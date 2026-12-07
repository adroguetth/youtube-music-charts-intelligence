# 🎵 Script 1: Adquisición Automatizada de Datos desde YouTube Charts

![MIT License](https://img.shields.io/badge/license-MIT-9ecae1?style=flat-square&logo=open-source-initiative&logoColor=white)
![ETL](https://img.shields.io/badge/ETL-9ecae1?style=flat-square)
![Data Ingestion](https://img.shields.io/badge/Data-Ingestion-blue?style=flat-square)
![Web Scraping](https://img.shields.io/badge/Web-Scraping-orange?style=flat-square)
![Local Only](https://img.shields.io/badge/Local-Only-critical?style=flat-square)
![YouTube Charts](https://img.shields.io/badge/YouTube-Charts-FF0000?style=flat-square&logo=youtube&logoColor=white)

![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white)
![Playwright](https://custom-icon-badges.demolab.com/badge/Playwright-2EAD33?logo=playwright&logoColor=white&style=flat-square)
![SQLite](https://img.shields.io/badge/SQLite-07405e?style=flat-square&logo=sqlite&logoColor=white)

> **Posición en el pipeline:** **`1_download_chart`** → `2_1_country_genre` → `2_2_song_catalog` → `3_chart_enrichment` → `4_notebooks` → `5_export`

> ⚠️ **Etapa solo local:** esta versión está diseñada para ejecutarse en un host físico con conexión residencial, una pantalla real y un perfil de navegador persistente. No se ejecuta en GitHub Actions, porque Google desafía la salida desde datacenters y el estado efímero del navegador.

> ⚠️ **Solo POSIX:** el bloqueo de proceso usa `fcntl`, por lo que las plataformas soportadas son Linux y macOS. Windows no está soportado directamente; WSL podría funcionar, pero no es el objetivo de despliegue.

> **Recursos obsoletos (deprecated):**
> - **Código:** [old_script.py](https://github.com/adroguetth/youtube-music-charts-intelligence/blob/main/scripts/deprecated/1_download/old_script.py)
> - **Documentación:** [1_download.md](https://github.com/adroguetth/youtube-music-charts-intelligence/blob/main/doc_en/deprecated/1_download.md)
> - **Workflow:** [workflow.txt](https://github.com/adroguetth/youtube-music-charts-intelligence/blob/main/scripts/deprecated/1_download/workflow.txt)

---

## 📋 Descripción General

El Script 1 es la **etapa de ingesta** del sistema de inteligencia de YouTube Charts. Descarga los charts semanales de uno o más países, normaliza cada fila a un esquema canónico, valida el resultado y lo persiste de dos formas:

1. **Snapshots CSV por país** — un archivo por país, usado entre el descargador y SQLite, y útil para inspección.
2. **Una base de datos SQLite por semana ISO** — cada base contiene una tabla por país, con el historial semanal completo.

La página del chart no es una tabla estática. Es una aplicación Polymer que renderiza mediante shadow DOM, expone un botón oficial de CSV solo a sesiones de confianza, y sirve interstitials de reCAPTCHA, hCaptcha, Turnstile o Cloudflare a las sesiones en las que no confía. Por lo tanto, el scraper es un **scraper de navegador**, no un cliente de API. Se ejecuta **con interfaz visible (headed) por defecto**, mantiene un **perfil persistente de Chrome**, calienta la sesión en la raíz del sitio y maneja los desafíos de forma automática.

### Modelo multi-país

La selección por defecto es:

```python
TARGET_COUNTRIES = ("global", "us", "in", "kr", "gb", "mx")
```

- `global` es el chart mundial, **no** un agregado de los charts por país.
- Cada país tiene su propio CSV y su propia tabla SQLite.
- Un país está completo cuando su tabla contiene al menos **50 filas no sintéticas** para la semana.
- Un país fallido o ausente nunca elimina ni sobrescribe la tabla de otro país.
- `--force` vuelve a descargar todos los países seleccionados, incluso los completos.

### Qué produce esta etapa

| Elemento | Ubicación | Formato |
| :--- | :--- | :--- |
| **CSV global** | `charts_archive/1_download-chart/latest_chart.csv` | CSV, columnas canónicas |
| **CSV por país** | `charts_archive/1_download-chart/latest_chart_<code>.csv` | CSV, columnas canónicas |
| **Base de datos semanal** | `charts_archive/1_download-chart/databases/youtube_charts_YYYY-Www.db` | SQLite, seis tablas de país por defecto |
| **Respaldos** | `charts_archive/1_download-chart/backup/backup_*.db` | Copias SQLite |
| **Logs** | `logs/scraper_YYYY-MM-DD.log` y `stdout` | Texto |
| **Artefactos de depuración** | `logs/debug/` | PNG, HTML, TXT (solo en caso de fallo) |
| **Fallback sintético** | `charts_archive/1_download-chart/fallback_chart_<week>_<country>.csv` | CSV, `is_synthetic=1` |

### ¿Por qué un host físico local?

La respuesta corta es **reputación de IP y estado del navegador**.

| Restricción | Runner de GitHub Actions | Host físico local |
| :--- | :--- | :--- |
| **IP de salida** | Rango de datacenter compartido, muy desafiado por Google | IP residencial/ISP, reputación normal |
| **Estado del navegador** | Efímero; el perfil desaparece al terminar el job | El `.browser-profile/` persistente conserva cookies y consentimiento |
| **Pantalla** | Ninguna; solo es posible headless | Pantalla real; Chrome headed es posible |
| **Manejo de desafíos** | El runner no puede mantener una sesión de confianza entre jobs | El perfil acumula confianza semana tras semana |
| **Tiempo de ejecución** | Límites de facturación, timeouts de jobs, concurrencia | Sin timeout externo; el operador controla el host |

El pipeline codifica esto como una guarda estricta:

```python
# scripts/1_download_chart/config.py
IS_GITHUB_ACTIONS = os.environ.get("GITHUB_ACTIONS") == "true"
IS_LOCAL = not IS_GITHUB_ACTIONS
```

```python
# scripts/1_download_chart/pipeline.py
if IS_GITHUB_ACTIONS:
    log.error("This build runs on local hosts only, not on CI runners")
    return ExitCode.NO_DATA
```

`download_youtube_charts()` repite la guarda antes de lanzar Playwright. Un job de CI no falla con un timeout confuso; termina de forma determinista con el código `20` y un mensaje claro.

---

## 🧩 Visión General de la Arquitectura

El pipeline está organizado intencionalmente en **módulos enfocados**, cada uno con una única responsabilidad. El objetivo no es minimizar líneas de código, sino asegurar que un cambio en una parte del proceso nunca rompa silenciosamente otra:

| Paquete / módulo | Responsabilidad |
| :--- | :--- |
| `__main__.py` | Punto de entrada: analiza argumentos, configura el logging, crea directorios y adquiere el bloqueo de proceso. |
| `pipeline.py` | El orquestador multi-país: ejecuta el ciclo por país, los circuit breakers, la retención y el resumen, y decide el código de salida. |
| `country_download.py` | Escalera de reintentos por país, rotación de proxy, validación y la compuerta de fallback. |
| `idempotency.py` | Verificación de completitud por país. |
| `cli.py` | Parser de argumentos y validación de países. |
| `config.py` | Rutas, alias de países, umbrales, rotación de proxy y flags del navegador. |
| `core/extraction/` | Todas las estrategias de extracción (DOM, shadow DOM, JSON embebido, API interna `youtubei`). |
| `core/browser/` | Ciclo de vida del navegador, identidad, navegación e interacción humanizada. |
| `core/download/` | Orquestación con Playwright y fallback HTTP directo. |
| `core/captcha/` | Detección de desafíos, estado compartido y recuperación automática. |
| `core/sqlite/` | Esquema de la base semanal, preparación, escrituras por país y consultas de inventario. |
| `persistence/` | Escritura y lectura de CSV, respaldos y políticas de retención. |
| `models/` | El esquema canónico (`ChartEntry`, `ChartData`) y el único límite de normalización. CSV y SQLite consumen estos tipos, por lo que no pueden divergir. |
| `utils/` | Helpers puros: parsers, bloqueo de procesos, limpieza de procesos huérfanos y configuración de logging. |
| `fallbacks/` | Datos sintéticos deterministas para pruebas y desarrollo offline. Nunca se escriben en `latest_chart*.csv`. |

La dirección de dependencias es **estricta y unidireccional**:

```text
__main__.py
   │
   ├──► cli.py ──────────────► models/enums.py
   ├──► config.py
   ├──► pipeline.py
   │      ├──► country_download.py
   │      │      ├──► core/browser/
   │      │      ├──► core/captcha/
   │      │      ├──► core/download/
   │      │      └──► fallbacks/synthetic.py
   │      ├──► idempotency.py ──► core/sqlite/queries.py
   │      ├──► core/sqlite/
   │      └──► persistence/backup.py
   ├──► persistence/csv_handler.py ──► models/chart.py
   │                                  └──► core/reassembler.py
   └──► utils/locking.py, utils/processes.py, utils/logging_setup.py
```

Ningún extractor escribe en SQLite. Ningún módulo de persistencia lanza un navegador. `utils/` nunca importa Playwright. Solo el punto de entrada y el pipeline conocen el orden completo de las operaciones. `core/sqlite/` es dueño de SQLite; `persistence/` es dueño de los CSV y los respaldos.

### Decisiones de diseño

| Decisión | Alternativa | Por qué esta |
| :--- | :--- | :--- |
| Navegador headed por defecto | Headless | Las sesiones headless son desafiadas casi de inmediato |
| Perfil persistente | Contexto nuevo en cada ejecución | La confianza se acumula; el perfil es el activo anti-captcha |
| Escalera de recuperación automática | Prompt manual de captcha | Cron nunca debe quedar bloqueado esperando a un humano |
| Tres intentos por país | Reintento infinito | Tiempo de ejecución acotado; el código `21` le indica a cron que reintente más tarde |
| Rotación de proxy por intento | Una sola salida | Una IP nueva es la única palanca que no destruye la confianza del perfil |
| Una BD por semana ISO | Una BD que crece sin límite | Fácil de publicar, inspeccionar, respaldar y retener |
| Una tabla por país | Una tabla global | Aislamiento por país e idempotencia por país |
| Delete-and-insert por país | Solo append | Los re-scrapes son idempotentes; no hay semanas duplicadas |
| CSV + SQLite | Solo SQLite | El CSV es portable; SQLite es el historial consultable |
| Códigos de salida explícitos | `1` genérico para todo | Cron y las alertas distinguen lo reintentable de lo terminal |
| Fallback sintético tras un flag | Placeholders silenciosos | Las pruebas pueden correr offline sin contaminar datos reales |

---

## ✨ Características Principales

### Ingesta multi-país

- Un conjunto por defecto de seis países: `global`, `us`, `in`, `kr`, `gb`, `mx`.
- `--country` acepta un código, una lista separada por comas, punto y coma o espacios, nombres comunes de países, o `all`.
- Los tokens de país desconocidos son rechazados por la CLI en lugar de producir una tabla vacía o inesperada.
- El pipeline descarga cada país de forma secuencial, con un retardo aleatorio entre países.

### Modelo SQLite por país

- Una base de datos por semana ISO, una tabla por país.
- Nombres canónicos de tabla: `chart_data_global`, `chart_data_us`, `chart_data_in`, `chart_data_kr`, `chart_data_gb`, `chart_data_mx`.
- La tabla heredada `chart_data` se renombra in situ a `chart_data_global` en la primera ejecución sobre una base semanal antigua.
- El delete-and-insert está acotado a una sola tabla de país, de modo que un país fallido no puede dañar a otro.
- La idempotencia es por país: los países completos se omiten, los que faltan se descargan.

### Esquema canónico exacto

Cada tabla de país tiene las mismas **14 columnas**:

`Rank`, `Previous Rank`, `Track Name`, `Artist Names`, `Periods on Chart`, `Views`, `Views Raw`, `Growth`, `YouTube URL`, `download_date`, `download_time`, `week_id`, `timestamp`, `is_synthetic`.

El esquema se crea de forma idempotente, y las tablas antiguas incorporan `is_synthetic` sin necesidad de reconstruirse.

### Archivos CSV por país

- `global` conserva el nombre histórico: `latest_chart.csv`.
- Los demás países usan `latest_chart_<code>.csv`.
- El botón oficial de descarga escribe en un archivo temporal hermano `.download`, y el llamador lo promueve solo después de validar el número de filas. Una exportación truncada no puede destruir el CSV anterior.

### División del paquete core

`core/` está dividido por responsabilidad:

- `core/extraction/` — DOM, shadow DOM, JSON embebido, `youtubei`, artefactos de depuración.
- `core/browser/` — identidad, sesión, interacción humanizada, navegación, diagnósticos, botón de descarga, preparación de página.
- `core/download/` — orquestación con Playwright y fallback HTTP directo.
- `core/captcha/` — estado compartido, detección, recuperación automática.
- `core/sqlite/` — esquema, preparación, escrituras por país, consultas de inventario.

Las rutas de importación históricas siguen disponibles mediante shims de compatibilidad:

- `core/extractor.py`
- `core/page_prep.py`
- `core/downloader.py`
- `persistence/sqlite_handler.py`

### Endurecimiento anti-bot

- `fetch` dentro de la página para `youtubei/v1/browse`, de modo que las solicitudes heredan la huella TLS, las cookies y los headers del navegador.
- Retardos con jitter y backoff exponencial en los reintentos.
- Movimiento de mouse humanizado, clics de consentimiento, clics en el botón de descarga y scroll gradual.
- Detección de interstitials de reCAPTCHA, hCaptcha, Turnstile y Cloudflare.
- Escalera de recuperación automática: recarga → ciclo por la raíz del sitio → reintento del llamador/rotación de proxy.
- Tope de racha de desafíos para dejar de reintentar con una IP quemada.
- Retardo aleatorio entre países y circuit breakers tras fallos repetidos.
- Se omite el HTTP directo después de un desafío del navegador para proteger la IP.

### Validación y fallback

- Cada estrategia se valida contra un umbral de filas antes de reemplazar el CSV de destino.
- `--allow-fallback` es la única vía que escribe filas sintéticas.
- Los archivos de fallback sintético incluyen tanto la semana como el país en el nombre.
- Una ejecución sin datos utilizables no crea una base semanal vacía.

### Reglas de calidad de código

- Cada archivo Python se mantiene en **300 líneas o menos**.
- Cada módulo conserva la plantilla de docstring del proyecto en inglés con `Features`, `Dependencies`, `Requirements`, `Notes`, `Author`, `Repository` y `Email`.
- Los banners de sección usan el formato exacto del proyecto.

### Ingesta

- **Chromium o Chrome headed por defecto** — la ventana es visible; headless es opcional y se desaconseja explícitamente.
- **Perfil persistente** (`.browser-profile/`) — conserva consentimiento, cookies y estado de sesión entre semanas.
- **Navegación de calentamiento** — visita `https://charts.youtube.com/` antes de la URL del chart.
- **Manejo del consentimiento en inglés** — `Accept all`, `Reject all`, `Accept`, `Reject`.
- **Seis estrategias de extracción**, de la más barata y autoritativa a la menos:
  1. Botón oficial de descarga de CSV.
  2. Endpoint interno `youtubei/v1/browse`, invocado con `fetch` dentro de la página.
  3. Recorrido de DOM + shadow DOM.
  4. JSON embebido (`__NEXT_DATA__`, `ytInitialData`).
  5. Heurística de tabla sobre `body.innerText`.
  6. Payloads JSON de red capturados.
- **Consciente del shadow DOM** — `document.body.innerText` está vacío en esta página Polymer; los extractores recorren los shadow roots.
- **Esquema canónico** — nueve columnas de chart más cinco columnas de metadatos en SQLite.
- **100 canciones por chart** — la página expone el top 100; los umbrales permiten resultados parciales cuando cambia el layout.

### Resiliencia

- **Detección automática de desafíos** — frames, locators que atraviesan shadow DOM, recorrido profundo en JS, título de página, texto visible y tamaño de layout.
- **Escalera de recuperación automática** — recarga → rebote por la raíz del sitio → rotación de salida → código de salida `21`.
- **Nunca un prompt manual** — no hay `input()` en la ruta de desafíos.
- **Rotación de proxy** — `YOUTUBE_CHARTS_PROXY_LIST` se consume un endpoint por intento.
- **Reintentos con jitter** — tres intentos con backoff exponencial y jitter aleatorio.
- **Limpieza de procesos huérfanos** — un Chromium caído se termina antes del siguiente intento; el perfil se preserva.
- **Bloqueo de proceso** — `flock` evita que dos ejecuciones de cron corrompan el perfil.
- **Idempotencia por país** — un país con al menos 50 filas reales se omite salvo `--force`.
- **Aislamiento por país** — un país fallido no puede sobrescribir la tabla de otro.
- **Umbrales de filas** — un render parcial nunca sobrescribe un CSV completo.
- **Circuit breakers** — la ejecución se detiene tras dos desafíos consecutivos o tres fallos consecutivos.
- **Códigos de salida explícitos** — `10`, `20`, `21`, `30` le dicen a cron exactamente qué pasó.
- **Fallback sintético con compuerta** — `--allow-fallback` es la única vía que escribe filas placeholder.

### Operaciones

- **Guarda solo-local** — `GITHUB_ACTIONS=true` termina con el código `20` antes de tocar el navegador.
- **Compatible con cron y systemd** — `--terminal` desactiva los prompts; las rutas están ancladas en la raíz del repositorio.
- **Archivo de log diario** — `logs/scraper_YYYY-MM-DD.log`, además de stdout.
- **Artefactos de depuración** — captura de pantalla, HTML, texto del shadow DOM y log de red en caso de fallo.
- **Respaldo antes de reescribir** — una BD semanal existente se copia antes de la primera escritura de una ejecución.
- **Retención** — 7 días de respaldos, 52 semanas de bases de datos (configurable).
- **Resultados publicables** — solo `charts_archive/` está pensado para ser commiteado.

---

## 🛡 Medidas Anti-Bot

El scraper no intenta resolver captchas de forma programática. Su estrategia es verse y comportarse como un navegador headed normal en una conexión residencial de confianza, y detenerse antes de quemar la IP de salida cuando Google insiste en un desafío.

### Capa 1 — Red y reputación del host

| Medida | Implementación |
| :--- | :--- |
| **Salida residencial local** | El pipeline se niega a ejecutarse cuando `GITHUB_ACTIONS=true`; las IP de datacenter de CI son el peor punto de partida posible. |
| **Rotación opcional de proxy** | `YOUTUBE_CHARTS_PROXY_LIST` se consume un endpoint por intento; `YOUTUBE_CHARTS_PROXY` es la forma de proxy único. |
| **HTTP directo omitido tras un desafío** | Una segunda huella TLS desde la misma IP suele empeorar el bloqueo, por lo que los intentos con navegador tienen prioridad. |
| **Backoff HTTP con jitter** | El fallback HTTP directo espera ante `403`, `429` y `503` en lugar de reintentar de inmediato. |
| **Retardo por país** | Los países se separan por un retardo aleatorio en el rango de `6.0–15.0 s`. |
| **Circuit breakers** | La ejecución se detiene tras dos desafíos consecutivos o tres fallos consecutivos, protegiendo el perfil y la IP. |

### Capa 2 — Identidad del navegador

| Medida | Implementación |
| :--- | :--- |
| **Headed por defecto** | Chrome headless es desafiado mucho más seguido. `--headless` existe para depuración, no para producción. |
| **Perfil persistente** | `.browser-profile/` acumula consentimiento, cookies y confianza de sesión a lo largo de las semanas. |
| **Contexto coherente** | User agent de Chrome 140, locale `en-US`, zona horaria configurada, headers `Accept`, `Accept-Language` y `Referer`. |
| **Endurecimiento del navigator** | Un init script elimina `navigator.webdriver`, establece idiomas en inglés, provee colecciones de plugins/mime-types, expone `window.chrome` y normaliza la respuesta del permiso de notificaciones. |
| **Flags de Chromium** | `--disable-blink-features=AutomationControlled`, translate/infobars/popup blocking desactivados, viewport fijo y ventana maximizada. |
| **Huella de fallback headless** | Cuando se solicita headless explícitamente, se usa `--headless=new` en lugar del modo headless antiguo. |
| **Preservación del perfil** | El ciclo de reintentos nunca elimina el perfil; `--wipe-profile` es la única vía de reseteo, y es explícita. |

### Capa 3 — Calentamiento de sesión y navegación

| Medida | Implementación |
| :--- | :--- |
| **Calentamiento en la raíz** | El navegador visita `https://charts.youtube.com/`, espera, descarta el consentimiento y mueve el mouse antes de solicitar el chart. |
| **Manejo del consentimiento** | Los botones se resuelven por rol accesible y se pulsan con un helper humanizado. |
| **Scroll gradual** | De tres a seis pasos de scroll aleatorios disparan el renderizado perezoso, con movimiento ocasional del mouse y retorno al inicio. |
| **URLs candidatas** | Primero se prueba el layout actual y luego la URL heredada `/weekly`. |

### Capa 4 — Interacción humanizada y temporización

| Medida | Implementación |
| :--- | :--- |
| **Pausas aleatorias** | `human_pause()` usa rangos en lugar de sleeps fijos. |
| **Jitter del mouse** | Los clics se mueven a un punto aleatorio dentro del bounding box del elemento, con pasos de movimiento aleatorios. |
| **Fallback de clic** | Si el elemento no tiene un box utilizable, el helper recurre a un clic normal de Playwright. |
| **Recuperación con jitter** | Los retardos de espera de la recuperación varían entre `0.75×` y `1.35×` del retardo base. |
| **Backoff con jitter** | Los reintentos por país usan `10 s × 2^(attempt-1) × random(0.7, 1.3)`. |
| **Retardos HTTP con jitter** | El retardo normal de reintento es `1.5–4.0 s`; las respuestas bloqueadas esperan `4.0–9.0 s`. |

### Capa 5 — Detección de desafíos

La detección combina señales independientes, porque el iframe del desafío es cross-origin y está anidado dentro de shadow roots:

| Señal | Qué detecta |
| :--- | :--- |
| **Frames de Playwright** | URLs de frames de reCAPTCHA, hCaptcha, Turnstile y Cloudflare. |
| **Locators que atraviesan shadow DOM** | Iframes y contenedores de desafío visibles que `document.querySelectorAll` no puede ver. |
| **Recorrido profundo en JavaScript** | Roots light y shadow, `src` de iframes, marcadores de class/id y texto renderizado. |
| **Título de página** | `Just a moment`, `Attention required`, `Verify you are human`. |
| **Texto visible** | `Select all images`, `Click verify`, `I'm not a robot`, `Verify you are human`, `Checking your browser`, `unusual traffic`. |
| **Umbral de tamaño de layout** | Solo cuentan frames o contenedores de al menos `200 × 80`, por lo que se ignoran los iframes de fondo de 1 px. |
| **Sonda de contenido del chart** | Si el encabezado semanal del chart y las métricas están presentes, la página se considera utilizable aunque exista un frame de desafío oculto. |

Familias de desafíos soportadas:

- **reCAPTCHA** — `recaptcha`, `google.com/recaptcha`, `/api2/`, `bframe`, `/anchor`.
- **hCaptcha** — `hcaptcha`, `h-captcha`.
- **Cloudflare Turnstile** — `turnstile`, `cf-turnstile`, `challenges.cloudflare.com`.
- **Interstitial de Cloudflare** — `challenge-platform`, `challenge-form`, `challenge-running`, `Just a moment`, `Checking your browser`.

### Capa 6 — Recuperación automática

La escalera de recuperación es completamente automática:

1. **Peldaño de recarga** — recarga la misma URL con un token de desafío nuevo, espera un intervalo con jitter y sondea el chart.
2. **Peldaño de ciclo por la raíz** — navega a `https://charts.youtube.com/`, espera y vuelve al chart. Esto reemite el consentimiento y el estado de sesión ligados al último documento de nivel superior.
3. **Reintento del llamador** — si ambos peldaños fallan, se lanza `ChallengeDetected`; el ciclo de reintentos por país rota el proxy, limpia huérfanos y reintenta con backoff exponencial con jitter.
4. **Tope de racha** — la racha de desafíos a nivel de proceso detiene la recuperación tras `MAX_CHALLENGE_STREAK = 3`, para no martillar una salida quemada.

### Capa 7 — Anti-automatización en la ruta de extracción

| Medida | Implementación |
| :--- | :--- |
| **`fetch` dentro de la página** | `youtubei/v1/browse` se invoca con `fetch` dentro de la página cargada, heredando la huella TLS, las cookies y los headers del navegador. |
| **Sin desajuste TLS Python/Node** | El código evita deliberadamente `page.request` y los clientes HTTP de Python para el endpoint interno. |
| **Fallback elegante del endpoint** | Un `404` de `youtubei` se trata como un cambio de layout, no como un desafío, y se ejecutan las estrategias de DOM. |
| **Validación de descarga temporal** | El CSV oficial se guarda en `*.download`, se valida y solo entonces se promueve sobre el snapshot anterior. |
| **Evidencia de depuración** | Las rutas de fallo escriben captura de pantalla, HTML, texto del shadow DOM y logs de red para diagnóstico. |

> **Lo que no se intenta:** resolver desafíos de reCAPTCHA, hCaptcha, Turnstile o Cloudflare de forma programática. Las palancas confiables son un perfil de confianza, un navegador headed, una sesión calentada, temporización humanizada y una IP de salida distinta.

---

## 📁 Estructura de Módulos

```text
scripts/1_download_chart/                       6,679 lines / 54 files
├── __main__.py                                  141   entry point and lock
├── __init__.py                                   38   package docstring
├── cli.py                                       175   argparse definition
├── config.py                                    292   paths, countries, flags
├── country_download.py                          261   per-country retries
├── idempotency.py                                77   per-country skip guard
├── pipeline.py                                  286   multi-country orchestrator
├── schema.py                                     79   canonical columns and aliases
│
├── core/                                        354
│   ├── __init__.py                               34
│   ├── extractor.py                              36   compatibility shim
│   ├── page_prep.py                              36   compatibility shim
│   ├── downloader.py                             36   compatibility shim
│   └── reassembler.py                           212   row cleanup and repair
│
│   ├── extraction/                            1,140
│   │   ├── __init__.py                           68   facade
│   │   ├── js_probes.py                         299   JavaScript probes
│   │   ├── dom.py                               159   DOM / shadow DOM
│   │   ├── json.py                              219   embedded and network JSON
│   │   ├── youtubei.py                          178   in-page endpoint client
│   │   ├── youtubei_json.py                     130   renderer parser
│   │   └── debug.py                              87   debug artifacts
│   │
│   ├── browser/                                 981
│   │   ├── __init__.py                           50   session facade
│   │   ├── session.py                           286   launch and teardown
│   │   ├── identity.py                           68   anti-detection script
│   │   ├── human.py                              72   pauses, mouse and clicks
│   │   ├── navigation.py                        133   warm-up, consent, scroll
│   │   ├── diagnostics.py                       203   page and network capture
│   │   ├── download_button.py                   112   official CSV export
│   │   └── page_prep.py                          57   page-helper facade
│   │
│   ├── download/                                476
│   │   ├── __init__.py                           37   facade
│   │   ├── playwright.py                        300   strategy orchestration
│   │   └── http.py                              139   direct HTTP fallback
│   │
│   ├── captcha/                                 496
│   │   ├── __init__.py                           52   facade
│   │   ├── base.py                               85   shared state and content check
│   │   ├── detect.py                            240   challenge detection
│   │   └── recovery.py                          119   automatic recovery
│   │
│   └── sqlite/                                  654
│       ├── __init__.py                           48   facade
│       ├── schema.py                            145   tables, indexes, migration
│       ├── prepare.py                           111   weekly database preparation
│       ├── write.py                             176   per-country delete/insert
│       └── queries.py                           174   inventory and counts
│
├── models/                                      291
│   ├── __init__.py                               30
│   ├── chart.py                                 200   ChartEntry / ChartData
│   └── enums.py                                  61   ChartType / ExitCode
│
├── persistence/                                 297
│   ├── __init__.py                               31
│   ├── backup.py                                124   backups and retention
│   ├── csv_handler.py                           106   canonical CSV read/write
│   └── sqlite_handler.py                         36   compatibility shim
│
├── utils/                                       496
│   ├── __init__.py                               31
│   ├── locking.py                               107   flock and Chrome lock cleanup
│   ├── logging_setup.py                          87   console + daily file
│   ├── parsers.py                               149   pure parsing helpers
│   └── processes.py                             122   orphan reaping, xdg-open
│
└── fallbacks/                                   145
    ├── __init__.py                               30
    └── synthetic.py                             115   deterministic test rows
```

El directorio del paquete comienza con un dígito, por lo que no se puede importar con una sentencia `import` normal. La única invocación soportada es:

```bash
python -m scripts.1_download_chart
```

### Shims de compatibilidad

El refactor movió las implementaciones a subpaquetes conservando las rutas de importación históricas:

| Shim | Implementación |
| :--- | :--- |
| `core/extractor.py` | Re-exporta `core/extraction` |
| `core/page_prep.py` | Re-exporta `core/browser/page_prep` |
| `core/downloader.py` | Re-exporta `core/download` |
| `persistence/sqlite_handler.py` | Re-exporta `core/sqlite` |

El código nuevo debe importar directamente desde el subpaquete correspondiente.

---

## 🔍 Análisis Detallado de Módulos

### 1. Punto de entrada — `__main__.py`

**Propósito:** analizar argumentos, configurar el logging, crear los directorios de ejecución, adquirir el bloqueo de proceso, opcionalmente borrar el perfil y delegar en `pipeline.run_pipeline()`.

**Flujo:**

```text
0. parse arguments and validate country selection
1. configure logging and create directories
2. acquire the process lock
3. wipe the profile only when --wipe-profile is set
4. run the multi-country pipeline
5. honour --open-folder and --pause outside the lock
```

El bloqueo de proceso se mantiene durante toda la ejecución, de modo que dos entradas de cron no pueden compartir el perfil del navegador. Ante contención del bloqueo, el proceso termina con `30`.

### 2. CLI — `cli.py`

**Propósito:** un flag por comportamiento, documentado para operadores de cron.

```bash
python -m scripts.1_download_chart --help
```

Comportamientos clave:

- `--country/--countries` es `all` por defecto.
- El valor puede ser un código (`us`), una lista (`us,mx,gb` o `us mx gb`), un nombre común (`mexico`, `united kingdom`) o `all`.
- Los tokens desconocidos se rechazan antes de que inicie el pipeline.
- `--terminal` desactiva los prompts; **no** es un flag de headless.

### 3. Configuración — `config.py`

**Propósito:** única fuente de verdad para rutas, países objetivo, alias, umbrales, rotación de proxy, identidad del navegador y flags de Chromium.

```python
TARGET_COUNTRIES = ("global", "us", "in", "kr", "gb", "mx")
TABLE_PREFIX = "chart_data"

MIN_ROWS_PRIMARY = 20
MIN_ROWS_SECONDARY = 10
MIN_ROWS_IDEMPOTENCY = 50

BACKUP_RETENTION_DAYS = 7
DATABASE_RETENTION_WEEKS = 52
```

Todas las rutas están ancladas en la raíz del repositorio. `YOUTUBE_CHARTS_BASE_DIR` reubica todo el despliegue sin editar código.

### 4. Extracción — `core/extraction/`

| Módulo | Responsabilidad |
| :--- | :--- |
| `js_probes.py` | Sondas JavaScript sin dependencias para filas del chart y texto del shadow DOM. |
| `dom.py` | Extracción de DOM / shadow DOM, fallback de texto plano, texto del shadow DOM. |
| `json.py` | `__NEXT_DATA__`, `ytInitialData`, JSON genérico y parseo de payloads de red. |
| `youtubei.py` | Cliente con `fetch` dentro de la página para `youtubei/v1/browse`. |
| `youtubei_json.py` | Parser de music list renderers. |
| `debug.py` | Artefactos de captura de pantalla, HTML y texto del shadow DOM en caso de fallo. |
| `__init__.py` | Fachada estable usada por el descargador y el detector de captcha. |

Los extractores devuelven diccionarios crudos. La normalización ocurre exactamente una vez, en el límite de persistencia.

### 5. Navegador — `core/browser/`

| Módulo | Responsabilidad |
| :--- | :--- |
| `session.py` | Preflight de Playwright, lanzamiento headed/headless, perfil persistente, cierre. |
| `identity.py` | Init script que elimina marcadores de automatización y mantiene coherente el navigator. |
| `human.py` | Pausas aleatorias, movimiento de mouse con jitter y fallback de clic. |
| `navigation.py` | Calentamiento en la raíz, descarte del consentimiento y scroll gradual aleatorio. |
| `diagnostics.py` | Estructura de la página, texto del shadow DOM y logs de captura de red. |
| `download_button.py` | Exportación oficial de CSV mediante un archivo temporal validado. |
| `page_prep.py` | Fachada de los helpers de página usados por `download/playwright.py`. |

El perfil persistente es el principal activo anti-captcha. Nunca se descarta automáticamente.

### 6. Descarga — `core/download/`

| Módulo | Responsabilidad |
| :--- | :--- |
| `playwright.py` | Ejecuta cada estrategia de extracción contra las URLs candidatas del chart. |
| `http.py` | Fallback HTTP directo que parsea islas de JSON embebido. |

Orden de estrategias por URL:

1. Botón oficial de descarga.
2. `youtubei/v1/browse` dentro de la página.
3. DOM + shadow DOM.
4. JSON embebido (`__NEXT_DATA__`, `ytInitialData`).
5. Heurística de `body.innerText`.
6. JSON de red capturado.

Una estrategia debe cumplir `MIN_ROWS_PRIMARY` o `MIN_ROWS_SECONDARY` antes de que su CSV sea promovido. `ChallengeDetected` se propaga, nunca se silencia.

### 7. Captcha — `core/captcha/`

| Módulo | Responsabilidad |
| :--- | :--- |
| `base.py` | `ChallengeDetected`, heurística de contenido del chart y racha a nivel de proceso. |
| `detect.py` | Detección de reCAPTCHA, hCaptcha, Turnstile y Cloudflare. |
| `recovery.py` | Peldaños de recuperación por recarga y por la raíz del sitio, con espera con jitter. |
| `__init__.py` | Fachada estable para el descargador y el ciclo por país. |

La escalera de recuperación es automática. No hay prompt manual de captcha.

### 8. SQLite — `core/sqlite/`

| Módulo | Responsabilidad |
| :--- | :--- |
| `schema.py` | Tabla canónica de 14 columnas, índices y migración heredada. |
| `prepare.py` | Crea la base semanal y una tabla por país. |
| `write.py` | Delete-and-insert acotado a un país. |
| `queries.py` | Conteos de filas no sintéticas e inventario de bases de datos. |
| `__init__.py` | Fachada estable usada por el pipeline y la guarda de idempotencia. |

### 9. Persistencia, modelos y utilidades

- `persistence/csv_handler.py` — limpia, reensambla, normaliza y escribe el CSV canónico.
- `persistence/backup.py` — nombres de respaldo con microsegundos y retención por tiempo/semana.
- `models/chart.py` — el único límite de normalización (`ChartEntry`, `ChartData`).
- `models/enums.py` — identificadores de chart y códigos de salida.
- `utils/parsers.py` — helpers de parseo puros, sin I/O.
- `utils/locking.py` — `flock` y limpieza de singleton de Chrome.
- `utils/processes.py` — limpieza de huérfanos y `xdg-open`.
- `utils/logging_setup.py` — logging en consola y en archivo diario.
- `fallbacks/synthetic.py` — archivos placeholder deterministas de 100 filas tras `--allow-fallback`.

---

## 📊 Diagrama de Flujo de Datos

```mermaid
flowchart TD
    A([cron or manual launch]) --> B[parse arguments]
    B --> C[validate country selection]
    C --> D[configure logging and directories]
    D --> E{process lock}
    E -->|busy| F([exit 30])
    E -->|acquired| G{GITHUB_ACTIONS}
    G -->|yes| H([exit 20])
    G -->|no| I[check per-country completeness]
    I -->|every country complete| J([exit 10])
    I -->|pending countries| K[check Playwright]
    K --> L{for each country}
    L --> M[random delay between countries]
    M --> N[download attempts with proxy rotation]
    N --> O[browser session + persistent profile]
    O --> P[warm-up and consent]
    P --> Q[load chart URL]
    Q --> R{chart rendered}
    R -->|no| S{challenge detected}
    S -->|yes| T[reload]
    T --> U{cleared}
    U -->|yes| V[run extractors]
    U -->|no| W[root cycle]
    W --> X{cleared}
    X -->|yes| V
    X -->|no| Y[ChallengeDetected]
    Y --> Z[rotate proxy and retry]
    Z --> N
    S -->|no| V
    R -->|yes| V
    V --> AA{strategy yields enough rows}
    AA -->|download button| AB[validate temporary CSV]
    AA -->|youtubei, DOM, JSON, text, network| AB
    AA -->|no| AC[debug artifacts]
    AC --> Z
    AB --> AD{rows enough}
    AD -->|no| AE{fallback allowed}
    AE -->|yes| AF[synthetic CSV]
    AE -->|no| AG[mark country failed]
    AD -->|yes| AH[prepare database once]
    AF --> AH
    AH --> AI[delete and insert one country table]
    AI --> AJ{more pending countries}
    AJ -->|yes| L
    AJ -->|no| AK[retention cleanup]
    AK --> AL[inventory summary]
    AL --> AM{any failed}
    AM -->|no| AN([exit 0])
    AM -->|yes, none stored + challenge| AO([exit 21])
    AM -->|yes, other| AP([exit 20])
```

### Ciclo de vida de una solicitud, en palabras

1. **Entrada:** analiza los flags, configura el logging, crea los directorios y adquiere el bloqueo.
2. **Guarda:** rechaza los runners de CI; verifica el conteo de filas reales de cada país seleccionado.
3. **Navegador:** verifica Playwright y Chromium; en Linux local el script nunca instala paquetes.
4. **Por país:** espera un retardo aleatorio y luego ejecuta hasta tres intentos con navegador y rotación de proxy.
5. **Calentamiento:** visita la raíz del sitio, descarta el consentimiento y mueve el mouse antes de solicitar el chart.
6. **Desafío:** detecta y se recupera automáticamente; si la recuperación falla, lanza `ChallengeDetected`.
7. **Extracción:** botón oficial → `youtubei` → DOM → JSON embebido → `innerText` → payloads de red.
8. **Validación:** aplica los umbrales de filas y la compuerta de fallback por país.
9. **Persistencia:** prepara la BD semanal una sola vez y luego hace delete-and-insert solo en la tabla del país actual.
10. **Retención y resumen:** poda respaldos/bases antiguos e imprime el inventario.

---

## 🗄 Modelo SQLite

### Una base de datos por semana ISO

```text
charts_archive/1_download-chart/databases/youtube_charts_2026-W49.db
```

### Una tabla por país

| País | Tabla |
| :--- | :--- |
| Global | `chart_data_global` |
| Estados Unidos | `chart_data_us` |
| India | `chart_data_in` |
| Corea del Sur | `chart_data_kr` |
| Reino Unido | `chart_data_gb` |
| México | `chart_data_mx` |

### Esquema exacto

Cada tabla de país tiene las mismas 14 columnas:

```sql
CREATE TABLE IF NOT EXISTS chart_data_us (
    "Rank" INTEGER,
    "Previous Rank" INTEGER,
    "Track Name" TEXT,
    "Artist Names" TEXT,
    "Periods on Chart" INTEGER,
    "Views" INTEGER,
    "Views Raw" TEXT,
    "Growth" TEXT,
    "YouTube URL" TEXT,
    download_date TEXT,
    download_time TEXT,
    week_id TEXT,
    timestamp TEXT,
    is_synthetic INTEGER DEFAULT 0
);
```

Los índices tienen espacio de nombres por tabla:

- `idx_<table>_date` sobre `download_date`
- `idx_<table>_week` sobre `week_id`
- `idx_<table>_rank` sobre `Rank`
- `idx_<table>_artist` sobre `Artist Names`

### Migración heredada

Las bases semanales antiguas usaban una única tabla llamada `chart_data`. En la primera ejecución, se renombra in situ:

```text
chart_data → chart_data_global
```

No se elimina nada. El historial mundial se preserva y luego se refresca con el scrape global.

### Aislamiento por país

La transacción de escritura está acotada a una sola tabla:

```sql
DELETE FROM "chart_data_us" WHERE week_id = ?;
INSERT INTO "chart_data_us" (...) VALUES (...);
```

Un fallo o un scrape vacío de `us` no puede tocar `chart_data_global`, `chart_data_in`, `chart_data_kr`, `chart_data_gb` ni `chart_data_mx`.

### Idempotencia

- Un país está completo cuando `count_real_rows(db, week, country) >= 50`.
- Las filas sintéticas nunca cuentan para la completitud.
- `--force` omite la guarda para todos los países seleccionados.
- Si todos los países seleccionados están completos, la ejecución termina con `10` sin lanzar el navegador.
- Si la base de datos es ilegible, el país se trata como incompleto en lugar de abortar la ejecución.

### Fila de ejemplo

```text
(1, 1, 'गुज़ारिश', 'Satinder Sartaaj', 8, 47326018, '47326018',
 '0.11%', 'https://www.youtube.com/watch?v=CEbB9kdu8ng',
 '2026-12-07', '14:02:25', '2026-W49', '20261207_140225', 0)
```

---

## 📤 Modelo CSV

### Rutas de CSV por país

| País | Ruta |
| :--- | :--- |
| `global` | `charts_archive/1_download-chart/latest_chart.csv` |
| `us` | `charts_archive/1_download-chart/latest_chart_us.csv` |
| `in` | `charts_archive/1_download-chart/latest_chart_in.csv` |
| `kr` | `charts_archive/1_download-chart/latest_chart_kr.csv` |
| `gb` | `charts_archive/1_download-chart/latest_chart_gb.csv` |
| `mx` | `charts_archive/1_download-chart/latest_chart_mx.csv` |

### Columnas canónicas del CSV

El escritor canónico emite nueve columnas:

| Columna | Tipo | Notas |
| :--- | :--- | :--- |
| `Rank` | entero | `1..100` |
| `Previous Rank` | entero | Puede estar vacío |
| `Track Name` | texto | Título de la canción |
| `Artist Names` | texto | Cadena de colaboración, preservada tal cual |
| `Periods on Chart` | entero | Semanas/períodos en el chart |
| `Views` | entero | Parseado desde `1,234,567`, `5.2M`, `850K`, `1.1B` |
| `Views Raw` | texto | Cadena original de vistas; puede faltar en las exportaciones oficiales |
| `Growth` | texto | `0.11%`, `NEW`, `↑ 2`, `Same`, … |
| `YouTube URL` | texto | `https://www.youtube.com/watch?v=…` |

El botón oficial de descarga exporta **ocho** columnas (sin `Views Raw`). El lector normaliza ambos formatos; SQLite siempre almacena las nueve canónicas más los metadatos.

### Fallback sintético

- Solo `--allow-fallback` puede producir filas sintéticas.
- El archivo es `fallback_chart_<week>_<country>.csv`, nunca un `latest_chart_*.csv`.
- Cada fila lleva `is_synthetic=1`.
- La consola imprime `WARNING: SYNTHETIC ROWS WERE WRITTEN`.

---

## ▶️ Ejecución del Pipeline

### Comandos comunes

```bash
# Default: all six countries, headed, non-interactive
python -m scripts.1_download_chart --terminal --use-chrome

# One country
python -m scripts.1_download_chart --terminal --use-chrome --country us

# Several countries
python -m scripts.1_download_chart --terminal --use-chrome --country us,mx,gb

# Country names are accepted too
python -m scripts.1_download_chart --terminal --country mexico

# Force a re-scrape of every selected country
python -m scripts.1_download_chart --terminal --use-chrome --force

# Specific chart and week
python -m scripts.1_download_chart --terminal --use-chrome --country global --chart TopSongs --week 2026-W49

# Skip Playwright and use direct HTTP only (usually blocked)
python -m scripts.1_download_chart --terminal --no-browser --country us

# Tests only: allow synthetic rows when the download fails
python -m scripts.1_download_chart --terminal --no-browser --allow-fallback --country mx

# Destructive: delete the persistent profile, then run
python -m scripts.1_download_chart --terminal --use-chrome --wipe-profile

# Not recommended: force headless
python -m scripts.1_download_chart --terminal --use-chrome --headless
```

> El directorio del paquete comienza con un dígito. `python scripts/1_download_chart/__main__.py` no está soportado; usa `python -m scripts.1_download_chart` desde la raíz del repositorio.

### Referencia de flags

| Flag | Efecto | Notas |
| :--- | :--- | :--- |
| `--country`, `--countries` | País o lista de países del chart | `all` es el valor por defecto; se aceptan códigos y nombres comunes |
| `--chart` | Tipo de chart | `TopSongs` (por defecto), `TopArtists`, `TopVideos` |
| `--week` | Fuerza una semana ISO | `2026-W49`; por defecto la semana ISO actual |
| `--allow-fallback` | Permite filas sintéticas | Solo para pruebas o ejecuciones offline explícitas |
| `--no-browser` | Omite Playwright | Usa HTTP directo + JSON embebido |
| `--terminal` | Desactiva los prompts | **No es headless**; la ventana igual se abre |
| `--show-browser` | Solicita modo headed | Headed ya es el valor por defecto; se mantiene por compatibilidad |
| `--headless` | Fuerza headless | Google desafía las sesiones headless mucho más seguido |
| `--use-chrome` | Usa el Chrome instalado | `channel="chrome"`; recomendado en escritorios |
| `--no-profile` | Contexto efímero | Pierde la confianza acumulada; no recomendado |
| `--open-folder` | Abre el archivo | Solo en caso de éxito; modo no terminal |
| `--force` | Vuelve a descargar los países seleccionados | Omite la guarda de idempotencia por país |
| `--wipe-profile` | Elimina el perfil | Destructivo; espera un captcha en la siguiente ejecución |
| `--pause` | Espera Enter | Comodidad para doble clic; no tiene relación con el captcha |

> **Malentendido común:** `--terminal` no es un flag de headless. Solo suprime el prompt final de `input()`. La ventana del navegador igual se abre cuando `DISPLAY` o `WAYLAND_DISPLAY` están disponibles.

### Códigos de salida

| Código | Significado | Qué hacer |
| :-: | :--- | :--- |
| `0` | Se escribieron datos reales | Nada |
| `1` | Error inesperado | Revisa el log; fallo de preparación de la BD u otro fallo terminal |
| `10` | Todos los países seleccionados ya están completos | Nada, o `--force` para volver a descargar |
| `20` | No se obtuvieron datos, o algunos países fallaron | Revisa el log, la red, Playwright o el layout del chart |
| `21` | No se pudo almacenar ningún país y se detectó al menos un desafío | Conserva el perfil, usa Chrome headed, rota la salida, reintenta más tarde |
| `30` | Otra ejecución tiene el bloqueo | Espera; revisa `logs/youtube_charts.lock` y los procesos en ejecución |
| `40` | Playwright/Chromium no disponible | Reservado; el pipeline recurre a HTTP y devuelve `20` si eso falla |
| `50` | Timeout global | Reservado; no hay un watchdog global instalado |

---

## 🔑 Variables de Entorno y Secretos

### Secretos

**No hay ninguno.** Esta etapa no usa claves de API, tokens, contraseñas ni proveedores de IA. Los únicos valores similares a credenciales son las credenciales opcionales del proxy.

| Secreto | ¿Requerido? | Propósito |
| :--- | :--- | :--- |
| `YOUTUBE_CHARTS_PROXY_USER` | No | Usuario del proxy |
| `YOUTUBE_CHARTS_PROXY_PASS` | No | Contraseña del proxy |

No commitees las credenciales del proxy. Prefiere un archivo de entorno por usuario, un `EnvironmentFile=` de systemd o el keyring de tu escritorio.

### Variables de entorno

| Variable | Valor por defecto | Propósito |
| :--- | :--- | :--- |
| `YOUTUBE_CHARTS_BASE_DIR` | raíz del repositorio | Reubica todas las rutas de ejecución (archivos, logs, perfil, lock) |
| `YOUTUBE_CHARTS_TZ` | `America/Santiago` | Zona horaria del navegador; `TZ` también se respeta |
| `TZ` | del sistema | Fallback para la zona horaria del navegador |
| `YOUTUBE_CHARTS_PROXY` | vacío | Proxy único, p. ej. `socks5://127.0.0.1:9050` |
| `YOUTUBE_CHARTS_PROXY_LIST` | vacío | Lista de rotación separada por comas/saltos de línea; una entrada por intento |
| `YOUTUBE_CHARTS_PROXY_USER` | vacío | Usuario del proxy |
| `YOUTUBE_CHARTS_PROXY_PASS` | vacío | Contraseña del proxy |
| `DISPLAY` | vacío | Display X11 para Chrome headed (p. ej. `:0`, `:1`) |
| `WAYLAND_DISPLAY` | vacío | Display Wayland, si aplica |
| `XDG_RUNTIME_DIR` | vacío | Directorio de runtime de Wayland |
| `GITHUB_ACTIONS` | vacío | **No debe ser `true`**; el pipeline rechaza los runners de CI |

> No existe una variable `LOG_LEVEL`. El logging está configurado en `INFO`; cambia `configure_logging(level=logging.DEBUG)` para solucionar problemas.

---

## 🚀 Instalación y Configuración Local

### Prerrequisitos

- **Linux o macOS** (POSIX). El bloqueo de proceso usa `fcntl`; Windows no está soportado directamente.
- **Python 3.10+** (se recomienda 3.12).
- **pip** y **venv**.
- **Playwright** y un build de **Chromium**.
- **Google Chrome** (opcional, recomendado; `--use-chrome`).
- **Un servidor de display** (X11 o Wayland en Linux).
- **Acceso de red** a `charts.youtube.com` y `www.youtube.com`.
- **Espacio en disco** para el perfil, las bases semanales, los respaldos, los logs y los artefactos de depuración.

### Instalación paso a paso

```bash
# 1. Clone the repository
git clone https://github.com/adroguetth/youtube-music-charts-intelligence.git
cd youtube-music-charts-intelligence

# 2. Create and activate a virtual environment
python3 -m venv .venv
source .venv/bin/activate

# 3. Install Python dependencies
pip install -r requirements.txt

# 4. Install Chromium for Playwright
python -m playwright install chromium --with-deps
```

La única dependencia de terceros es Playwright. Todo lo demás usa la biblioteca estándar: `sqlite3`, `csv`, `json`, `urllib`, `fcntl`, `asyncio`.

### Verificar la instalación

```bash
python -m scripts.1_download_chart --help
python -m compileall -q scripts/1_download_chart
```

La salida de ayuda debe listar todos los flags. La compilación no debe producir errores.

### Primera ejecución

```bash
python -m scripts.1_download_chart --terminal --use-chrome
```

- Se abre la ventana del navegador. `--terminal` solo suprime el prompt final de Enter.
- La primera ejecución con un perfil nuevo puede ser desafiada. La escalera automática intentará recuperarse; si no puede, la ejecución termina con `21` y cron reintenta más tarde.
- Una ejecución exitosa imprime el conteo de filas de cada país, la ruta de la base de datos y el resumen del inventario.

> **No ejecutes el scraper como `root`.** El perfil y el archivo deben pertenecer al usuario del operador.

### Uso de disco esperado

| Elemento | Tamaño típico | Notas |
| :--- | :--- | :--- |
| BD SQLite semanal | ~44 KB por cada 100 filas | Seis países, aproximadamente 250–300 KB por semana |
| Respaldos | ~250–300 KB cada uno | Retención de 7 días |
| CSV por país | ~11 KB cada uno | Seis archivos por ejecución |
| Perfil del navegador | decenas a cientos de MB | Cookies, caché, local storage |
| Logs | de unos pocos KB a unos pocos MB por ejecución | Artefactos de depuración solo en caso de fallo |

El perfil del navegador es el artefacto más grande. Está intencionalmente ignorado por Git.

---

## ⏰ Programación con Cron y Línea de Tiempo del Pipeline

### Programación recomendada

```cron
0 12 * * 1 cd /home/alfonso/youtube-music-charts-intelligence && DISPLAY=:0 .venv/bin/python -m scripts.1_download_chart --terminal --use-chrome >> logs/cron.log 2>&1
```

**Ejecución:** todos los **lunes a las 12:00** en la zona horaria local del host.

Por qué importa cada parte:

| Parte | Por qué |
| :--- | :--- |
| `cd ...` | El paquete se invoca con `-m`; la raíz del repositorio debe ser el directorio de trabajo |
| `DISPLAY=:0` | El navegador es headed; cron no tiene display por defecto. Reemplázalo por el display de tu sesión |
| `.venv/bin/python` | Usa el virtualenv del operador |
| `--terminal` | Desactiva el prompt final de `input()`; **no** es un flag de headless |
| `--use-chrome` | Usa Google Chrome instalado; el Chromium incluido también funciona |
| `>> logs/cron.log 2>&1` | Conserva la salida de cron para análisis post-mortem |

> **Hosts con Wayland:** usa `WAYLAND_DISPLAY` y `XDG_RUNTIME_DIR` en lugar de `DISPLAY`, o ejecuta el job desde un servicio de usuario de systemd que herede la sesión gráfica.

### Timer de usuario de systemd

```ini
# ~/.config/systemd/user/youtube-charts.service
[Unit]
Description=YouTube Charts weekly download
After=graphical-session.target

[Service]
Type=oneshot
WorkingDirectory=%h/youtube-music-charts-intelligence
Environment=DISPLAY=:0
ExecStart=%h/youtube-music-charts-intelligence/.venv/bin/python -m scripts.1_download_chart --terminal --use-chrome
```

```ini
# ~/.config/systemd/user/youtube-charts.timer
[Unit]
Description=Run YouTube Charts every Monday at 12:00 UTC

[Timer]
OnCalendar=Mon *-*-* 12:00:00 UTC
Persistent=true

[Install]
WantedBy=timers.target
```

```bash
systemctl --user daemon-reload
systemctl --user enable --now youtube-charts.timer
systemctl --user list-timers youtube-charts.timer
```

### Trampas de cron

- **`--terminal` no es headless.** El navegador igual necesita un display.
- **cron no hereda `DISPLAY`.** Defínelo explícitamente o usa un servicio de usuario de systemd.
- **`PATH` es mínimo.** Usa la ruta absoluta al Python del virtualenv.
- **El perfil es por usuario.** No ejecutes el job de cron como `root`.
- **El bloqueo es por host.** Dos entradas de cron para el mismo perfil colisionan; la segunda termina con `30`.
- **La rotación de logs es tu responsabilidad.** `logs/scraper_*.log` crece a diario.
- **Permisos:** asegúrate de que el virtualenv y `.browser-profile/` pertenezcan al usuario que ejecuta el job.

---

## 🧪 Pruebas y Validación

### 1. Compilar todos los módulos

```bash
python -m compileall -q scripts/1_download_chart
```

### 2. Smoke test de importación

```bash
python - <<'PY'
import importlib
for name in (
    "scripts.1_download_chart",
    "scripts.1_download_chart.config",
    "scripts.1_download_chart.cli",
    "scripts.1_download_chart.pipeline",
    "scripts.1_download_chart.country_download",
    "scripts.1_download_chart.idempotency",
    "scripts.1_download_chart.core.extraction",
    "scripts.1_download_chart.core.browser",
    "scripts.1_download_chart.core.download",
    "scripts.1_download_chart.core.captcha",
    "scripts.1_download_chart.core.sqlite",
    "scripts.1_download_chart.core.extractor",
    "scripts.1_download_chart.core.page_prep",
    "scripts.1_download_chart.core.downloader",
    "scripts.1_download_chart.models.chart",
    "scripts.1_download_chart.models.enums",
    "scripts.1_download_chart.persistence.csv_handler",
    "scripts.1_download_chart.persistence.sqlite_handler",
    "scripts.1_download_chart.persistence.backup",
    "scripts.1_download_chart.utils.parsers",
    "scripts.1_download_chart.utils.locking",
    "scripts.1_download_chart.utils.processes",
    "scripts.1_download_chart.utils.logging_setup",
    "scripts.1_download_chart.fallbacks.synthetic",
):
    importlib.import_module(name)
print("imports OK")
PY
```

### 3. Verificaciones de parsers puros

```bash
python - <<'PY'
import importlib
parsers = importlib.import_module("scripts.1_download_chart.utils.parsers")
assert parsers.parse_views("1,234,567") == 1234567
assert parsers.parse_views("5.2M") == 5200000
assert parsers.parse_views("850K") == 850000
assert parsers.parse_views("1.1B") == 1100000000
assert parsers.parse_int("5.2M") == 52
assert parsers.looks_like_period("12") is True
assert parsers.looks_like_views("250K") is True
print("parsers OK")
PY
```

### 4. Verificaciones funcionales de SQLite

Ejecuta en un directorio base aislado para no tocar el archivo real:

```bash
export YOUTUBE_CHARTS_BASE_DIR=/tmp/yt-charts-test
rm -rf "$YOUTUBE_CHARTS_BASE_DIR"
```

Valida que:

- existan las seis tablas de país;
- cada una tenga exactamente 14 columnas en orden canónico;
- una escritura por país reemplace solo la tabla de ese país;
- la idempotencia cuente solo filas reales;
- las filas sintéticas estén marcadas con `is_synthetic=1`;
- el `chart_data` heredado migre a `chart_data_global`.

### 5. Prueba de fallback offline

```bash
export YOUTUBE_CHARTS_BASE_DIR=/tmp/yt-charts-test
python -m scripts.1_download_chart --terminal --no-browser --allow-fallback --country mx --week 2026-W01
```

Resultado esperado:

- `fallback_chart_2026-W01_mx.csv` contiene 100 filas sintéticas.
- `youtube_charts_2026-W01.db` contiene `chart_data_mx` con `is_synthetic=1`.
- Las demás tablas de país están vacías.
- La consola imprime `WARNING: SYNTHETIC ROWS WERE WRITTEN`.

### 6. Prueba de idempotencia

```bash
python -m scripts.1_download_chart --terminal --week 2026-W49
echo "exit=$?"
```

Esperado: `exit=10` cuando todos los países seleccionados ya tienen al menos 50 filas reales.

### 7. Integridad de la base de datos

```bash
python - <<'PY'
import sqlite3
path = "charts_archive/1_download-chart/databases/youtube_charts_2026-W49.db"
conn = sqlite3.connect(path)
print(conn.execute("PRAGMA integrity_check").fetchone())
for table in ("global", "us", "in", "kr", "gb", "mx"):
    name = f"chart_data_{table}"
    count = conn.execute(f'SELECT COUNT(*) FROM "{name}"').fetchone()[0]
    print(name, count)
conn.close()
PY
```

### 8. Prueba de recuperación de desafíos

Un desafío real no se puede provocar a demanda sin una sesión no confiable. Para validar la ruta:

1. Ejecuta con un directorio base temporal y un perfil frío.
2. Observa en el log `Challenge detected`, `reload`, `root cycle`, `rotate proxy`.
3. Confirma que el proceso termina con `21` tras agotar los intentos, o que se recupera y escribe datos.

No borres el perfil de producción para esta prueba.

---

## 🐛 Solución de Problemas

| Síntoma | Causa probable | Solución |
| :--- | :--- | :--- |
| `ModuleNotFoundError: No module named 'scripts'` | Directorio de trabajo incorrecto | Ejecuta desde la raíz del repositorio: `python -m scripts.1_download_chart` |
| `Playwright is not installed` | Virtualenv inactivo / dependencia faltante | `source .venv/bin/activate && pip install -r requirements.txt` |
| `The Playwright Chromium build is missing` | Navegador no instalado | `python -m playwright install chromium --with-deps` |
| `--show-browser requested without DISPLAY` | Sesión de cron o SSH sin display | Ejecuta desde una sesión de escritorio, define `DISPLAY` o usa un servicio de usuario de systemd |
| `unknown country selection` | Token de país inválido | Usa `all`, un código (`us`, `mx`) o un nombre soportado (`mexico`, `united kingdom`) |
| `ChallengeDetected` / exit `21` | Todas las salidas fueron desafiadas | Conserva el perfil, usa Chrome headed, rota proxies, reintenta más tarde |
| `TargetClosedError` / `Connection closed` | Chromium caído reteniendo el perfil | La ruta de reintento limpia huérfanos y locks singleton; reintenta |
| `LockBusy` / exit `30` | Otra ejecución tiene el bloqueo | Espera; revisa `logs/youtube_charts.lock` y los procesos en ejecución |
| `Week ... already holds ... rows` / exit `10` | Todos los países seleccionados están completos | Nada, o `--force` |
| Un país falló, los demás se almacenaron | Fallo por país | Inspecciona el log; las tablas exitosas permanecen intactas |
| `CSV incomplete` / exit `20` | Cambio de layout o render parcial | Inspecciona `logs/debug/`, reintenta o ajusta el extractor |
| `Database update failed` | Disco lleno, permisos, bloqueo de SQLite | Revisa `df -h`, la propiedad de archivos y los procesos en ejecución |
| `Backup failed` | Disco lleno o permisos | La actualización puede continuar; corrige la ruta de respaldo y reintenta |
| `google-chrome: not found` | `--use-chrome` sin Chrome instalado | Instala Chrome u omite `--use-chrome` |
| `UnicodeDecodeError` | Codificación inusual del CSV | El lector prueba UTF-8, UTF-8-SIG y Latin-1; inspecciona el archivo |
| `Profile corrupt` | Navegador terminado a la fuerza o error de disco | `--wipe-profile` como último recurso; espera un desafío |
| cron se ejecuta pero no pasa nada | Desajuste de `DISPLAY`, `PATH`, directorio de trabajo o usuario | Usa rutas absolutas y un display; revisa `logs/cron.log` |
| Headless sigue siendo desafiado | Esperado | Usa modo headed; headless no es una ruta de producción soportada |
| El HTTP directo no devuelve nada | El chart requiere una sesión de navegador | Usa Playwright; `--no-browser` es un fallback |
| Filas sintéticas en la base de datos | Se usó `--allow-fallback` | Filtra con `is_synthetic = 0`; elimina las filas del país y vuelve a ejecutar con `--force` |
| Falta `Views Raw` en el CSV | La exportación del botón oficial tiene ocho columnas | SQLite igual lo almacena; el escritor canónico lo agrega |

### Guía de desafíos (playbook)

1. **Conserva el perfil.** `.browser-profile/` es el activo de confianza.
2. **Ejecuta headed.** No uses `--headless` a menos que estés depurando el depurador.
3. **Calienta la sesión.** El descargador ya visita la raíz del sitio antes del chart.
4. **Rota la salida.** Una IP de salida distinta es la única palanca que no destruye la confianza del perfil.
5. **Espera y reintenta.** El código `21` es reintentable; cron vuelve a ejecutarse la semana siguiente.
6. **No lo resuelvas programáticamente.** El pipeline no evade captchas.
7. **No borres el perfil** a menos que esté realmente corrupto.

### Logs y artefactos de depuración

| Artefacto | Ubicación | Qué te dice |
| :--- | :--- | :--- |
| Log diario | `logs/scraper_YYYY-MM-DD.log` | Historial completo de la ejecución, resultados por país, errores |
| Log de cron | `logs/cron.log` (si está configurado) | La vista de cron sobre la ejecución |
| Captura de pantalla | `logs/debug/debug_*_*.png` | Cómo se veía la página cuando falló la extracción |
| HTML | `logs/debug/debug_*_*.html` | El DOM renderizado, incluidos los shadow hosts |
| Texto | `logs/debug/debug_*_*.txt` | URL, título, URL final, fragmento de texto del shadow DOM |
| Log de red | `logs/debug/red_*.txt` | Cada URL de respuesta capturada durante el intento |

---

## 📈 Monitoreo y Mantenimiento

### Indicadores de salud

| Métrica | Rango esperado | Notas |
| :--- | :--- | :--- |
| Filas por país | 100 | El chart expone el top 100 |
| Mínimo de filas aceptable | 20 | Por debajo de esto, el CSV se considera incompleto |
| Países completos por semana | 6 | `global`, `us`, `in`, `kr`, `gb`, `mx` |
| Tasa de éxito (perfil caliente) | >95% | Un código `21` ocasional es normal |
| Tasa de éxito (perfil frío) | 50–80% | La primera ejecución puede ser desafiada |
| Tiempo de ejecución (perfil caliente) | 2–6 min | Seis países más los retardos entre países |
| Tiempo de ejecución (perfil frío) | 10–30 min | Recuperación de desafíos y reintentos |
| Tamaño de la base de datos | ~250–300 KB por semana | Seis tablas de 100 filas |
| Respaldos | ≤7 | Los respaldos más antiguos se podan |
| Filas sintéticas | 0 en producción | Cualquier valor >0 significa que se usó `--allow-fallback` |
| Tasa de desafíos | <10% con perfil caliente | Mayor con headless, IPs de datacenter o perfil frío |

### Consultas de calidad de datos

```sql
-- Rows per country for the current week
SELECT 'global' AS country, COUNT(*) FROM chart_data_global WHERE week_id = '2026-W49'
UNION ALL
SELECT 'us', COUNT(*) FROM chart_data_us WHERE week_id = '2026-W49'
UNION ALL
SELECT 'in', COUNT(*) FROM chart_data_in WHERE week_id = '2026-W49'
UNION ALL
SELECT 'kr', COUNT(*) FROM chart_data_kr WHERE week_id = '2026-W49'
UNION ALL
SELECT 'gb', COUNT(*) FROM chart_data_gb WHERE week_id = '2026-W49'
UNION ALL
SELECT 'mx', COUNT(*) FROM chart_data_mx WHERE week_id = '2026-W49';

-- Duplicate titles within one country/week (should be empty)
SELECT week_id, "Track Name", "Artist Names", COUNT(*) AS cnt
FROM chart_data_us
GROUP BY week_id, "Track Name", "Artist Names"
HAVING cnt > 1;

-- Rows without a YouTube URL
SELECT COUNT(*) FROM chart_data_global
WHERE "YouTube URL" IS NULL OR "YouTube URL" = '';

-- Top artists by chart appearances
SELECT "Artist Names", COUNT(*) AS appearances
FROM chart_data_global
GROUP BY "Artist Names"
ORDER BY appearances DESC
LIMIT 10;

-- Synthetic rows by country
SELECT 'global' AS country, COUNT(*) FROM chart_data_global WHERE is_synthetic = 1
UNION ALL
SELECT 'us', COUNT(*) FROM chart_data_us WHERE is_synthetic = 1
UNION ALL
SELECT 'in', COUNT(*) FROM chart_data_in WHERE is_synthetic = 1
UNION ALL
SELECT 'kr', COUNT(*) FROM chart_data_kr WHERE is_synthetic = 1
UNION ALL
SELECT 'gb', COUNT(*) FROM chart_data_gb WHERE is_synthetic = 1
UNION ALL
SELECT 'mx', COUNT(*) FROM chart_data_mx WHERE is_synthetic = 1;
```

### Tareas regulares de mantenimiento

```bash
# Weekly: inspect the newest database and log
ls -lt charts_archive/1_download-chart/databases/ | head
tail -n 60 logs/scraper_$(date +%F).log

# Weekly: publish the results
git add charts_archive
git commit -m "charts: $(date +%G-W%V)"
git push

# Monthly: disk usage and backup count
du -sh .browser-profile charts_archive logs
find charts_archive/1_download-chart/backup -name 'backup_*.db' | wc -l

# Quarterly: update the browser stack
source .venv/bin/activate
pip install --upgrade playwright
python -m playwright install chromium --with-deps
```

---

## 🔒 Seguridad y Privacidad

### Qué es sensible

| Artefacto | Por qué importa | Manejo |
| :--- | :--- | :--- |
| `.browser-profile/` | Cookies, estado de consentimiento, identificadores de sesión | Nunca commitear; mantener permisos `700` |
| `logs/` | URLs, texto de páginas, capturas de depuración | Nunca commitear; revisar antes de compartir |
| `logs/debug/*.png` | Pueden mostrar estado de cuenta o recomendaciones | Limpiar antes de publicar |
| Credenciales de proxy | Acceso a la red | Solo por entorno; nunca hardcodear |
| `charts_archive/` | Datos del chart | Publicable, pero respetando los términos de YouTube |

### Lineamientos

- **Ejecuta como usuario normal.** No ejecutes el scraper como `root`.
- **Protege el perfil.** `chmod 700 .browser-profile`; no lo copies a otra máquina sin entender las implicancias de la sesión.
- **No publiques los logs.** Pueden contener URLs exactas y texto de páginas.
- **No publiques el perfil.** Puede otorgar acceso a la sesión de Google.
- **Usa credenciales de proxy desde el entorno.** Prefiere un `EnvironmentFile=` de systemd con permisos `600`.
- **Revisa los artefactos de depuración antes de compartirlos.** Una captura de pantalla puede incluir recomendaciones personales o la interfaz de una cuenta.
- **Respeta los términos de servicio.** Este es un proyecto de analítica personal.
- **Ningún dato de IA sale del host.** No hay llamadas a LLM, claves de API ni telemetría.

### Solo local por diseño

La guarda de `GITHUB_ACTIONS` es también un control de privacidad: el perfil del navegador nunca sale del host local, y los logs de CI nunca capturan el perfil ni la sesión. La publicación se limita a los artefactos generados en `charts_archive/`.

---

## ❓ Preguntas Frecuentes

### ¿Por qué no se puede ejecutar en GitHub Actions?

Los runners de GitHub usan IPs de datacenter compartidas, parten con un perfil de navegador vacío y no tienen display. Google desafía esa combinación casi de inmediato. El pipeline termina con `20` cuando `GITHUB_ACTIONS=true`.

### ¿Por qué headed y no headless?

Chrome headless es desafiado mucho más seguido. Un navegador headed en una conexión residencial con un perfil persistente es la única combinación que ha demostrado ser confiable. `--headless` existe para depuración, no para producción.

### ¿Esta etapa usa IA?

No. No hay llamadas a LLM, claves de API, prompts ni dependencias de modelos. El enriquecimiento de país y género pertenece al Script 2.1.

### ¿Por qué SQLite en lugar de solo CSV?

El CSV es el artefacto portable; SQLite es el historial consultable. Una base de datos por semana ISO simplifica la publicación, el respaldo y la retención.

### ¿Por qué una tabla por país en lugar de una sola tabla?

El aislamiento por país es explícito: un scrape fallido o parcial de un país no puede eliminar los datos de otro, y la idempotencia puede omitir solo los países completos.

### ¿Por qué mantener tanto CSV como SQLite?

Los archivos `latest_chart*.csv` son fáciles de inspeccionar, comparar y compartir. SQLite soporta índices, consultas y análisis multi-semana. Ambos consumen los mismos objetos `ChartEntry` normalizados, por lo que no pueden divergir.

### ¿Por qué el CSV a veces tiene 8 columnas y a veces 9?

El botón oficial de descarga exporta ocho columnas (sin `Views Raw`). El escritor canónico emite nueve. El lector normaliza ambos; SQLite siempre almacena las nueve canónicas más los metadatos.

### ¿Por qué el código de salida `21` en lugar de reintentar para siempre?

Cron necesita una ejecución acotada. `21` significa "no se pudo almacenar ningún país porque se detectó al menos un desafío; reintenta más tarde". La siguiente ejecución programada puede tener éxito con otra IP o un perfil más caliente.

### ¿Por qué no borrar el perfil después de un desafío?

El perfil es el activo de confianza. Borrarlo garantiza un desafío en la siguiente ejecución. `--wipe-profile` es solo para un perfil confirmado como corrupto.

### ¿Por qué `--terminal` si el navegador igual se abre?

`--terminal` desactiva el prompt final de `input()`; es el modo cron. No es un flag de headless. El navegador igual necesita un display.

### ¿Puedo descargar varios países?

Sí. El valor por defecto son los seis:

```bash
python -m scripts.1_download_chart --terminal --use-chrome
python -m scripts.1_download_chart --terminal --use-chrome --country us,mx,gb
```

Cada país escribe su propio CSV y su propia tabla. El chart global es independiente y no es un agregado.

### ¿Puedo hacer backfill de semanas históricas?

No desde la página del chart, que solo expone el ranking semanal actual. `--week` etiqueta la salida; no obtiene una semana pasada.

### ¿Los datos del chart tienen licencia para redistribución?

El código es MIT, pero los datos pertenecen a YouTube y a los titulares de derechos. Publicar análisis derivados puede ser aceptable; redistribuir datos crudos del chart con fines comerciales puede no serlo. Consulta los términos de YouTube.

---

## 🧱 Limitaciones Conocidas y Mejoras Futuras

### Limitaciones actuales

- **Fragilidad del layout** — el chart es una aplicación Polymer; un rediseño puede romper a la vez los extractores de DOM, JSON y `youtubei`.
- **Dependencia del captcha** — un perfil frío, una IP de datacenter o un navegador headless serán desafiados. La recuperación es automática pero no está garantizada.
- **Sin backfill histórico** — la página del chart expone la semana actual, no un archivo.
- **Sin suite pytest automatizada** — las capas puras son testeables, pero el repositorio aún no incluye pruebas con pytest.
- **Escritor único** — el bloqueo de proceso evita solapamientos, pero el diseño no es distribuido.
- **Solo SQLite** — no hay exportación a Postgres/Parquet; las etapas posteriores leen SQLite.
- **Sin versionado de esquema** — la migración suave cubre `is_synthetic` y el renombrado de la tabla heredada, pero un cambio de esquema mayor requeriría un plan de migración.
- **Sin alertas integradas** — los códigos de salida son significativos, pero el operador debe conectar las notificaciones de cron/systemd.
- **Sin health checks de proxy** — un proxy muerto consume un intento; el siguiente intento continúa.
- **Sin soporte para Windows** — el bloqueo usa `fcntl`; el objetivo de despliegue es POSIX.
- **Sin imagen Docker** — los supuestos de display, perfil y salida hacen que un contenedor sea menos útil que un host local.

### Casos límite

| Caso | Comportamiento actual | Posible mejora |
| :--- | :--- | :--- |
| El chart tiene menos de 20 filas | País marcado como fallido, sin escritura | Reducir `MIN_ROWS_PRIMARY` o añadir un modo de chart parcial |
| Un cambio de layout rompe todos los extractores | Artefactos de depuración, exit `20` | Actualizar el extractor; añadir un chequeo de salud de selectores |
| Desafío en todos los proxies | Exit `21`, cron reintenta | Añadir más proxies o una salida residencial |
| Perfil corrupto | `--wipe-profile`, luego un desafío | Añadir un chequeo de salud del perfil |
| Dos ejecuciones de cron se solapan | La segunda termina con `30` | Mantener el bloqueo; no eliminarlo |
| Disco lleno durante el respaldo | Advertencia de respaldo, la actualización puede continuar | Monitorear el disco; fallar cerrado si no se puede escribir el respaldo |
| Zona horaria cerca de Año Nuevo | La semana ISO puede pertenecer al año anterior/siguiente | Definir `TZ`/`YOUTUBE_CHARTS_TZ` de forma consistente |
| Botón oficial de CSV ausente | Recurre a las estrategias de DOM/JSON | Añadir una nueva fuente autoritativa |
| CSV con una codificación inusual | El lector prueba UTF-8, UTF-8-SIG, Latin-1 | Añadir otra codificación o normalizar en origen |
| Filas sintéticas en producción | Marcadas con `is_synthetic=1` | Filtrarlas; nunca usar `--allow-fallback` en producción |
| Error de tipeo en el código de país | Rechazado por la CLI | Añadir más alias si es necesario |
| Semana 53 | `isocalendar()` la maneja | No requiere acción |

### Mejoras futuras

- **Añadir una suite pytest** para parsers, reensamblado, modelos, CSV, SQLite y aislamiento por país.
- **Añadir versionado de esquema** y migraciones explícitas.
- **Añadir un comando healthcheck** que verifique el perfil, el navegador, la base de datos y la última ejecución.
- **Añadir un reporte de diferencias semana a semana** (nuevas entradas, salidas, mayores movimientos).
- **Añadir exportación JSON/Parquet** para herramientas posteriores.
- **Añadir health checks de proxy** antes de consumir un intento.
- **Añadir retry/backoff configurable** en lugar de constantes de módulo.
- **Añadir métricas de captcha** (detecciones, recuperaciones, rotaciones agotadas) al resumen del log.
- **Añadir un modo dry-run** que descargue y valide sin escribir.
- **Añadir más tipos de chart y países** con espacios de nombres de archivo separados.
- **Añadir manejo de localización** para interfaces de chart que no estén en inglés.
- **Añadir una unidad/timer de systemd** al repositorio como ejemplo listo para usar.
- **Añadir CI solo de lint** (sin scraping) para detectar regresiones de sintaxis y estilo.

---

## 📊 Referencia de Rendimiento

### Tiempos por ejecución

| Escenario | Tiempo | Notas |
| :--- | :--- | :--- |
| Perfil caliente, botón de descarga | 15–30 s por país | Mejor caso |
| Perfil caliente, extracción por DOM | 30–60 s por país | Incluye scroll y recorrido del shadow DOM |
| Perfil caliente, `youtubei` | 20–40 s por país | Depende del endpoint interno |
| Perfil frío, primer país | 2–10 min | Recuperación de desafíos y reintentos |
| Tres intentos bloqueados | ~1–3 min por país | Backoff exponencial más timeouts de página |
| Ejecución de seis países con perfil caliente | 2–6 min | Incluye retardos de 6–15 s entre países |
| Fallback HTTP directo | 5–15 s por país | Normalmente devuelve muy pocas filas |
| Fallback sintético | <1 s por país | Sin red |
| Escritura CSV + SQLite | <1 s por país | 100 filas |

### Cuellos de botella

- **Render de la página** — la app Polymer necesita unos segundos después de `domcontentloaded`.
- **Recuperación de desafíos** — las recargas y los ciclos por la raíz suman 8–15 s por peldaño.
- **Espera de `networkidle`** — hasta 15 s; la página puede no quedar nunca completamente inactiva.
- **Scroll** — de tres a seis pasos con pausas aleatorias.
- **Inicio de Chromium** — unos segundos por intento.
- **Latencia del proxy** — cada solicitud hereda el RTT del proxy.
- **Retardos entre países** — espaciado intencional de 6–15 s que protege el perfil.

### Consejos de optimización

1. **Mantén el perfil caliente.** Ejecuta semanalmente; no lo borres.
2. **Usa Chrome headed.** Headless es más lento en la práctica porque es desafiado más seguido.
3. **Usa una conexión residencial.** Las IPs de datacenter son desafiadas de inmediato.
4. **Prefiere el botón oficial de CSV.** Es la ruta más rápida y limpia.
5. **Usa la selección de países.** Descarga solo los países que necesitas con `--country`.
6. **Evita `--force` salvo que sea necesario.** La guarda de idempotencia por país ahorra ejecuciones del navegador.
7. **Monitorea el layout.** Un extractor roto cuesta una ejecución completa; una revisión rápida del log lo detecta temprano.

---

## 📄 Licencia y Atribución

### Licencia

Este proyecto está licenciado bajo la **Licencia MIT**.

### Autor

- **Nombre:** Alfonso Droguett
- 🔗 **LinkedIn:** [Alfonso Droguett](https://www.linkedin.com/in/adroguetth/)
- 🌐 **Portafolio web:** [adroguett-portfolio.cl](https://www.adroguett-portfolio.cl/)
- 📧 **Email:** adroguett.consultor@gmail.com

### Fuentes de datos externas

| Fuente | Licencia / términos | Usada para |
| :--- | :--- | :--- |
| **YouTube Charts** (Google) | Términos de servicio de YouTube; los datos del chart no son datos abiertos | Ranking semanal, vistas, crecimiento, URLs |
| **YouTube** | Términos de servicio de YouTube | URLs y metadatos de videos |

### Dependencias clave

| Dependencia | Licencia | Propósito |
| :--- | :--- | :--- |
| `playwright` | Apache 2.0 | Automatización del navegador, perfil persistente, descargas |
| **Chromium** | Estilo BSD | Motor de navegador instalado por Playwright |
| **Google Chrome** | Propietaria (opcional) | Navegador alternativo mediante `--use-chrome` |
| `sqlite3` | Dominio público (stdlib de Python) | Almacenamiento local en base de datos |
| `csv`, `json`, `urllib`, `fcntl` | Python Software Foundation License | Biblioteca estándar |

### Licencia de los datos

El **código** es MIT. Los **datos de chart generados** son un derivado de YouTube Charts y siguen sujetos a los términos de YouTube:

- **Atribución:** si publicas análisis, atribuye a YouTube Charts como fuente.
- **Uso comercial:** consulta los términos de YouTube antes de redistribuir datos crudos del chart con fines comerciales.
- **Uso personal:** este proyecto está diseñado para analítica e investigación personal.
- **Sin garantía:** el scraper se entrega tal cual; el layout del chart y la política de acceso pueden cambiar sin previo aviso.

---

## 🤝 Contribución

### Cómo contribuir

Se agradecen las contribuciones que mejoren la confiabilidad, la cobertura o la mantenibilidad.

- **Reporta problemas** con el log completo, el código de salida, la distribución del host, la versión de Chrome/Chromium y si el perfil estaba caliente.
- **Propón mejoras de extractores** con el HTML/captura de depuración que las motivó.
- **Añade pruebas** para las capas puras (parsers, reensamblado, modelos, CSV, SQLite, aislamiento por país).
- **Mejora la detección de desafíos** sin añadir prompts manuales.
- **Añade mejoras a la rotación de proxy** (health checks, selección por intento).
- **Documenta casos límite** (localización, semana 53, charts parciales).
- **Mantén el diseño local-first.** No añadas un workflow de scraping en CI.
- **Preserva los códigos de salida, el esquema canónico y los nombres de tabla por país.** Las etapas posteriores dependen de ellos.

### Guía rápida de contribución

```bash
# 1. Fork the repository on GitHub
# 2. Clone your fork
git clone https://github.com/your-username/youtube-music-charts-intelligence.git
cd youtube-music-charts-intelligence

# 3. Create a branch
git checkout -b fix/extractor-layout

# 4. Make the change
#    - keep the module header block
#    - keep the section banners
#    - keep NumPy-style docstrings
#    - keep logs and docs in English

# 5. Compile and smoke-test
python -m compileall -q scripts/1_download_chart
python -m scripts.1_download_chart --help

# 6. Run the offline fallback test in an isolated directory
export YOUTUBE_CHARTS_BASE_DIR=/tmp/yt-charts-test
python -m scripts.1_download_chart --terminal --no-browser --allow-fallback --country mx --week 2026-W01

# 7. Commit and push
git add scripts/1_download_chart 1_download.md
git commit -m "fix(extractor): handle new chart row container"
git push origin fix/extractor-layout
```

### Convenciones de código

- Cada módulo comienza con el encabezado del proyecto: título, separador `====`, descripción, `Features`, `Dependencies` (Internal/External/Downstream), `Requirements`, `Notes` y el bloque de autor.
- Las secciones funcionales usan el estilo de banner:

```python
# ============================================================================
# SECTION NAME
# ============================================================================
```

- Los docstrings siguen la convención NumPy (`Parameters`, `Returns`, `Notes`).
- Los logs y la documentación del código están en inglés.
- Sin prompts manuales de captcha. El manejo de desafíos debe seguir siendo automático.
- Sin `pip install` en tiempo de ejecución en Linux local.
- No commitees `.browser-profile/`, `logs/` ni `data/`.
- Mantén cada archivo Python en **300 líneas o menos**.

### Áreas prioritarias

- ✅ Añadir una suite pytest para las capas puras.
- ✅ Añadir versionado de esquema y una ruta de migración.
- ✅ Mejorar el extractor de shadow DOM ante cambios de layout.
- ✅ Añadir health checks de proxy.
- ✅ Añadir un reporte de diferencias semana a semana por país.
- ✅ Añadir un ejemplo de unidad/timer de systemd.
- ✅ Añadir un modo dry-run.
- ✅ Documentar casos límite de localización.
- ✅ Añadir exportación JSON/Parquet.
- ✅ Añadir un comando healthcheck.

---

*Documentación del Script 1 — Adquisición de Datos de YouTube Charts. Última actualización: 2026-12-07.*
