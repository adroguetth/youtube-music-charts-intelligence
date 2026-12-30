# Dashboard — ejecución local

Dashboard de Streamlit para los charts semanales de YouTube Music.
Se ejecuta **solo en local**; no está preparado para desplegarse en la nube.

## 1. Crear el entorno virtual

Desde la raíz del repositorio:

```bash
cd dashboard
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
pip install -r requirements.txt
```

En Windows (PowerShell), la activación es:

```powershell
.venv\Scripts\Activate.ps1
```

## 2. Arrancar

Con el entorno activado y desde `dashboard/`:

```bash
streamlit run app.py
```

Se abre en `http://localhost:8501`. Para detenerlo, `Ctrl+C`.

Para salir del entorno virtual:

```bash
deactivate
```

## Requisitos

- Python 3.11 o superior.
- Conexión a internet: la app descarga los `.db` semanales desde GitHub.
- No se despliega en la nube; solo se ejecuta en la máquina local.
