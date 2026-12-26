# 🎵 Script 1: Automated Data Acquisition from YouTube Charts

![MIT License](https://img.shields.io/badge/license-MIT-9ecae1?style=flat-square&logo=open-source-initiative&logoColor=white)
![ETL](https://img.shields.io/badge/ETL-9ecae1?style=flat-square)
![Data Ingestion](https://img.shields.io/badge/Data-Ingestion-blue?style=flat-square)
![Web Scraping](https://img.shields.io/badge/Web-Scraping-orange?style=flat-square)
![Local Only](https://img.shields.io/badge/Local-Only-critical?style=flat-square)
![No AI](https://img.shields.io/badge/AI-none-lightgrey?style=flat-square)
![No Secrets](https://img.shields.io/badge/Secrets-none-lightgrey?style=flat-square)
![YouTube Charts](https://img.shields.io/badge/YouTube-Charts-FF0000?style=flat-square&logo=youtube&logoColor=white)

![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white)
![Playwright](https://custom-icon-badges.demolab.com/badge/Playwright-2EAD33?logo=playwright&logoColor=white&style=flat-square)
![SQLite](https://img.shields.io/badge/SQLite-07405e?style=flat-square&logo=sqlite&logoColor=white)

> **Pipeline position:** **`1_download_chart`** → `2_1_country_genre` → `2_2_song_catalog` → `3_chart_enrichment` → `4_notebooks` → `5_export`

> ⚠️ **Local-only stage:** this version is designed to run on a physical host with a residential connection, a real display and a persistent browser profile. It does not run on GitHub Actions, because Google challenges datacenter egress and ephemeral browser state.

> ⚠️ **POSIX only:** the process lock uses `fcntl`, so the supported platforms are Linux and macOS. Windows is not supported directly; WSL may work, but it is not the deployment target.

> **Deprecated resources:**
> - **Code:** [1_download.py](https://github.com/adroguetth/youtube-music-charts-intelligence/blob/main/scripts_deprecated/1_download/1_download.py)
> - **Documentation:** [README.md](https://github.com/adroguetth/youtube-music-charts-intelligence/blob/main/scripts_deprecated/1_download/README.md)
> - **Path:** [scripts_deprecated/1_download/](https://github.com/adroguetth/youtube-music-charts-intelligence/tree/main/scripts_deprecated/1_download)

> **Local checkout note:** this checkout contains only the current package under `scripts/1_download_chart/`. The GitHub links above point to the deprecated tree published in the repository. Where the old README and the current code disagree, **the code wins**.

---

## 📑 Table of Contents

- [General Description](#-general-description)
- [Recent Changes (December 2026)](#-recent-changes-december-2026)
- [Architecture Overview](#-architecture-overview)
- [Key Features](#-key-features)
- [Anti-Bot Measures](#-anti-bot-measures)
- [Module Structure](#-module-structure)
- [Detailed Module Analysis](#-detailed-module-analysis)
- [Data Flow Diagram](#-data-flow-diagram)
- [SQLite Model](#-sqlite-model)
- [CSV Model](#-csv-model)
- [Running the Pipeline](#-running-the-pipeline)
- [Environment Variables and Secrets](#-environment-variables-and-secrets)
- [Installation and Local Setup](#-installation-and-local-setup)
- [Cron Schedule and Pipeline Timeline](#-cron-schedule-and-pipeline-timeline)
- [Testing and Validation](#-testing-and-validation)
- [Troubleshooting](#-troubleshooting)
- [Monitoring and Maintenance](#-monitoring-and-maintenance)
- [Security and Privacy](#-security-and-privacy)
- [FAQ](#-faq)
- [Known Limitations and Future Improvements](#-known-limitations-and-future-improvements)
- [Performance Reference](#-performance-reference)
- [License and Attribution](#-license-and-attribution)
- [Contribution](#-contribution)

---

## 📋 General Description

Script 1 is the **ingestion stage** of the YouTube Charts intelligence system. It downloads the weekly charts for one or more countries, normalizes every row to a canonical schema, validates the result, and persists it in two forms:

1. **Per-country CSV snapshots** — one file per country, used between the downloader and SQLite and useful for inspection.
2. **One SQLite database per ISO week** — each database contains one table per country, with the full weekly history.

The chart page is not a static table. It is a Polymer application that renders through shadow DOM, exposes an official CSV button only to trusted sessions, and serves reCAPTCHA, hCaptcha, Turnstile or Cloudflare interstitials to sessions it does not trust. The scraper is therefore a **browser scraper**, not an API client. It runs **headed by default**, keeps a **persistent Chrome profile**, warms the session on the site root, and handles challenges automatically.

### Multi-country model

The default selection is:

```python
TARGET_COUNTRIES = ("global", "us", "in", "kr", "gb", "mx", "br", "jp", "co")
```

- `global` is the worldwide chart, **not** an aggregate of the country charts.
- Each country has its own CSV and its own SQLite table.
- A country is complete when its table holds at least **50 non-synthetic rows** for the week.
- A failed or missing country never deletes or overwrites another country's table.
- `--force` re-scrapes every selected country, even complete ones.

### What this stage produces

| Item | Location | Format |
| :--- | :--- | :--- |
| **Global CSV** | `charts_archive/1_download-chart/latest_chart.csv` | CSV, canonical columns |
| **Country CSV** | `charts_archive/1_download-chart/latest_chart_<code>.csv` | CSV, canonical columns |
| **Weekly database** | `charts_archive/1_download-chart/databases/youtube_charts_YYYY-Www.db` | SQLite, nine country tables by default |
| **Backups** | `charts_archive/1_download-chart/backup/backup_*.db` | SQLite copies |
| **Logs** | `logs/scraper_YYYY-MM-DD.log` and `stdout` | Text |
| **Debug artifacts** | `logs/debug/` | PNG, HTML, TXT (only on failure) |
| **Synthetic fallback** | `charts_archive/1_download-chart/fallback_chart_<week>_<country>.csv` | CSV, `is_synthetic=1` |

### Why a local physical host?

The short answer is **IP reputation and browser state**.

| Constraint | GitHub Actions runner | Local physical host |
| :--- | :--- | :--- |
| **Egress IP** | Shared datacenter range, heavily challenged by Google | Residential/ISP IP, normal reputation |
| **Browser state** | Ephemeral; the profile disappears after the job | Persistent `.browser-profile/` keeps cookies and consent |
| **Display** | None; headless is the only option | Real display; headed Chrome is possible |
| **Challenge handling** | The runner cannot keep a trusted session across jobs | The profile accumulates trust week after week |
| **Runtime** | Billing limits, job timeouts, concurrency | No external timeout; the operator controls the host |

The pipeline encodes this as a hard guard:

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

`download_youtube_charts()` repeats the guard before launching Playwright. A CI job does not fail with a confusing timeout; it exits deterministically with code `20` and a clear message.

---

## 🆕 Recent Changes (December 2026)

### 1. Multi-country ingestion

- Added a default set of nine countries: `global`, `us`, `in`, `kr`, `gb`, `mx`, `br`, `jp`, `co`.
- `--country` now accepts one code, a comma/semicolon/space-separated list, common country names, or `all`.
- Unknown country tokens are rejected by the CLI instead of producing an empty or unexpected table.
- The pipeline downloads each country sequentially with a randomized delay between countries.

### 2. Per-country SQLite model

- One database per ISO week, one table per country.
- Canonical table names: `chart_data_global`, `chart_data_us`, `chart_data_in`, `chart_data_kr`, `chart_data_gb`, `chart_data_mx`, `chart_data_br`, `chart_data_jp`, `chart_data_co`.
- The legacy `chart_data` table is renamed in place to `chart_data_global` on the first run against an old weekly database.
- Delete-and-insert is scoped to one country table, so a failed country cannot damage another country.
- Idempotency is per country: complete countries are skipped, missing countries are downloaded.

### 3. Exact canonical schema

Every country table has the same **14 columns**:

`Rank`, `Previous Rank`, `Track Name`, `Artist Names`, `Periods on Chart`, `Views`, `Views Raw`, `Growth`, `YouTube URL`, `download_date`, `download_time`, `week_id`, `timestamp`, `is_synthetic`.

The schema is created idempotently, and older tables gain `is_synthetic` without a rebuild.

### 4. Per-country CSV files

- `global` keeps the historical name: `latest_chart.csv`.
- Other countries use `latest_chart_<code>.csv`.
- The official download button writes to a temporary `.download` sibling and the caller promotes it only after validating the row count. A truncated export cannot destroy the previous CSV.

### 5. Core package split

`core/` is now divided by responsibility:

- `core/extraction/` — DOM, shadow DOM, embedded JSON, `youtubei`, debug artifacts.
- `core/browser/` — identity, session, humanized interaction, navigation, diagnostics, download button, page preparation.
- `core/download/` — Playwright orchestration and direct HTTP fallback.
- `core/captcha/` — shared state, detection, automatic recovery.
- `core/sqlite/` — schema, preparation, per-country writes, inventory queries.

Historical import paths remain available through compatibility shims:

- `core/extractor.py`
- `core/page_prep.py`
- `core/downloader.py`
- `persistence/sqlite_handler.py`

### 6. Anti-bot hardening

- In-page `fetch` for `youtubei/v1/browse`, so requests inherit the browser TLS fingerprint, cookies and headers.
- Jittered delays and exponential retry backoff.
- Humanized mouse movement, consent clicks, download-button clicks and gradual scrolling.
- Detection for reCAPTCHA, hCaptcha, Turnstile and Cloudflare interstitials.
- Automatic recovery ladder: reload → site-root cycle → caller retry/proxy rotation.
- Challenge streak cap to stop retrying a burnt IP.
- Randomized delay between countries and circuit breakers after repeated failures.
- Direct HTTP is skipped after a browser challenge to protect the IP.

### 7. Validation and fallback

- Each strategy is validated against a row threshold before it replaces the destination CSV.
- `--allow-fallback` is the only path that writes synthetic rows.
- Synthetic fallback files include both the week and the country in the file name.
- A run with no usable data does not create an empty weekly database.

### 8. Code quality rules

- Every Python file stays at or below **300 lines**.
- Every module keeps the English project docstring template with `Features`, `Dependencies`, `Requirements`, `Notes`, `Author`, `Repository` and `Email`.
- Section banners use the exact project format.

---

## 🧩 Architecture Overview

The pipeline is organized into focused modules, each with a single responsibility. A change in one layer must not silently break another.

| Package / module | Responsibility |
| :--- | :--- |
| `__main__.py` | Entry point: arguments, logging, directory setup, process lock. |
| `pipeline.py` | Multi-country orchestration, circuit breakers, retention, summary. |
| `country_download.py` | Per-country retry ladder, proxy rotation, validation, fallback gate. |
| `idempotency.py` | Per-country completeness check. |
| `cli.py` | Argument parser and country validation. |
| `config.py` | Paths, country aliases, thresholds, proxy rotation, browser flags. |
| `core/extraction/` | All extraction strategies. |
| `core/browser/` | Browser lifecycle, identity, navigation and humanization. |
| `core/download/` | Playwright and direct HTTP download orchestration. |
| `core/captcha/` | Challenge detection, shared state and recovery. |
| `core/sqlite/` | Weekly database schema and per-country writes. |
| `persistence/` | CSV normalization, backups and retention. |
| `models/` | `ChartEntry`, `ChartData`, chart enums and exit codes. |
| `utils/` | Parsers, locking, process reaping and logging. |
| `fallbacks/` | Deterministic synthetic rows behind `--allow-fallback`. |

### Dependency direction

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

The dependency direction is strict and one-way:

- Extractors do not write to SQLite.
- Persistence modules do not launch a browser.
- `utils/` never imports Playwright.
- Only the entry point and the pipeline know the full order of operations.
- `core/sqlite/` owns SQLite; `persistence/` owns CSV and backups.

### Design decisions

| Decision | Alternative | Why this one |
| :--- | :--- | :--- |
| Headed browser by default | Headless | Headless sessions are challenged almost immediately |
| Persistent profile | Fresh context every run | Trust is accumulated; the profile is the anti-captcha asset |
| Automatic recovery ladder | Manual captcha prompt | Cron must never block on a human |
| Three attempts per country | Infinite retry | Bounded runtime; exit `21` tells cron to retry later |
| Proxy rotation per attempt | Single egress | A fresh IP is the only lever that does not destroy profile trust |
| One DB per ISO week | One growing DB | Easy to publish, inspect, back up and retain |
| One table per country | One global table | Country isolation and per-country idempotency |
| Per-country delete-and-insert | Append-only | Re-scrapes are idempotent; no duplicate weeks |
| CSV + SQLite | SQLite only | CSV is portable; SQLite is the queryable history |
| Explicit exit codes | Generic `1` for everything | Cron and alerting distinguish retryable from terminal |
| Synthetic fallback behind a flag | Silent placeholders | Tests can run offline without contaminating real data |

---

## ✨ Key Features

### Ingestion

- **Headed Chromium or Chrome by default** — the window is visible; headless is opt-in and explicitly discouraged.
- **Persistent profile** (`.browser-profile/`) — keeps consent, cookies and session state across weeks.
- **Warm-up navigation** — visits `https://charts.youtube.com/` before the chart URL.
- **English consent handling** — `Accept all`, `Reject all`, `Accept`, `Reject`.
- **Six extraction strategies**, cheapest and most authoritative first:
  1. Official CSV download button.
  2. Internal `youtubei/v1/browse` endpoint, called with in-page `fetch`.
  3. DOM + shadow DOM walker.
  4. Embedded JSON (`__NEXT_DATA__`, `ytInitialData`).
  5. `body.innerText` table heuristic.
  6. Captured network JSON payloads.
- **Shadow-DOM aware** — `document.body.innerText` is empty on this Polymer page; the extractors walk shadow roots.
- **Canonical schema** — nine chart columns plus five metadata columns in SQLite.
- **100 songs per chart** — the page exposes the top 100; thresholds allow partial results when the layout changes.

### Resilience

- **Automatic challenge detection** — frames, shadow-piercing locators, deep JS walk, page title, visible text and layout size.
- **Automatic recovery ladder** — reload → bounce through the site root → rotate egress → exit `21`.
- **No manual prompt, ever** — there is no `input()` in the challenge path.
- **Proxy rotation** — `YOUTUBE_CHARTS_PROXY_LIST` is consumed one endpoint per attempt.
- **Jittered retries** — three attempts with exponential backoff and random jitter.
- **Orphan process reaping** — a crashed Chromium is terminated before the next attempt; the profile is preserved.
- **Process lock** — `flock` prevents two cron runs from corrupting the profile.
- **Per-country idempotency** — a country with at least 50 real rows is skipped unless `--force`.
- **Country isolation** — one failed country cannot overwrite another country's table.
- **Row thresholds** — a partial render never overwrites a complete CSV.
- **Circuit breakers** — the run stops after two consecutive challenges or three consecutive failures.
- **Explicit exit codes** — `10`, `20`, `21`, `30` tell cron exactly what happened.
- **Synthetic fallback gated** — `--allow-fallback` is the only path that writes placeholder rows.

### Operations

- **Local-only guard** — `GITHUB_ACTIONS=true` exits with code `20` before touching the browser.
- **Cron and systemd friendly** — `--terminal` disables prompts; paths are anchored at the repository root.
- **Daily log file** — `logs/scraper_YYYY-MM-DD.log`, plus stdout.
- **Debug artifacts** — screenshot, HTML, shadow text and network log on failure.
- **Backup before rewrite** — an existing weekly DB is copied before the first write of a run.
- **Retention** — 7 days of backups, 52 weeks of databases (configurable).
- **Publishable results** — only `charts_archive/` is meant to be committed.

---

## 🛡 Anti-Bot Measures

The scraper does not attempt to solve captchas programmatically. Its strategy is to look and behave like a normal headed browser on a trusted residential connection, and to stop before burning the egress when Google insists on a challenge.

### Layer 1 — Network and host reputation

| Measure | Implementation |
| :--- | :--- |
| **Local residential egress** | The pipeline refuses to run when `GITHUB_ACTIONS=true`; datacenter CI IPs are the worst possible starting point. |
| **Optional proxy rotation** | `YOUTUBE_CHARTS_PROXY_LIST` is consumed one endpoint per attempt; `YOUTUBE_CHARTS_PROXY` is the single-proxy form. |
| **Direct HTTP skipped after a challenge** | A second TLS fingerprint from the same IP usually worsens the block, so browser attempts take precedence. |
| **Jittered HTTP backoff** | The direct HTTP fallback backs off on `403`, `429` and `503` instead of retrying immediately. |
| **Per-country delay** | Countries are separated by a random delay in the `6.0–15.0 s` range. |
| **Circuit breakers** | The run stops after two consecutive challenges or three consecutive failures, protecting the profile and IP. |

### Layer 2 — Browser identity

| Measure | Implementation |
| :--- | :--- |
| **Headed by default** | Headless Chrome is challenged far more often. `--headless` exists for debugging, not production. |
| **Persistent profile** | `.browser-profile/` accumulates consent, cookies and session trust across weeks. |
| **Coherent context** | Chrome 140 user agent, `en-US` locale, configured timezone, `Accept`, `Accept-Language` and `Referer` headers. |
| **Navigator hardening** | An init script removes `navigator.webdriver`, sets English languages, provides plugin/mime-type collections, exposes `window.chrome` and normalizes the notification permission answer. |
| **Chromium flags** | `--disable-blink-features=AutomationControlled`, disabled translate/infobars/popup blocking, fixed viewport and maximized window. |
| **Headless fallback fingerprint** | When headless is explicitly requested, `--headless=new` is used instead of the old headless mode. |
| **Profile preservation** | The retry loop never deletes the profile; `--wipe-profile` is the only, explicit reset path. |

### Layer 3 — Session warm-up and navigation

| Measure | Implementation |
| :--- | :--- |
| **Root warm-up** | The browser visits `https://charts.youtube.com/`, waits, dismisses consent and moves the mouse before requesting the chart. |
| **Consent handling** | Buttons are resolved by accessible role and clicked with a humanized helper. |
| **Gradual scrolling** | Three to six randomized scroll steps trigger lazy rendering, with occasional mouse movement and a return to the top. |
| **Candidate URLs** | The current layout is tried first, then the legacy `/weekly` URL. |

### Layer 4 — Humanized interaction and timing

| Measure | Implementation |
| :--- | :--- |
| **Random pauses** | `human_pause()` uses ranges instead of fixed sleeps. |
| **Mouse jitter** | Clicks move to a random point inside the element's bounding box, with randomized movement steps. |
| **Click fallback** | If the element has no usable box, the helper falls back to a normal Playwright click. |
| **Jittered recovery** | Recovery settle delays vary between `0.75×` and `1.35×` of the base delay. |
| **Jittered backoff** | Country retries use `10 s × 2^(attempt-1) × random(0.7, 1.3)`. |
| **Jittered HTTP delays** | Normal retry delay is `1.5–4.0 s`; blocked responses wait `4.0–9.0 s`. |

### Layer 5 — Challenge detection

Detection combines independent signals, because the challenge iframe is cross-origin and nested inside shadow roots:

| Signal | What it catches |
| :--- | :--- |
| **Playwright frames** | reCAPTCHA, hCaptcha, Turnstile and Cloudflare frame URLs. |
| **Shadow-piercing locators** | Visible challenge iframes and containers that `document.querySelectorAll` cannot see. |
| **Deep JavaScript walk** | Light and shadow roots, iframe `src`, class/id markers and rendered text. |
| **Page title** | `Just a moment`, `Attention required`, `Verify you are human`. |
| **Visible text** | `Select all images`, `Click verify`, `I'm not a robot`, `Verify you are human`, `Checking your browser`, `unusual traffic`. |
| **Layout-size threshold** | Only frames or containers at least `200 × 80` count, so 1 px background iframes are ignored. |
| **Chart-content probe** | If the weekly chart header and metrics are present, the page is treated as usable even if a hidden challenge frame exists. |

Supported challenge families:

- **reCAPTCHA** — `recaptcha`, `google.com/recaptcha`, `/api2/`, `bframe`, `/anchor`.
- **hCaptcha** — `hcaptcha`, `h-captcha`.
- **Cloudflare Turnstile** — `turnstile`, `cf-turnstile`, `challenges.cloudflare.com`.
- **Cloudflare interstitial** — `challenge-platform`, `challenge-form`, `challenge-running`, `Just a moment`, `Checking your browser`.

### Layer 6 — Automatic recovery

The recovery ladder is fully automatic:

1. **Reload rung** — reload the same URL with a fresh challenge token, wait a jittered settle interval and poll for the chart.
2. **Root-cycle rung** — navigate to `https://charts.youtube.com/`, wait, then return to the chart. This re-issues consent and session state tied to the last top-level document.
3. **Caller retry** — if both rungs fail, `ChallengeDetected` is raised; the country retry loop rotates the proxy, reaps orphans and retries with jittered exponential backoff.
4. **Streak cap** — the process-wide challenge streak stops recovery after `MAX_CHALLENGE_STREAK = 3`, so a burnt egress is not hammered.

### Layer 7 — Anti-automation in the extraction path

| Measure | Implementation |
| :--- | :--- |
| **In-page `fetch`** | `youtubei/v1/browse` is called with `fetch` inside the loaded page, inheriting the browser TLS fingerprint, cookies and headers. |
| **No Python/Node TLS mismatch** | The code deliberately avoids `page.request` and Python HTTP clients for the internal endpoint. |
| **Graceful endpoint fallback** | A `404` from `youtubei` is treated as a layout change, not a challenge, and the DOM strategies run. |
| **Temporary download validation** | The official CSV is saved to `*.download`, validated, and only then promoted over the previous snapshot. |
| **Debug evidence** | Failure paths write screenshot, HTML, shadow text and network logs for diagnosis. |

> **What is not attempted:** solving reCAPTCHA, hCaptcha, Turnstile or Cloudflare challenges programmatically. The reliable levers are a trusted profile, a headed browser, a warm session, humanized timing and a different exit IP.

---

## 📁 Module Structure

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

The package directory starts with a digit, so it cannot be imported with a normal `import` statement. The only supported invocation is:

```bash
python -m scripts.1_download_chart
```

### Compatibility shims

The refactor moved implementations into subpackages while retaining the historical import paths:

| Shim | Implementation |
| :--- | :--- |
| `core/extractor.py` | Re-exports `core/extraction` |
| `core/page_prep.py` | Re-exports `core/browser/page_prep` |
| `core/downloader.py` | Re-exports `core/download` |
| `persistence/sqlite_handler.py` | Re-exports `core/sqlite` |

New code should import from the focused subpackage directly.

---

## 🔍 Detailed Module Analysis

### 1. Entry Point — `__main__.py`

**Purpose:** parse arguments, configure logging, create runtime directories, acquire the process lock, optionally wipe the profile, and delegate to `pipeline.run_pipeline()`.

**Flow:**

```text
0. parse arguments and validate country selection
1. configure logging and create directories
2. acquire the process lock
3. wipe the profile only when --wipe-profile is set
4. run the multi-country pipeline
5. honour --open-folder and --pause outside the lock
```

The process lock is held for the whole run, so two cron entries cannot share the browser profile. On lock contention the process exits `30`.

### 2. CLI — `cli.py`

**Purpose:** one flag per behaviour, documented for cron operators.

```bash
python -m scripts.1_download_chart --help
```

Key behaviours:

- `--country/--countries` defaults to `all`.
- The value may be a code (`us`), a list (`us,mx,gb` or `us mx gb`), a common name (`mexico`, `united kingdom`) or `all`.
- Unknown tokens are rejected before the pipeline starts.
- `--terminal` disables prompts; it is **not** a headless flag.

### 3. Configuration — `config.py`

**Purpose:** single source of truth for paths, target countries, aliases, thresholds, proxy rotation, browser identity and Chromium flags.

```python
TARGET_COUNTRIES = ("global", "us", "in", "kr", "gb", "mx", "br", "jp", "co")
TABLE_PREFIX = "chart_data"

MIN_ROWS_PRIMARY = 20
MIN_ROWS_SECONDARY = 10
MIN_ROWS_IDEMPOTENCY = 50

BACKUP_RETENTION_DAYS = 7
DATABASE_RETENTION_WEEKS = 52
```

All paths are anchored at the repository root. `YOUTUBE_CHARTS_BASE_DIR` relocates the whole deployment without editing code.

### 4. Extraction — `core/extraction/`

| Module | Responsibility |
| :--- | :--- |
| `js_probes.py` | Dependency-free JavaScript probes for chart rows and shadow text. |
| `dom.py` | DOM / shadow-DOM extraction, flat-text fallback, shadow text. |
| `json.py` | `__NEXT_DATA__`, `ytInitialData`, generic JSON and network payload parsing. |
| `youtubei.py` | In-page `fetch` client for `youtubei/v1/browse`. |
| `youtubei_json.py` | Parser for music list renderers. |
| `debug.py` | Screenshot, HTML and shadow-text artifacts on failure. |
| `__init__.py` | Stable facade used by the downloader and captcha detector. |

The extractors return raw dictionaries. Normalization happens exactly once, at the persistence boundary.

### 5. Browser — `core/browser/`

| Module | Responsibility |
| :--- | :--- |
| `session.py` | Playwright preflight, headed/headless launch, persistent profile, teardown. |
| `identity.py` | Init script that removes automation markers and keeps the navigator coherent. |
| `human.py` | Random pauses, mouse movement with jitter and click fallback. |
| `navigation.py` | Root warm-up, consent dismissal and randomized gradual scrolling. |
| `diagnostics.py` | Page structure, shadow text and network capture logs. |
| `download_button.py` | Official CSV export through a temporary validated file. |
| `page_prep.py` | Facade for the page helpers used by `download/playwright.py`. |

The persistent profile is the primary anti-captcha asset. It is never discarded automatically.

### 6. Download — `core/download/`

| Module | Responsibility |
| :--- | :--- |
| `playwright.py` | Runs every extraction strategy against the candidate chart URLs. |
| `http.py` | Direct HTTP fallback that parses embedded JSON islands. |

Strategy order per URL:

1. Official download button.
2. In-page `youtubei/v1/browse`.
3. DOM + shadow DOM.
4. Embedded JSON (`__NEXT_DATA__`, `ytInitialData`).
5. `body.innerText` heuristic.
6. Captured network JSON.

A strategy must meet `MIN_ROWS_PRIMARY` or `MIN_ROWS_SECONDARY` before its CSV is promoted. `ChallengeDetected` is propagated, never swallowed.

### 7. Captcha — `core/captcha/`

| Module | Responsibility |
| :--- | :--- |
| `base.py` | `ChallengeDetected`, chart-content heuristic and process-wide streak. |
| `detect.py` | reCAPTCHA, hCaptcha, Turnstile and Cloudflare detection. |
| `recovery.py` | Reload and site-root recovery rungs with jittered settling. |
| `__init__.py` | Stable facade for the downloader and country loop. |

The recovery ladder is automatic. There is no manual captcha prompt.

### 8. SQLite — `core/sqlite/`

| Module | Responsibility |
| :--- | :--- |
| `schema.py` | Canonical 14-column table, indexes and legacy migration. |
| `prepare.py` | Creates the weekly database and one table per country. |
| `write.py` | Scoped delete-and-insert for one country. |
| `queries.py` | Non-synthetic row counts and database inventory. |
| `__init__.py` | Stable facade used by the pipeline and idempotency guard. |

### 9. Persistence, models and utilities

- `persistence/csv_handler.py` — cleans, reassembles, normalizes and writes canonical CSV.
- `persistence/backup.py` — microsecond backup names and time/week retention.
- `models/chart.py` — the only normalization boundary (`ChartEntry`, `ChartData`).
- `models/enums.py` — chart identifiers and exit codes.
- `utils/parsers.py` — pure parsing helpers with no I/O.
- `utils/locking.py` — `flock` and Chrome singleton cleanup.
- `utils/processes.py` — orphan reaping and `xdg-open`.
- `utils/logging_setup.py` — console and daily file logging.
- `fallbacks/synthetic.py` — deterministic 100-row placeholder files behind `--allow-fallback`.

---

## 📊 Data Flow Diagram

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

### Request lifecycle in words

1. **Entry:** parse flags, configure logging, create directories and acquire the lock.
2. **Guard:** reject CI runners; check each selected country's real-row count.
3. **Browser:** verify Playwright and Chromium; on local Linux the script never installs packages.
4. **Per country:** wait a randomized delay, then run up to three browser attempts with proxy rotation.
5. **Warm-up:** visit the site root, dismiss consent and move the mouse before the chart request.
6. **Challenge:** detect and recover automatically; if recovery fails, raise `ChallengeDetected`.
7. **Extraction:** official button → `youtubei` → DOM → embedded JSON → `innerText` → network payloads.
8. **Validation:** enforce row thresholds and the per-country fallback gate.
9. **Persistence:** prepare the weekly DB once, then delete and insert only the current country's table.
10. **Retention and summary:** prune old backups/databases and print the inventory.

---

## 🗄 SQLite Model

### One database per ISO week

```text
charts_archive/1_download-chart/databases/youtube_charts_2026-W49.db
```

### One table per country

| Country | Table |
| :--- | :--- |
| Global | `chart_data_global` |
| United States | `chart_data_us` |
| India | `chart_data_in` |
| South Korea | `chart_data_kr` |
| United Kingdom | `chart_data_gb` |
| Mexico | `chart_data_mx` |
| Brazil | `chart_data_br` |
| Japan | `chart_data_jp` |
| Colombia | `chart_data_co` |

### Exact schema

Every country table has the same 14 columns:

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

Indexes are namespaced per table:

- `idx_<table>_date` on `download_date`
- `idx_<table>_week` on `week_id`
- `idx_<table>_rank` on `Rank`
- `idx_<table>_artist` on `Artist Names`

### Legacy migration

Old weekly databases used a single table named `chart_data`. On the first run, it is renamed in place:

```text
chart_data → chart_data_global
```

Nothing is dropped. The worldwide history is preserved and then refreshed by the global scrape.

### Per-country isolation

The write transaction is scoped to one table:

```sql
DELETE FROM "chart_data_us" WHERE week_id = ?;
INSERT INTO "chart_data_us" (...) VALUES (...);
```

A failure or empty scrape for `us` cannot touch `chart_data_global`, `chart_data_in`, `chart_data_kr`, `chart_data_gb`, `chart_data_mx`, `chart_data_br`, `chart_data_jp` or `chart_data_co`.

### Idempotency

- A country is complete when `count_real_rows(db, week, country) >= 50`.
- Synthetic rows never count toward completeness.
- `--force` bypasses the guard for every selected country.
- If every selected country is complete, the run exits `10` without launching the browser.
- If the database is unreadable, the country is treated as incomplete instead of aborting the run.

### Example row

```text
(1, 1, 'गुज़ारिश', 'Satinder Sartaaj', 8, 47326018, '47326018',
 '0.11%', 'https://www.youtube.com/watch?v=CEbB9kdu8ng',
 '2026-12-07', '14:02:25', '2026-W49', '20261207_140225', 0)
```

---

## 📤 CSV Model

### Per-country CSV paths

| Country | Path |
| :--- | :--- |
| `global` | `charts_archive/1_download-chart/latest_chart.csv` |
| `us` | `charts_archive/1_download-chart/latest_chart_us.csv` |
| `in` | `charts_archive/1_download-chart/latest_chart_in.csv` |
| `kr` | `charts_archive/1_download-chart/latest_chart_kr.csv` |
| `gb` | `charts_archive/1_download-chart/latest_chart_gb.csv` |
| `mx` | `charts_archive/1_download-chart/latest_chart_mx.csv` |
| `br` | `charts_archive/1_download-chart/latest_chart_br.csv` |
| `jp` | `charts_archive/1_download-chart/latest_chart_jp.csv` |
| `co` | `charts_archive/1_download-chart/latest_chart_co.csv` |

### Canonical CSV columns

The canonical writer emits nine columns:

| Column | Type | Notes |
| :--- | :--- | :--- |
| `Rank` | integer | `1..100` |
| `Previous Rank` | integer | May be empty |
| `Track Name` | text | Song title |
| `Artist Names` | text | Collaboration string, preserved as-is |
| `Periods on Chart` | integer | Weeks/periods on the chart |
| `Views` | integer | Parsed from `1,234,567`, `5.2M`, `850K`, `1.1B` |
| `Views Raw` | text | Original view string; may be absent from official exports |
| `Growth` | text | `0.11%`, `NEW`, `↑ 2`, `Same`, … |
| `YouTube URL` | text | `https://www.youtube.com/watch?v=…` |

The official download button exports **eight** columns (no `Views Raw`). The reader normalizes both formats; SQLite always stores the canonical nine plus metadata.

### Synthetic fallback

- Only `--allow-fallback` can produce synthetic rows.
- The file is `fallback_chart_<week>_<country>.csv`, never a `latest_chart_*.csv`.
- Every row carries `is_synthetic=1`.
- The console prints `WARNING: SYNTHETIC ROWS WERE WRITTEN`.

---

## ▶️ Running the Pipeline

### Common commands

```bash
# Default: all nine countries, headed, non-interactive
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

> The package directory starts with a digit. `python scripts/1_download_chart/__main__.py` is not supported; use `python -m scripts.1_download_chart` from the repository root.

### Flag reference

| Flag | Effect | Notes |
| :--- | :--- | :--- |
| `--country`, `--countries` | Chart country or list | `all` is the default; codes and common names are accepted |
| `--chart` | Chart type | `TopSongs` (default), `TopArtists`, `TopVideos` |
| `--week` | Force an ISO week | `2026-W49`; defaults to the current ISO week |
| `--allow-fallback` | Permit synthetic rows | Only for tests or explicit offline runs |
| `--no-browser` | Skip Playwright | Uses direct HTTP + embedded JSON |
| `--terminal` | Disable prompts | **Not headless**; the window still opens |
| `--show-browser` | Request headed mode | Headed is already the default; kept for compatibility |
| `--headless` | Force headless | Google challenges headless sessions much more often |
| `--use-chrome` | Use installed Chrome | `channel="chrome"`; recommended on desktops |
| `--no-profile` | Ephemeral context | Loses accumulated trust; not recommended |
| `--open-folder` | Open the archive | Only on success; non-terminal mode |
| `--force` | Re-scrape selected countries | Bypasses the per-country idempotency guard |
| `--wipe-profile` | Delete the profile | Destructive; expect a captcha on the next run |
| `--pause` | Wait for Enter | Double-click convenience; unrelated to captcha |

> **Common misunderstanding:** `--terminal` is not a headless flag. It only suppresses the final `input()` prompt. The browser window still opens when `DISPLAY` or `WAYLAND_DISPLAY` is available.

### Exit codes

| Code | Meaning | What to do |
| :-: | :--- | :--- |
| `0` | Real data written | Nothing |
| `1` | Unexpected error | Check the log; database preparation or another terminal failure |
| `10` | Every selected country is already complete | Nothing, or `--force` to re-scrape |
| `20` | No data obtained, or some countries failed | Check the log, network, Playwright or the chart layout |
| `21` | No country could be stored and at least one challenge was detected | Keep the profile, use headed Chrome, rotate egress, retry later |
| `30` | Another run holds the lock | Wait; check `logs/youtube_charts.lock` and running processes |
| `40` | Playwright/Chromium unavailable | Reserved; the pipeline falls back to HTTP and returns `20` if that fails |
| `50` | Global timeout | Reserved; no global watchdog is installed |

---

## 🔑 Environment Variables and Secrets

### Secrets

**There are none.** This stage does not use API keys, tokens, passwords or AI providers. The only credential-like values are optional proxy credentials.

| Secret | Required? | Purpose |
| :--- | :--- | :--- |
| `YOUTUBE_CHARTS_PROXY_USER` | No | Proxy username |
| `YOUTUBE_CHARTS_PROXY_PASS` | No | Proxy password |

Do not commit proxy credentials. Prefer a user-scoped environment file, a systemd `EnvironmentFile=` or your desktop keyring.

### Environment variables

| Variable | Default | Purpose |
| :--- | :--- | :--- |
| `YOUTUBE_CHARTS_BASE_DIR` | repository root | Relocates every runtime path (archives, logs, profile, lock) |
| `YOUTUBE_CHARTS_TZ` | `America/Santiago` | Browser timezone; `TZ` is also honored |
| `TZ` | system | Fallback for the browser timezone |
| `YOUTUBE_CHARTS_PROXY` | empty | Single proxy, e.g. `socks5://127.0.0.1:9050` |
| `YOUTUBE_CHARTS_PROXY_LIST` | empty | Comma/newline-separated rotation list; one entry per attempt |
| `YOUTUBE_CHARTS_PROXY_USER` | empty | Proxy username |
| `YOUTUBE_CHARTS_PROXY_PASS` | empty | Proxy password |
| `DISPLAY` | empty | X11 display for headed Chrome (e.g. `:0`, `:1`) |
| `WAYLAND_DISPLAY` | empty | Wayland display, if applicable |
| `XDG_RUNTIME_DIR` | empty | Wayland runtime directory |
| `GITHUB_ACTIONS` | empty | **Must not be `true`**; the pipeline rejects CI runners |

> There is no `LOG_LEVEL` variable. Logging is configured at `INFO`; change `configure_logging(level=logging.DEBUG)` for troubleshooting.

---

## 🚀 Installation and Local Setup

### Prerequisites

- **Linux or macOS** (POSIX). The process lock uses `fcntl`; Windows is not supported directly.
- **Python 3.10+** (3.12 recommended).
- **pip** and **venv**.
- **Playwright** and a **Chromium** build.
- **Google Chrome** (optional, recommended; `--use-chrome`).
- **A display server** (X11 or Wayland on Linux).
- **Network access** to `charts.youtube.com` and `www.youtube.com`.
- **Disk space** for the profile, weekly databases, backups, logs and debug artifacts.

### Step-by-step installation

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

The only third-party dependency is Playwright. Everything else uses the standard library: `sqlite3`, `csv`, `json`, `urllib`, `fcntl`, `asyncio`.

### Verify the installation

```bash
python -m scripts.1_download_chart --help
python -m compileall -q scripts/1_download_chart
```

The help output should list every flag. Compilation should produce no errors.

### First run

```bash
python -m scripts.1_download_chart --terminal --use-chrome
```

- The browser window opens. `--terminal` only suppresses the final Enter prompt.
- The first run with a fresh profile may be challenged. The automatic ladder will try to recover; if it cannot, the run exits `21` and cron retries later.
- A successful run prints each country's row count, the database path and the inventory summary.

> **Do not run the scraper as `root`.** The profile and the archive should belong to the operator's user.

### Disk usage expectations

| Item | Typical size | Notes |
| :--- | :--- | :--- |
| Weekly SQLite DB | ~44 KB per 100 rows | Nine countries roughly 400 KB per week |
| Backups | ~400 KB each | 7-day retention |
| Country CSVs | ~11 KB each | Nine files per run |
| Browser profile | tens to hundreds of MB | Cookies, cache, local storage |
| Logs | a few KB to a few MB per run | Debug artifacts only on failure |

The browser profile is the largest artifact. It is intentionally ignored by Git.

---

## ⏰ Cron Schedule and Pipeline Timeline

### Recommended schedule

```cron
0 12 * * 1 cd /home/alfonso/youtube-music-charts-intelligence && DISPLAY=:0 .venv/bin/python -m scripts.1_download_chart --terminal --use-chrome >> logs/cron.log 2>&1
```

**Execution:** every **Monday at 12:00 UTC** in the host's local timezone.

Why each part matters:

| Part | Why |
| :--- | :--- |
| `cd ...` | The package is invoked with `-m`; the repository root must be the working directory |
| `DISPLAY=:0` | The browser is headed; cron has no display by default. Replace with your session's display |
| `.venv/bin/python` | Uses the operator-owned virtualenv |
| `--terminal` | Disables the final `input()` prompt; **not** a headless flag |
| `--use-chrome` | Uses installed Google Chrome; the bundled Chromium also works |
| `>> logs/cron.log 2>&1` | Keeps cron output for post-mortem analysis |

> **Wayland hosts:** use `WAYLAND_DISPLAY` and `XDG_RUNTIME_DIR` instead of `DISPLAY`, or run the job from a systemd user service that inherits the graphical session.

### systemd user timer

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

### Cron gotchas

- **`--terminal` is not headless.** The browser still needs a display.
- **`DISPLAY` is not inherited by cron.** Set it explicitly, or use a systemd user service.
- **`PATH` is minimal.** Use the absolute path to the virtualenv Python.
- **The profile is per-user.** Do not run the cron job as `root`.
- **The lock is per-host.** Two cron entries for the same profile collide; the second exits `30`.
- **Log rotation is your responsibility.** `logs/scraper_*.log` grows daily.
- **Permissions:** ensure the virtualenv and `.browser-profile/` are owned by the user running the job.

---

## 🧪 Testing and Validation

### 1. Compile every module

```bash
python -m compileall -q scripts/1_download_chart
```

### 2. Import smoke test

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

### 3. Pure parser checks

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

### 4. SQLite functional checks

Run in an isolated base directory so the real archive is untouched:

```bash
export YOUTUBE_CHARTS_BASE_DIR=/tmp/yt-charts-test
rm -rf "$YOUTUBE_CHARTS_BASE_DIR"
```

Validate:

- nine country tables exist;
- each has exactly 14 columns in canonical order;
- a per-country write replaces only that country's table;
- idempotency counts real rows only;
- synthetic rows are stamped `is_synthetic=1`;
- legacy `chart_data` migrates to `chart_data_global`.

### 5. Offline fallback test

```bash
export YOUTUBE_CHARTS_BASE_DIR=/tmp/yt-charts-test
python -m scripts.1_download_chart --terminal --no-browser --allow-fallback --country mx --week 2026-W01
```

Expected:

- `fallback_chart_2026-W01_mx.csv` contains 100 synthetic rows.
- `youtube_charts_2026-W01.db` contains `chart_data_mx` with `is_synthetic=1`.
- Other country tables are empty.
- The console prints `WARNING: SYNTHETIC ROWS WERE WRITTEN`.

### 6. Idempotency test

```bash
python -m scripts.1_download_chart --terminal --week 2026-W49
echo "exit=$?"
```

Expected: `exit=10` when every selected country already holds at least 50 real rows.

### 7. Database integrity

```bash
python - <<'PY'
import sqlite3
path = "charts_archive/1_download-chart/databases/youtube_charts_2026-W49.db"
conn = sqlite3.connect(path)
print(conn.execute("PRAGMA integrity_check").fetchone())
for table in ("global", "us", "in", "kr", "gb", "mx", "br", "jp", "co"):
    name = f"chart_data_{table}"
    count = conn.execute(f'SELECT COUNT(*) FROM "{name}"').fetchone()[0]
    print(name, count)
conn.close()
PY
```

### 8. Challenge recovery test

A real challenge cannot be triggered on demand without an untrusted session. To validate the path:

1. Run with a temporary base directory and a cold profile.
2. Watch the log for `Challenge detected`, `reload`, `root cycle`, `rotate proxy`.
3. Confirm the process exits `21` after the attempts are exhausted, or recovers and writes data.

Do not wipe the production profile for this test.

---

## 🐛 Troubleshooting

| Symptom | Likely cause | Solution |
| :--- | :--- | :--- |
| `ModuleNotFoundError: No module named 'scripts'` | Wrong working directory | Run from the repository root: `python -m scripts.1_download_chart` |
| `Playwright is not installed` | Virtualenv not active / dependency missing | `source .venv/bin/activate && pip install -r requirements.txt` |
| `The Playwright Chromium build is missing` | Browser not installed | `python -m playwright install chromium --with-deps` |
| `--show-browser requested without DISPLAY` | cron or SSH session without a display | Run from a desktop session, set `DISPLAY`, or use a systemd user service |
| `unknown country selection` | Invalid country token | Use `all`, a code (`us`, `mx`) or a supported name (`mexico`, `united kingdom`) |
| `ChallengeDetected` / exit `21` | Every egress was challenged | Keep the profile, use headed Chrome, rotate proxies, retry later |
| `TargetClosedError` / `Connection closed` | Crashed Chromium holding the profile | The retry path reaps orphans and cleans singleton locks; retry |
| `LockBusy` / exit `30` | Another run holds the lock | Wait; check `logs/youtube_charts.lock` and running processes |
| `Week ... already holds ... rows` / exit `10` | Every selected country is complete | Nothing, or `--force` |
| One country failed, others stored | Per-country failure | Inspect the log; the successful tables remain intact |
| `CSV incomplete` / exit `20` | Layout change or partial render | Inspect `logs/debug/`, retry, or adjust the extractor |
| `Database update failed` | Disk full, permissions, SQLite lock | Check `df -h`, file ownership and running processes |
| `Backup failed` | Disk full or permissions | The update may continue; fix the backup path and retry |
| `google-chrome: not found` | `--use-chrome` without Chrome | Install Chrome or omit `--use-chrome` |
| `UnicodeDecodeError` | Unusual CSV encoding | The reader tries UTF-8, UTF-8-SIG and Latin-1; inspect the file |
| `Profile corrupt` | Killed browser or disk error | `--wipe-profile` as a last resort; expect a challenge |
| cron runs but nothing happens | `DISPLAY`, `PATH`, working directory or user mismatch | Use absolute paths and a display; check `logs/cron.log` |
| Headless still challenged | Expected | Use headed mode; headless is not a supported production path |
| Direct HTTP returns nothing | The chart requires a browser session | Use Playwright; `--no-browser` is a fallback |
| Synthetic rows in the database | `--allow-fallback` was used | Filter `is_synthetic = 0`; delete the country rows and re-run with `--force` |
| `Views Raw` missing from CSV | Official button export has eight columns | SQLite still stores it; the canonical writer adds it |

### Challenge playbook

1. **Keep the profile.** `.browser-profile/` is the trust asset.
2. **Run headed.** Do not use `--headless` unless you are debugging the debugger.
3. **Warm the session.** The downloader already visits the site root before the chart.
4. **Rotate egress.** A different exit IP is the only lever that does not destroy profile trust.
5. **Wait and retry.** Exit `21` is retryable; cron runs again next week.
6. **Do not solve programmatically.** The pipeline does not bypass captchas.
7. **Do not wipe the profile** unless it is genuinely corrupt.

### Logs and debug artifacts

| Artifact | Location | What it tells you |
| :--- | :--- | :--- |
| Daily log | `logs/scraper_YYYY-MM-DD.log` | Full run history, country results, errors |
| Cron log | `logs/cron.log` (if configured) | cron's view of the run |
| Screenshot | `logs/debug/debug_*_*.png` | What the page looked like when extraction failed |
| HTML | `logs/debug/debug_*_*.html` | The rendered DOM, including shadow hosts |
| Text | `logs/debug/debug_*_*.txt` | URL, title, final URL, shadow text snippet |
| Network log | `logs/debug/red_*.txt` | Every response URL captured during the attempt |

---

## 📈 Monitoring and Maintenance

### Health indicators

| Metric | Expected range | Notes |
| :--- | :--- | :--- |
| Rows per country | 100 | The chart exposes the top 100 |
| Minimum acceptable rows | 20 | Below this, the CSV is considered incomplete |
| Complete countries per week | 9 | `global`, `us`, `in`, `kr`, `gb`, `mx`, `br`, `jp`, `co` |
| Success rate (warm profile) | >95% | Occasional exit `21` is normal |
| Success rate (cold profile) | 50–80% | The first run may be challenged |
| Runtime (warm profile) | 4–9 min | Nine countries plus inter-country delays |
| Runtime (cold profile) | 10–30 min | Challenge recovery and retries |
| Database size | ~400 KB per week | Nine tables of 100 rows |
| Backups | ≤7 | Older backups are pruned |
| Synthetic rows | 0 in production | Any value >0 means `--allow-fallback` was used |
| Challenge rate | <10% with a warm profile | Higher with headless, datacenter IPs or a cold profile |

### Data quality queries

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
SELECT 'mx', COUNT(*) FROM chart_data_mx WHERE week_id = '2026-W49'
UNION ALL
SELECT 'br', COUNT(*) FROM chart_data_br WHERE week_id = '2026-W49'
UNION ALL
SELECT 'jp', COUNT(*) FROM chart_data_jp WHERE week_id = '2026-W49'
UNION ALL
SELECT 'co', COUNT(*) FROM chart_data_co WHERE week_id = '2026-W49';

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
SELECT 'mx', COUNT(*) FROM chart_data_mx WHERE is_synthetic = 1
UNION ALL
SELECT 'br', COUNT(*) FROM chart_data_br WHERE is_synthetic = 1
UNION ALL
SELECT 'jp', COUNT(*) FROM chart_data_jp WHERE is_synthetic = 1
UNION ALL
SELECT 'co', COUNT(*) FROM chart_data_co WHERE is_synthetic = 1;
```

### Regular maintenance tasks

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

## 🔒 Security and Privacy

### What is sensitive

| Artifact | Why it matters | Handling |
| :--- | :--- | :--- |
| `.browser-profile/` | Cookies, consent state, session identifiers | Never commit; keep permissions `700` |
| `logs/` | URLs, page text, debug screenshots | Never commit; review before sharing |
| `logs/debug/*.png` | May show account state or recommendations | Scrub before publishing |
| Proxy credentials | Network access | Environment only; never hardcode |
| `charts_archive/` | Chart data | Publishable, but respect YouTube's terms |

### Guidelines

- **Run as a normal user.** Do not run the scraper as `root`.
- **Protect the profile.** `chmod 700 .browser-profile`; do not copy it to another machine without understanding the session implications.
- **Do not publish logs.** They can contain exact URLs and page text.
- **Do not publish the profile.** It can grant access to the Google session.
- **Use proxy credentials from the environment.** Prefer a systemd `EnvironmentFile=` with `600` permissions.
- **Review debug artifacts before sharing.** A screenshot may include personal recommendations or account UI.
- **Respect the terms of service.** This is a personal analytics project.
- **No AI data leaves the host.** There are no LLM calls, API keys or telemetry.

### Local-only by design

The `GITHUB_ACTIONS` guard is also a privacy control: the browser profile never leaves the local host, and CI logs never capture the profile or the session. Publishing is limited to the generated `charts_archive/` artifacts.

---

## ❓ FAQ

### Why can't this run on GitHub Actions?

GitHub runners use shared datacenter IPs, start with an empty browser profile and have no display. Google challenges that combination almost immediately. The pipeline exits `20` when `GITHUB_ACTIONS=true`.

### Why headed and not headless?

Headless Chrome is challenged far more often. A headed browser on a residential connection with a persistent profile is the only combination that has proven reliable. `--headless` exists for debugging, not production.

### Does this stage use AI?

No. There are no LLM calls, API keys, prompts or model dependencies. Country and genre enrichment belongs to Script 2.1.

### Why SQLite instead of CSV only?

CSV is the portable artifact; SQLite is the queryable history. One database per ISO week makes publishing, backup and retention simple.

### Why one table per country instead of one table?

Country isolation is explicit: a failed or partial scrape for one country cannot delete another country's data, and idempotency can skip only the completed countries.

### Why keep both CSV and SQLite?

`latest_chart*.csv` files are easy to inspect, diff and share. SQLite supports indexes, queries and multi-week analysis. Both consume the same normalized `ChartEntry` objects, so they cannot drift apart.

### Why does the CSV sometimes have 8 columns and sometimes 9?

The official download button exports eight columns (no `Views Raw`). The canonical writer emits nine. The reader normalizes both; SQLite always stores the canonical nine plus metadata.

### Why exit `21` instead of retrying forever?

Cron needs a bounded run. `21` means "no country could be stored because at least one challenge was detected; retry later". The next scheduled run can succeed with a different IP or a warmer profile.

### Why not delete the profile after a challenge?

The profile is the trust asset. Deleting it guarantees a challenge on the next run. `--wipe-profile` is only for a confirmed corrupt profile.

### Why `--terminal` if the browser still opens?

`--terminal` disables the final `input()` prompt; it is the cron mode. It is not a headless flag. The browser still needs a display.

### Can I scrape multiple countries?

Yes. The default is all nine:

```bash
python -m scripts.1_download_chart --terminal --use-chrome
python -m scripts.1_download_chart --terminal --use-chrome --country us,mx,gb
```

Each country writes its own CSV and its own table. The global chart is separate and is not an aggregate.

### Can I backfill historical weeks?

Not from the chart page, which only exposes the current weekly ranking. `--week` labels the output; it does not fetch a past week.

### Is the chart data licensed for redistribution?

The code is MIT, but the data belongs to YouTube and the rights holders. Publishing derived analysis may be acceptable; redistributing raw chart data commercially may not be. Check YouTube's terms.

---

## 🧱 Known Limitations and Future Improvements

### Current limitations

- **Layout fragility** — the chart is a Polymer application; a redesign can break the DOM, JSON and `youtubei` extractors at the same time.
- **Captcha dependency** — a cold profile, a datacenter IP or a headless browser will be challenged. Recovery is automatic but not guaranteed.
- **No historical backfill** — the chart page exposes the current week, not an archive.
- **No automated pytest suite** — the pure layers are testable, but the repository does not ship pytest tests yet.
- **Single writer** — the process lock prevents overlap, but the design is not distributed.
- **SQLite only** — no Postgres/Parquet export; downstream stages read SQLite.
- **No schema versioning** — the soft migration covers `is_synthetic` and the legacy table rename, but a larger schema change would need a migration plan.
- **No alerting built in** — exit codes are meaningful, but the operator must wire cron/systemd notifications.
- **No proxy health checks** — a dead proxy consumes an attempt; the next attempt moves on.
- **No Windows support** — the lock uses `fcntl`; the deployment target is POSIX.
- **No Docker image** — the display, profile and egress assumptions make a container less useful than a local host.

### Edge cases

| Case | Current behavior | Possible improvement |
| :--- | :--- | :--- |
| Chart has fewer than 20 rows | Country marked failed, no write | Lower `MIN_ROWS_PRIMARY` or add a partial-chart mode |
| Layout change breaks every extractor | Debug artifacts, exit `20` | Update the extractor; add a selector-health check |
| Challenge on every proxy | Exit `21`, cron retries | Add more proxies or a residential egress |
| Profile corrupted | `--wipe-profile`, then a challenge | Add a profile health check |
| Two cron runs overlap | Second exits `30` | Keep the lock; do not remove it |
| Disk full during backup | Backup warning, update may continue | Monitor disk; fail closed if the backup cannot be written |
| Timezone near New Year | ISO week may belong to the previous/next year | Set `TZ`/`YOUTUBE_CHARTS_TZ` consistently |
| Official CSV button absent | Falls back to DOM/JSON strategies | Add a new authoritative source |
| CSV in an unusual encoding | Reader tries UTF-8, UTF-8-SIG, Latin-1 | Add another encoding or normalize at the source |
| Synthetic rows in production | Flagged `is_synthetic=1` | Filter them; never use `--allow-fallback` in production |
| Country code typo | Rejected by the CLI | Add more aliases if needed |
| Week 53 | `isocalendar()` handles it | No action needed |

### Future improvements

- **Add a pytest suite** for parsers, reassembly, models, CSV, SQLite and per-country isolation.
- **Add schema versioning** and explicit migrations.
- **Add a healthcheck command** that verifies the profile, browser, database and last run.
- **Add a week-over-week diff report** (new entries, dropouts, biggest movers).
- **Add JSON/Parquet export** for downstream tools.
- **Add proxy health checks** before consuming an attempt.
- **Add configurable retry/backoff** instead of module constants.
- **Add captcha metrics** (detections, recoveries, exhausted rotations) to the log summary.
- **Add a dry-run mode** that downloads and validates without writing.
- **Add more chart types and countries** with separate archive namespaces.
- **Add localization handling** for non-English chart UIs.
- **Add a systemd unit/timer** to the repository as a ready-to-use example.
- **Add CI lint only** (no scraping) to catch syntax and style regressions.

---

## 📊 Performance Reference

### Per-run timing

| Scenario | Time | Notes |
| :--- | :--- | :--- |
| Warm profile, download button | 15–30 s per country | Best case |
| Warm profile, DOM extraction | 30–60 s per country | Includes scrolling and shadow walk |
| Warm profile, `youtubei` | 20–40 s per country | Depends on the internal endpoint |
| Cold profile, first country | 2–10 min | Challenge recovery and retries |
| Three blocked attempts | ~1–3 min per country | Exponential backoff plus page timeouts |
| Nine-country warm run | 4–9 min | Includes 6–15 s inter-country delays |
| Direct HTTP fallback | 5–15 s per country | Usually returns too few rows |
| Synthetic fallback | <1 s per country | No network |
| CSV + SQLite write | <1 s per country | 100 rows |

### Bottlenecks

- **Page render** — the Polymer app needs a few seconds after `domcontentloaded`.
- **Challenge recovery** — reloads and root cycles add 8–15 s per rung.
- **`networkidle` wait** — up to 15 s; the page may never be fully idle.
- **Scrolling** — three to six steps with randomized pauses.
- **Chromium startup** — a few seconds per attempt.
- **Proxy latency** — every request inherits the proxy's RTT.
- **Inter-country delays** — intentional 6–15 s spacing protects the profile.

### Optimization tips

1. **Keep the profile warm.** Run weekly; do not wipe it.
2. **Use headed Chrome.** Headless is slower in practice because it is challenged more.
3. **Use a residential connection.** Datacenter IPs are challenged immediately.
4. **Prefer the official CSV button.** It is the fastest and cleanest path.
5. **Use country selection.** Scrape only the countries you need with `--country`.
6. **Avoid `--force` unless needed.** The per-country idempotency guard saves browser runs.
7. **Monitor the layout.** A broken extractor costs a full run; a quick log check catches it early.

---

## 📄 License and Attribution

### License

MIT License. See the repository's [`LICENSE`](https://github.com/adroguetth/youtube-music-charts-intelligence/blob/main/LICENSE) file.

### Author

**Alfonso Droguett**

- Repository: [adroguetth/youtube-music-charts-intelligence](https://github.com/adroguetth/youtube-music-charts-intelligence)
- Email: [adroguett.consultor@gmail.com](mailto:adroguett.consultor@gmail.com)
- LinkedIn: [Alfonso Droguett](https://www.linkedin.com/in/adroguetth/)


### External data sources

| Source | License / terms | Used for |
| :--- | :--- | :--- |
| **YouTube Charts** (Google) | YouTube Terms of Service; chart data is not open data | Weekly ranking, views, growth, URLs |
| **YouTube** | YouTube Terms of Service | Video URLs and metadata |

### Key dependencies

| Dependency | License | Purpose |
| :--- | :--- | :--- |
| `playwright` | Apache 2.0 | Browser automation, persistent profile, downloads |
| **Chromium** | BSD-style | Browser engine installed by Playwright |
| **Google Chrome** | Proprietary (optional) | Alternative browser via `--use-chrome` |
| `sqlite3` | Public domain (Python stdlib) | Local database storage |
| `csv`, `json`, `urllib`, `fcntl` | Python Software Foundation License | Standard library |

### Data license

The **code** is MIT. The **generated chart data** is a derivative of YouTube Charts and remains subject to YouTube's terms:

- **Attribution:** if you publish analyses, attribute YouTube Charts as the source.
- **Commercial use:** check YouTube's terms before redistributing raw chart data commercially.
- **Personal use:** this project is designed for personal analytics and research.
- **No warranty:** the scraper is provided as-is; the chart layout and access policy can change without notice.

---

## 🤝 Contribution

## 🤝 Contribution

### How to contribute

1. Fork the repository and create a feature/fix branch from `main`.
2. Read the existing stage docs (`doc_en/1_download.md`, `doc_en/2_2.build_song_catalog.md`, and this file) to preserve style and contracts.
3. Make focused changes; keep every Python module under 300 lines and preserve layer boundaries (pipeline → metadata/storage → config/utils).
4. Keep all comments, function names, logs, and docs in English. Spanish keyword literals in `detector.py` and consent selectors are functional data and must not be translated.
5. Preserve the mandatory module header template and titled `# ===` section separators.
6. Do not make real YouTube API calls during verification; use stubs/mocks and local SQLite fixtures.
7. Compile, run the checks in [Testing and Validation](#-testing-and-validation), and verify no unrelated files are modified.
8. Update this documentation when behavior, schema, workflow, or limitations change.
9. Open a pull request with a clear summary and test evidence.

### Code conventions

- **Module header template (mandatory):**

```python
"""
<Module Title> - <Short Purpose>
============================================================================
<One-line summary.>

Features
--------
- ...

Dependencies
------------
- Internal: ...
- External: ...
- Downstream: ...

Requirements
------------
- Python 3.10+

Notes
-----
- ...

Author: Alfonso Droguett
Repository: https://github.com/adroguetth/youtube-music-charts-intelligence
Email: adroguett.consultor@gmail.com
"""
```

- **Section separators:** titled `# ===...===` banners only (e.g. `# PUBLIC API`, `# LIFECYCLE`, `# ROW INSERTION`). No ad-hoc divider styles.
- **Docstrings:** NumPy-style for public functions/classes; concise private helpers allowed.
- **Imports:** stdlib first, then local; lazy-import optional third-party packages inside functions so importing the package never requires them.
- **Error handling:** convert external failures to structured `error` strings at layer boundaries; sanitize secrets before caching/logging/persisting.
- **JSON-ish data:** keep metadata keys compatible with `METADATA_FIELDS`; output keys must match `ENRICHED_INSERT_COLUMNS`.

### Quick contribution guide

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
### Priority areas

- ✅ Add a pytest suite for the pure layers.
- ✅ Add schema versioning and a migration path.
- ✅ Improve the shadow-DOM extractor for layout changes.
- ✅ Add proxy health checks.
- ✅ Add a week-over-week diff report per country.
- ✅ Add a systemd unit/timer example.
- ✅ Add a dry-run mode.
- ✅ Document localization edge cases.
- ✅ Add JSON/Parquet export.
- ✅ Add a healthcheck command.

---

*Documentation for Script 1 — YouTube Charts Data Acquisition. Last updated: 2026-12-26.*
