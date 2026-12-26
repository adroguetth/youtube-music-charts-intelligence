# 🎵 Script 3 — Chart Data Enrichment, Metadata Integration with Catalog Linking

![MIT License](https://img.shields.io/badge/license-MIT-9ecae1?style=flat-square&logo=open-source-initiative&logoColor=white) ![ETL](https://img.shields.io/badge/ETL-9ecae1?style=flat-square) 
![Web Scraping](https://img.shields.io/badge/Web-Scraping-orange?style=flat-square) ![Data Enrichment](https://img.shields.io/badge/Data-Enrichment-blue?style=flat-square) ![No AI](https://img.shields.io/badge/AI-none-lightgrey?style=flat-square) ![GitHub Actions](https://img.shields.io/badge/GitHub-Actions-2088FF?style=flat-square&logo=github-actions&logoColor=white)
![YouTube Charts](https://img.shields.io/badge/YouTube-Charts-FF0000?style=flat-square&logo=youtube&logoColor=white)

![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white) ![SQLite](https://img.shields.io/badge/SQLite-07405e?style=flat-square&logo=sqlite&logoColor=white) ![YouTube API](https://img.shields.io/badge/YouTube-Data%20API-red?style=flat-square&logo=youtube&logoColor=white) ![yt-dlp](https://img.shields.io/badge/yt--dlp-FF6F61?style=flat-square&logo=youtube&logoColor=white) ![Selenium](https://custom-icon-badges.demolab.com/badge/Selenium-4B32C3?logo=selenium&logoColor=white&style=flat-square)



> **Pipeline position:** `1_download_chart` → `2_1_country_genre` → `2_2_song_catalog` → **`3_chart_enrichment`** → `4_notebooks` → `5_export`

> **Upstream inputs:** the latest Script 1 weekly chart database (`youtube_charts_YYYY-Www.db`) and the Script 2.2 song catalog (`build_song.db`). Both are consumed without modification.

> **This stage uses no AI.** It does use optional external metadata services (YouTube Data API v3, yt-dlp, and Selenium/Chrome) behind a bounded three-layer fallback chain.

> ⚠️ **Important note:** This script is designed to run **in GitHub Actions** (`ubuntu-latest`), triggered manually with `workflow_dispatch`. Local execution is possible for development or debugging, but it is **not the purpose of this stage** and is not the primary operating model. The code has no POSIX-only dependency and can also run locally on Windows; however, GitHub Actions is the intended environment.

> **Deprecated resources:**
> - **Directory:** [scripts_deprecated/3_enrich_chart_data/](https://github.com/adroguetth/youtube-music-charts-intelligence/tree/main/scripts_deprecated/3_enrich_chart_data)
> - **Documentation:** [README.md](https://github.com/adroguetth/youtube-music-charts-intelligence/blob/main/scripts_deprecated/3_enrich_chart_data/README.md)
> - **Monolithic script:** [3_enrich_chart_data.py](https://github.com/adroguetth/youtube-music-charts-intelligence/blob/main/scripts_deprecated/3_enrich_chart_data/3_enrich_chart_data.py)

> Where the deprecated README and the current code disagree, **the code wins**.

---

## 📑 Table of Contents

- [Description](#-description)
- [Changes since previous version](#-changes-since-previous-version)
- [Key features](#-key-features)
- [Module structure](#-module-structure)
- [Detailed module analysis](#-detailed-module-analysis)
- [Data flow diagram](#-data-flow-diagram)
- [Data model and schemas](#-data-model-and-schemas)
- [Decision tree](#-decision-tree)
- [Idempotency and transactional behavior](#-idempotency-and-transactional-behavior)
- [GitHub Actions workflow analysis](#-github-actions-workflow-analysis)
- [Manual execution](#-manual-execution)
- [Environment variables and secrets](#-environment-variables-and-secrets)
- [Installation and local setup](#-installation-and-local-setup)
- [Running the pipeline](#-running-the-pipeline)
- [Expected output](#-expected-output)
- [Customization and configuration](#-customization-and-configuration)
- [Troubleshooting](#-troubleshooting)
- [Monitoring and maintenance](#-monitoring-and-maintenance)
- [Testing and validation](#-testing-and-validation)
- [FAQ](#-faq)
- [Known limitations and future improvements](#-known-limitations-and-future-improvements)
- [Performance reference](#-performance-reference)
- [License and attribution](#-license-and-attribution)
- [Contribution](#-contribution)

---

## 📋 Description

Script 3 is the **fourth stage** of the YouTube Charts intelligence system. It takes the most recent weekly chart database produced by Script 1, links every song to the canonical catalog produced by Script 2.2, enriches each chart row with YouTube video metadata obtained through a three-layer fallback chain, and writes a fresh weekly enriched SQLite database.

The stage is deliberately **read-mostly and fail-forward**:

- **Read-mostly** — it never writes to the Script 1 chart database or the Script 2.2 catalog. It opens them with ordinary SQLite connections and only issues `SELECT`/`PRAGMA` statements. The only file it creates or replaces is its own `<chart_db_stem>_enriched.db` in `charts_archive/3_enrich-chart-data/`.
- **Fail-forward** — a missing song in the catalog, a missing optional catalog column, a failed metadata layer, or a malformed optional chart column does not stop the run. The row is still emitted with explicit defaults (`Unknown`, `Pop`, `0/0`, `NULL`, or an `error` message). Only missing inputs or an unrecoverable output/enrichment failure stop the pipeline.

### Position in the pipeline

| Stage | Producer | Artifact | Consumed by Script 3? |
| :--- | :--- | :--- | :--- |
| **1** | `scripts/1_download_chart` | `charts_archive/1_download-chart/databases/youtube_charts_YYYY-Www.db` | **Yes** — latest matching week is selected by numeric `(year, week)` order. |
| **2.1** | `scripts/2_1_country_genre` | `artist_countries_genres.db` | Indirectly, through Script 2.2. |
| **2.2** | `scripts/2_2_song_catalog` | `charts_archive/2_2.build-song-catalog/build_song.db` (`artist_track`) | **Yes** — loaded once into an in-memory lookup. |
| **3** | `scripts/3_enrich_chart_data` | `charts_archive/3_enrich-chart-data/<stem>_enriched.db` | This stage. |
| **4** | `scripts/4_report_generator` | Notebooks/charts/reports | Downstream; consumes the enriched tables. |
| **5** | export stage | Published artifacts | Downstream. |

Script 3 never invokes Script 1 or Script 2.2. The operator (or workflow) must ensure both upstream artifacts are present before a run.

### What one run does

1. **Discovers** the latest weekly chart database in `charts_archive/1_download-chart/databases/`.
2. **Loads** the entire `artist_track` catalog from Script 2.2 into memory.
3. **Verifies** that `yt-dlp` is importable, installing it on demand if missing.
4. **Reads** every chart table in the weekly database (`chart_data`, `chart_data_global`, `chart_data_<country>`), deduplicating rows by `Rank` within each table.
5. **Creates** a temporary output database and one `enriched_songs_<suffix>` table per source chart table, with indexes and stale-table cleanup.
6. **Enriches** every song: validates and canonicalizes the YouTube URL, resolves metadata through API → yt-dlp → Selenium with a per-run video-ID cache, resolves catalog attributes, maps the chart and metadata fields into the output schema, and inserts one row.
7. **Publishes** the temporary database atomically over `<stem>_enriched.db`, then reopens the published database to print aggregate summary statistics restricted to the tables created by this run.

### Why three metadata layers?

YouTube video metadata is not reliably available from a single source. Each layer contributes different fields and fails differently:

| Layer | Tool | Fields it can supply | Requirements | Typical failure | Fatal to the run? |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **1** | YouTube Data API v3 (`videos.list`) | Duration, likes, comments, audio language, upload date, region restriction; detector flags | Valid `YOUTUBE_API_KEY`; API quota; network | Missing key, quota exhaustion, HTTP/API error, video removed | No. Error recorded; Layer 2 runs. |
| **2** | yt-dlp with player-client rotation (`android`, `ios`, `android_web`, `web`) | Duration, upload date, title, description, channel; detector flags | `yt-dlp`; network; YouTube reachable | Bot check, client rejected, missing/invalid duration for all clients | No. Error recorded; Layer 3 runs. |
| **3** | Selenium headless Chrome | Duration, channel, upload date, title; detector flags | `selenium`, `webdriver-manager`, Chrome, ChromeDriver, network | Missing browser/driver, timeout, consent dialog not dismissed, DOM change | No. Error recorded; row written with defaults. |

The chain stops at the first layer whose result passes `is_valid_result()`: **empty `error` and positive `Duration (s)`**. Everything else is treated as a failed attempt, including a populated dict with zero duration.

The layers are intentionally **complementary, not equivalent**:

- Only Layer 1 returns `likes`, `comment_count`, `audio_language`, and `region_restricted`.
- Layers 2 and 3 leave those four fields at their zero defaults.
- Layer 2 is the richest keyless layer (title, description, channel, duration, upload date).
- Layer 3 is the slowest and most fragile fallback, but it can still recover duration and channel data from the rendered watch page.
- If `YOUTUBE_API_KEY` is absent or empty, Layer 1 is skipped entirely; the run starts at Layer 2.

Results **and failures** are cached by the canonical 11-character YouTube `video_id` for the lifetime of the Python process. A video that appears in several country charts is fetched once; a URL that fails in every layer is not retried for the remaining charts in the same run.

### What this stage produces

| Item | Location | Format |
| :--- | :--- | :--- |
| **Enriched database** | `charts_archive/3_enrich-chart-data/<chart_db_stem>_enriched.db` | SQLite; one `enriched_songs_<suffix>` table per source chart table |
| **Console report** | stdout / GitHub Actions run log | Text with per-song badges, table counts, and final aggregate summary |
| **Workflow artifact (failure only)** | `enrich-debug-<run_number>` | ZIP upload of logs/package/output paths configured in the workflow; 7-day retention |
| **Workflow commit** | `charts_archive/3_enrich-chart-data/` | Committed and pushed to `main` by the manual workflow when changed |

Examples of output names:

| Source chart DB stem | Output database | Source tables | Output tables |
| :--- | :--- | :--- | :--- |
| `youtube_charts_2026-W48` (legacy) | `youtube_charts_2026-W48_enriched.db` | `chart_data` | `enriched_songs_legacy` |
| `youtube_charts_2026-W52` (multi-country) | `youtube_charts_2026-W52_enriched.db` | `chart_data_global`, `chart_data_gb`, `chart_data_in`, `chart_data_kr`, `chart_data_mx`, `chart_data_us` | `enriched_songs_global`, `enriched_songs_gb`, `enriched_songs_in`, `enriched_songs_kr`, `enriched_songs_mx`, `enriched_songs_us` |
| `youtube_charts_2026-W52` (mixed) | same | `chart_data`, `chart_data_global`, `chart_data_us` | `enriched_songs_legacy`, `enriched_songs_global`, `enriched_songs_us` |

### What this stage does not do

- It does **not** download or scrape YouTube Charts. That is Script 1.
- It does **not** resolve artist country or genre from external sources. That is Script 2.1; Script 3 only reads the resolved catalog from Script 2.2.
- It does **not** modify the source chart database, the song catalog, or `build_song.db` in any way.
- It does **not** call an LLM, OpenAI, Groq, Gemini, or any AI service.
- It does **not** download video/audio streams. yt-dlp is used in metadata-only mode (`skip_download=True`).
- It does **not** iterate over historical weeks. It enriches **only the single latest matching chart database** per run.
- It does **not** preserve every Script 1 chart column. The output schema maps six chart fields (`Rank`, `Artist Names`, `Track Name`, `YouTube URL`, `Periods on Chart`, `Views`) and drops the rest (`Previous Rank`, `Views Raw`, `Growth`, `download_date`, `download_time`, `week_id`, `timestamp`, `is_synthetic`).
- It does **not** enforce a persistent cross-run cache, per-artist breakdown, or retry/backoff policy. It is intended to run in GitHub Actions; local runs are optional and not the primary purpose.
- It does **not** run on a schedule. The GitHub Actions workflow has no `schedule`/`cron` trigger.

### Architecture at a glance

The package is split into four layers with a one-way dependency direction:

| Package | Responsibility | Depends on |
| :--- | :--- | :--- |
| `pipeline/` | CLI orchestration, phase sequencing, dependency check, console badges | `config`, `metadata`, `storage` |
| `metadata/` | URL validation, cache, schema contract, heuristics, redaction, three extractors, lazy Selenium browser | `config`, `utils` |
| `storage/` | Table naming, DDL, input/catalog/output repositories, aggregate summary | `config`, `utils` |
| `utils/` | Generic SQL identifier quoting, video-ID extraction, YouTube URL allowlist/canonicalization | standard library only |

```mermaid
flowchart TD
    CLI["__main__.py"] --> PIPE["pipeline/orchestrator.py"]
    PIPE --> CFG["config.py"]
    PIPE --> PHASES["pipeline/phases/*"]
    PIPE --> RUNTIME["pipeline/runtime.py"]
    PIPE --> META["metadata/orchestrator.py"]
    PIPE --> STORAGE["storage/output_repository.py"]

    PHASES --> STORAGE
    PHASES --> META
    PHASES --> RUNTIME
    PHASES --> CFG

    META --> MCFG["config.py"]
    META --> CACHE["metadata/cache.py"]
    META --> SCHEMA["metadata/schema.py"]
    META --> REDACT["metadata/redaction.py"]
    META --> EXTRACTORS["metadata/extractors/*"]
    META --> UTILS["utils/__init__.py"]

    EXTRACTORS --> DETECTOR["metadata/detector.py"]
    EXTRACTORS --> SELENIUM["metadata/selenium/* (lazy)"]
    EXTRACTORS --> REDACT
    EXTRACTORS --> UTILS

    STORAGE --> SCHEMA_ST["storage/schema.py"]
    STORAGE --> NAMING["storage/naming.py"]
    STORAGE --> SUM["storage/summary.py"]
    STORAGE --> UTILS
    STORAGE --> CFG
```

No storage module imports the metadata package. No metadata module imports a repository. `utils/` imports neither. This keeps the enrichment step testable with stubs: a fake extractor or a fake repository can be swapped in without touching the other layers.

### Design decisions

| Decision | Alternative | Why this one |
| :--- | :--- | :--- |
| **Three-layer fallback** | Single extractor | No single YouTube metadata source is reliable without credentials and quota; API is richest, yt-dlp is keyless, Selenium is a last resort. |
| **Stop at first valid result** | Merge fields from all layers | Avoids spending minutes on browser automation after the API already succeeded; keeps runtime predictable. |
| **Cache failures too** | Cache successes only | A failed video ID often appears in several charts; retrying a known-bad URL in every chart wastes time and quota. |
| **Process-local cache** | SQLite persistent cache | Simplicity and deterministic per-run freshness; persistent caching is a documented future improvement. |
| **Per-source output tables** | One flat `enriched_songs` table | Preserves which chart a song came from, mirrors the multi-country Script 1 layout, and avoids collisions between global/country ranks. |
| **One enriched file per week** | One cumulative enriched database | Mirrors Script 1's weekly databases; easy to inspect, publish, and retain; re-running a week replaces only that week. |
| **Reset output on every run** | Incremental append/upsert | The input is one immutable weekly snapshot; recreating tables guarantees stale rows do not survive. Freshness is enforced twice (drop stale tables during creation and restrict summary to current-run tables). |
| **Temporary DB + `os.replace()`** | Write directly to final file | A failed run never corrupts a previously good enriched database. |
| **Read-only semantics with ordinary connections** | SQLite URI `mode=ro` | The code opens inputs with `sqlite3.connect()` and only executes reads; read-only enforcement is conventional, not a SQLite-level lock. |
| **Catalog snapshot in memory** | Query catalog per song | O(1) resolution per song; the catalog is read once and never mutated. |
| **Explicit defaults for missing catalog data** | Skip row or stop | Keeps every chart row in the output and makes missing join data visible (`Unknown`, `Pop`, `0/0`, `NULL`). |
| **Secret redaction in every error path** | Rely on log scrubbing | Error strings are persisted to SQLite and printed in CI; sanitizing at the source prevents key leakage. |
| **Lazy Selenium imports** | Top-level imports | The pipeline must run without Selenium installed (API/yt-dlp paths); optional packages are installed only when Layer 3 is reached. |
| **Bounded timeouts** | Default blocking calls | pip installs, API HTTP, yt-dlp sockets, and ChromeDriver downloads cannot hang a CI job indefinitely. |
| **Manual-only workflow** | Cron + dispatch | Metadata retrieval can be slow and quota-sensitive; an operator decides when to spend time and API quota. |

### Who this document is for

This document is written for a data engineer or operator who needs to **run, debug, extend, or audit** Script 3. It documents the current code in `scripts/3_enrich_chart_data/`, not the deprecated monolithic script. Every behavioral claim maps to a module in that package; where the workflow shell differs from the Python package (for example, because the workflow predates the per-source table layout), that mismatch is called out explicitly in [GitHub Actions workflow analysis](#-github-actions-workflow-analysis).

---

## 🆕 Changes since Previous Version

This document describes the **new Script 3 package** in `scripts/3_enrich_chart_data/`. The comparison baseline is the deprecated resources published under [`scripts_deprecated/3_enrich_chart_data/`](https://github.com/adroguetth/youtube-music-charts-intelligence/tree/main/scripts_deprecated/3_enrich_chart_data): the [README.md](https://github.com/adroguetth/youtube-music-charts-intelligence/blob/main/scripts_deprecated/3_enrich_chart_data/README.md) and the monolithic [3_enrich_chart_data.py](https://github.com/adroguetth/youtube-music-charts-intelligence/blob/main/scripts_deprecated/3_enrich_chart_data/3_enrich_chart_data.py). Where the deprecated README and the new code differ, **the code wins**.

The current package contains **37 Python files** and **4,361 physical lines**. Every module is below the 300-line limit; the largest is `storage/output_repository.py` at 270 lines, followed by `metadata/detector.py` at 255 and `storage/catalog_repository.py` at 233. The deprecated implementation concentrated discovery, catalog reading, metadata extraction, SQLite writes, and CLI handling in one script, which made failures hard to isolate and metadata layers impossible to test independently.

### Previous → New comparison

| Area | Previous version (`scripts_deprecated/3_enrich_chart_data/`) | New version (`scripts/3_enrich_chart_data/`) |
| :--- | :--- | :--- |
| **Architecture** | Single monolithic script (~1,300 lines) handling discovery, catalog lookup, metadata extraction, SQLite writes, and CLI in one file. | Split into focused packages: `pipeline/` (orchestrator, runtime, six phase modules), `storage/` (schema, naming, utils, summary, three repositories), `metadata/` (orchestrator, cache, schema, detector, redaction, three extractors, five lazy Selenium modules), and `utils/` (URL/SQL helpers). Every module stays under 300 lines. |
| **Package layout** | One file plus helper scripts; no package API. | `scripts/3_enrich_chart_data/` is a namespace package with `__init__.py` (`__version__`, `fetch_video_metadata`), `__main__.py` (CLI), and explicit public `__all__` lists in every package initializer. |
| **Metadata layers** | yt-dlp only, with Selenium bundled in the same file. | Three-layer fallback: YouTube Data API v3 → yt-dlp with client rotation → Selenium headless Chrome. Layer 1 requires `YOUTUBE_API_KEY`; Layers 2 and 3 work without an API key. |
| **API layer** | Absent. | `metadata/extractors/api_extractor.py` calls `videos.list(part="snippet,contentDetails,statistics")`; parses ISO 8601 durations with `isodate`; reads likes, comments, audio language, upload date, region restriction; classifies channel/video/collaboration; wraps `httplib2.Http(timeout=15)` when available. |
| **yt-dlp layer** | Single attempt with default client. | Rotates `android` → `ios` → `android_web` → `web`; treats empty `info`, non-integer duration, or `duration <= 0` as a failed attempt and continues; aggregates per-client errors; `socket_timeout=15`. |
| **Selenium layer** | Imported eagerly. | Lazily loaded: `metadata/selenium/__init__.py` resolves attributes through module `__getattr__`; `browser.py`, `consent.py`, and `parser.py` import Selenium and helpers inside functions. Missing `selenium`/`webdriver-manager` are pip-installed on demand with a 120 s timeout. |
| **ChromeDriver lifecycle** | No explicit singleton or timeout. | `_get_chromedriver_path()` caches one path per process behind a `threading.Lock`; `ChromeDriverManager().install()` runs in a daemon thread bounded by `DRIVER_INSTALL_TIMEOUT=120`; `create_driver()` quits the driver if `set_page_load_timeout(30)` raises. |
| **Consent handling** | Not isolated. | `handle_consent_dialog()` tries three CSS selectors and eight XPath selectors (English/Spanish consent labels) with a 3-second `WebDriverWait`; a missing dialog is not an error. |
| **DOM extraction** | Not isolated. | `extract_metadata_from_page()` waits up to 10 s per element for title, duration, channel, and `meta[itemprop='datePublished']`; missing fields are omitted and logged at debug level. |
| **Cache** | No caching; repeated videos re-fetched. | In-memory `_metadata_cache` keyed by 11-character YouTube `video_id`; both successes and failures are cached per pipeline run. `get_cached()` returns a shallow copy; `set_cached()` stores a copy. `clear_cache()` and `cache_size()` exist for tests. |
| **URL validation** | Loose regex extraction. | `utils.normalize_youtube_url()` accepts only `http`/`https` URLs on allowlisted hosts (`youtube.com`, `www.youtube.com`, `m.youtube.com`, `music.youtube.com`, `youtu.be`, `www.youtu.be`), rejects userinfo/port/credentials, validates the 11-character ID with `[0-9A-Za-z_-]{11}`, and returns `https://www.youtube.com/watch?v=<id>`. Shared `utils.extract_video_id()` is used by cache and API extractor. |
| **Catalog integration** | Basic country/genre lookup with hardcoded defaults. | Full Script 2.2 catalog integration: `id`, `artist_country`, `genre`, `macro_genre`, `genre_scene`, `artists_found`. Natural key `(artist_names, track_name)` loaded once into memory. Legacy catalogs without `genre`/`genre_scene` are handled via `PRAGMA table_info(artist_track)` with `NULL` expressions and safe defaults. |
| **Catalog NULL handling** | Could raise on `None` / non-string values. | `CatalogRepository` coerces every selected value with `_as_text()` / `_as_int_or_none()`; rows with NULL `artist_names` or `track_name` are skipped and counted in a warning. |
| **Output schema** | Flat `enriched_songs` table. | One `enriched_songs_<suffix>` table per source chart table (`chart_data` → `enriched_songs_legacy`; `chart_data_global` → `enriched_songs_global`; `chart_data_<country>` → `enriched_songs_<country>`). 28 columns in fixed order, with `genre` between `artist_country` and `macro_genre`, `genre_scene` between `macro_genre` and `artists_found`, and a declared foreign key to `artist_track(id)`. |
| **Output freshness** | Overwrote or appended to a single table. | `create_all_tables()` drops `enriched_songs_*` tables that are not part of the current run before creating the current tables. Summary aggregation is restricted to tables created in this run. |
| **Output atomicity** | Wrote the final database directly. | Phase 5 opens a hidden temp file (`mkstemp`); `close()` commits and calls `os.replace(temp, final)`; `abort()` rolls back, closes, and deletes the temp file. A failed run preserves the previous final DB. |
| **Transactions** | Auto-commit per row likely. | Phase 6 inserts rows into the temp DB without per-row commit; the single commit happens in `OutputRepository.close()` just before atomic replacement. `insert_batch()` commits explicitly when used. |
| **Secret handling** | API key and errors surfaced raw in logs and DB. | `metadata.redaction.sanitize_error()` replaces explicit secrets (raw, URL-quoted, plus-quoted variants) and credential query parameters (`key`, `api_key`, `apikey`, `access_token`, `token`) with `[REDACTED]` before caching, logging, or persisting. |
| **Timeouts** | No bounded timeouts. | `config.py` defines `PIP_INSTALL_TIMEOUT=120`, `NETWORK_TIMEOUT=15`, `DRIVER_INSTALL_TIMEOUT=120`. All pip installs pass `timeout=PIP_INSTALL_TIMEOUT`; API builds `httplib2.Http(timeout=NETWORK_TIMEOUT)`; yt-dlp sets `socket_timeout=NETWORK_TIMEOUT`; ChromeDriver install is thread-bounded. |
| **Workflow trigger** | Cron trigger `00 15 * * 1` plus `workflow_dispatch`. | Manual execution only (`workflow_dispatch`); the cron block was removed. |
| **Workflow retention** | Not documented with a numeric window. | `RETENTION_WEEKS=78`; cleanup uses `find ... -mtime +$((RETENTION_WEEKS * 7))`, i.e. files older than 546 days by file modification time. |
| **Exit behavior** | Generic success/failure. | `0` on success; `1` on chart discovery error; `1` on enrichment exception (previous output preserved); interactive `n` cancels with `0`; non-interactive stdin and `EOFError` continue automatically without an API key. Other phase exceptions (`load_catalog`, `ensure_ytdlp`, `load_charts`, `prepare_output`, `summarize`) are not caught in `run_pipeline()` and propagate to the caller. |
| **Offline testability** | Coupled to live network and database. | Pure detector and URL helpers are unit-testable; repositories accept path arguments; metadata orchestrator can be tested with monkeypatched extractors; tests use stubs/mocks and SQLite fixtures without live API calls. |

### Genre and genre_scene integration

The current version extends the catalog join and output schema with two fields:

| Field | Position in output | Catalog source | Missing/legacy fallback |
| :--- | :--- | :--- | :--- |
| `genre` | Between `artist_country` and `macro_genre` | `artist_track.genre` | `Unknown` when the song is absent or the legacy catalog lacks the column |
| `genre_scene` | Between `macro_genre` and `artists_found` | `artist_track.genre_scene` | `Unknown` when the song is absent or the legacy catalog lacks the column |

The default tuple returned for an unresolved song is exactly:

```python
(None, "Unknown", "Unknown", "Pop", "Unknown", "0/0")
# (song_id, artist_country, genre, macro_genre, genre_scene, artists_found)
```

The load query probes `PRAGMA table_info(artist_track)` and substitutes `NULL` for missing `genre` or `genre_scene` columns. The row-normalization code then maps those `NULL` values to `Unknown`. Existing Script 2.2 catalogs remain readable without a migration.

### Reliability hardening in this version

The package was audited and hardened before this document was written. The behaviors below are present in the current code and were verified with stubs/mocks and local SQLite fixtures:

| ID | Area | Hardening now present in the code |
| :--- | :--- | :--- |
| **C-01** | Package structure | Legacy duplicate modules (`utils/db_utils.py`, `metadata/api.py`, `metadata/yt_dlp.py`, `metadata/selenium.py`) removed after validation; responsibilities live in the current packages. Every module is below 300 lines. |
| **H-01..H-03** | Output lifecycle | Fresh temp DB per run; current-run tables only; stale-table cleanup guard; summary restricted to allowed current-run tables; atomic temp file + `os.replace()` publication; `abort()` preserves the previous output. |
| **H-04** | Secret redaction | Centralized `sanitize_error()` redacts explicit secrets and credential query parameters. |
| **H-05** | Freshness guarantee #2 | Stale-table drop and allowed-table summary filtering both enforce current-run output. |
| **H-06** | Consent wait | `WebDriverWait(driver, 3)` with the real `until(method, message="")` signature; per-selector exceptions are swallowed and the next selector is tried. |
| **H-07** | Shared video ID | API extractor and orchestrator use `utils.extract_video_id`; orchestrator rejects missing IDs before cache or layer calls. |
| **M-01** | Non-interactive prompt | `GITHUB_ACTIONS=true`, non-TTY stdin, and `EOFError` continue automatically; explicit interactive `n` exits `0`. |
| **M-02** | Chart DB discovery | Full-match regex `^youtube_charts_(\d{4})-W(\d{1,3})\.db$`; regular files only; numeric `(year, week)` sort; selected path revalidated. |
| **M-03** | yt-dlp rotation | Truthy `info` without positive duration is a failed attempt; rotation continues to the next client; per-client errors are logged/aggregated. |
| **M-04** | NULL/non-string coercion | Detector, catalog repository, and enrichment coerce NULL/non-string values before slicing or lookup; rows with NULL catalog keys are skipped. |
| **M-05** | Resource cleanup | `closing()` for cursors; input repository context manager; output `abort()` cleanup; temp file cleanup; `driver.quit()` on post-creation setup failure and in `finally`. |
| **M-06** | Bounded external calls | `PIP_INSTALL_TIMEOUT`, `NETWORK_TIMEOUT`, and `DRIVER_INSTALL_TIMEOUT` bound every install, API HTTP client, yt-dlp socket, and ChromeDriver install. |

### Items checked against the code

- **Implemented:** three-layer fallback chain; in-memory cache keyed by `video_id` (successes and failures); per-source output tables (`chart_data` → `enriched_songs_legacy`, `chart_data_<country>` → `enriched_songs_<country>`); catalog columns `genre` and `genre_scene`; legacy catalog fallback via `PRAGMA table_info`; secret redaction in errors; URL allowlisting and canonicalization; bounded timeouts for pip/network/driver; lazy Selenium; manual-only workflow; idempotent table creation with stale-table cleanup; atomic output promotion via temp file + `os.replace()`; cursor/connection/WebDriver cleanup on failure.
- **Not implemented (documented as limitations):** persistent cross-run metadata cache; per-artist table; real YouTube API calls during verification (stubs/mocks used instead); SQLite `PRAGMA foreign_keys=ON`; workflow final-report SQL updated for per-source tables; workflow artifact log path created by the script; repository test suite.
- **Checked and corrected in this document:** the output schema has **28 columns**, not 31; the source chart connection is not opened with SQLite `mode=ro` (it is a normal connection used read-only); the summary reopen uses a normal connection with `SELECT`-only queries; the package has **37 Python files / 4,361 lines**, not 28 files; the workflow's final report still queries the legacy `enriched_songs` table and therefore reports `N/A` for the current per-source layout.

---

## ✨ Key Features

### Metadata retrieval

- **Three-layer fallback chain** — Layer 1 YouTube Data API v3 (when `YOUTUBE_API_KEY` is non-empty), Layer 2 yt-dlp with `android` / `ios` / `android_web` / `web` client rotation, Layer 3 Selenium headless Chrome as the last resort.
- **Validity gate** — `is_valid_result()` requires `error == ""` and `Duration (s) > 0`. A layer that returns a dict with zero/negative/missing duration is treated as failed and the chain continues. This prevents a partially populated layer from short-circuiting the fallback.
- **In-memory cache** — keyed by the canonical 11-character YouTube `video_id`. Both successful results and final failures are cached for the run, so a video appearing in multiple charts is fetched only once and a known-bad URL is not retried in every table.
- **Defensive cache copies** — `get_cached()` returns a shallow copy and `set_cached()` stores a copy; callers cannot mutate the cached dictionary by accident.
- **Strict URL allowlist** — only `http`/`https` URLs on allowlisted YouTube hosts are accepted. Userinfo (`user:pass@`), explicit ports, non-YouTube hosts, malformed IDs, and non-watch paths are rejected. The output is always a canonical `https://www.youtube.com/watch?v=<id>` URL.
- **Shared video-ID extraction** — `utils.extract_video_id()` is the single implementation used by the cache path and the API extractor. The regex requires exactly 11 ID characters followed by a non-word boundary, so longer IDs are not silently truncated to 11 characters.
- **Per-layer error aggregation** — when all layers fail, each layer's sanitized error is joined with `" | "` into the persisted `error` column. This makes it possible to tell whether the API was skipped/failed, whether every yt-dlp client failed, and whether Selenium also failed.
- **Secret redaction** — API keys and credential query parameters (`key`, `api_key`, `apikey`, `access_token`, `token`) are replaced with `[REDACTED]` before errors are cached, logged, or written to SQLite.
- **Bounded timeouts** — pip installs (`PIP_INSTALL_TIMEOUT=120` s), API network calls (`NETWORK_TIMEOUT=15` s through `httplib2.Http(timeout=...)`), yt-dlp socket operations (`socket_timeout=15` s), and ChromeDriver install (`DRIVER_INSTALL_TIMEOUT=120` s through a daemon thread) are all bounded so no external call can block the pipeline indefinitely.
- **Zero-download metadata** — yt-dlp runs with `skip_download=True` and `quiet=True`; Selenium only loads the watch page. No video or audio stream is downloaded.

### Classification and derived fields

- **Video type flags** — `detect_video_type(title, description)` returns `is_official_video`, `is_lyric_video`, `is_live_performance`, and `is_special_version` from English/Spanish keyword lists. Official/live keywords scan title + description; lyric/special-version keywords scan the title first (plus `"lyric"` in the full text) to reduce false positives. `is_special_version` is computed in metadata but is not persisted in the output schema.
- **Collaboration detection** — `detect_collaboration(title, artists_csv)` checks title patterns (`ft.`, `feat.`, `featuring`, `con`, `with`, `&`, `x`, `×`, parenthesised variants) and counts artists from the chart CSV (`&` and `,` delimiters + 1). If `Artist Names` is empty it falls back to a title-based heuristic. `artist_count` is capped at 10.
- **Channel classification** — `detect_channel_type(channel_title)` maps channel names to `VEVO`, `Topic`, `Label/Studio`, `Artist Channel`, `User Channel`, `General`, or `unknown` (empty input). The checks are ordered and substring-based.
- **Upload season** — `parse_upload_season(publish_date)` maps an ISO `YYYY-MM-DD` prefix to `Q1`–`Q4`; malformed or short dates return `unknown`.
- **Region restriction** — Layer 1 sets `region_restricted=True` when `contentDetails.regionRestriction` has a non-empty `blocked` or `allowed` list. Other layers leave it `False`.

### Catalog integration

- **Snapshot load** — the complete `artist_track` table is read once into a Python dict keyed by `(artist_names, track_name)`; resolution is O(1).
- **Read-only relationship** — the catalog is opened with `sqlite3.connect()` and queried only with `SELECT`/`PRAGMA`; no writes, DDL, or schema changes are performed.
- **Catalog columns** — enriched rows carry `id`, `artist_country`, `genre` (between `artist_country` and `macro_genre`), `macro_genre`, `genre_scene` (between `macro_genre` and `artists_found`), `artists_found`, and catalog `id`.
- **Legacy catalog support** — catalogs without `genre` or `genre_scene` are still readable. `PRAGMA table_info(artist_track)` detects available columns; missing ones are selected as `NULL` and normalized to `Unknown`.
- **Missing-catalog tolerance** — if `build_song.db` does not exist, has no `artist_track` table, or raises a read error, `load()` logs a warning/error and returns an empty lookup. Enrichment continues with `(None, "Unknown", "Unknown", "Pop", "Unknown", "0/0")`.
- **NULL-safe coercion** — `_as_text()` / `_as_int_or_none()` prevent type errors from NULL or non-string SQLite values. Rows with NULL natural-key parts are skipped and counted in a warning.
- **Deterministic defaults** — catalog misses, legacy columns, and missing values all resolve through the same fallback tuple, so downstream SQL can rely on `POP`/`Unknown`/`0/0` instead of NULLs.

### Output persistence and freshness

- **One table per source chart** — mapping is suffix-based: `chart_data` → `enriched_songs_legacy`; `chart_data_global` → `enriched_songs_global`; `chart_data_us` → `enriched_songs_us`; any other `chart_data_<suffix>` → `enriched_songs_<suffix>`.
- **Deterministic discovery order** — chart tables are processed as `chart_data_global` first, legacy `chart_data` second, then country tables alphabetically. This makes logs, cache usage, and insert order predictable.
- **Idempotent table creation** — each enriched table is dropped with `DROP TABLE IF EXISTS` and recreated before rows are inserted; indexes are created immediately after each table.
- **Stale-table cleanup** — existing `enriched_songs_*` tables not present in the current source database are dropped during `create_all_tables()`, so a prior run's extra country tables cannot leak into the new output.
- **Atomic publication** — writes go to a hidden temporary file in the output directory. `close()` commits, closes, and calls `os.replace(temp, final)`. `abort()` rolls back, closes, and unlinks the temp file, leaving any previous final DB untouched.
- **Single commit boundary** — Phase 6 calls `insert_row()` for every song without committing each row; the whole enrichment commits once in `close()` before replacement. A crash or exception during enrichment aborts the temp DB.
- **Declared foreign key** — `id` is declared as `INTEGER UNIQUE` and the table includes `FOREIGN KEY (id) REFERENCES artist_track(id)`. Important: SQLite foreign-key enforcement is **off by default**, and neither the output repository nor the pipeline executes `PRAGMA foreign_keys=ON`. The constraint is documentation-level only in the current implementation.
- **Indexed columns** — four indexes per enriched table: `artist_country`, `macro_genre`, `upload_date`, `error`.
- **Timestamp** — `processed_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP` is excluded from the INSERT column list and filled by SQLite.

### Resilience and operations

- **NULL/non-string coercion** — detector inputs, catalog values, and chart strings are coerced before `.lower()`, slicing, or dictionary lookup. Chart `Track Name` / `Artist Names` values that are `None` or numeric do not crash the enrichment loop.
- **Rank deduplication** — `ChartInputRepository` keeps the first rowid per `Rank` within each source table, then sorts by numeric rank with a tolerant sort key (invalid/NULL ranks last).
- **Input validation** — discovered chart tables must contain `Rank`, `Artist Names`, `Track Name`, and `YouTube URL`; a missing column raises a clear error before any metadata call.
- **Cleanup guarantees** — cursors use `contextlib.closing()`; `ChartInputRepository` closes its connection in `__exit__` even on errors; `OutputRepository.__exit__` commits on success and aborts on exception; the Selenium extractor quits the WebDriver in a `finally` block; `create_driver()` quits the driver if post-creation setup fails.
- **API-key prompt (local runs only)** — without `YOUTUBE_API_KEY` and outside GitHub Actions, `main()` warns that Layers 2 and 3 will be used. On an interactive TTY it asks `Continue anyway? (y/n):`; `n` cancels with exit code `0`. Non-TTY stdin and `EOFError` continue automatically. In GitHub Actions the prompt is skipped entirely.
- **No mutation of inputs** — Script 3 never deletes, updates, or creates tables in the chart DB or the catalog DB. Re-running the same week only replaces the Script 3 output file.
- **No AI or LLM dependency** — the only external services are YouTube Data API, yt-dlp's YouTube requests, and the YouTube watch page loaded by Chrome.
- **Deterministic output format** — the output column order is fixed by `ENRICHED_COLUMNS`; inserts always use `ENRICHED_INSERT_COLUMNS`; table naming and indexes are generated from schema constants.

### Operational visibility

- **Structured console phases** — the orchestrator prints numbered banners for discovery, catalog load, dependency check, chart read, output prepare, enrichment, and summary.
- **Per-song progress** — each row prints `[i/total] <track prefix>... ` followed by a compact badge line with duration, official/lyric/live/collaboration indicators, country, catalog ID, resolved country, and macro-genre.
- **Per-table creation logs** — each output table and each stale table removed is logged.
- **Final summary** — total rows, multi-country count/percentage, distinct countries, distinct genres, unknown country count/percentage, metadata error count/percentage, catalog ID coverage count/percentage, and per-table row counts.
- **Workflow failure artifact** — configured to upload logs, package source, and output DBs on failure (`if: failure()`), with 7-day retention.
- **Sanitized CI warnings** — when `GITHUB_ACTIONS=true`, invalid URLs and fully failed metadata lookups emit warning lines that never contain the API key.

---

## 📁 Module Structure

`scripts/3_enrich_chart_data/` contains **37 Python files** and **4,361 physical lines**. Every module is below the 300-line ceiling.

```text
scripts/3_enrich_chart_data/                      4,361 lines / 37 Python files
├── __init__.py                                     43   package version + fetch_video_metadata export
├── __main__.py                                     40   CLI wrapper: sys.exit(main())
├── config.py                                      129   paths, env flags, timeouts, logger
│
├── pipeline/                                      890
│   ├── __init__.py                                 39   re-exports main, run_pipeline
│   ├── orchestrator.py                            168   run_pipeline() and main() prompt
│   ├── runtime.py                                 100   ensure_ytdlp(), format_status_badges()
│   └── phases/                                    583   one module per pipeline phase
│       ├── __init__.py                             44   phase module re-exports
│       ├── discover.py                             94   Phase 1: locate latest weekly chart DB
│       ├── load_catalog.py                         51   Phase 2: load song catalog
│       ├── load_charts.py                          58   Phase 4: read chart songs per table
│       ├── prepare_output.py                       73   Phase 5: open temp DB, create tables
│       ├── enrich.py                              185   Phase 6: enrichment loop + row builder
│       └── summarize.py                            78   Phase 7: aggregate statistics report
│
├── storage/                                     1,325   SQLite repository and schema layer
│   ├── __init__.py                                106   schema/naming/repository re-exports
│   ├── schema.py                                  194   Column definitions, DDL builders, column map
│   ├── naming.py                                  161   table detection, ordering, suffix mapping
│   ├── utils.py                                    85   rank sort key, input→output mapping
│   ├── summary.py                                 116   aggregate stats across enriched tables
│   ├── input_repository.py                        160   ChartInputRepository (read chart DB)
│   ├── catalog_repository.py                      233   CatalogRepository (load + resolve catalog)
│   └── output_repository.py                       270   OutputRepository (temp DB, tables, rows)
│
├── metadata/                                    1,816   three-layer metadata retrieval
│   ├── __init__.py                                 45   public metadata/cache re-exports
│   ├── orchestrator.py                            189   fetch_video_metadata(): validate → cache → layers
│   ├── cache.py                                    88   process-local video_id cache
│   ├── schema.py                                  111   METADATA_FIELDS, empty_metadata(), validity
│   ├── detector.py                                255   pure classification heuristics
│   ├── redaction.py                                83   sanitize_error(): secrets + query params
│   ├── extractors/                                476
│   │   ├── __init__.py                             45   extractor facades
│   │   ├── api_extractor.py                       156   Layer 1: YouTube Data API v3
│   │   ├── ytdlp_extractor.py                     154   Layer 2: yt-dlp client rotation
│   │   └── selenium_extractor.py                  121   Layer 3: headless Chrome fallback
│   └── selenium/                                  569   lazy Selenium layer
│       ├── __init__.py                             82   module __getattr__ lazy API
│       ├── browser.py                             146   create_driver(), ChromeDriver singleton
│       ├── consent.py                             103   cookie-consent dialog dismissal
│       ├── parser.py                              104   watch-page DOM extraction
│       └── utils.py                               134   user-agent generation, duration parser
│
└── utils/                                         118   dependency-free shared helpers
    └── __init__.py                                118   quote_identifier, extract_video_id,
                                                        normalize_youtube_url
```

### Package dependency rules

The package follows a strict one-way dependency rule:

1. **`utils/`** imports only the standard library (`re`, `urllib.parse`). It must never import project code, to avoid cycles.
2. **`config.py`** imports only the standard library and has no project imports. It is safe to import from every package and is the only place that creates a directory at import time.
3. **`metadata/`** may import `config` and `utils`; it never imports `storage` or `pipeline`. Extractors import `detector`, `schema`, and `redaction`. Selenium submodules are imported lazily.
4. **`storage/`** may import `config` and `utils`; it never imports `metadata` or `pipeline`. `storage.schema` imports `storage.naming`; repositories import `schema`, `naming`, `utils`, and `summary`.
5. **`pipeline/`** is the only layer allowed to import both `metadata` and `storage`. Phase modules coordinate repositories and the metadata orchestrator but own no DDL or extraction logic.
6. **`__init__.py` at the package root** re-exports `fetch_video_metadata` from `metadata`; it does not execute the pipeline. Importing `scripts.3_enrich_chart_data` therefore imports the metadata orchestrator and extractor modules, but no optional third-party package is imported at that time.

### Responsibilities at a glance

| File | Responsibility | Side effects |
| :--- | :--- | :--- |
| `__init__.py` | Package version `1.0.0`; exports `fetch_video_metadata` | None |
| `__main__.py` | CLI entry; delegates to `pipeline.main()` | Returns exit code to shell |
| `config.py` | Paths, env vars, timeouts, shared logger | Creates `OUTPUT_DIR` at import |
| `pipeline/__init__.py` | Re-exports `main`, `run_pipeline` | None |
| `pipeline/orchestrator.py` | Sequences all seven phases; API-key prompt in `main()` | Writes output DB; prints summary |
| `pipeline/runtime.py` | `ensure_ytdlp()` availability check/install; console badge formatting | May `pip install yt-dlp` |
| `pipeline/phases/__init__.py` | Imports all phase modules for the orchestrator | None |
| `pipeline/phases/discover.py` | Locate latest `youtube_charts_YYYY-Www.db` by numeric week | None (directory scan) |
| `pipeline/phases/load_catalog.py` | Load `artist_track` into memory via `CatalogRepository` | None (SELECT only) |
| `pipeline/phases/load_charts.py` | Read all chart songs grouped by table via `ChartInputRepository` | None (SELECT only) |
| `pipeline/phases/prepare_output.py` | Open temp DB; create all enriched tables; return mapping | Creates temp file and tables |
| `pipeline/phases/enrich.py` | For each song: fetch metadata, resolve catalog, build row, insert, print badge | Writes rows to temp DB; sleeps 0.1 s per song |
| `pipeline/phases/summarize.py` | Print totals, percentages, per-table counts | None (SELECT only) |
| `storage/__init__.py` | Re-exports schema constants, naming helpers, repositories | None |
| `storage/schema.py` | Immutable `Column` definitions; required/optional input columns; catalog and enriched schemas; DDL builders; input→output map | None (constants + SQL builders) |
| `storage/naming.py` | Chart/enriched table detection, processing order, suffix mapping, identifier quoting, validation | None (pure functions) |
| `storage/utils.py` | Tolerant rank sort key; input→output dict mapping | None (pure functions) |
| `storage/summary.py` | Aggregate counts across allowed `enriched_songs_*` tables | None (SELECT only) |
| `storage/input_repository.py` | Open chart DB; discover/validate tables; dedup by Rank; return sorted dicts | None (SELECT/PRAGMA only) |
| `storage/catalog_repository.py` | Load `artist_track` into lookup incl. legacy columns; resolve keys with defaults | None (SELECT/PRAGMA only) |
| `storage/output_repository.py` | Temp DB lifecycle; table creation/stale drop; inserts; summary restriction; atomic close/abort | Creates/replaces output DB; writes rows |
| `metadata/__init__.py` | Re-exports `fetch_video_metadata`, cache helpers, `extract_video_id` | None |
| `metadata/orchestrator.py` | URL validation, cache lookup, three-layer fallback, error aggregation, failure caching | May call API / yt-dlp / Selenium |
| `metadata/cache.py` | Process-local `video_id` → metadata dict cache; clear/size helpers | None (in-memory dict) |
| `metadata/schema.py` | Canonical `METADATA_FIELDS`, zero defaults, `is_valid_result()` | None |
| `metadata/detector.py` | Video type, collaboration, channel type, upload season, region restriction heuristics | None (pure functions) |
| `metadata/redaction.py` | Redact explicit secrets and credential query params | None (pure string function) |
| `metadata/extractors/__init__.py` | Re-exports the three layer extractor functions | None |
| `metadata/extractors/api_extractor.py` | Layer 1: YouTube Data API v3 call and mapping | Network call; may `pip install isodate`; imports `googleapiclient` |
| `metadata/extractors/ytdlp_extractor.py` | Layer 2: yt-dlp client rotation and mapping | Network calls; may `pip install yt-dlp` |
| `metadata/extractors/selenium_extractor.py` | Layer 3: driver creation, consent, DOM extraction, classification, cleanup | Browser launch; network call; imports Selenium lazily |
| `metadata/selenium/__init__.py` | Lazy attribute resolution via `__getattr__` | None at import time |
| `metadata/selenium/browser.py` | ChromeDriver path singleton, lazy installs, headless Chrome creation, 30 s page-load timeout | May `pip install selenium`/`webdriver-manager`; downloads ChromeDriver; launches Chrome |
| `metadata/selenium/consent.py` | Dismiss cookie-consent dialogs via CSS/XPath selectors | Clicks buttons in browser |
| `metadata/selenium/parser.py` | Extract title, duration, channel, upload date from watch-page DOM | None (reads DOM) |
| `metadata/selenium/utils.py` | Chrome user-agent detection; duration text parser | May run `google-chrome --version` with 2 s timeout |
| `utils/__init__.py` | SQL identifier quoting; YouTube video-ID extraction; URL allowlist/canonicalization | None (pure functions) |

### Module size guard

Every Python module in the package must stay under 300 lines. The current distribution is:

| Rank | Module | Lines |
| :--- | :--- | :--- |
| 1 | `storage/output_repository.py` | 270 |
| 2 | `metadata/detector.py` | 255 |
| 3 | `storage/catalog_repository.py` | 233 |
| 4 | `storage/schema.py` | 194 |
| 5 | `metadata/orchestrator.py` | 189 |
| 6 | `pipeline/phases/enrich.py` | 185 |
| 7 | `pipeline/orchestrator.py` | 168 |
| 8 | `storage/naming.py` | 161 |
| 9 | `storage/input_repository.py` | 160 |
| 10 | `metadata/extractors/api_extractor.py` | 156 |

When adding logic, prefer extending an existing phase/repository only if it stays under the limit; otherwise add a focused module and re-export its public API from the appropriate package initializer.

---

## 🔍 Detailed Module Analysis

This section walks through every script in the package in execution order, then the storage and metadata layers it calls. Each subsection describes the module's responsibility, public functions/classes, inputs and outputs, error handling, and operational caveats. Code snippets are excerpts from the current files; refer to the source for the full implementation.

### 1. Package Initializer — `__init__.py`

**Purpose:** declare the package version and expose the single public metadata entry point.

```python
__version__ = "1.0.0"

from .metadata import fetch_video_metadata

__all__ = [
    "__version__",
    "fetch_video_metadata",
]
```

| Item | Details |
| :--- | :--- |
| Package version | `1.0.0` (SemVer string) |
| Public API | `fetch_video_metadata` (re-exported from `metadata.orchestrator`) |
| Import side effects | Imports `metadata` package, which imports the orchestrator, cache, extractors, and detector. No pipeline execution; no Selenium, yt-dlp, `googleapiclient`, or `isodate` import at this point. |
| Intended callers | External Python callers and tests that only need `fetch_video_metadata`; `python -m` execution does **not** use this module's `__main__` path (it uses `__main__.py`). |
| Not exported | Repositories, phase functions, detector helpers, schema constants. Import those from their subpackages. |

**Why `__version__` lives here:** it identifies the package as a whole. There is no separate version file; bump this string when releasing behavior changes that downstream consumers should be able to detect.

---

### 2. Entry Point — `__main__.py`

**Purpose:** thin CLI wrapper executed by `python -m scripts.3_enrich_chart_data`.

```python
import sys

from .pipeline import main

if __name__ == "__main__":
    sys.exit(main())
```

| Aspect | Behavior |
| :--- | :--- |
| Invocation | `python -m scripts.3_enrich_chart_data` from the repository root |
| Delegation | Calls `pipeline.main()` and passes its integer return value to `sys.exit()` |
| Return codes | `0` success or interactive cancel; `1` discovery failure or enrichment failure; uncaught phase exceptions produce Python's default non-zero exit with traceback |
| Arguments | None. The script defines no CLI flags, options, or positional arguments. All configuration is path-based or environment-based. |
| Design note | Kept intentionally thin so all orchestration, prompting, and error handling remain testable in `pipeline.orchestrator`. |

**Why not execute the file directly?** `python scripts/3_enrich_chart_data/__main__.py` breaks relative imports (`ImportError: attempted relative import with no known parent package`). The package directory also starts with a digit (`3_enrich_chart_data`), so a normal `import 3_enrich_chart_data` is invalid Python syntax. Use `-m` or `importlib.import_module("scripts.3_enrich_chart_data")`.

---

### 3. Configuration — `config.py`

**Purpose:** single source of truth for filesystem paths, environment-driven flags, timeout constants, and the shared logger.

```python
REPO_ROOT: Path = Path(__file__).parent.parent.parent

INPUT_DB_DIR: Path = REPO_ROOT / "charts_archive" / "1_download-chart" / "databases"

SONG_CATALOG_DB_PATH: Path = (
    REPO_ROOT / "charts_archive" / "2_2.build-song-catalog" / "build_song.db"
)

OUTPUT_DIR: Path = REPO_ROOT / "charts_archive" / "3_enrich-chart-data"

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
```

#### Path resolution

`config.py` lives at `<repo>/scripts/3_enrich_chart_data/config.py`. `Path(__file__).parent` is the package directory; `.parent.parent` is `scripts/`; the third `.parent` is the repository root. Every path is repository-relative, which keeps local runs and GitHub Actions runs aligned regardless of the current shell directory (though the package still needs to be importable, so running from the repository root is recommended).

| Constant | Default value | Used by | Notes |
| :--- | :--- | :--- | :--- |
| `REPO_ROOT` | Repository root | All path constants | Derived from `__file__`; moving the package within the repo changes the resolved paths. |
| `INPUT_DB_DIR` | `charts_archive/1_download-chart/databases` | `phases/discover.py` | Must contain `youtube_charts_YYYY-Www.db` files. |
| `SONG_CATALOG_DB_PATH` | `charts_archive/2_2.build-song-catalog/build_song.db` | `storage/catalog_repository.py` default argument | Default argument is evaluated at import time in the class constructor signature; pass an explicit path to override. |
| `OUTPUT_DIR` | `charts_archive/3_enrich-chart-data` | `output_repository.py`, `prepare_output.py` | Created at config import with `parents=True, exist_ok=True`. |

#### Environment variables

```python
YOUTUBE_API_KEY: str = os.environ.get("YOUTUBE_API_KEY", "")
IN_GITHUB_ACTIONS: bool = os.environ.get("GITHUB_ACTIONS") == "true"
```

| Constant | Source | Semantics | Import-time caveat |
| :--- | :--- | :--- | :--- |
| `YOUTUBE_API_KEY` | `os.environ["YOUTUBE_API_KEY"]` | Empty string disables Layer 1. Non-empty key is passed to the API extractor and to redaction. | Read once when `config` is imported. Exporting/changing the variable after the module is imported does **not** update this constant. In tests, patch `config.YOUTUBE_API_KEY` or reload the module. |
| `IN_GITHUB_ACTIONS` | `os.environ["GITHUB_ACTIONS"]` | `True` only when the value is exactly the lowercase string `"true"`. | Workflow sets `GITHUB_ACTIONS: true`. Other truthy strings (e.g. `"1"`, `"True"`) do not match. |
| `RETENTION_WEEKS` | Workflow `env` only | Not read by Python. Used by the workflow cleanup shell step. | Documented under the workflow section. |

#### Timeout constants

| Constant | Value | Scope | Where enforced |
| :--- | :--- | :--- | :--- |
| `PIP_INSTALL_TIMEOUT` | `120` seconds | Every `subprocess.check_call([..., "-m", "pip", "install", ...])` | `pipeline/runtime.py`, `api_extractor.py`, `ytdlp_extractor.py`, `selenium/browser.py` |
| `NETWORK_TIMEOUT` | `15` seconds | HTTP client for API calls; yt-dlp socket timeout | `api_extractor.py` (`httplib2.Http(timeout=NETWORK_TIMEOUT)`), `ytdlp_extractor.py` (`socket_timeout`) |
| `DRIVER_INSTALL_TIMEOUT` | `120` seconds | ChromeDriver download via `webdriver-manager` | `selenium/browser.py` daemon-thread wrapper |

**Caveat on API HTTP timeout:** `api_extractor.py` tries to import `httplib2` and passes `httplib2.Http(timeout=NETWORK_TIMEOUT)` to `googleapiclient.discovery.build`. If `httplib2` is not importable (for example in a minimal test stub), the code falls back to `build("youtube", "v3", developerKey=api_key)` without an explicit timeout. Production installations of `google-api-python-client` normally bundle `httplib2`, but this fallback is worth knowing when interpreting timeout guarantees.

#### Logger

```python
def _setup_logger() -> logging.Logger:
    log = logging.getLogger("3_enrich_chart_data")
    if not log.handlers:
        log.setLevel(logging.INFO)
        handler = logging.StreamHandler(sys.stdout)
        handler.setFormatter(logging.Formatter('%(message)s'))
        log.addHandler(handler)
        log.propagate = False
    return log

logger: logging.Logger = _setup_logger()
```

| Property | Value |
| :--- | :--- |
| Name | `3_enrich_chart_data` |
| Level | `INFO` |
| Handler | `StreamHandler(sys.stdout)` |
| Format | `%(message)s` only (no timestamp/level prefix), matching Scripts 2.1 and 2.2 |
| Duplicate guard | Handlers are added only if `log.handlers` is empty; reloading the module does not duplicate output |
| Propagation | Disabled (`propagate = False`) so messages do not also go to the root logger |
| Per-song progress | Printed with `print(..., end="", flush=True)` in `phases/enrich.py`, not through the logger |

#### Public API

`__all__` exports all path constants, environment flags, timeout constants, and `logger`. Downstream modules should import from `..config` / `...config` rather than recalculating paths.

---

### 4. Pipeline Package — `pipeline/`

#### `pipeline/__init__.py`

A thin facade that re-exports:

```python
from .orchestrator import main, run_pipeline

__all__ = ["main", "run_pipeline"]
```

Callers can import from `scripts.3_enrich_chart_data.pipeline` without knowing the orchestrator module path.

#### `pipeline/orchestrator.py`

**Purpose:** sequence the seven phases, handle the local API-key warning/prompt, and translate enrichment failures into an exit code. It intentionally contains no SQL, no metadata extraction logic, and no detector heuristics.

##### `run_pipeline()` — control flow

```python
def run_pipeline() -> int:
    # Banner
    logger.info("\n" + "=" * 70)
    logger.info("🎵 CHART ENRICHMENT PIPELINE (API → yt-dlp → Selenium)")
    logger.info("   METADATA EXTRACTION + CATALOG INTEGRATION")
    logger.info(f"📅 {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    logger.info("=" * 70)

    # Phase 1: discovery (caught -> return 1)
    try:
        chart_db_path = discover.find_latest_chart_db()
    except Exception as e:
        logger.error(f"   ❌ {e}")
        return 1

    catalog_lookup = load_catalog.load_song_catalog()
    ensure_ytdlp()
    songs_by_table = load_charts.load_chart_songs(chart_db_path)

    chart_tables = list(songs_by_table.keys())
    output_repo, output_db_path, table_mapping = prepare_output.prepare_output_database(
        chart_db_path, chart_tables
    )

    try:
        enrich.enrich_songs(songs_by_table, catalog_lookup, output_repo, table_mapping)
        output_repo.close()
        output_repo = None
    except Exception as exc:
        logger.error(f"   ❌ Enrichment failed; previous output preserved: {exc}")
        return 1
    finally:
        if output_repo is not None:
            output_repo.abort()

    from ..storage.output_repository import OutputRepository
    stats_repo = OutputRepository()
    try:
        stats_repo.open_existing(chart_db_path.stem)
        summarize.print_summary(
            stats_repo, output_db_path, allowed_tables=set(table_mapping.values())
        )
    finally:
        stats_repo.close()

    return 0
```

| Phase | Function | Failure behavior | Return/state after phase |
| :--- | :--- | :--- | :--- |
| **1** | `discover.find_latest_chart_db()` | Exception caught, message logged, `return 1` | `chart_db_path: Path` |
| **2** | `load_catalog.load_song_catalog()` | Missing catalog returns `{}`; unexpected exception propagates out of `run_pipeline()` | `catalog_lookup: dict` |
| **3** | `runtime.ensure_ytdlp()` | pip failure/timeout propagates out of `run_pipeline()` | `yt-dlp` importable |
| **4** | `load_charts.load_chart_songs(chart_db_path)` | Missing tables/columns or SQLite error propagates | `songs_by_table: dict[table, list[row]]` |
| **5** | `prepare_output.prepare_output_database(...)` | On `create_all_tables()` failure, aborts temp repo and re-raises; exception propagates | opened `OutputRepository`, output path, mapping |
| **6** | `enrich.enrich_songs(...)` then `output_repo.close()` | Any exception is caught, logged as `Enrichment failed; previous output preserved`, temp repo aborted in `finally`, `return 1` | Final DB atomically published on success |
| **7** | `OutputRepository.open_existing` + `summarize.print_summary` | Any exception propagates; `finally` closes stats repo | Summary printed; `return 0` |

**Failure semantics worth noting:**

- Only Phase 1 and Phase 6 are wrapped in `try/except` inside `run_pipeline()`. A failure in catalog load, yt-dlp installation, chart reading, output preparation, or summary reporting raises out of `run_pipeline()`. When invoked through `__main__.py`, Python prints the traceback and exits non-zero (typically `1`). Programmatic callers must catch these exceptions themselves.
- Phase 5's `prepare_output_database()` aborts the temp repository before re-raising, so a table-creation failure still leaves any previous final DB untouched.
- On Phase 6 success, `close()` publishes the database and returns; the local `output_repo` variable is set to `None` so the `finally` block does not abort an already closed repository.
- On Phase 6 failure, `finally` calls `abort()` only if `output_repo` is still not `None`. The previous `<stem>_enriched.db` is preserved.
- Phase 7 creates a **new** `OutputRepository` and calls `open_existing(chart_db_path.stem)`, which opens the published file with a normal SQLite connection. Only `SELECT`/`sqlite_master` queries run. `allowed_tables=set(table_mapping.values())` restricts the summary to tables created in this run.

**`main()` — API-key prompt logic:**

```python
def main() -> int:
    if not IN_GITHUB_ACTIONS and not YOUTUBE_API_KEY:
        logger.warning("\n⚠️  YOUTUBE_API_KEY environment variable is not set.")
        logger.warning("   Metadata will be fetched via yt-dlp and Selenium (slower).")
        stdin = sys.stdin
        interactive = bool(
            stdin is not None
            and hasattr(stdin, "isatty")
            and stdin.isatty()
        )
        if not interactive:
            logger.warning("   Non-interactive input detected; continuing automatically.")
        else:
            try:
                answer = input("Continue anyway? (y/n): ").strip().lower()
            except EOFError:
                logger.warning("   No input received; continuing automatically.")
                answer = "y"
            if answer not in ["y", "yes"]:
                logger.info("Process cancelled.")
                return 0

    return run_pipeline()
```

| Condition | Prompt behavior | Exit behavior |
| :--- | :--- | :--- |
| `YOUTUBE_API_KEY` set | No prompt | Runs pipeline |
| `GITHUB_ACTIONS=true`, no key | No warning, no prompt | Runs pipeline without Layer 1 |
| No key, non-TTY stdin (pipe, cron, redirected) | Warning + automatic continuation | Runs pipeline |
| No key, TTY, answer `y` or `yes` (case-insensitive, whitespace-trimmed) | Accepted | Runs pipeline |
| No key, TTY, any other answer (including empty) | Logs `Process cancelled.` | Returns `0` without touching output |
| No key, TTY, Ctrl-D / `EOFError` | Logs automatic continuation | Runs pipeline |

**Why cancel returns `0`:** cancelling is an operator choice, not a pipeline failure. CI and schedulers will not treat an intentional local cancel as a crash. If you script Script 3 and want a non-zero signal when no key is present, avoid relying on this prompt; set `YOUTUBE_API_KEY` or call `run_pipeline()` directly (which never prompts).

#### `pipeline/runtime.py`

**Purpose:** runtime helpers shared by phases: on-demand yt-dlp installation and compact console status badges.

##### `ensure_ytdlp()`

```python
def ensure_ytdlp() -> None:
    try:
        import yt_dlp  # noqa: F401
        logger.info("   ✅ yt-dlp available")
    except ImportError:
        logger.info("   📦 Installing yt-dlp...")
        subprocess.check_call(
            [sys.executable, "-m", "pip", "install", "yt-dlp"],
            timeout=PIP_INSTALL_TIMEOUT,
        )
        logger.info("   ✅ yt-dlp installed")
```

- Runs in Phase 3, before any chart is read.
- Uses the **active interpreter** (`sys.executable -m pip`) so installation lands in the same environment that will import `yt_dlp`.
- `timeout=PIP_INSTALL_TIMEOUT` bounds the subprocess. On timeout, `subprocess.TimeoutExpired` propagates out of `run_pipeline()`.
- `yt_dlp` is imported again inside `ytdlp_extractor.py` and installed there too if somehow missing. `ensure_ytdlp()` is an early check, not the only guard.
- Requirements pin `yt-dlp` without a version; production/CI should preinstall it via `requirements.txt` to avoid network variance during the run.

##### `format_status_badges(metadata, artist_country, song_id)`

Builds the compact suffix printed after each song's progress prefix:

| Metadata condition | Badge appended |
| :--- | :--- |
| `Duration (s) > 0` | `⏱️<duration (m:s)>` |
| `is_official_video` | `📀` |
| `is_lyric_video` | `📝` |
| `is_live_performance` | `🎤` |
| `is_collaboration` | `👥<artist_count>` |
| `artist_country` not in `["Unknown", "Multi-country"]` | `🌍<first 2 chars>` |
| `artist_country == "Multi-country"` | `🌐` |
| `song_id is not None` | `🆔<song_id>` |

When at least one badge exists, the return string is:

```python
f"({' '.join(badges)}) → {artist_country[:15]}, {metadata.get('_macro_genre', 'N/A')[:15]}"
```

When no badge exists (for example a failed lookup with default country and no duration/flags/id), it returns:

```python
f"({metadata['error'][:20] if metadata['error'] else 'No data'})"
```

Notes:

- The function expects the metadata dict to contain all canonical keys. `phases/enrich.py` passes a merged dict with `_macro_genre` added for display only; `_macro_genre` is not persisted.
- Slicing assumes string values; the metadata factory guarantees strings, and errors are sanitized strings.
- `artist_country[:2]` gives a two-character country hint (e.g. `CL`, `US`); it is a display abbreviation, not an ISO-code conversion.

#### `pipeline/phases/__init__.py`

Imports and re-exports the six phase modules (`discover`, `load_catalog`, `load_charts`, `prepare_output`, `enrich`, `summarize`) so the orchestrator can reference them by name. Each phase owns one stage; there is no hidden registry or dynamic dispatch.

#### Phase 1 — `pipeline/phases/discover.py`

```python
_CHART_DB_PATTERN = re.compile(r"^youtube_charts_(\d{4})-W(\d{1,3})\.db$")

def _chart_db_sort_key(name: str) -> Optional[Tuple[int, int]]:
    match = _CHART_DB_PATTERN.fullmatch(name)
    if not match:
        return None
    return int(match.group(1)), int(match.group(2))
```

| Step | Behavior |
| :--- | :--- |
| Directory check | If `INPUT_DB_DIR` does not exist, raises `FileNotFoundError("Input directory not found: ...")`. |
| Candidate scan | `INPUT_DB_DIR.glob("*.db")` — only `.db` files in the top level of the database directory. |
| Name filter | Full-match regex requires four-digit year, literal `-W`, one-to-three-digit week, and `.db`. Files such as backups, `build_song.db`, `youtube_charts_2026-W52_enriched.db`, or `youtube_charts_2026-W52.db.bak` are ignored. |
| File-type filter | `path.is_file()` excludes directories that happen to end in `.db`. |
| Sort | Descending by numeric tuple `(year, week)`. `2026-W9` and `2026-W09` both parse to `(2026, 9)`; `W100` parses to `100` and sorts after `W99`. |
| Empty result | Raises `FileNotFoundError("No chart database matching youtube_charts_YYYY-Www.db found in ...")`. |
| Revalidation | After selection, checks `latest.is_file()` again; if it disappeared, raises `FileNotFoundError("Selected chart database is no longer available: ...")`. |
| Return | `Path` to the selected database, after logging `✅ Found: <name>`. |

**Edge cases:** week `W0` is technically accepted by `\d{1,3}`; there is no calendar validation that the week exists in that year. Future-dated filenames would win if present. The regex does not accept lowercase `w` or extra suffixes. Ties in `(year, week)` (e.g. `W9` and `W09`) fall back to Python's stable sort order over the glob iteration, which is filesystem-dependent.

#### Phase 2 — `pipeline/phases/load_catalog.py`

```python
def load_song_catalog() -> dict:
    logger.info("\n2. 📀 LOADING SONG CATALOG...")
    repo = CatalogRepository()
    catalog_lookup = repo.load()
    return catalog_lookup
```

- Delegates entirely to `CatalogRepository.load()` (see storage analysis below).
- Logs the phase banner before any catalog access.
- If the catalog file is missing or unreadable, `load()` returns `{}` with warning/error logs; this phase does not raise for a missing catalog.
- The repository object is discarded after `load()`; the returned dictionary is the only state passed forward.
- `CatalogRepository()` uses the default `SONG_CATALOG_DB_PATH` captured at import time in the constructor default. Tests that need a different catalog pass the path directly to `CatalogRepository(path)`; they do not call `load_song_catalog()` unless they patch the class/default.

#### Phase 4 — `pipeline/phases/load_charts.py`

```python
def load_chart_songs(chart_db_path: Path) -> Dict[str, List[dict]]:
    logger.info(f"\n4. 📖 READING CHART DATA FROM {chart_db_path.name}...")
    with ChartInputRepository(chart_db_path) as repo:
        songs_by_table = repo.load_all()
    total_songs = sum(len(s) for s in songs_by_table.values())
    logger.info(f"   ✅ {total_songs} songs loaded across {len(songs_by_table)} table(s)")
    return songs_by_table
```

- Uses `ChartInputRepository` as a context manager; `__exit__` closes the connection whether `load_all()` succeeds or raises.
- Returns a dictionary keyed by source table name in the deterministic processing order (`chart_data_global`, `chart_data`, then countries alphabetically).
- Each value is a list of plain `dict` rows (converted from `sqlite3.Row`) sorted by rank.
- Logs the number of loaded songs and tables.
- No writes or schema changes occur here.

#### Phase 5 — `pipeline/phases/prepare_output.py`

```python
def prepare_output_database(chart_db_path: Path, chart_tables: List[str]):
    logger.info("\n5. 🗃️  PREPARING OUTPUT DATABASE...")
    output_repo = OutputRepository(OUTPUT_DIR)
    output_db_path = output_repo.open(chart_db_path.stem)
    try:
        table_mapping = output_repo.create_all_tables(chart_tables)
    except Exception:
        output_repo.abort()
        raise
    logger.info(f"   ✅ Output path: {output_db_path}")
    return output_repo, output_db_path, table_mapping
```

| Step | Detail |
| :--- | :--- |
| Repository creation | `OutputRepository(OUTPUT_DIR)` ensures the output directory exists in `__init__`. |
| Temp DB open | `open(chart_db_path.stem)` computes final path `<OUTPUT_DIR>/<stem>_enriched.db` and creates a hidden temp file with prefix `.<stem>_enriched.` and suffix `.tmp` in the same directory. |
| Table creation | `create_all_tables(chart_tables)` drops stale enriched tables, then drops/recreates each current table and its indexes. |
| Failure handling | Any exception during table creation calls `output_repo.abort()` (rollback, close, delete temp) and re-raises to `run_pipeline()`. The caller never receives a half-prepared repository. |
| Ownership | The caller owns the returned repository and must call `close()` (publish) or `abort()` (discard). The orchestrator does this in its Phase 6 `try/finally`. |

**Naming subtlety:** `chart_db_path.stem` for `youtube_charts_2026-W52.db` is `youtube_charts_2026-W52`, so the final DB is `youtube_charts_2026-W52_enriched.db`. The temp file is hidden but remains in `OUTPUT_DIR` until `close()`/`abort()` removes or replaces it.

#### Phase 6 — `pipeline/phases/enrich.py`

**Purpose:** the hot loop. For every chart row in every table, fetch metadata, resolve catalog data, build the output dict, insert it, print a badge, and sleep briefly.

##### Helper `_as_text(value)`

```python
def _as_text(value) -> str:
    if value is None:
        return ""
    if isinstance(value, str):
        return value
    return str(value)
```

Used for `Track Name` and `Artist Names` before slicing, progress display, and catalog resolution. This prevents `TypeError` from `None[:30]` or non-string SQLite values.

##### `enrich_songs(songs_by_table, catalog_lookup, output_repo, table_mapping)`

```python
total_songs = sum(len(s) for s in songs_by_table.values())
catalog_repo = CatalogRepository()

logger.info(f"\n6. 🎬 ENRICHING {total_songs} SONGS...")
logger.info("   ⏱️  This may take several minutes depending on the retrieval layer used...")

global_index = 0

for src_table, songs in songs_by_table.items():
    out_table = table_mapping[src_table]
    logger.info(f"\n   📊 Processing {src_table} → {out_table} ({len(songs)} songs)")

    for song in songs:
        global_index += 1
        url = song.get("YouTube URL")
        track_name = _as_text(song.get("Track Name"))
        track = track_name[:30]
        artists_csv = _as_text(song.get("Artist Names"))

        print(f"   [{global_index:2d}/{total_songs}] {track:30}... ", end="", flush=True)

        metadata = fetch_video_metadata(url, artists_csv, YOUTUBE_API_KEY)
        (song_id, artist_country, genre, macro_genre, genre_scene, artists_found) = (
            catalog_repo.resolve(catalog_lookup, artists_csv, track_name)
        )
        row = _build_output_row(
            song, metadata, song_id, artist_country, genre, macro_genre,
            genre_scene, artists_found,
        )
        output_repo.insert_row(out_table, row)

        metadata_for_display = {**metadata, "_macro_genre": macro_genre}
        print(format_status_badges(metadata_for_display, artist_country, song_id))

        time.sleep(0.1)

return total_songs
```

| Aspect | Detail |
| :--- | :--- |
| Iteration order | Outer loop follows the insertion order of `songs_by_table` from `load_all()`: global table first, legacy second, countries alphabetically. Inner loop follows rank order per table. |
| Progress index | `global_index` runs `1..total_songs` across all tables; each table also logs its own count. |
| Track display | `_as_text()` then first 30 characters. The format width is 30, so shorter names are padded to align the suffix. |
| URL handling | Passed as-is from the row; `fetch_video_metadata` validates and normalizes it. |
| Catalog resolution | `CatalogRepository.resolve()` is called for every row, including rows with empty `artists_csv`/`track_name`. Such rows miss the lookup and receive defaults. |
| Insert | `output_repo.insert_row(out_table, row)` uses parameterized SQL. No commit is issued per row. |
| Display | `metadata_for_display` adds `_macro_genre` for badge output only. It is not in the output schema. |
| Throttle | `time.sleep(0.1)` after every song, including Layer 1 API hits. This is a fixed 100 ms delay, not conditional on the layer used; the code comment says it targets non-API paths, but the sleep is unconditional. |
| Error propagation | Any exception from metadata retrieval (unexpected, since orchestrator catches layer exceptions), catalog resolution, row building, insert, or badge formatting propagates to `run_pipeline()`, which aborts the temp DB and returns `1`. |
| Return | Total number of songs processed (equal to `total_songs`). The orchestrator ignores the return value. |
| Metadata cache | `fetch_video_metadata` handles cache lookup/store internally; `enrich.py` does not touch the cache. |

**Performance note:** each song performs a metadata lookup plus a catalog dictionary lookup. The first occurrence of a video can take seconds (API/yt-dlp/browser); subsequent occurrences in other charts are O(1) cache hits plus the 0.1 s sleep. For 600 rows with 500 distinct videos, most rows are cache hits only if the same videos appear across country charts.

##### `_build_output_row(...)`

```python
row = map_input_to_output_columns(song)

row.update({
    "id": song_id,
    "duration_s": metadata["Duration (s)"],
    "duration_ms": metadata["duration (m:s)"],
    "upload_date": metadata["upload_date"],
    "likes": metadata["likes"],
    "comment_count": metadata["comment_count"],
    "audio_language": metadata["audio_language"],
    "is_official_video": metadata["is_official_video"],
    "is_lyric_video": metadata["is_lyric_video"],
    "is_live_performance": metadata["is_live_performance"],
    "upload_season": metadata["upload_season"],
    "channel_type": metadata["channel_type"],
    "is_collaboration": metadata["is_collaboration"],
    "artist_count": metadata["artist_count"],
    "region_restricted": metadata["region_restricted"],
    "artist_country": artist_country,
    "genre": genre,
    "macro_genre": macro_genre,
    "genre_scene": genre_scene,
    "artists_found": artists_found,
    "error": sanitize_error(
        metadata["error"], (YOUTUBE_API_KEY,) if YOUTUBE_API_KEY else ()
    ),
})
```

Mapping details:

| Output key | Source |
| :--- | :--- |
| `rank` | Chart `Rank` via `INPUT_TO_OUTPUT_COLUMN_MAP` (missing → `None`) |
| `artist_names` | Chart `Artist Names` |
| `track_name` | Chart `Track Name` |
| `youtube_url` | Chart `YouTube URL` |
| `periods_on_chart` | Chart `Periods on Chart` (optional; missing → `None`) |
| `views` | Chart `Views` (optional; missing → `None`) |
| `id` | Catalog `id` or `None` |
| `duration_s` | Metadata `Duration (s)` (int; 0 on failure) |
| `duration_ms` | Metadata `duration (m:s)` (string like `3:47`; historical name) |
| `upload_date` | Metadata `upload_date` (YYYY-MM-DD or `""`) |
| `likes`, `comment_count` | Metadata (Layer 1 only; 0 otherwise) |
| `audio_language` | Metadata two-letter uppercase code or `""` |
| `is_official_video`, `is_lyric_video`, `is_live_performance` | Detector booleans |
| `upload_season` | `Q1`–`Q4` or `unknown` |
| `channel_type` | Detector category |
| `is_collaboration`, `artist_count` | Collaboration detector |
| `region_restricted` | Layer 1 only; `False` otherwise |
| `artist_country`, `genre`, `macro_genre`, `genre_scene`, `artists_found` | Catalog resolution |
| `error` | Sanitized metadata error (final safety net with API key secret) |
| `processed_at` | Not set here; SQLite default `CURRENT_TIMESTAMP` |

**Key detail:** `is_special_version` is produced by `detect_video_type()` but is **not** in `ENRICHED_COLUMNS`, so it is dropped at persistence. Likewise, output rows do not include `Previous Rank`, `Views Raw`, `Growth`, `download_date`, `download_time`, `week_id`, `timestamp`, or `is_synthetic`.

#### Phase 7 — `pipeline/phases/summarize.py`

```python
def print_summary(output_repo, output_db_path, allowed_tables=None):
    logger.info("\n7. 📊 FINAL SUMMARY:")

    stats = output_repo.get_summary_stats(allowed_tables=allowed_tables)
    total = stats["total"]

    def _pct(count: int) -> str:
        return f"{(count / total * 100) if total else 0.0:.1f}%"
    ...
```

| Metric | Source in `fetch_summary_stats` | Display |
| :--- | :--- | :--- |
| Total songs | Sum of `COUNT(*)` over allowed tables | integer |
| Multi-country collabs | `artist_country = 'Multi-country'` | count and 1-decimal percent |
| Distinct countries | `COUNT(DISTINCT artist_country)` excluding `Unknown` and `Multi-country` | integer |
| Distinct genres | `COUNT(DISTINCT macro_genre)` excluding `Multi-genre` and NULL | integer |
| Unknown country | `artist_country = 'Unknown'` | count and percent |
| Metadata errors | `error != ''` | count and percent |
| Catalog ID | `id IS NOT NULL` | count and percent |
| Per-table rows | One `COUNT(*)` per allowed table, in discovery order | lines `table: N songs` |

The function divides safely through `_pct()`; when `total == 0`, every percentage is `0.0%`. After the stats it prints the closing banner:

```text
======================================================================
✅ ENRICHMENT PIPELINE COMPLETED SUCCESSFULLY
======================================================================
```

**Empty-output nuance:** if there are zero rows (for example every chart table was empty), `print_summary` still prints `0` and `0.0%` and the success banner. The pipeline does not fail just because no songs were enriched. The workflow's downstream `Verify results` step lists the database file, and its final report handles missing or legacy tables separately.

---

### 5. Storage Layer — `storage/`

The storage package owns every SQLite operation. It is split into pure definition modules (`schema.py`, `naming.py`, `utils.py`, `summary.py`) and three stateful repositories (`input_repository.py`, `catalog_repository.py`, `output_repository.py`).

#### `storage/__init__.py`

Re-exports the public storage API:

| Group | Exports |
| :--- | :--- |
| Schema constants | `CHART_REQUIRED_COLUMNS`, `CATALOG_TABLE`, `CATALOG_LOOKUP_KEY`, `CATALOG_LOOKUP_VALUE`, `ENRICHED_INSERT_COLUMNS`, `INPUT_TO_OUTPUT_COLUMN_MAP` |
| DDL builders | `build_create_table_sql`, `build_create_indexes_sql`, `build_drop_table_sql` |
| Naming | `CHART_TABLE_PREFIX`, `LEGACY_CHART_TABLE`, `GLOBAL_CHART_TABLE`, `ENRICHED_TABLE_PREFIX`, `is_chart_table`, `is_enriched_table`, `chart_table_sort_key`, `get_chart_tables`, `chart_table_to_suffix`, `suffix_to_enriched_table`, `chart_table_to_enriched_table`, `enriched_table_to_suffix`, `validate_chart_table_name` |
| Repositories | `ChartInputRepository`, `CatalogRepository`, `OutputRepository` |

The package initializer imports the repository modules, which import `sqlite3`, `pathlib`, etc., but no network or browser library. Importing `storage` is cheap and safe.

#### `storage/schema.py`

**Purpose:** single source of truth for chart validation sets, catalog field lists, and enriched table DDL.

##### `Column` dataclass

```python
@dataclass(frozen=True)
class Column:
    """Immutable column specification: name, SQL type, optional constraints."""
    name: str
    type: str
    constraints: str = ""
```

Frozen so schema constants cannot be mutated accidentally after import.

##### Input chart validation sets

```python
CHART_REQUIRED_COLUMNS = frozenset({
    "Rank",
    "Artist Names",
    "Track Name",
    "YouTube URL",
})

CHART_OPTIONAL_COLUMNS = frozenset({
    "Previous Rank",
    "Periods on Chart",
    "Views",
    "Views Raw",
    "Growth",
    "download_date",
    "download_time",
    "week_id",
    "timestamp",
    "is_synthetic",
})
```

- `ChartInputRepository.load_all()` intersects each discovered table's actual columns with `CHART_REQUIRED_COLUMNS`. Any missing required column raises `Exception(f"Missing columns in {table_name}: {missing}")`.
- `CHART_OPTIONAL_COLUMNS` documents the expected Script 1 column family, but is **not** used to validate or project columns. `SELECT *` returns whatever the table has; `map_input_to_output_columns` reads only six known keys with `.get()`, so absent optional columns become `None`.
- This means extra columns in a source table are loaded into raw row dicts and then ignored at output-mapping time.

##### Catalog schema constants

```python
CATALOG_TABLE = "artist_track"

CATALOG_COLUMNS = (
    Column("artist_names", "TEXT"),
    Column("track_name", "TEXT"),
    Column("id", "INTEGER"),
    Column("artist_country", "TEXT"),
    Column("genre", "TEXT"),
    Column("macro_genre", "TEXT"),
    Column("genre_scene", "TEXT"),
    Column("artists_found", "TEXT"),
)

CATALOG_LOOKUP_KEY = ("artist_names", "track_name")
CATALOG_LOOKUP_VALUE = (
    "id",
    "artist_country",
    "genre",
    "macro_genre",
    "genre_scene",
    "artists_found",
)
```

`CATALOG_COLUMNS` and the lookup tuples document the contract. `CatalogRepository.load()` does not iterate `CATALOG_COLUMNS`; it probes `PRAGMA table_info(artist_track)` and builds an explicit `SELECT` so legacy catalogs without `genre`/`genre_scene` still work. `id` is not listed as a primary key in this constant even though Script 2.2 defines it as the integer primary key; the catalog is only read here.

##### Enriched schema — 28 columns

`ENRICHED_COLUMNS` is the authoritative order for `CREATE TABLE` and `ENRICHED_INSERT_COLUMNS`:

| # | Column | SQL type | Constraint | Populated from |
| :-: | :--- | :--- | :--- | :--- |
| 1 | `rank` | `INTEGER` | — | Chart `Rank` |
| 2 | `id` | `INTEGER` | `UNIQUE` | Catalog `id` (may be `NULL`) |
| 3 | `artist_names` | `TEXT` | — | Chart `Artist Names` |
| 4 | `track_name` | `TEXT` | — | Chart `Track Name` |
| 5 | `periods_on_chart` | `INTEGER` | — | Chart `Periods on Chart` |
| 6 | `views` | `INTEGER` | — | Chart `Views` |
| 7 | `youtube_url` | `TEXT` | — | Chart `YouTube URL` |
| 8 | `duration_s` | `INTEGER` | — | Metadata `Duration (s)` |
| 9 | `duration_ms` | `TEXT` | — | Metadata `duration (m:s)` (e.g. `3:47`) |
| 10 | `upload_date` | `TEXT` | — | Metadata `upload_date` |
| 11 | `likes` | `INTEGER` | — | Metadata `likes` (Layer 1 only) |
| 12 | `comment_count` | `INTEGER` | — | Metadata `comment_count` (Layer 1 only) |
| 13 | `audio_language` | `TEXT` | — | Metadata `audio_language` (Layer 1 only) |
| 14 | `is_official_video` | `BOOLEAN` | — | Detector |
| 15 | `is_lyric_video` | `BOOLEAN` | — | Detector |
| 16 | `is_live_performance` | `BOOLEAN` | — | Detector |
| 17 | `upload_season` | `TEXT` | — | Detector (`Q1`–`Q4`/`unknown`) |
| 18 | `channel_type` | `TEXT` | — | Detector |
| 19 | `is_collaboration` | `BOOLEAN` | — | Detector |
| 20 | `artist_count` | `INTEGER` | — | Detector (capped at 10) |
| 21 | `region_restricted` | `BOOLEAN` | — | Layer 1 only |
| 22 | `artist_country` | `TEXT` | — | Catalog |
| 23 | `genre` | `TEXT` | — | Catalog |
| 24 | `macro_genre` | `TEXT` | — | Catalog |
| 25 | `genre_scene` | `TEXT` | — | Catalog |
| 26 | `artists_found` | `TEXT` | — | Catalog |
| 27 | `error` | `TEXT` | — | Sanitized metadata error |
| 28 | `processed_at` | `TIMESTAMP` | `DEFAULT CURRENT_TIMESTAMP` | SQLite default |

The count is **28**, not 31. The `genre` position (23) is directly after `artist_country` (22) and before `macro_genre` (24); `genre_scene` (25) is directly after `macro_genre` and before `artists_found` (26).

Additional constants:

```python
ENRICHED_INDEXES = (
    "artist_country",
    "macro_genre",
    "upload_date",
    "error",
)

ENRICHED_FK = "FOREIGN KEY (id) REFERENCES artist_track(id)"
```

- SQLite maps `BOOLEAN` to numeric affinity; inserted Python `bool` values are stored as `0`/`1`.
- SQLite does not enforce declared types strictly; strings can be stored in INTEGER columns if a malformed row supplies one.
- `id UNIQUE` allows multiple `NULL` values in SQLite (NULLs are distinct for UNIQUE). Many catalog misses can coexist in one table.
- The foreign key is declared in DDL but **not enforced** unless `PRAGMA foreign_keys=ON` is set on the connection. The current code never sets it. Moreover, the enriched DB is a separate SQLite file from `build_song.db`; SQLite foreign keys cannot reference a table in another database file. The constraint is therefore not enforceable as written across files and should be treated as documentation of intent, not an integrity guarantee.

##### DDL builders

```python
def build_create_table_sql(table_name: str) -> str:
    cols_sql = ", ".join(
        f"{c.name} {c.type}" + (f" {c.constraints}" if c.constraints else "")
        for c in ENRICHED_COLUMNS
    )
    fk_sql = f", {ENRICHED_FK}" if ENRICHED_FK else ""
    return f"CREATE TABLE {quote_ident(table_name)} ({cols_sql}{fk_sql})"

def build_create_indexes_sql(table_name: str) -> List[str]:
    quoted_table = quote_ident(table_name)
    return [
        f"CREATE INDEX {quote_ident(f'idx_{table_name}_{col}')} "
        f"ON {quoted_table}({quote_ident(col)})"
        for col in ENRICHED_INDEXES
    ]

def build_drop_table_sql(table_name: str) -> str:
    return f"DROP TABLE IF EXISTS {quote_ident(table_name)}"
```

- Identifiers are always quoted with `storage.naming.quote_ident()` (double quotes, embedded quotes doubled).
- Column names/types come from the trusted frozen tuple, not user input.
- Index names are deterministic: `idx_enriched_songs_us_artist_country`, `idx_enriched_songs_us_macro_genre`, `idx_enriched_songs_us_upload_date`, `idx_enriched_songs_us_error`.
- `DROP TABLE IF EXISTS` makes table creation callable repeatedly on a populated connection.

##### Input-to-output mapping

```python
INPUT_TO_OUTPUT_COLUMN_MAP = {
    "Rank": "rank",
    "Artist Names": "artist_names",
    "Track Name": "track_name",
    "YouTube URL": "youtube_url",
    "Periods on Chart": "periods_on_chart",
    "Views": "views",
}

ENRICHED_INSERT_COLUMNS = [c.name for c in ENRICHED_COLUMNS if c.name != "processed_at"]
```

`ENRICHED_INSERT_COLUMNS` has 27 entries. `processed_at` is filled by SQLite's `DEFAULT CURRENT_TIMESTAMP`. `storage.utils.map_input_to_output_columns(row)` turns the six source keys into six output keys using `.get()`; absent keys become `None`. The remaining 21 insert columns come from metadata/catalog resolution in `_build_output_row()`.

#### `storage/naming.py`

**Purpose:** centralize all table-name parsing, validation, ordering, and suffix mapping. Pure functions; no database access except `get_chart_tables(cursor)`.

##### Constants and patterns

```python
CHART_TABLE_PREFIX = "chart_data_"
LEGACY_CHART_TABLE = "chart_data"
GLOBAL_CHART_TABLE = "chart_data_global"

ENRICHED_TABLE_PREFIX = "enriched_songs_"
ENRICHED_TABLE_PATTERN = re.compile(r"^enriched_songs_[A-Za-z0-9_]+$")
_CHART_TABLE_NAME_PATTERN = re.compile(r"^chart_data(?:_[A-Za-z0-9_]+)?$")

SUFFIX_LEGACY = "legacy"
SUFFIX_GLOBAL = "global"
```

| Function | Behavior | Examples |
| :--- | :--- | :--- |
| `quote_ident(ident)` | Wraps identifier in double quotes and doubles internal `"` | `chart_data_us` → `"chart_data_us"` |
| `is_chart_table(name)` | True for `chart_data`, `chart_data_global`, or any name starting with `chart_data_` | True for `chart_data_mx`; False for `chart_data_` and `other` |
| `is_enriched_table(name)` | Matches `^enriched_songs_[A-Za-z0-9_]+$` | True for `enriched_songs_us`; False for `enriched_songs_` |
| `validate_chart_table_name(name)` | Raises `ValueError` unless the stricter chart-name regex matches | `chart_data` OK; `chart_data_` ValueError |
| `chart_table_sort_key(name)` | `(0, name)` for global; `(1, name)` for legacy; `(2, name)` otherwise | Global → legacy → countries A–Z |
| `get_chart_tables(cursor)` | Reads `sqlite_master` table names, filters with `is_chart_table`, validates each, sorts by sort key | Discovers all chart tables |
| `chart_table_to_suffix(name)` | `chart_data` → `legacy`; `chart_data_global` → `global`; prefix strip otherwise; defensive fallback returns input unchanged | `chart_data_br` → `br` |
| `suffix_to_enriched_table(suffix)` | Prepends `enriched_songs_` | `us` → `enriched_songs_us` |
| `chart_table_to_enriched_table(name)` | Combines suffix mapping | `chart_data` → `enriched_songs_legacy` |
| `enriched_table_to_suffix(name)` | Validates and strips prefix; raises `ValueError` otherwise | `enriched_songs_legacy` → `legacy` |

**Defensive fallback caveat:** `chart_table_to_suffix()` returns the input unchanged for an unrecognized name instead of raising. Callers should validate source table names with `validate_chart_table_name()` first. `get_chart_tables()` does validate. `chart_table_to_enriched_table()` is called on validated table names in the pipeline.

**Why legacy is second, not first:** Script 1 databases are either legacy single-table or multi-country. If a database somehow contains both, processing global first, then legacy, then countries follows the historical priority documented by the helper and keeps the order deterministic.

#### `storage/utils.py`

Two helpers plus re-exports:

```python
def rank_sort_key(song: dict) -> tuple:
    rank = song.get("Rank")
    if isinstance(rank, bool):
        return (1, 0)
    if isinstance(rank, (int, float)):
        return (0, rank)
    try:
        return (0, int(rank))
    except (TypeError, ValueError):
        return (1, 0)
```

- Valid numeric ranks sort ascending as `(0, rank)`.
- `bool` is explicitly rejected before the `int` check because `bool` is a subclass of `int` in Python; `True` must not become rank 1.
- Numeric strings such as `"5"` become `5`. Floats are preserved as floats.
- NULL, empty, or non-numeric ranks sort last as `(1, 0)`.
- Rows are already selected `ORDER BY "Rank"` by SQLite, then re-sorted in Python to tolerate mixed types and malformed text. Python's stable sort preserves SQLite's order among equal keys.

```python
def map_input_to_output_columns(row: dict) -> dict:
    from .schema import INPUT_TO_OUTPUT_COLUMN_MAP
    return {
        output_col: row.get(input_col)
        for input_col, output_col in INPUT_TO_OUTPUT_COLUMN_MAP.items()
    }
```

- Lazy schema import avoids an import cycle (`schema` imports `naming`, `utils` re-exports from `..utils`).
- Uses `.get()` so absent optional columns map to `None` rather than raising `KeyError`.
- Does not transform or validate values; `sqlite3` supplies whatever affinity value the source column held.

`__all__ = ["quote_identifier", "extract_video_id", "rank_sort_key", "map_input_to_output_columns"]`. `quote_identifier` and `extract_video_id` are re-exported from the top-level `utils` package for convenience.

#### `storage/input_repository.py`

**Purpose:** read all chart rows from one weekly chart database as plain dictionaries grouped by table.

##### Lifecycle

```python
class ChartInputRepository:
    def __init__(self, db_path: Path):
        self.db_path = db_path
        self._conn = None

    def __enter__(self):
        conn = sqlite3.connect(self.db_path)
        try:
            conn.row_factory = sqlite3.Row
        except Exception:
            conn.close()
            raise
        self._conn = conn
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        conn, self._conn = self._conn, None
        if conn:
            conn.close()
```

| Aspect | Detail |
| :--- | :--- |
| Connection mode | `sqlite3.connect(self.db_path)` — a normal read-write connection. The repository only executes `SELECT`/`PRAGMA`, but SQLite does not open the file with `mode=ro`. |
| Missing DB file | `sqlite3.connect()` on a nonexistent path creates an empty database file; `load_all()` then fails with `No chart_data tables found in ...`. Because Script 3 discovered the file moments earlier, this is mostly a race/typo concern. |
| Row factory | `sqlite3.Row` lets rows be converted with `dict(row)` preserving column names. |
| Cleanup | `__exit__` always closes the connection, including when `load_all()` raises. If setting `row_factory` raises, the connection is closed before re-raising. |
| Reuse | The repository is single-use per `with` block; after exit `_conn` is `None`. |

##### `load_all()`

```python
with closing(self._conn.cursor()) as cursor:
    table_names = get_chart_tables(cursor)

    if not table_names:
        raise Exception(f"No chart_data tables found in {self.db_path}")

    logger.info(
        f"   📊 Found {len(table_names)} chart table(s): {', '.join(table_names)}"
    )

    songs_by_table = {}

    for table_name in table_names:
        missing = CHART_REQUIRED_COLUMNS - _table_columns(cursor, table_name)
        if missing:
            raise Exception(f"Missing columns in {table_name}: {missing}")

        quoted = quote_identifier(table_name)
        cursor.execute(f"""
            SELECT * FROM {quoted}
            WHERE rowid IN (
                SELECT MIN(rowid) FROM {quoted} GROUP BY "Rank"
            )
            ORDER BY "Rank"
        """)

        rows = [dict(row) for row in cursor.fetchall()]
        rows.sort(key=rank_sort_key)

        songs_by_table[table_name] = rows
        logger.info(f"      📋 {table_name}: {len(rows)} songs")
```

| Step | Detail |
| :--- | :--- |
| Table discovery | `get_chart_tables(cursor)` returns sorted chart table names; unrelated tables are ignored. |
| Empty DB | Raises a generic `Exception` with the database path if no chart tables exist. |
| Column validation | `_table_columns()` executes `PRAGMA table_info("table")` and returns the set of column names. Missing required columns produce a message listing the missing set. |
| Deduplication | The subquery selects `MIN(rowid)` grouped by `"Rank"`; the outer query returns only those rowids. For duplicate ranks, the earliest inserted row (lowest rowid) wins. NULL ranks are grouped together by SQLite and also reduced to one row. |
| Ordering | SQL orders by `"Rank"`; Python re-sorts with `rank_sort_key()` to handle mixed types and invalid values. |
| Output | `{table_name: [dict, ...]}`; the dict includes every source column, including extras not used downstream. |
| Cursor cleanup | `closing()` closes the cursor on success or exception; connection cleanup is handled by `__exit__`. |
| Logging | Logs discovered tables, per-table row counts, and total. |

**Cross-table duplicates:** deduplication is intra-table only. The same song can appear in `chart_data_global` and `chart_data_us`; both rows are enriched and written to their respective output tables. Metadata retrieval is deduplicated by `video_id` cache, not at the repository layer.

##### `get_output_table_names(chart_tables)`

```python
return {
    chart: chart_table_to_enriched_table(chart)
    for chart in chart_tables
}
```

A helper that maps source names to enriched names. The current orchestrator builds the mapping through `OutputRepository.create_all_tables()` instead, so this method is currently unused by the pipeline but available to callers/tests.

#### `storage/catalog_repository.py`

**Purpose:** load `artist_track` from `build_song.db` into an in-memory lookup and resolve chart songs to catalog attributes with safe defaults.

##### Type alias and constructor

```python
CatalogLookup = Dict[
    Tuple[str, str],
    Tuple[Optional[int], str, str, str, str, str],
]

class CatalogRepository:
    def __init__(self, catalog_path: Path = SONG_CATALOG_DB_PATH):
        self.catalog_path = catalog_path
```

The lookup key is `(artist_names, track_name)` exactly as stored in the catalog (after coercion). The value is `(id, artist_country, genre, macro_genre, genre_scene, artists_found)`.

**Import-time default caveat:** the default argument `SONG_CATALOG_DB_PATH` is bound when `catalog_repository.py` is imported. Changing `config.SONG_CATALOG_DB_PATH` later does not change `CatalogRepository()`'s default. Patch the class attribute/constructor or pass an explicit path in tests.

##### Coercion helpers

```python
def _as_text(value, default: str = "") -> str:
    if value is None:
        return default
    text = value if isinstance(value, str) else str(value)
    return text if text != "" else default

def _as_int_or_none(value) -> Optional[int]:
    if value is None or isinstance(value, bool):
        return None
    if isinstance(value, int):
        return value
    try:
        return int(value)
    except (TypeError, ValueError):
        return None
```

- `None` and empty strings become the supplied default.
- Non-string values (`int`, `float`, `bytes`? note `bytes` becomes `"b'...'"` via `str`) are stringified, then checked for emptiness.
- IDs accept ints or numeric strings; booleans and unparseable values become `None`.

##### `load()`

```python
lookup: CatalogLookup = {}

if not self.catalog_path.exists():
    logger.warning(f"⚠️  Song catalog not found at {self.catalog_path}.")
    logger.warning("   Please run 2_2.build_song_catalog first to create the catalog.")
    logger.warning("   Continuing with id = NULL and empty country/genre for all records.")
    return lookup
```

Then, inside a `try` with `closing(sqlite3.connect(...))` and `closing(conn.cursor())`:

1. Checks that a table named `artist_track` exists in `sqlite_master`. If not, logs two error lines and returns the empty lookup.
2. Executes `PRAGMA table_info(artist_track)` and builds `available = {row[1] for row in ...}`.
3. Chooses `genre_expr = "genre" if "genre" in available else "NULL"` and `scene_expr = "genre_scene" if "genre_scene" in available else "NULL"`.
4. Runs:

```sql
SELECT artist_names, track_name, id, artist_country,
       {genre_expr}, macro_genre, {scene_expr}, artists_found
FROM artist_track
```

5. Iterates returned tuples:
   - If `artist_names is None` or `track_name is None`: increments `skipped`, continues.
   - Otherwise builds key `(_as_text(artist_names), _as_text(track_name))` and value:

```python
(
    _as_int_or_none(song_id),
    _as_text(country, "Unknown"),
    _as_text(genre, "Unknown"),
    _as_text(macro_genre, "Pop"),
    _as_text(genre_scene, "Unknown"),
    _as_text(found, "0/0"),
)
```

6. Logs loaded count and, if any, skipped NULL-key count.
7. If `rows` is non-empty, logs a sample of the first five raw rows with ID, truncated artist/track, country, genre/macro/scene, and `artists_found`. The sample uses the raw rows, so it may display `None` IDs as `--` and defaults for blank fields.
8. Catches `(sqlite3.Error, TypeError, ValueError)`, logs `Error reading song catalog: ...`, and returns whatever `lookup` has accumulated (empty if the error occurred before/during fetching; partial entries could exist only if iteration had started, which happens after `fetchall()` succeeds).

| Situation | Result |
| :--- | :--- |
| Catalog file missing | warning logs, `{}` |
| `artist_track` table missing | error logs, `{}` |
| Legacy catalog missing `genre`/`genre_scene` | query succeeds with `NULL`; values become `Unknown` |
| NULL natural-key part | row skipped; warning count |
| NULL ID | `None` |
| NULL/empty country/genre/scene/macro/found | defaults `Unknown`/`Unknown`/`Unknown`/`Pop`/`0/0` |
| Duplicate `(artist_names, track_name)` keys in catalog | later row overwrites earlier row in the dict (no uniqueness enforcement here) |
| SQLite read error | logged, returns lookup (typically `{}`) |

**Docstring drift:** `load()`'s docstring describes the lookup value as four fields (`id, artist_country, macro_genre, artists_found`), while the actual tuple contains six fields in the order documented above. The code is authoritative.

##### `resolve(lookup, artist_names, track_name)`

```python
entry = lookup.get((_as_text(artist_names), _as_text(track_name)))
if entry:
    song_id, country, genre, macro_genre, genre_scene, found = entry
    return (
        _as_int_or_none(song_id),
        _as_text(country, "Unknown"),
        _as_text(genre, "Unknown"),
        _as_text(macro_genre, "Pop"),
        _as_text(genre_scene, "Unknown"),
        _as_text(found, "0/0"),
    )
return (None, "Unknown", "Unknown", "Pop", "Unknown", "0/0")
```

- O(1) dictionary lookup.
- Re-applies coercion/defaults even though `load()` already normalized values; this defends against a hand-built lookup passed by tests or external callers.
- The function signature annotation and docstring say a four-tuple, but the actual return is a **six-tuple** `(song_id, artist_country, genre, macro_genre, genre_scene, artists_found)`. `phases/enrich.py` unpacks six values correctly.
- A lookup entry with `id=None` is still truthy as a tuple (non-empty), so it returns the tuple with `song_id=None` rather than falling through to defaults. Values are still normalized.

#### `storage/output_repository.py`

**Purpose:** own the output database lifecycle: temp file creation, enriched table creation, stale-table cleanup, row insertion, atomic publication/abort, and summary delegation.

##### State fields

```python
self.output_dir = output_dir
self.output_dir.mkdir(parents=True, exist_ok=True)
self._conn: sqlite3.Connection | None = None
self._output_path: Path | None = None
self._temp_path: Path | None = None
self._tables_created: Dict[str, str] = {}  # chart_table -> enriched_table
```

`__init__` ensures the output directory exists. A repository instance is single-use: `open()` or `open_existing()` sets the connection, and close/abort clears it.

##### `open(chart_db_stem)`

```python
self._output_path = self.output_dir / f"{chart_db_stem}_enriched.db"
fd, temp_name = tempfile.mkstemp(
    prefix=f".{chart_db_stem}_enriched.",
    suffix=".tmp",
    dir=self.output_dir,
)
os.close(fd)
self._temp_path = Path(temp_name)
try:
    self._conn = sqlite3.connect(self._temp_path)
except Exception:
    self._output_path = None
    self._discard_temp()
    raise
```

- Final path: `<output_dir>/<stem>_enriched.db`.
- Temp path: `<output_dir>/.<stem>_enriched.<random>.tmp` (hidden dotfile, same filesystem, so `os.replace` is atomic).
- `mkstemp` creates the file descriptor and file safely; `os.close(fd)` closes the descriptor and SQLite opens it by path.
- If `sqlite3.connect` fails, `_output_path` is reset, the temp file is deleted, and the exception propagates.
- Returns the final output path (not the temp path) for logging and summary display.

##### `open_existing(chart_db_stem)`

```python
self._output_path = self.output_dir / f"{chart_db_stem}_enriched.db"
self._temp_path = None
self._conn = sqlite3.connect(self._output_path)
```

Opens the published DB directly for Phase 7 summary. `_temp_path` stays `None`, so `close()` will not call `os.replace`. **Caveat:** `sqlite3.connect()` creates a new empty file if the path is missing. The pipeline only calls this after a successful `close()`, so the file should exist; external callers should check existence first.

##### `close()`

```python
if not self._conn:
    return
conn = self._conn
try:
    conn.commit()
    conn.close()
except Exception:
    try:
        conn.close()
    finally:
        self._conn = None
        self._discard_temp()
    raise
self._conn = None
if self._temp_path is not None and self._output_path is not None:
    try:
        os.replace(self._temp_path, self._output_path)
    except Exception:
        self._discard_temp()
        raise
    self._temp_path = None
```

| Step | Behavior |
| :--- | :--- |
| No connection | Returns immediately (idempotent). |
| Commit + close | All pending inserts are committed and the connection closed. |
| Commit/close failure | Tries to close, clears `_conn`, deletes temp file, re-raises. Previous final DB untouched. |
| `os.replace` | Atomically renames temp over final on the same filesystem. If it fails, temp is deleted and the exception propagates; previous final DB remains. |
| Success | `_temp_path = None`; `_output_path` points to the published file. |
| `open_existing` instance | `_temp_path` is `None`, so commit/close occurs but no rename. |

##### `abort()`

```python
conn, self._conn = self._conn, None
try:
    if conn:
        try:
            conn.rollback()
        except Exception:
            pass
        conn.close()
finally:
    self._discard_temp()
```

- Swaps out `_conn` first so repeated calls are safe.
- Rolls back best-effort, closes, and always deletes the temp file.
- Does not touch `_output_path` (the previous final DB remains).
- `_tables_created` is not cleared by `abort()`/`close()`; a repository instance is not reopened after either in the pipeline.

##### Context manager

```python
def __enter__(self):
    return self

def __exit__(self, exc_type, exc_val, exc_tb):
    if exc_type is None:
        self.close()
    else:
        self.abort()
```

`with OutputRepository(...) as repo:` requires calling `open()` inside the block. Normal exit publishes; any exception aborts. The current pipeline uses explicit `close()`/`abort()` to control the order around Phase 6/7.

##### `create_table(chart_table)`

```python
if not self._conn:
    raise RuntimeError("Repository not opened. Call open() first.")

enriched_table = chart_table_to_enriched_table(chart_table)
with closing(self._conn.cursor()) as cursor:
    cursor.execute(build_drop_table_sql(enriched_table))
    cursor.execute(build_create_table_sql(enriched_table))
    for idx_sql in build_create_indexes_sql(enriched_table):
        cursor.execute(idx_sql)

self._conn.commit()
self._tables_created[chart_table] = enriched_table
logger.info(f"   📋 Created table: {enriched_table}")
return enriched_table
```

- Drops and recreates the table (idempotent on a populated connection).
- Creates all four indexes immediately.
- Commits after each table. On a fresh temp DB this is a small DDL commit; on failure, the exception propagates to `create_all_tables()` and then `prepare_output` aborts the temp DB.
- Records `chart_table -> enriched_table` in `_tables_created`.

##### `_drop_stale_enriched_tables(expected)`

```python
cursor.execute("SELECT name FROM sqlite_master WHERE type='table'")
stale = [
    row[0] for row in cursor.fetchall()
    if is_enriched_table(row[0]) and row[0] not in expected
]
for table in stale:
    cursor.execute(build_drop_table_sql(table))
    self._tables_created = {
        chart: enriched
        for chart, enriched in self._tables_created.items()
        if enriched != table
    }
    logger.info(f"   🧹 Removed stale table: {table}")
if stale:
    self._conn.commit()
```

**Important implementation nuance:** in the normal pipeline, `open()` creates a brand-new empty temp database, so this method scans an empty `sqlite_master` and finds no stale tables. The freshness guarantee for a normal run comes from **whole-file replacement**: the temp DB contains only tables created in Phase 5, and `os.replace` swaps the entire file. `_drop_stale_enriched_tables()` still protects a repository used against a populated connection (for example a future in-place mode or a test that reuses an opened temp DB) and maintains `_tables_created` consistency. The document states this explicitly so the stale-cleanup guarantee is not overstated.

##### `create_all_tables(chart_tables)`

```python
expected = {chart_table_to_enriched_table(chart) for chart in chart_tables}
self._drop_stale_enriched_tables(expected)
for chart in chart_tables:
    self.create_table(chart)
return self._tables_created.copy()
```

- Computes the expected enriched table set from the current source tables.
- Calls stale cleanup, then creates each table in the given order (which follows `songs_by_table` insertion order: global → legacy → countries A–Z).
- Returns a **copy** of the mapping; later changes to `_tables_created` do not mutate the caller's dict.
- If `chart_tables` is empty, returns `{}`; in practice `load_all()` raises before this if there are no chart tables. A source table list with zero rows still creates empty tables.

##### `get_enriched_table(chart_table)`

Returns `_tables_created.get(chart_table)` or falls back to `chart_table_to_enriched_table(chart_table)`. Useful for callers that did not go through `create_all_tables()`. The pipeline uses the explicit `table_mapping` from Phase 5 instead.

##### `insert_row(enriched_table, row)`

```python
if not self._conn:
    raise RuntimeError("Repository not opened. Call open() first.")

placeholders = ", ".join(["?"] * len(ENRICHED_INSERT_COLUMNS))
cols_sql = ", ".join(quote_ident(col) for col in ENRICHED_INSERT_COLUMNS)
with closing(self._conn.cursor()) as cursor:
    cursor.execute(
        f"INSERT INTO {quote_ident(enriched_table)} ({cols_sql}) VALUES ({placeholders})",
        tuple(row[col] for col in ENRICHED_INSERT_COLUMNS),
    )
```

- All values are bound parameters (`?`); no row data is interpolated into SQL.
- Column names and table name are quoted identifiers from trusted constants/mapping.
- `row[col]` raises `KeyError` if the row builder missed a required insert column; this triggers Phase 6 abort.
- **No commit** here. Rows accumulate in the current transaction until `close()` commits. A long run keeps one write transaction open on the temp DB (invisible to other connections until published; no readers depend on the temp file).
- A `closing()` cursor is created per row. This is simple but adds per-row cursor overhead; for ~100-row charts this is negligible, for very large charts a cursor reuse or batch would be faster.

##### `insert_batch(enriched_table, rows)`

- Builds tuples for all rows and uses `cursor.executemany(...)`, then calls `self._conn.commit()`.
- Provided as an alternative API for callers/tests that want an explicit batch commit; the pipeline does not use it (it calls `insert_row` per song and relies on `close()` for the single commit).
- Mixing `insert_batch()` with `insert_row()` still works, but each batch commits earlier than a pure single-commit run.

##### `get_summary_stats(allowed_tables=None)`

```python
if not self._conn:
    raise RuntimeError("Repository not opened. Call open() first.")
if allowed_tables is not None:
    allowed = set(allowed_tables)
else:
    allowed = set(self._tables_created.values()) or None
return fetch_summary_stats(self._conn, allowed_tables=allowed)
```

- If the caller passes `allowed_tables`, only those names are aggregated.
- Otherwise, if the repository created tables in this instance, those names are used.
- Otherwise (e.g. reopened existing DB), `allowed=None` means "all valid enriched tables present in the connection".
- The pipeline passes `allowed_tables=set(table_mapping.values())` from Phase 5, providing a second freshness guarantee alongside the fresh temp file.

#### `storage/summary.py`

**Purpose:** compute aggregate statistics across selected `enriched_songs_*` tables using an open SQLite connection.

```python
def fetch_summary_stats(conn, allowed_tables=None) -> dict:
    with closing(conn.cursor()) as cursor:
        cursor.execute(
            "SELECT name FROM sqlite_master WHERE type='table' AND name LIKE 'enriched_songs_%'"
        )
        enriched_tables = [
            row[0]
            for row in cursor.fetchall()
            if is_enriched_table(row[0])
            and (allowed_tables is None or row[0] in allowed_tables)
        ]
        ...
```

| Metric key | Calculation |
| :--- | :--- |
| `per_table` | `{table: COUNT(*)}` for each selected table |
| `total` | Sum of all per-table counts |
| `multi_country` | `COUNT(*) WHERE artist_country = 'Multi-country'` summed |
| `unknown_count` | `COUNT(*) WHERE artist_country = 'Unknown'` summed |
| `error_count` | `COUNT(*) WHERE error != ''` summed (NULL errors are not counted because `NULL != ''` is NULL/false) |
| `songs_with_id` | `COUNT(*) WHERE id IS NOT NULL` summed |
| `unique_countries` | Size of the union of `DISTINCT artist_country` where not `Unknown` and not `Multi-country` |
| `unique_genres` | Size of the union of `DISTINCT macro_genre` where `!= 'Multi-genre'` and not NULL |

Important details:

- Discovery uses `LIKE 'enriched_songs_%'` and then re-validates with `is_enriched_table()` before querying. `allowed_tables` is applied after discovery; names in the allowed set that do not exist in the DB are simply not selected.
- Table identifiers are quoted with `quote_ident()`; no value data is interpolated.
- The summary counts **per-table rows**, not distinct songs. A song appearing in global and US charts contributes twice to `total`, `songs_with_id`, `multi_country`, etc.
- `unique_countries` and `unique_genres` also operate on per-table rows but use `DISTINCT` within each table and a Python set across tables, so a country/genre seen in multiple charts is counted once.
- `unique_genres` counts `macro_genre`, not `genre` or `genre_scene`, despite the console label "Distinct genres".
- `error_count` relies on `error` being a non-NULL string; the metadata factory always produces a string, so this is safe for current rows.
- Cursor is closed by `closing()` even if a query raises.
- Returns a plain dict; `summarize.print_summary()` consumes it.

---

### 6. Metadata Layer — `metadata/`

The metadata package implements validation, caching, classification, redaction, and the three extraction layers. Only the orchestrator calls extractors; `enrich.py` calls only `fetch_video_metadata`.

#### `metadata/__init__.py`

**Purpose:** public API facade. Re-exports:

```python
from .orchestrator import fetch_video_metadata
from .cache import extract_video_id, get_cached, set_cached, clear_cache, cache_size

__all__ = [
    "fetch_video_metadata",
    "extract_video_id",
    "get_cached",
    "set_cached",
    "clear_cache",
    "cache_size",
]
```

Importing this package imports the orchestrator, which imports the extractor facade modules. None of those modules imports `selenium`, `yt_dlp`, `googleapiclient`, or `isodate` at module import time, so the package loads on a machine with no optional metadata dependencies installed.

#### `metadata/orchestrator.py`

**Purpose:** coordinate validation, cache, and the three fallback layers. This is the only function the pipeline calls for metadata.

```python
def fetch_video_metadata(
    url: str,
    artists_csv: str = "",
    api_key: Optional[str] = None,
) -> dict:
```

##### Step 1 — Input validation (before cache)

```python
if not url or not isinstance(url, str) or not url.strip():
    metadata = empty_metadata()
    metadata["error"] = "Invalid input: URL is empty, None, or not a string"
    if IN_GITHUB_ACTIONS:
        logger.warning("⚠️  Metadata error: invalid URL input")
    return metadata

safe_url = normalize_youtube_url(url)
if safe_url is None:
    metadata = empty_metadata()
    metadata["error"] = "Invalid input: URL is not an allowed YouTube URL"
    if IN_GITHUB_ACTIONS:
        logger.warning("⚠️  Metadata error: rejected non-YouTube URL")
    return metadata

video_id = extract_video_id(safe_url)
if not video_id:
    metadata = empty_metadata()
    metadata["error"] = "Invalid input: could not extract a valid YouTube video ID"
    if IN_GITHUB_ACTIONS:
        logger.warning("⚠️  Metadata error: invalid YouTube video ID")
    return metadata
```

| Check | Error string | Cached? | Extractor called? |
| :--- | :--- | :--- | :--- |
| Empty, `None`, non-string, or whitespace URL | `Invalid input: URL is empty, None, or not a string` | **No** | No |
| URL fails allowlist/canonicalization | `Invalid input: URL is not an allowed YouTube URL` | **No** | No |
| Canonical URL yields no ID (defensive) | `Invalid input: could not extract a valid YouTube video ID` | **No** | No |

**Correction to a common assumption:** invalid-input results are **not** stored in the metadata cache because no valid `video_id` exists (or the URL was not normalized). Only valid, normalized YouTube URLs reach the cache.

##### Step 2 — Cache lookup

```python
cached = get_cached(video_id)
if cached is not None:
    return cached
```

A cached entry can be a success or a cached all-layers-failed result; both are returned directly. `get_cached()` returns a shallow copy.

##### Step 3 — Layer 1: YouTube Data API v3

```python
metadata = empty_metadata()
errors = []

if api_key:
    try:
        api_metadata = fetch_metadata_via_api(safe_url, artists_csv, api_key)
        if is_valid_result(api_metadata):
            set_cached(video_id, api_metadata)
            return api_metadata
        errors.append(sanitize_error(
            api_metadata.get("error", "API returned incomplete data"),
            (api_key,),
        ))
    except Exception as e:
        errors.append(f"API layer exception: {sanitize_error(e, (api_key,))}")
```

- If `api_key` is falsy (empty string/None), Layer 1 is skipped silently; no error is appended.
- On a valid result, `api_metadata` is cached and returned immediately (the local `metadata` variable is not used; the API extractor returns a complete dict from `empty_metadata()`).
- On an invalid result, the extractor's `error` is used, or `"API returned incomplete data"` if the extractor returned no error (for example positive-error empty duration).
- On an exception, the exception text is sanitized with the API key and prefixed `API layer exception:`.
- All API errors are sanitized before being appended to the aggregate.

##### Step 4 — Layer 2: yt-dlp

```python
try:
    ytdlp_metadata = fetch_metadata_via_ytdlp(safe_url, artists_csv)
    if is_valid_result(ytdlp_metadata):
        metadata.update(ytdlp_metadata)
        set_cached(video_id, metadata)
        return metadata
    errors.append(sanitize_error(
        ytdlp_metadata.get("error", "yt-dlp returned no data (empty dict)"),
        (api_key,) if api_key else (),
    ))
except Exception as e:
    errors.append(
        f"yt-dlp layer exception: {sanitize_error(e, (api_key,) if api_key else ())}"
    )
```

- yt-dlp does not get the API key, but the accumulated error string may still contain the key if a lower layer echoed it; sanitization receives the key when configured.
- On success, the layer dict updates the zeroed `metadata` and is cached.
- On failure or exception, an error is appended and Layer 3 runs.

##### Step 5 — Layer 3: Selenium

```python
try:
    sel_metadata = fetch_metadata_via_selenium(safe_url, artists_csv)
    if is_valid_result(sel_metadata):
        metadata.update(sel_metadata)
        set_cached(video_id, metadata)
        return metadata
    errors.append(sanitize_error(
        sel_metadata.get("error", "Selenium returned no data"),
        (api_key,) if api_key else (),
    ))
except Exception as e:
    errors.append(
        f"Selenium layer exception: {sanitize_error(e, (api_key,) if api_key else ())}"
    )
```

- Selenium returns a dict with defaults plus any fields it could read. Valid requires positive duration and empty error.
- If all DOM fields were missing, the extractor may return no error and zero duration; the orchestrator adds `"Selenium returned no data"` because `is_valid_result()` is false.

##### Step 6 — Failure aggregation and caching

```python
if errors:
    metadata["error"] = sanitize_error(
        " | ".join(errors), (api_key,) if api_key else ()
    )
    if IN_GITHUB_ACTIONS:
        logger.warning(f"⚠️  Metadata error for {safe_url}: {metadata['error']}")

set_cached(video_id, metadata)
return metadata
```

- `metadata` remains the zero-default dict when all layers failed; it has `error` set to the joined sanitized messages.
- The final sanitization is a second safety net over the whole joined string.
- The failure is cached under `video_id`, so later charts do not retry it.
- In GitHub Actions, a warning line includes the canonical URL and the redacted error; locally, failures are surfaced through the per-song badge and the final summary rather than warning logs.
- If `errors` somehow were empty and no layer succeeded, the returned dict would have an empty error and zero duration; `is_valid_result()` would still be false for the row's caller. In practice each failed extractor path appends at least a default error.

##### Error message examples

| Scenario | `error` value (illustrative) |
| :--- | :--- |
| API returns video not found, yt-dlp and Selenium succeed? | Not applicable — chain stops at yt-dlp if it succeeds. Only layer errors before the success are discarded. |
| All three layers fail with distinct errors | `API: video not found \| yt-dlp (android): ... \| yt-dlp (ios): ... \| yt-dlp (android_web): ... \| yt-dlp (web): ... \| Selenium error: ...` |
| API key configured and API exception contains key | Key replaced by `[REDACTED]` in the `API layer exception:` segment and again in the final string |
| No API key, all layers fail | `yt-dlp (...): ... \| Selenium error: ...` |
| Invalid URL | Single `Invalid input: ...` message, not cached |

##### Why cache failures?

Charts share many songs: top global videos appear in most country tables. A video blocked by every layer would otherwise trigger up to four yt-dlp attempts and a browser launch in every chart. Failure caching turns that into one expensive attempt per run.

**Tradeoff:** a transient failure (network blip, temporary bot block) stays failed for the entire run; there is no retry or TTL within the process. This is documented as a limitation. A new run starts with an empty cache.

#### `metadata/cache.py`

**Purpose:** process-local in-memory cache keyed by 11-character YouTube video ID.

```python
_metadata_cache: dict[str, dict] = {}

def get_cached(video_id: str) -> Optional[dict]:
    if video_id and video_id in _metadata_cache:
        logger.debug(f"   💾 Cache hit for video_id: {video_id}")
        return _metadata_cache[video_id].copy()
    return None

def set_cached(video_id: Optional[str], metadata: dict) -> None:
    if video_id:
        _metadata_cache[video_id] = metadata.copy()

def clear_cache() -> None:
    _metadata_cache.clear()

def cache_size() -> int:
    return len(_metadata_cache)
```

| Function | Behavior | Notes |
| :--- | :--- | :--- |
| `get_cached(video_id)` | Returns a shallow copy if present, else `None` | Debug log on hit; logger level is `INFO`, so debug hits are hidden in normal runs |
| `set_cached(video_id, metadata)` | Stores a shallow copy when `video_id` is truthy | `None`/empty ID is ignored |
| `clear_cache()` | Empties the dict | Intended for tests/fresh runs; pipeline does not call it explicitly because each process starts clean |
| `cache_size()` | Number of entries | Useful in tests |
| `extract_video_id` | Re-exported from `..utils` | Keeps URL parsing centralized |

**Concurrency:** there is no lock. The pipeline is single-threaded; concurrent programmatic calls in threads would share the dict and the cache would not be thread-safe.

**Scope:** module-level dict lives for the Python process. Restarting the process (or a new GitHub Actions job) clears it. It is not persisted to SQLite or disk.

**Shallow copy caveat:** values inside the metadata dict are primitives (strings/ints/bools), so a shallow copy is fully isolated for the current schema. If a future field holds a nested list/dict, shallow copies would share that nested object.

#### `metadata/schema.py`

**Purpose:** define the canonical metadata contract shared by all extractors.

```python
METADATA_FIELDS = (
    "Duration (s)",
    "duration (m:s)",
    "upload_date",
    "likes",
    "comment_count",
    "audio_language",
    "is_official_video",
    "is_lyric_video",
    "is_live_performance",
    "is_special_version",
    "upload_season",
    "channel_type",
    "is_collaboration",
    "artist_count",
    "region_restricted",
    "error",
)

def empty_metadata() -> dict:
    return {
        "Duration (s)": 0,
        "duration (m:s)": "0:00",
        "upload_date": "",
        "likes": 0,
        "comment_count": 0,
        "audio_language": "",
        "is_official_video": False,
        "is_lyric_video": False,
        "is_live_performance": False,
        "is_special_version": False,
        "upload_season": "unknown",
        "channel_type": "unknown",
        "is_collaboration": False,
        "artist_count": 1,
        "region_restricted": False,
        "error": "",
    }
```

| Field | Default | Persisted to enriched DB? | Notes |
| :--- | :--- | :--- | :--- |
| `Duration (s)` | `0` | Yes as `duration_s` | Positive required for validity |
| `duration (m:s)` | `"0:00"` | Yes as `duration_ms` | String `M:SS` or `H:MM:SS` constructed as `seconds // 60 : seconds % 60` with 2-digit seconds |
| `upload_date` | `""` | Yes | `YYYY-MM-DD` or empty |
| `likes` | `0` | Yes | Layer 1 only |
| `comment_count` | `0` | Yes | Layer 1 only |
| `audio_language` | `""` | Yes | Layer 1 only, uppercased first two chars |
| `is_official_video` | `False` | Yes | Detector |
| `is_lyric_video` | `False` | Yes | Detector |
| `is_live_performance` | `False` | Yes | Detector |
| `is_special_version` | `False` | **No** | Computed, not in `ENRICHED_COLUMNS` |
| `upload_season` | `"unknown"` | Yes | `Q1`–`Q4` or `unknown` |
| `channel_type` | `"unknown"` | Yes | Detector |
| `is_collaboration` | `False` | Yes | Detector |
| `artist_count` | `1` | Yes | 1–10 |
| `region_restricted` | `False` | Yes | Layer 1 only |
| `error` | `""` | Yes (sanitized) | Non-empty marks failure |

`is_valid_result(metadata)`:

```python
def is_valid_result(metadata: dict) -> bool:
    if not metadata:
        return False
    if metadata.get("error"):
        return False
    if metadata.get("Duration (s)", 0) <= 0:
        return False
    return True
```

- Empty dict → invalid.
- Truthy `error` → invalid.
- Missing, zero, negative, or non-numeric duration → non-positive comparison can raise `TypeError` for `None`/strings; extractors always populate `Duration (s)` with ints (or 0), so this is safe in the pipeline. Direct callers with malformed dicts should normalize first.

**Naming compatibility:** `Duration (s)` and `duration (m:s)` keep historical mixed naming and are mapped to snake_case output columns in `_build_output_row()`. New metadata fields should be added to `empty_metadata()` and every extractor's return path (all start from `empty_metadata()`, so defaults propagate automatically).

#### `metadata/detector.py`

**Purpose:** deterministic, side-effect-free heuristics shared by all three extractors. No I/O, no network, no database. All string inputs pass through `_as_text()` so `None`/non-string values are tolerated.

##### `detect_video_type(title, description="")`

```python
title_lower = _as_text(title).lower()
description_lower = _as_text(description).lower()
full_text = f"{title_lower} {description_lower}"
```

| Flag | Keyword source | Keyword list |
| :--- | :--- | :--- |
| `is_official_video` | `full_text` | `official`, `video oficial`, `official video`, `official music video`, `vídeo oficial` |
| `is_lyric_video` | `title_lower` OR `"lyric" in full_text` | `lyric`, `lyrics`, `letra`, `letras`, `karaoke`, `lyric video`, `letra oficial`; plus any `lyric` in full text |
| `is_live_performance` | `full_text` | `live`, `en vivo`, `concert`, `performance`, `show`, `live performance`, `en concierto`, `directo` |
| `is_special_version` | `title_lower` | `remix`, `version`, `edit`, `mix`, `bootleg`, `rework`, `sped up`, `slowed`, `reverb`, `acoustic`, `acústico`, `piano version`, `instrumental` |

- Evidence is matched by substring, not word boundaries. `"live"` matches `"deliver"`/`"olive"` if those appear in title/description; `"show"` matches `"showcase"`; `"mix"` matches `"remix"` too. These are accepted heuristic tradeoffs.
- Official and live scan title + description; lyric and special-version scan title (lyric additionally the full text for `"lyric"` only) to reduce false positives from descriptions.
- Spanish keyword literals are functional data and must not be translated.
- `is_special_version` is returned but not persisted; the other three are persisted.

##### `detect_collaboration(title, artists_csv)`

```python
collab_patterns = [
    r"\sft\.\s", r"\sfeat\.\s", r"\sfeaturing\s", r"\sft\s",
    r"\scon\s", r"\swith\s", r"\s&\s", r"\sx\s", r"\s×\s",
    r"\(feat\.", r"\(ft\.", r"\(with", r"\[feat\.", r"\[ft\.",
]
is_collab = any(re.search(p, title_lower, re.IGNORECASE) for p in collab_patterns)

if artists_text:
    artist_count = artists_text.count("&") + artists_text.count(",") + 1
else:
    artist_count = 1
    if is_collab:
        artist_count = 2 + title_lower.count(" & ") + title_lower.count(" x ")

return {
    "is_collaboration": is_collab,
    "artist_count": min(artist_count, 10),
}
```

| Input condition | `is_collaboration` | `artist_count` |
| :--- | :--- | :--- |
| `artists_csv` non-empty | Based only on title regex; **not** inferred from CSV delimiters | `1 + count("&") + count(",")`, capped at 10 |
| `artists_csv` empty, title has collab pattern | `True` | `2 + count(" & ") + count(" x ")`, capped at 10 |
| `artists_csv` empty, no pattern | `False` | `1` |
| `artists_csv = "A, B"` and title has no pattern | `False` | `2` |

**Notable edge cases:**

- `artists_csv` `"A & B"` counts 2 artists even if title has no feat pattern; `is_collaboration` can be False while `artist_count` is 2. The fields are independent heuristics.
- `artists_csv` values with commas inside names (e.g. `"Tyler, The Creator"`) overcount artists.
- `feat` without a trailing period/space may not match depending on spacing; patterns require surrounding whitespace or parenthesised forms.
- The title count fallback only counts `" & "` and `" x "` (lowercase, spaced), not comma or `ft.`.
- Cap of 10 prevents outlier values from malformed CSV.

##### `detect_channel_type(channel_title)`

```python
channel_text = _as_text(channel_title)
if not channel_text:
    return {"channel_type": "unknown"}

ch = channel_text.lower()
if "vevo" in ch:
    return {"channel_type": "VEVO"}
if "topic" in ch:
    return {"channel_type": "Topic"}
if any(w in ch for w in [
    "records", "music", "label", "entertainment",
    "studios", "production", "presents", "network",
]):
    return {"channel_type": "Label/Studio"}
if any(w in ch for w in [
    "official", "oficial", "artist", "band", "singer",
    "musician", "rapper", "dj", "producer",
]):
    return {"channel_type": "Artist Channel"}
if any(w in ch for w in ["channel", "tv", "hd", "video", "videos"]):
    return {"channel_type": "User Channel"}
if " - " in channel_text or " | " in channel_text:
    return {"channel_type": "Artist Channel"}
return {"channel_type": "General"}
```

| Priority | Category | Trigger examples |
| :-: | :--- | :--- |
| 1 | `unknown` | Empty/None channel |
| 2 | `VEVO` | `ArtistVEVO` |
| 3 | `Topic` | `Artist - Topic` |
| 4 | `Label/Studio` | `Universal Music`, `Records`, `Studios`, `Network` |
| 5 | `Artist Channel` | `Official...`, `Band`, `DJ`, `Producer`, `Artist - Topic` variants not caught by Topic? (`Topic` wins earlier) |
| 6 | `User Channel` | `... Channel`, `... TV`, `... HD`, `Videos` |
| 7 | `Artist Channel` | Names containing `" - "` or `" | "` not caught above |
| 8 | `General` | Any other non-empty name |

Because matching is substring-based, common words like `"music"` classify many channels as `Label/Studio` before artist keywords are considered. The order is intentional and deterministic.

##### `parse_upload_season(publish_date)`

```python
date_text = _as_text(publish_date)
if len(date_text) < 10:
    return {"upload_season": "unknown"}
try:
    date = datetime.strptime(date_text[:10], "%Y-%m-%d")
    quarter = (date.month - 1) // 3 + 1
    return {"upload_season": f"Q{quarter}"}
except Exception:
    return {"upload_season": "unknown"}
```

- Only the first 10 characters are inspected; ISO datetimes such as `2026-12-24T10:00:00Z` work because the prefix is `YYYY-MM-DD`.
- Months 1–3 → Q1, 4–6 → Q2, 7–9 → Q3, 10–12 → Q4.
- Invalid calendar dates (`2026-02-30`) raise and return `unknown`.
- `None`, numbers, and short strings return `unknown`.

##### `detect_region_restrictions(content_details)`

```python
if not content_details:
    return {"region_restricted": False}
region = content_details.get("regionRestriction", {})
return {"region_restricted": bool(region.get("blocked") or region.get("allowed"))}
```

- A video is flagged restricted when YouTube returns either a `blocked` or an `allowed` region list (both indicate geo-gating).
- Non-dict truthy `content_details` would raise on `.get`; the API extractor passes the `contentDetails` dict from the response (or `{}`).
- This helper is exported but the API extractor currently computes the same boolean inline from `content.get("regionRestriction", {})`; the behavior is equivalent.

#### `metadata/redaction.py`

**Purpose:** make every persisted/logged error safe to store. Error strings go into the `error` column and CI logs, so redaction happens at the source.

```python
_CREDENTIAL_PARAM_PATTERN = re.compile(
    r"(?i)((?:^|[?&\s,;'\"(])(?:key|api_key|apikey|access_token|token)=)"
    r"[^&\s'\"<>]+"
)
_REDACTED = "[REDACTED]"

def sanitize_error(error: object, secrets: Iterable[str] = ()) -> str:
    message = str(error)
    for secret in secrets:
        if not secret or not isinstance(secret, str):
            continue
        variants = {
            secret,
            quote(secret, safe=""),
            quote_plus(secret, safe=""),
        }
        for variant in sorted(variants, key=len, reverse=True):
            if variant:
                message = message.replace(variant, _REDACTED)
    return _CREDENTIAL_PARAM_PATTERN.sub(rf"\1{_REDACTED}", message)
```

| Mechanism | What it catches | Examples |
| :--- | :--- | :--- |
| Explicit secret replacement | Raw secret, URL-percent-encoded (`quote`), plus-encoded (`quote_plus`) variants | `abc+123/xyz=` and `abc%2B123%2Fxyz%3D` → `[REDACTED]` |
| Query parameter regex | `key=`, `api_key=`, `apikey=`, `access_token=`, `token=` (case-insensitive) at start or after `?`, `&`, whitespace, comma, semicolon, quote, double quote, or `(` | `...?key=SECRET&part=snippet` → `...?key=[REDACTED]&part=snippet` |
| Preserved text | Non-sensitive diagnostics | `API error: video not found` unchanged |

Limitations:

- Query parameter redaction stops at `&`, whitespace, quotes, `<`, or `>`. It does not redact a secret after a fragment `#` unless the key matches one of the listed names; secrets embedded in paths or headers under other names are not detected.
- The regex value excludes `&`, whitespace, single/double quotes, `<`, `>`, but may consume closing punctuation such as `)` or `,` if adjacent; the replacement still hides the secret.
- Explicit secret matching is plain string replacement; very short secrets (e.g. `"a"`) would replace every occurrence of that character and corrupt diagnostics. API keys are long; callers should not pass trivial strings.
- Redaction is best-effort defense-in-depth; it is not a general DLP system. Never log raw request objects or environment dumps.

#### `metadata/extractors/__init__.py`

**Purpose:** facade re-exporting the three layer functions:

```python
from .api_extractor import fetch_metadata_via_api
from .ytdlp_extractor import fetch_metadata_via_ytdlp
from .selenium_extractor import fetch_metadata_via_selenium

__all__ = [
    "fetch_metadata_via_api",
    "fetch_metadata_via_ytdlp",
    "fetch_metadata_via_selenium",
]
```

The modules themselves are imported at package import time, but each imports optional third-party packages only inside its function. The Selenium extractor imports Selenium submodules inside its function; `selenium/__init__.py` uses lazy `__getattr__`.

#### `metadata/extractors/api_extractor.py` — Layer 1

```python
def fetch_metadata_via_api(url: str, artists_csv: str, api_key: str) -> dict:
```

##### Dependency handling

```python
try:
    import isodate
except ImportError:
    logger.info("   📦 Installing isodate...")
    subprocess.check_call(
        [sys.executable, "-m", "pip", "install", "isodate"],
        timeout=PIP_INSTALL_TIMEOUT,
    )
    import isodate

from googleapiclient.discovery import build
```

- `isodate` is auto-installed with `PIP_INSTALL_TIMEOUT`.
- **`googleapiclient` is not auto-installed here.** If `google-api-python-client` is missing, `from googleapiclient.discovery import build` raises `ModuleNotFoundError`; the orchestrator catches it as `API layer exception: ...` and falls through to Layer 2. `requirements.txt` installs `google-api-python-client==2.149.0`, so normal setups have it.
- `httplib2` is optional in the code: if importable, an HTTP object with `NETWORK_TIMEOUT` is passed to `build`; if not, `build` is called without an explicit HTTP timeout (the test-stub fallback).

##### Request and mapping

```python
metadata = empty_metadata()

video_id = extract_video_id(url)
if not video_id:
    metadata["error"] = "API: could not extract video_id from URL"
    return metadata

try:
    build_kwargs = {"developerKey": api_key}
    try:
        import httplib2
        build_kwargs["http"] = httplib2.Http(timeout=NETWORK_TIMEOUT)
    except ImportError:
        pass
    youtube = build("youtube", "v3", **build_kwargs)
    response = youtube.videos().list(
        part="snippet,contentDetails,statistics",
        id=video_id,
    ).execute()

    if not response.get("items"):
        metadata["error"] = "API: video not found"
        return metadata

    video = response["items"][0]
    snippet = video.get("snippet", {})
    stats = video.get("statistics", {})
    content = video.get("contentDetails", {})
    ...
except Exception as e:
    metadata["error"] = f"API error: {sanitize_error(e, (api_key,))}"
    return metadata
```

| API field | Metadata field | Transformation |
| :--- | :--- | :--- |
| `contentDetails.duration` | `Duration (s)`, `duration (m:s)` | `isodate.parse_duration(iso).total_seconds()` → `int`; formatted `f"{dur // 60}:{dur % 60:02d}"`. Empty duration leaves 0. Invalid ISO raises → caught as API error. |
| `statistics.likeCount` | `likes` | `int(stats.get("likeCount", 0))`; non-numeric raises → API error |
| `statistics.commentCount` | `comment_count` | `int(stats.get("commentCount", 0))` |
| `snippet.defaultAudioLanguage` | `audio_language` | First two chars uppercased, or `""` |
| `contentDetails.regionRestriction` | `region_restricted` | True if `blocked` or `allowed` truthy |
| `snippet.publishedAt` | `upload_date`, `upload_season` | First 10 chars; season via `parse_upload_season` |
| `snippet.title`, `snippet.description` | video type flags | `detect_video_type(title, description)` |
| `snippet.channelTitle` | `channel_type` | `detect_channel_type(channel)` |
| `snippet.title`, `artists_csv` | collaboration flags | `detect_collaboration(title, artists_csv)` |

**Important details:**

- The API extractor accepts the canonical URL from the orchestrator (it would work with other URL forms, but the orchestrator always passes `safe_url`).
- `videos.list` requests three parts in one call; `id` is the 11-character video ID, not the full URL.
- If `items` is empty, the error is `"API: video not found"` and the metadata remains defaults. The orchestrator treats this as invalid and moves on.
- If the video has no duration (rare), metadata returns with empty error and duration 0; `is_valid_result()` rejects it and the orchestrator appends `"API returned incomplete data"`.
- All exceptions inside the request/mapping block are caught and converted to a sanitized `"API error: ..."` string. This includes quota errors, network errors, JSON shape changes, non-numeric statistics, and invalid durations.
- The URL video ID uses the shared `utils.extract_video_id()` (not a local regex), satisfying the H-07 hardening.
- The API error string itself already includes `sanitize_error`, and the orchestrator sanitizes again when joining errors.

#### `metadata/extractors/ytdlp_extractor.py` — Layer 2

```python
YT_DLP_CLIENTS = ["android", "ios", "android_web", "web"]

def fetch_metadata_via_ytdlp(url: str, artists_csv: str = "") -> dict:
```

##### URL validation and dependency

```python
metadata = empty_metadata()
safe_url = normalize_youtube_url(url)
if safe_url is None:
    metadata["error"] = "yt-dlp: rejected non-YouTube URL"
    return metadata

try:
    import yt_dlp  # noqa: F401
except ImportError:
    logger.info("   📦 Installing yt-dlp...")
    subprocess.check_call(
        [sys.executable, "-m", "pip", "install", "yt-dlp"],
        timeout=PIP_INSTALL_TIMEOUT,
    )
    import yt_dlp  # noqa: F401
```

- Re-validates the URL even though the orchestrator already normalized it. Direct callers get the same allowlist protection.
- `yt-dlp` is auto-installed with a bounded timeout if missing (same as Phase 3's `ensure_ytdlp()`).

##### Client rotation loop

```python
errors = []

for client in YT_DLP_CLIENTS:
    ydl_opts = {
        "quiet": True,
        "skip_download": True,
        "socket_timeout": NETWORK_TIMEOUT,
        "extractor_args": {"youtube": {"player_client": [client]}},
    }

    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            info = ydl.extract_info(safe_url, download=False)

        if not info:
            errors.append(f"yt-dlp ({client}): no info returned")
            continue

        try:
            duration_s = int(info.get("duration") or 0)
        except (TypeError, ValueError):
            duration_s = 0
        if duration_s <= 0:
            errors.append(f"yt-dlp ({client}): missing or invalid duration")
            continue

        metadata["Duration (s)"] = duration_s
        metadata["duration (m:s)"] = f"{duration_s // 60}:{duration_s % 60:02d}"

        upload_date = info.get("upload_date")
        if upload_date:
            formatted = f"{upload_date[:4]}-{upload_date[4:6]}-{upload_date[6:8]}"
            metadata["upload_date"] = formatted
            metadata.update(parse_upload_season(formatted))

        title = info.get("title", "")
        description = info.get("description", "")
        channel = info.get("channel", "")

        metadata.update(detect_video_type(title, description))
        metadata.update(detect_channel_type(channel))
        metadata.update(detect_collaboration(title, artists_csv))

        return metadata

    except Exception as e:
        errors.append(f"yt-dlp ({client}): {e}")
        continue

metadata["error"] = " | ".join(errors) if errors else "yt-dlp: all clients failed"
return metadata
```

| Aspect | Detail |
| :--- | :--- |
| Client order | `android` → `ios` → `android_web` → `web`; stops at the first client yielding a positive duration |
| Options | `quiet=True`, `skip_download=True`, `socket_timeout=15`, YouTube extractor client override |
| Missing `info` | Error appended (`no info returned`), next client |
| Invalid/missing duration | Attempt converted to int; `TypeError`/`ValueError` → 0; `<= 0` appends `missing or invalid duration`, next client. This satisfies M-03 (truthy `info` without positive duration is not accepted). |
| Duration format | Total seconds → `M:SS` (hours become total minutes, e.g. `90:05`) |
| Upload date | yt-dlp returns `YYYYMMDD`; code slices into `YYYY-MM-DD` without validating digits/date. A malformed string can produce a non-calendar value, which `parse_upload_season` maps to `unknown` but `upload_date` keeps. |
| Fields not set | `likes`, `comment_count`, `audio_language`, `region_restricted` remain at zero defaults (only Layer 1 sets them) |
| Exception handling | Any exception per client is caught, appended, and rotation continues |
| Final error | Joined client errors, or `"yt-dlp: all clients failed"` if the loop produced no error strings (defensive) |
| Return | The same `metadata` dict is mutated and returned on success; on failure it has defaults plus `error` |

**Potential secret exposure:** yt-dlp exception strings are not sanitized inside the extractor; the orchestrator sanitizes the error text returned/caught before caching or persisting. Direct callers of `fetch_metadata_via_ytdlp()` should sanitize if they log the error.

#### `metadata/extractors/selenium_extractor.py` — Layer 3

```python
def fetch_metadata_via_selenium(url: str, artists_csv: str = "") -> dict:
```

##### Lazy imports

```python
from ..detector import (
    detect_channel_type, detect_collaboration, detect_video_type, parse_upload_season,
)
from ..selenium.browser import create_driver
from ..selenium.consent import handle_consent_dialog
from ..selenium.parser import extract_metadata_from_page
```

All Selenium-related imports happen inside the function, only when Layer 3 runs. The extractor module itself can be imported without Selenium.

##### Flow

```python
metadata = empty_metadata()
safe_url = normalize_youtube_url(url)
if safe_url is None:
    metadata["error"] = "Selenium: rejected non-YouTube URL"
    return metadata

errors = []
driver = None

try:
    driver = create_driver()
    driver.get(safe_url)

    handle_consent_dialog(driver)
    page_data = extract_metadata_from_page(driver)

    if page_data.get("duration_s"):
        metadata["Duration (s)"] = page_data["duration_s"]
        metadata["duration (m:s)"] = page_data["duration_ms"]

    if page_data.get("upload_date"):
        metadata["upload_date"] = page_data["upload_date"]
        metadata.update(parse_upload_season(page_data["upload_date"]))

    title = page_data.get("title", "")
    channel = page_data.get("channel", "")

    metadata.update(detect_video_type(title, ""))
    metadata.update(detect_channel_type(channel))
    metadata.update(detect_collaboration(title, artists_csv))

    return metadata

except Exception as e:
    errors.append(f"Selenium error: {e}")
    logger.warning(f"   ⚠️ Selenium layer failed: {e}")

finally:
    if driver is not None:
        try:
            driver.quit()
        except Exception:
            pass

if errors:
    metadata["error"] = " | ".join(errors)

return metadata
```

| Aspect | Detail |
| :--- | :--- |
| URL validation | Normalizes; rejects non-YouTube URLs before creating a browser |
| Driver lifecycle | `create_driver()`; `finally` always calls `driver.quit()` if a driver was created, swallowing quit errors |
| Navigation | `driver.get(safe_url)` waits for the page load up to the 30 s page-load timeout set in `browser.py` |
| Consent | `handle_consent_dialog(driver)` best-effort; does not raise if no dialog found |
| DOM extraction | `extract_metadata_from_page(driver)` returns partial dict |
| Duration | Stored only if truthy; `duration_ms` comes from the parser's formatted value |
| Upload date | Stored if present; season derived |
| Classification | Video type from title only (empty description), channel type, collaboration from title + `artists_csv` |
| Empty page data | Returns `empty_metadata()` with empty `error`; orchestrator rejects due to duration 0 and adds `"Selenium returned no data"` |
| Exceptions | Caught; error string appended and warning logged; extractor returns defaults + error |
| Not set | likes, comments, audio_language, region_restricted |
| Error sanitization | Not done in this extractor; orchestrator sanitizes when using the result. The warning log in the extractor could contain raw exception text (no API key is passed to Selenium, so no key is expected there). |

#### `metadata/selenium/__init__.py` — lazy facade

```python
__all__ = [
    "create_driver",
    "extract_metadata_from_page",
    "handle_consent_dialog",
    "get_user_agent",
    "parse_duration_text",
    "detect_channel_type",
    "detect_collaboration",
    "detect_video_type",
    "parse_upload_season",
]

def __getattr__(name: str):
    if name == "create_driver":
        from .browser import create_driver
        return create_driver
    if name == "extract_metadata_from_page":
        from .parser import extract_metadata_from_page
        return extract_metadata_from_page
    if name == "handle_consent_dialog":
        from .consent import handle_consent_dialog
        return handle_consent_dialog
    if name == "get_user_agent":
        from .utils import get_user_agent
        return get_user_agent
    if name == "parse_duration_text":
        from .utils import parse_duration_text
        return parse_duration_text
    if name == "detect_channel_type":
        from ..detector import detect_channel_type
        return detect_channel_type
    if name == "detect_collaboration":
        from ..detector import detect_collaboration
        return detect_collaboration
    if name == "detect_video_type":
        from ..detector import detect_video_type
        return detect_video_type
    if name == "parse_upload_season":
        from ..detector import parse_upload_season
        return parse_upload_season
    raise AttributeError(f"module 'selenium' has no attribute '{name}'")
```

- Importing `metadata.selenium` executes only the docstring, `__all__`, and `__getattr__` definition; no Selenium import occurs.
- Accessing `metadata.selenium.create_driver` triggers the import of `browser.py` (which still imports Selenium only inside `create_driver()`), not the Selenium package itself until `create_driver()` runs.
- Unknown attributes raise `AttributeError` as normal.
- The detector re-exports are convenience only; extractors import detector functions directly.

#### `metadata/selenium/browser.py` — WebDriver lifecycle

##### Constants and timeout helper

```python
_chromedriver_path: str | None = None
_chromedriver_lock = threading.Lock()

def _run_with_timeout(label: str, func, timeout: float):
    outcome = {}

    def worker():
        try:
            outcome["value"] = func()
        except BaseException as exc:
            outcome["error"] = exc

    thread = threading.Thread(target=worker, name=label, daemon=True)
    thread.start()
    thread.join(timeout)
    if thread.is_alive():
        raise TimeoutError(f"{label} timed out after {timeout} seconds")
    if "error" in outcome:
        raise outcome["error"]
    return outcome.get("value")
```

- Runs `func` in a daemon thread and waits up to `timeout` seconds.
- On timeout, raises `TimeoutError`; the daemon thread is left running in the background (Python cannot forcibly kill it), but it will not block process exit.
- Re-raises the original exception from the worker if it failed quickly (catches `BaseException` to propagate).
- Used only for ChromeDriver installation.

##### `_get_chromedriver_path()`

```python
global _chromedriver_path
if _chromedriver_path is not None:
    return _chromedriver_path
with _chromedriver_lock:
    if _chromedriver_path is None:
        try:
            from webdriver_manager.chrome import ChromeDriverManager
        except ImportError:
            logger.info("   📦 Installing webdriver-manager...")
            subprocess.check_call(
                [sys.executable, "-m", "pip", "install", "webdriver-manager"],
                timeout=PIP_INSTALL_TIMEOUT,
            )
            from webdriver_manager.chrome import ChromeDriverManager
        _chromedriver_path = _run_with_timeout(
            "ChromeDriver install",
            lambda: ChromeDriverManager().install(),
            DRIVER_INSTALL_TIMEOUT,
        )
        logger.debug(f"   🔧 ChromeDriver installed at: {_chromedriver_path}")
return _chromedriver_path
```

- Process-wide singleton: one ChromeDriver install/download per process, reused for every video.
- Double-checked locking with `_chromedriver_lock`; a second thread waits and then sees the cached path.
- `webdriver-manager` is auto-installed on demand with `PIP_INSTALL_TIMEOUT`.
- Download/install is bounded by `DRIVER_INSTALL_TIMEOUT`.
- If install fails or times out, the exception propagates out of `create_driver()`, is caught by the Selenium extractor, and the row is marked with an error.
- `logger.debug` is not shown at the configured `INFO` level.

##### `create_driver()`

```python
try:
    from selenium import webdriver
    from selenium.webdriver.chrome.options import Options
    from selenium.webdriver.chrome.service import Service
except ImportError:
    logger.info("   📦 Installing selenium...")
    subprocess.check_call(
        [sys.executable, "-m", "pip", "install", "selenium"],
        timeout=PIP_INSTALL_TIMEOUT,
    )
    from selenium import webdriver
    from selenium.webdriver.chrome.options import Options
    from selenium.webdriver.chrome.service import Service

chrome_options = Options()
chrome_options.add_argument("--headless=new")
chrome_options.add_argument("--disable-dev-shm-usage")
chrome_options.add_argument("--disable-gpu")
chrome_options.add_argument("--window-size=1920,1080")
chrome_options.add_argument(f"--user-agent={get_user_agent()}")

service = Service(_get_chromedriver_path())
driver = webdriver.Chrome(service=service, options=chrome_options)
try:
    driver.set_page_load_timeout(30)
except Exception:
    try:
        driver.quit()
    except Exception:
        pass
    raise

return driver
```

| Option | Purpose |
| :--- | :--- |
| `--headless=new` | Headless Chrome for servers/CI |
| `--disable-dev-shm-usage` | Avoids small `/dev/shm` crashes in containers |
| `--disable-gpu` | Avoids GPU init issues on headless hosts |
| `--window-size=1920,1080` | Desktop viewport |
| `--user-agent=...` | Realistic UA from `get_user_agent()` |

- `selenium` is auto-installed with timeout if missing.
- ChromeDriver path comes from the singleton.
- If `webdriver.Chrome(...)` itself raises, no driver object exists to quit; exception propagates.
- If `set_page_load_timeout(30)` raises, the newly created driver is quit (errors swallowed) and the exception re-raised. This is the post-creation setup cleanup guarantee.
- Page-load timeout is 30 seconds; element waits inside `parser.py` are separate (10 s per field) and consent wait is 3 s per selector.
- Chrome's sandbox is left enabled; `--no-sandbox` is **not** added. On a host where Chrome cannot use its sandbox (e.g. certain containers as root), driver creation fails and Layer 3 records an error. Running the workflow on a normal GitHub runner and local non-root users is the expected environment.

#### `metadata/selenium/consent.py` — cookie consent

```python
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

if wait is None:
    wait = WebDriverWait(driver, 3)

consent_selectors = [
    "button[aria-label*='Accept all']",
    "button[aria-label*='Aceptar todo']",
    "form[action*='consent'] button[type='submit']",
]
for selector in consent_selectors:
    try:
        btn = wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, selector)))
        btn.click()
        logger.debug(f"   🍪 Consent dialog accepted via: {selector}")
        return True
    except Exception:
        continue

xpath_selectors = [
    "//button[contains(., 'Accept all')]",
    "//button[contains(., 'Aceptar todo')]",
    "//button[contains(., 'Accept')]",
    "//button[contains(., 'Aceptar')]",
    "//button[contains(., 'I agree')]",
    "//button[contains(., 'Acepto')]",
    "//ytd-button-renderer[contains(., 'Accept all')]",
    "//ytd-button-renderer[contains(., 'Aceptar todo')]",
]
...
```

| Aspect | Detail |
| :--- | :--- |
| Wait | Caller-provided wait or a new `WebDriverWait(driver, 3)` |
| CSS selectors | 3 (aria-label English/Spanish, consent form submit) |
| XPath selectors | 8 (button text English/Spanish and YouTube renderer variants) |
| Failure handling | Each selector exception is swallowed; next selector tried |
| No dialog | Returns `False`; extraction proceeds |
| Success | Clicks the first clickable match and returns `True` |
| Language literals | Spanish labels are functional data for regional consent dialogs |

**Timing:** `wait.until()` is called fresh for each failed selector. With a 3-second timeout, the worst case when no consent dialog exists is roughly 11 × 3 = 33 seconds before extraction begins (element lookup usually fails faster only if the element is absent; Selenium polls until timeout). This is a real latency cost of Layer 3 on pages without a consent dialog.

#### `metadata/selenium/parser.py` — watch-page DOM extraction

```python
wait = WebDriverWait(driver, 10)
data = {}

try:
    title_el = wait.until(
        EC.presence_of_element_located(
            (By.CSS_SELECTOR, "h1.ytd-video-primary-info-renderer")
        )
    )
    data["title"] = title_el.text
except Exception as e:
    logger.debug(f"   ⚠️ Selenium: could not extract title: {e}")

try:
    dur_el = wait.until(
        EC.presence_of_element_located((By.CSS_SELECTOR, "span.ytp-time-duration"))
    )
    data["duration_s"] = parse_duration_text(dur_el.text)
    if data["duration_s"]:
        data["duration_ms"] = f"{data['duration_s'] // 60}:{data['duration_s'] % 60:02d}"
except Exception as e:
    logger.debug(f"   ⚠️ Selenium: could not extract duration: {e}")

try:
    channel_el = wait.until(
        EC.presence_of_element_located((By.CSS_SELECTOR, "a.ytd-channel-name"))
    )
    data["channel"] = channel_el.text
except Exception as e:
    logger.debug(f"   ⚠️ Selenium: could not extract channel: {e}")

try:
    date_el = driver.find_element(
        By.CSS_SELECTOR, "meta[itemprop='datePublished']"
    )
    date_str = date_el.get_attribute("content")[:10]
    if date_str:
        data["upload_date"] = date_str
except Exception as e:
    logger.debug(f"   ⚠️ Selenium: could not extract upload date: {e}")

return data
```

| Field | Selector | Wait | Notes |
| :--- | :--- | :--- | :--- |
| `title` | `h1.ytd-video-primary-info-renderer` | 10 s presence | YouTube DOM selector may change |
| `duration_s` / `duration_ms` | `span.ytp-time-duration` | 10 s presence | Text parsed by `parse_duration_text()` |
| `channel` | `a.ytd-channel-name` | 10 s presence | Text |
| `upload_date` | `meta[itemprop='datePublished']` | No wait; immediate `find_element` | Reads `content` attribute, first 10 chars |

- Best-effort: each field has its own `try/except`; missing fields are omitted from the returned dict and logged at debug.
- The four waits can add up to 40 seconds if all selectors are missing, in addition to consent and page load.
- `date_el.get_attribute("content")` returning `None` would make `[:10]` raise `TypeError`; caught by the date block, so upload date is simply omitted.
- Returned keys are subset of `title`, `duration_s`, `duration_ms`, `channel`, `upload_date`; the extractor applies defaults for missing keys.

#### `metadata/selenium/utils.py` — browser and duration helpers

##### `get_user_agent()`

```python
_user_agent: str | None = None

def get_user_agent() -> str:
    global _user_agent
    if _user_agent is not None:
        return _user_agent

    chrome_version = "126"
    try:
        if platform.system() == "Linux":
            result = subprocess.run(
                ["google-chrome", "--version"],
                capture_output=True, text=True, timeout=2
            )
            if result.returncode == 0:
                match = re.search(r"(\d+)\.\d+\.\d+\.\d+", result.stdout)
                if match:
                    chrome_version = match.group(1)
        elif platform.system() == "Darwin":
            result = subprocess.run(
                ["/Applications/Google Chrome.app/Contents/MacOS/Google Chrome", "--version"],
                capture_output=True, text=True, timeout=2
            )
            if result.returncode == 0:
                match = re.search(r"(\d+)\.\d+\.\d+\.\d+", result.stdout)
                if match:
                    chrome_version = match.group(1)
    except Exception:
        pass

    _user_agent = (
        f"Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
        f"AppleWebKit/537.36 (KHTML, like Gecko) "
        f"Chrome/{chrome_version}.0.0.0 Safari/537.36"
    )
    return _user_agent
```

- Cached per process in `_user_agent`.
- Linux/macOS probe the installed Google Chrome version with a 2-second timeout; failures are swallowed.
- The UA platform string is always `Windows NT 10.0; Win64; x64`, even when the browser runs on Linux/macOS. Only the Chrome major version is adapted. That is intentional spoofing, not an OS detection bug.
- Falls back to Chrome major version `126` when probing fails or on other platforms.
- On Windows the Chrome-version probe is skipped and the fallback version is used. This does not prevent local Windows execution; GitHub Actions (`ubuntu-latest`) remains the intended environment.

##### `parse_duration_text(text)`

```python
if not text:
    return 0

text = text.strip()

if ":" in text:
    parts = text.split(":")
    try:
        if len(parts) == 2:
            return int(parts[0]) * 60 + int(parts[1])
        elif len(parts) == 3:
            return int(parts[0]) * 3600 + int(parts[1]) * 60 + int(parts[2])
    except ValueError:
        pass

if text.isdigit():
    return int(text)

total = 0
try:
    for match in re.finditer(r"(\d+)\s*([hms])", text, re.IGNORECASE):
        value = int(match.group(1))
        unit = match.group(2).lower()
        if unit == "h":
            total += value * 3600
        elif unit == "m":
            total += value * 60
        elif unit == "s":
            total += value
    if total > 0:
        return total
except Exception:
    pass

return 0
```

| Input | Output |
| :--- | :--- |
| `""` / `None` | `0` |
| `"3:47"` | `227` |
| `"1:02:03"` | `3723` |
| `"45"` | `45` |
| `"1h 30m 15s"` | `5415` |
| `"30m 15s"` | `1815` |
| `"1h 15s"` | `3615` |
| `"1:2:3:4"` (4 parts) | falls through; not digits; regex finds none → `0` |
| `"abc"` | `0` |
| `"1:xx"` | colon parse fails, regex none → `0` |

- No support for negative durations or fractional seconds.
- Regex text form accepts uppercase units due to `re.IGNORECASE` and arbitrary whitespace between number and unit.
- Bare `"0"` returns `0`; `"0:00"` returns `0`; text form with total 0 returns `0`.

---

### 7. Shared Utilities — `utils/__init__.py`

**Purpose:** generic helpers with no project imports, shared by storage and metadata.

#### SQL identifier quoting

```python
def quote_identifier(identifier: str) -> str:
    return '"' + identifier.replace('"', '""') + '"'
```

`storage.naming.quote_ident()` implements the same logic independently (importing the top-level utility into naming would be possible, but the duplication keeps `naming.py` self-contained and dependency-free). Both double any embedded double quote and wrap the identifier in double quotes.

#### YouTube video ID extraction

```python
_VIDEO_ID_PATTERN = re.compile(r"^[0-9A-Za-z_-]{11}$")

def extract_video_id(url: str) -> str | None:
    if not url:
        return None
    match = re.search(r"(?:v=|\/)([0-9A-Za-z_-]{11})(?:[^\w-]|$)", url)
    return match.group(1) if match else None
```

- Recognizes `watch?v=<id>`, path-based IDs (`youtu.be/<id>`, `/shorts/<id>`, `/embed/<id>`, `/live/<id>`, `/v/<id>`), and similar URL shapes.
- Requires exactly 11 ID characters followed by a non-word, non-hyphen boundary or end of string. A 12-character ID does not match because the 12th character is a word character or hyphen, so the pattern cannot stop at 11; this is the H-07 fix for silent truncation.
- **Note:** `extract_video_id()` is a loose extractor, not a URL validator. It will extract an ID-like substring from a non-YouTube URL. The orchestrator always calls `normalize_youtube_url()` first; direct callers needing security should do the same.

#### YouTube URL normalization and allowlist

```python
_YOUTUBE_HOSTS = frozenset({
    "youtube.com",
    "www.youtube.com",
    "m.youtube.com",
    "music.youtube.com",
    "youtu.be",
    "www.youtu.be",
})
_YOUTUBE_PATH_PREFIXES = frozenset({"shorts", "embed", "live", "v"})

def normalize_youtube_url(url: str) -> str | None:
    if not isinstance(url, str):
        return None
    raw = url.strip()
    if not raw:
        return None
    try:
        parts = urlsplit(raw)
        port = parts.port
    except ValueError:
        return None
    if parts.scheme.lower() not in {"http", "https"}:
        return None
    if parts.username is not None or parts.password is not None:
        return None
    if port is not None:
        return None
    host = (parts.hostname or "").lower().rstrip(".")
    if host not in _YOUTUBE_HOSTS:
        return None

    segments = [segment for segment in parts.path.split("/") if segment]
    video_id = None
    if host in {"youtu.be", "www.youtu.be"}:
        if len(segments) == 1 and _VIDEO_ID_PATTERN.fullmatch(segments[0]):
            video_id = segments[0]
    elif segments == ["watch"]:
        values = parse_qs(parts.query).get("v", [])
        if len(values) == 1 and _VIDEO_ID_PATTERN.fullmatch(values[0]):
            video_id = values[0]
    elif (
        len(segments) == 2
        and segments[0] in _YOUTUBE_PATH_PREFIXES
        and _VIDEO_ID_PATTERN.fullmatch(segments[1])
    ):
        video_id = segments[1]
    if video_id is None:
        return None
    return f"https://www.youtube.com/watch?v={video_id}"
```

| Rule | Detail |
| :--- | :--- |
| Input type | Must be `str`; `None`, ints, etc. → `None` |
| Whitespace | Leading/trailing stripped |
| Scheme | `http` or `https` (case-insensitive) only |
| Credentials | Any `username` or `password` in URL → rejected |
| Port | Any explicit port → rejected (even `:443`) |
| Host | Lowercased, trailing dots stripped; must be in the exact allowlist. Subdomains such as `gaming.youtube.com` are rejected. |
| `youtu.be` | Path must be exactly one segment and a valid 11-char ID |
| Watch URL | Path must be exactly `/watch`; query must contain exactly one `v` value and it must be a valid ID. Extra query params (e.g. `&t=10s`, `&list=...`, `&si=...`) are allowed and dropped. |
| Path forms | Exactly two segments: `shorts`, `embed`, `live`, or `v` followed by a valid ID. Extra trailing segments are rejected. |
| Other hosts/paths | `youtube.com/<id>` or `/playlist?...` → rejected |
| Output | Canonical `https://www.youtube.com/watch?v=<id>` |

**What gets discarded:** playlist/list IDs, timestamps (`t`), share tracking (`si`), `feature`, `ab_channel`, and any other query parameters are dropped from the canonical URL used for API/yt-dlp/browser calls. Fragments are ignored by `urlsplit`/path logic.

---

### 8. Cross-cutting behavior summary

| Concern | Where implemented | Behavior |
| :--- | :--- | :--- |
| Discovery | `phases/discover.py` | Latest numeric week file; regular files only; revalidate selection |
| Input validation | `storage/input_repository.py` | Required columns; chart table names validated; no source writes |
| Catalog degradation | `storage/catalog_repository.py` | Missing file/table/columns → defaults, never stops enrichment |
| URL security | `utils/__init__.py` | Scheme/host/credential/port allowlist; canonical output; shared ID extraction |
| Metadata fallback | `metadata/orchestrator.py` | API → yt-dlp → Selenium; stop at first positive-duration, error-free result |
| Failure caching | `metadata/cache.py` | Valid video IDs cache both successes and final failures |
| Error safety | `metadata/redaction.py` | Secret values and credential query params → `[REDACTED]` |
| Timeouts | `config.py` + extractors/browser/runtime | 120 s pip, 15 s network, 120 s driver install, 30 s page load |
| Output freshness | `output_repository.py` | Fresh temp DB; per-run tables; atomic replace; summary allowed set |
| Output failure safety | `output_repository.py` + orchestrator | `abort()` on Phase 5/6 failure; previous final DB preserved |
| Cleanup | repositories, extractor, browser | `closing()` cursors; connection context manager; WebDriver `finally`; temp file deletion |
| API-key prompt | `pipeline/orchestrator.py` | CI/non-TTY/EOF continue; interactive `n` exits 0 |
| Summary | `storage/summary.py` + `phases/summarize.py` | Totals, percentages, distinct counts, per-table breakdown; restricted to current-run tables |

---

## 📊 Data Flow Diagram

### End-to-end pipeline flow

```mermaid
flowchart TD
    subgraph INPUTS["Inputs (read-only usage)"]
        S1["Script 1<br/>youtube_charts_YYYY-Www.db<br/>(latest week discovered)"]
        S1T["chart_data / chart_data_global /<br/>chart_data_&lt;country&gt;"]
        S2["Script 2.2<br/>build_song.db"]
        CAT["artist_track<br/>id, artist_names, track_name,<br/>artist_country, genre, macro_genre,<br/>genre_scene, artists_found"]
        S1 --> S1T
        S2 --> CAT
    end

    subgraph PHASES["Script 3 pipeline phases"]
        P1["Phase 1 · discover.py<br/>find_latest_chart_db()<br/>numeric (year, week) sort"]
        P2["Phase 2 · load_catalog.py<br/>CatalogRepository.load()<br/>in-memory lookup"]
        P3["Phase 3 · runtime.py<br/>ensure_ytdlp()"]
        P4["Phase 4 · load_charts.py<br/>ChartInputRepository.load_all()<br/>validate + dedup by Rank"]
        P5["Phase 5 · prepare_output.py<br/>OutputRepository.open()<br/>create_all_tables()"]
        P6["Phase 6 · enrich.py<br/>for each song: fetch → resolve → build → insert"]
        P7["Phase 7 · summarize.py<br/>fetch_summary_stats() + print_summary()"]
    end

    S1T --> P1 --> P4
    S1T --> P4
    CAT --> P2 --> P6
    P3 --> P6
    P4 --> P6
    P4 --> P5
    P5 -->|"opened temp repository + mapping"| P6

    subgraph META["metadata/ · fetch_video_metadata(url, artists_csv, YOUTUBE_API_KEY)"]
        VAL["validate URL<br/>normalize_youtube_url()<br/>extract_video_id()"]
        CACHE{"video_id in cache?"}
        L1["Layer 1 · API v3<br/>if YOUTUBE_API_KEY"]
        L2["Layer 2 · yt-dlp<br/>android → ios → android_web → web"]
        L3["Layer 3 · Selenium<br/>headless Chrome + DOM parser"]
        AGG["aggregate sanitized errors<br/>cache failure"]
        STORE["set_cached(video_id, result)"]
        VAL --> CACHE
        CACHE -->|hit| RET["return cached result<br/>(success or failure)"]
        CACHE -->|miss| L1
        L1 -->|valid| STORE
        L1 -->|skip/invalid| L2
        L2 -->|valid| STORE
        L2 -->|invalid| L3
        L3 -->|valid| STORE
        L3 -->|invalid| AGG --> STORE
        STORE --> RET
    end

    P6 --> VAL
    RET --> P6

    P6 -->|"insert_row() into enriched_songs_&lt;suffix&gt;<br/>no per-row commit"| TEMP[("hidden temp DB<br/>.&lt;stem&gt;_enriched.*.tmp")]
    TEMP -->|"OutputRepository.close()<br/>commit + os.replace()"| FINAL[("published DB<br/>charts_archive/3_enrich-chart-data/<br/>&lt;stem&gt;_enriched.db")]
    FINAL -->|"open_existing()"| P7
    P7 --> CONSOLE["stdout summary<br/>totals, diversity, errors,<br/>catalog coverage, per-table counts"]
    TEMP -.->|"any Phase 5/6 exception<br/>abort(): rollback + unlink"| PRESERVED["previous final DB preserved"]
```

### Metadata layer sequence

```mermaid
sequenceDiagram
    autonumber
    participant E as enrich.py
    participant O as metadata/orchestrator.py
    participant U as utils/__init__.py
    participant C as metadata/cache.py
    participant A as api_extractor.py
    participant Y as ytdlp_extractor.py
    participant S as selenium_extractor.py
    participant R as metadata/redaction.py

    E->>O: fetch_video_metadata(url, artists_csv, YOUTUBE_API_KEY)
    O->>O: check non-empty string URL
    alt empty/invalid input
        O-->>E: empty_metadata + "Invalid input: ..." (not cached)
    end
    O->>U: normalize_youtube_url(url)
    alt host/scheme/path not allowed
        O-->>E: empty_metadata + "Invalid input: URL is not an allowed YouTube URL" (not cached)
    end
    O->>U: extract_video_id(safe_url)
    O->>C: get_cached(video_id)
    alt cache hit
        C-->>O: shallow copy
        O-->>E: cached metadata
    end
    opt YOUTUBE_API_KEY non-empty
        O->>A: fetch_metadata_via_api(safe_url, artists_csv, api_key)
        A-->>O: metadata dict
        alt valid result
            O->>R: sanitize_error(error, (api_key,))
            O->>C: set_cached(video_id, api_metadata)
            O-->>E: api_metadata
        else invalid / exception
            O->>R: sanitize error + API key
        end
    end
    O->>Y: fetch_metadata_via_ytdlp(safe_url, artists_csv)
    Y-->>O: metadata dict
    alt valid result
        O->>C: set_cached(video_id, metadata)
        O-->>E: metadata
    else all clients failed
        O->>R: sanitize yt-dlp error
    end
    O->>S: fetch_metadata_via_selenium(safe_url, artists_csv)
    S-->>O: metadata dict
    alt valid result
        O->>C: set_cached(video_id, metadata)
        O-->>E: metadata
    else failed
        O->>R: sanitize Selenium error
    end
    O->>R: sanitize " | ".join(errors)
    O->>C: set_cached(video_id, failure metadata)
    O-->>E: metadata with non-empty error
```

### Request lifecycle in words

1. **Launch.** The operator runs `python -m scripts.3_enrich_chart_data`, the workflow runs the same module with `YOUTUBE_API_KEY` and `GITHUB_ACTIONS=true`, or a caller invokes `run_pipeline()` / `main()` programmatically.
2. **Prompt gate.** `main()` checks `IN_GITHUB_ACTIONS`, `YOUTUBE_API_KEY`, and TTY status. Without a key it either warns and continues automatically (CI/non-TTY/EOF) or asks `Continue anyway? (y/n):`.
3. **Discovery.** `discover.find_latest_chart_db()` scans `INPUT_DB_DIR`, keeps regular files whose names full-match `youtube_charts_YYYY-Www.db`, and selects the highest numeric `(year, week)`. Failure logs an error and returns exit code `1`.
4. **Catalog load.** `CatalogRepository.load()` reads `artist_track` from `build_song.db` into a dictionary. Missing catalog or table yields `{}`; legacy schemas substitute `NULL` for missing `genre`/`genre_scene`.
5. **Dependency check.** `ensure_ytdlp()` imports `yt_dlp`; if missing it runs `pip install yt-dlp` with a 120 s timeout.
6. **Chart read.** `ChartInputRepository.load_all()` discovers chart tables in processing order, validates required columns, deduplicates by `Rank` keeping the lowest rowid, converts rows to dicts, and sorts by numeric rank.
7. **Output preparation.** `OutputRepository.open()` creates a hidden temp DB and computes the final path. `create_all_tables()` drops/recreates one enriched table per source table and its four indexes, returning the `source → enriched` mapping.
8. **Enrichment loop.** For each song in order:
   - `fetch_video_metadata(url, artists_csv, YOUTUBE_API_KEY)` validates/normalizes the URL, checks the video-ID cache, and runs API → yt-dlp → Selenium until a valid result. Success and final failure are cached.
   - `CatalogRepository.resolve(lookup, artists_csv, track_name)` returns six catalog fields or defaults.
   - `_build_output_row()` merges six mapped chart columns, metadata fields, catalog fields, and a sanitized error.
   - `OutputRepository.insert_row(out_table, row)` executes a parameterized INSERT in the temp DB (no commit).
   - The console prints a per-song badge; the loop sleeps 0.1 s.
9. **Publish or abort.** On success, `OutputRepository.close()` commits, closes, and atomically replaces `<stem>_enriched.db` with the temp DB. On exception, `run_pipeline()` logs the failure, returns `1`, and the `finally` block calls `abort()` to rollback/close/unlink the temp DB.
10. **Summary.** A new `OutputRepository` reopens the published DB via `open_existing()`, and `print_summary()` computes statistics restricted to `set(table_mapping.values())`.
11. **Exit.** `run_pipeline()` returns `0`; `__main__.py` passes it to `sys.exit()`.

### Data transformations at each boundary

| Boundary | Input shape | Output shape | Transformation |
| :--- | :--- | :--- | :--- |
| Chart DB → `songs_by_table` | SQLite rows in `chart_data*` | `dict[table, list[dict]]` | Discover/validate tables; dedup by `Rank` (lowest rowid); sort ranks; keep all source columns |
| Catalog DB → `catalog_lookup` | `artist_track` rows | `dict[(artist_names, track_name), (id, country, genre, macro, scene, found)]` | Column probing; NULL row skipping; coercion/defaults; first-5 logging |
| Chart song + catalog → output row | Raw dict + 6-tuple | Dict with 27 insert keys | Six chart fields mapped; metadata fields copied; catalog fields merged; error sanitized |
| Output row → temp DB | Python dict | SQLite row in `enriched_songs_<suffix>` | Parameterized INSERT with fixed column order; `processed_at` filled by SQLite |
| Temp DB → final DB | Temp file | Published file | `commit()`, `close()`, `os.replace()` |
| Final DB → summary | Enriched tables | Stats dict + console lines | Per-table `COUNT(*)`, aggregate counts, distinct sets, percentages |

### Flow invariants

- The source chart DB and catalog DB are only read; no connection executes `INSERT`, `UPDATE`, `DELETE`, `CREATE`, `ALTER`, or `DROP` against them.
- A final output DB is never written directly; all writes target a temp file in the same directory.
- A row is inserted into the output table matching its source table; table identity is never mixed.
- Metadata cache is keyed by canonical `video_id`, not by URL string or chart row, so equivalent YouTube URL forms share an entry.
- Invalid input URLs never reach an extractor and are never cached.
- Summary statistics never include tables outside the current run's mapping, even if a stale enriched table somehow existed in the connection.

### Edge cases visible in the flow

| Case | Flow behavior |
| :--- | :--- |
| Latest chart DB has only legacy `chart_data` | One output table `enriched_songs_legacy` |
| Latest chart DB has `chart_data_global` + six countries | Seven output tables; processing order global first, then alphabetical countries |
| Same song in global and US charts | Two output rows (one per table); metadata fetched once and cached |
| Invalid URL in a chart row | `fetch_video_metadata` returns `Invalid input: ...`; row written with defaults and non-empty `error`; invalid URL not cached |
| Video fails all layers | Row written with zero metadata/defaults and joined sanitized error; failure cached for later charts |
| Catalog file missing | `load_catalog` returns `{}`; all rows get `id=NULL`, `Unknown`, `Pop`, `0/0`; run continues |
| Catalog lacks `genre`/`genre_scene` columns | Load succeeds with `NULL` expressions; those fields become `Unknown` |
| Enrichment raises midway | Temp DB aborted; previous final DB preserved; process exit `1` |
| Zero songs in chart tables | Empty enriched tables created; summary prints 0 and success banner; exit `0` |
| Existing enriched DB from previous run | Replaced atomically on success; untouched on failure |
| Process killed during enrichment | No `abort()` runs; previous final DB remains; hidden `.tmp` file may remain and needs manual cleanup |

---

## 🗄️ Data Model and Schemas

Script 3 touches three SQLite schemas: the Script 1 chart input, the Script 2.2 catalog input, and its own enriched output. It owns no persistent schema of its own beyond the output tables created per run.

### 1. Input: Script 1 chart tables (`chart_data` family)

**Database file:** `charts_archive/1_download-chart/databases/youtube_charts_YYYY-Www.db` (latest week only).

**Table discovery:** every table in `sqlite_master` whose name matches `chart_data` or `chart_data_<suffix>` (and passes `validate_chart_table_name`). One weekly database contains either the legacy single table or the multi-country family, or in principle a mix.

**Required columns:**

| Column | Type in Script 1 | Used by Script 3? | Requirement |
| :--- | :--- | :--- | :--- |
| `Rank` | INTEGER | Dedup/order and output `rank` | Required |
| `Artist Names` | TEXT | Catalog key, collaboration heuristic, output `artist_names` | Required |
| `Track Name` | TEXT | Catalog key, progress display, output `track_name` | Required |
| `YouTube URL` | TEXT | Metadata retrieval; output `youtube_url` | Required |

**Optional columns** (documented in `CHART_OPTIONAL_COLUMNS`, not validated, read only if mapped):

| Column | Type | Used by Script 3? | Destination |
| :--- | :--- | :--- | :--- |
| `Previous Rank` | INTEGER | No | Dropped |
| `Periods on Chart` | INTEGER | Yes | `periods_on_chart` |
| `Views` | INTEGER | Yes | `views` |
| `Views Raw` | TEXT | No | Dropped |
| `Growth` | TEXT | No | Dropped |
| `download_date` | TEXT | No | Dropped |
| `download_time` | TEXT | No | Dropped |
| `week_id` | TEXT | No | Dropped |
| `timestamp` | TEXT | No | Dropped |
| `is_synthetic` | INTEGER | No | Dropped |

**Representative Script 1 schema** (from current weekly databases):

```sql
CREATE TABLE chart_data_global (
    "Rank" INTEGER,
    "Previous Rank" INTEGER,
    "Track Name" TEXT,
    "Artist Names" TEXT,
    "Periods on Chart" INTEGER,
    "Views" INTEGER,
    "Views Raw" TEXT,
    "Growth" TEXT,
    "YouTube URL" TEXT,
    "download_date" TEXT,
    "download_time" TEXT,
    "week_id" TEXT,
    "timestamp" TEXT,
    "is_synthetic" INTEGER
);
```

Legacy weeks may lack `Views Raw` and `is_synthetic`; the repository accepts any superset of the four required columns.

**Deduplication semantics:**

```sql
SELECT * FROM "chart_data_us"
WHERE rowid IN (
    SELECT MIN(rowid) FROM "chart_data_us" GROUP BY "Rank"
)
ORDER BY "Rank"
```

- One row per distinct `Rank` value within the table; the first inserted row (lowest rowid) wins.
- `NULL` ranks are grouped together and reduced to one row.
- Deduplication is per table; the same song in several tables yields several enriched rows.
- The query assumes a normal rowid table; a `WITHOUT ROWID` source table would fail on `rowid`.

**Synthetic rows:** Script 3 does not inspect `is_synthetic`. If Script 1 wrote a synthetic fallback chart, those rows are enriched like real rows. This matches Script 2.2's behavior and is documented as an operational consideration.

### 2. Input: Script 2.2 song catalog (`build_song.db`)

**Database file:** `charts_archive/2_2.build-song-catalog/build_song.db`.

**Table:** `artist_track`.

```sql
CREATE TABLE artist_track (
    id                 INTEGER PRIMARY KEY AUTOINCREMENT,
    artist_names       VARCHAR(200) NOT NULL,
    track_name         VARCHAR(200) NOT NULL,
    artist_country     TEXT NOT NULL,
    genre              TEXT NOT NULL DEFAULT 'Multi-genre',
    macro_genre        TEXT NOT NULL DEFAULT 'Multi-genre',
    genre_scene        TEXT NOT NULL DEFAULT 'Multi-scene',
    resolution_version TEXT NOT NULL DEFAULT '',
    artists_found      TEXT
)
```

Script 3 reads only the columns below; `resolution_version` is **not** read or persisted:

| Catalog column | Read by Script 3? | Lookup/output field | Default if NULL/empty | Notes |
| :--- | :--- | :--- | :--- | :--- |
| `artist_names` | Yes | Key part → `artist_names`? No, output `artist_names` comes from the chart, not the catalog | Skipped if NULL | Natural key part |
| `track_name` | Yes | Key part | Skipped if NULL | Natural key part |
| `id` | Yes | `id` | `NULL` | Integer coerced; booleans/invalid → NULL |
| `artist_country` | Yes | `artist_country` | `Unknown` | Values like `Multi-country` pass through |
| `genre` | Yes if column exists | `genre` | `Unknown` | Legacy catalogs without column yield `NULL` → `Unknown` |
| `macro_genre` | Yes | `macro_genre` | `Pop` | Note: Script 2.2 default for new rows is `Multi-genre`, but Script 3's missing-value fallback is `Pop` |
| `genre_scene` | Yes if column exists | `genre_scene` | `Unknown` | Legacy catalogs without column yield `NULL` → `Unknown` |
| `artists_found` | Yes | `artists_found` | `0/0` | Format `matched/total` produced by Script 2.2 |
| `resolution_version` | No | Not persisted | — | Out of scope for enrichment |

**Natural key:** `(artist_names, track_name)`, matched exactly after coercion. Chart values come from Script 1; Script 2.2 stores the same raw chart strings. Any whitespace/case difference means a miss and defaults.

**Legacy catalog compatibility matrix:**

| Catalog shape | Query behavior | Resulting fields |
| :--- | :--- | :--- |
| Current: all 8 read columns present | Selects all directly | Actual values + defaults for blank/NULL |
| Legacy missing `genre` | `genre_expr = "NULL"` | `genre = Unknown` |
| Legacy missing `genre_scene` | `scene_expr = "NULL"` | `genre_scene = Unknown` |
| Legacy missing both | Both expressions `NULL` | `genre = Unknown`, `genre_scene = Unknown` |
| Missing other columns such as `macro_genre` or `artists_found` | SQLite raises `no such column` during `execute`; caught by `(sqlite3.Error, TypeError, ValueError)` | Logs `Error reading song catalog`; lookup remains `{}` (all songs default) |
| Missing table | `sqlite_master` check fails | Logs errors; lookup `{}` |
| Missing file | Early existence check | Logs warnings; lookup `{}` |

**Catalog hit vs. miss:**

| Situation | `id` | `artist_country` | `genre` | `macro_genre` | `genre_scene` | `artists_found` |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| Exact key match, populated row | catalog `id` | catalog value | catalog value | catalog value | catalog value | catalog value |
| Exact key match, row with blank fields | catalog `id` or `NULL` | `Unknown` if blank | `Unknown` if blank | `Pop` if blank | `Unknown` if blank | `0/0` if blank |
| Key not in lookup | `NULL` | `Unknown` | `Unknown` | `Pop` | `Unknown` | `0/0` |
| Legacy catalog without genre/scene | catalog `id` | catalog value | `Unknown` | catalog value | `Unknown` | catalog value |
| Catalog unavailable | `NULL` | `Unknown` | `Unknown` | `Pop` | `Unknown` | `0/0` |

### 3. Output: `enriched_songs_<suffix>` tables

**Database file:** `charts_archive/3_enrich-chart-data/<chart_db_stem>_enriched.db`.

**Table naming:**

| Source table | Suffix | Output table |
| :--- | :--- | :--- |
| `chart_data` | `legacy` | `enriched_songs_legacy` |
| `chart_data_global` | `global` | `enriched_songs_global` |
| `chart_data_us` | `us` | `enriched_songs_us` |
| `chart_data_<country>` | `<country>` | `enriched_songs_<country>` |

**Generated DDL** (for `enriched_songs_us`):

```sql
CREATE TABLE "enriched_songs_us" (
    rank INTEGER,
    id INTEGER UNIQUE,
    artist_names TEXT,
    track_name TEXT,
    periods_on_chart INTEGER,
    views INTEGER,
    youtube_url TEXT,
    duration_s INTEGER,
    duration_ms TEXT,
    upload_date TEXT,
    likes INTEGER,
    comment_count INTEGER,
    audio_language TEXT,
    is_official_video BOOLEAN,
    is_lyric_video BOOLEAN,
    is_live_performance BOOLEAN,
    upload_season TEXT,
    channel_type TEXT,
    is_collaboration BOOLEAN,
    artist_count INTEGER,
    region_restricted BOOLEAN,
    artist_country TEXT,
    genre TEXT,
    macro_genre TEXT,
    genre_scene TEXT,
    artists_found TEXT,
    error TEXT,
    processed_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (id) REFERENCES artist_track(id)
);

CREATE INDEX "idx_enriched_songs_us_artist_country" ON "enriched_songs_us"("artist_country");
CREATE INDEX "idx_enriched_songs_us_macro_genre" ON "enriched_songs_us"("macro_genre");
CREATE INDEX "idx_enriched_songs_us_upload_date" ON "enriched_songs_us"("upload_date");
CREATE INDEX "idx_enriched_songs_us_error" ON "enriched_songs_us"("error");
```

**Field semantics and provenance:**

| Column | Meaning | Typical values | Failure/default behavior |
| :--- | :--- | :--- | :--- |
| `rank` | Chart position from source row | `1`–`100` | Preserved even if invalid/NULL (source value) |
| `id` | Catalog song ID | integer or `NULL` | `NULL` on catalog miss |
| `artist_names` | Raw chart artist string | `"Artist A & Artist B"` | Empty string only if source empty; not sanitized |
| `track_name` | Raw chart track string | `"Song"` | Same |
| `periods_on_chart` | Chart weeks | integer or `NULL` | `None` if optional column absent |
| `views` | Chart view count | integer or `NULL` | `None` if absent |
| `youtube_url` | Raw chart URL (not canonicalized in output) | original chart URL | Preserved as supplied; metadata uses canonical URL internally |
| `duration_s` | Video duration seconds | `0`, `227` | `0` on failure; Layer 1/2/3 |
| `duration_ms` | Display duration `M:SS` (despite name) | `"0:00"`, `"3:47"` | `"0:00"` on failure |
| `upload_date` | Publish date | `"2026-12-01"` or `""` | Empty on failure |
| `likes` | Like count | integer | `0` unless Layer 1 returned it |
| `comment_count` | Comment count | integer | `0` unless Layer 1 |
| `audio_language` | Two-letter language code | `"EN"`, `"ES"`, `""` | Empty unless Layer 1 |
| `is_official_video` | Title/description official keyword flag | `0`/`1` | `0` on failure |
| `is_lyric_video` | Lyric keyword flag | `0`/`1` | `0` on failure |
| `is_live_performance` | Live keyword flag | `0`/`1` | `0` on failure |
| `upload_season` | Calendar quarter | `Q1`–`Q4`, `unknown` | `unknown` on failure |
| `channel_type` | Channel classification | `VEVO`, `Topic`, `Label/Studio`, `Artist Channel`, `User Channel`, `General`, `unknown` | `unknown` on failure |
| `is_collaboration` | Title collaboration pattern flag | `0`/`1` | `0` on failure |
| `artist_count` | Estimated artist count | `1`–`10` | `1` on failure (metadata default) |
| `region_restricted` | Geo-restriction flag | `0`/`1` | `0` unless Layer 1 |
| `artist_country` | Catalog country | `"Chile"`, `"Multi-country"`, `"Unknown"` | `Unknown` on miss |
| `genre` | Catalog detailed genre | `"Pop"`, `"Reggaetón"`, `"Unknown"` | `Unknown` on miss/legacy |
| `macro_genre` | Catalog macro genre | `"Pop"`, `"Hip-Hop/Rap"`, `"Pop"` fallback | `Pop` on miss/blank |
| `genre_scene` | Catalog scene | `"Global Pop/Rock"`, `"Unknown"` | `Unknown` on miss/legacy |
| `artists_found` | Catalog matched/total | `"2/3"`, `"0/0"` | `0/0` on miss |
| `error` | Sanitized metadata failure | `""` or diagnostic string with `[REDACTED]` | Empty string on success |
| `processed_at` | Row insert timestamp | `YYYY-MM-DD HH:MM:SS` UTC from SQLite | Auto |

**Important nuance about `youtube_url`:** the output stores the raw chart URL, while metadata retrieval normalizes and canonicalizes it internally. If the chart URL has tracking parameters or a `youtu.be` form, the output keeps the original string; the cache key uses the canonical ID.

**Example row (illustrative):**

```text
rank                = 3
id                  = 1842
artist_names        = "Artist A & Artist B"
track_name          = "Example Song"
periods_on_chart    = 12
views               = 4520000
youtube_url         = "https://www.youtube.com/watch?v=dQw4w9WgXcQ&list=..."
duration_s          = 227
duration_ms         = "3:47"
upload_date         = "2026-11-20"
likes               = 120000
comment_count       = 3400
audio_language      = "EN"
is_official_video   = 1
is_lyric_video      = 0
is_live_performance = 0
upload_season       = "Q4"
channel_type        = "VEVO"
is_collaboration    = 1
artist_count        = 2
region_restricted   = 0
artist_country      = "United States"
genre               = "Pop"
macro_genre         = "Pop"
genre_scene         = "Global Pop/Rock"
artists_found       = "2/2"
error               = ""
processed_at        = "2026-12-24 10:00:00"
```

**Indexes:** four per table:

| Index | Column | Likely query |
| :--- | :--- | :--- |
| `idx_<table>_artist_country` | `artist_country` | Country filters/grouping in reports |
| `idx_<table>_macro_genre` | `macro_genre` | Genre-level aggregation |
| `idx_<table>_upload_date` | `upload_date` | Time/season analysis |
| `idx_<table>_error` | `error` | Finding failed enrichment rows |

**Uniqueness:** only `id` has a `UNIQUE` constraint, and `NULL`s are allowed multiple times. There is no unique constraint on `(rank)` or `(artist_names, track_name)`. Within a table, `load_all()` deduplicates by `Rank`, so rank duplicates should not appear unless the source changes between read and insert (not possible here).

**Foreign key reality:** DDL declares `FOREIGN KEY (id) REFERENCES artist_track(id)`, but:

1. `PRAGMA foreign_keys` defaults to `OFF` in SQLite and the code never enables it.
2. The enriched DB is a separate database file; a foreign key cannot reference `artist_track` in `build_song.db` without attached databases/virtual tables.
3. `CatalogRepository` only reads the catalog; it does not validate IDs against the catalog at insert time.

Therefore an `id` is simply an integer copied from the catalog lookup; referential integrity is a convention, not enforced by SQLite.

### 4. Mapping summary: Script 1/2.2/metadata → output

| Output column | Source system | Source field | Transform |
| :--- | :--- | :--- | :--- |
| `rank` | Script 1 | `Rank` | Passthrough |
| `id` | Script 2.2 | `artist_track.id` | `_as_int_or_none` or `NULL` |
| `artist_names` | Script 1 | `Artist Names` | Passthrough |
| `track_name` | Script 1 | `Track Name` | Passthrough |
| `periods_on_chart` | Script 1 | `Periods on Chart` | Passthrough / `NULL` if missing |
| `views` | Script 1 | `Views` | Passthrough / `NULL` if missing |
| `youtube_url` | Script 1 | `YouTube URL` | Passthrough (canonicalization only internal) |
| `duration_s` | Metadata | `Duration (s)` | int |
| `duration_ms` | Metadata | `duration (m:s)` | string `M:SS` |
| `upload_date` | Metadata | `upload_date` | `YYYY-MM-DD`/`""` |
| `likes` | Metadata | `likes` | int |
| `comment_count` | Metadata | `comment_count` | int |
| `audio_language` | Metadata | `audio_language` | uppercase 2-char/`""` |
| `is_official_video` | Metadata detector | `is_official_video` | bool → 0/1 |
| `is_lyric_video` | Metadata detector | `is_lyric_video` | bool → 0/1 |
| `is_live_performance` | Metadata detector | `is_live_performance` | bool → 0/1 |
| `upload_season` | Metadata detector | `upload_season` | `Q1`–`Q4`/`unknown` |
| `channel_type` | Metadata detector | `channel_type` | category string |
| `is_collaboration` | Metadata detector | `is_collaboration` | bool → 0/1 |
| `artist_count` | Metadata detector | `artist_count` | int 1–10 |
| `region_restricted` | Metadata | `region_restricted` | bool → 0/1 |
| `artist_country` | Script 2.2 | `artist_country` | default `Unknown` |
| `genre` | Script 2.2 | `genre` | default `Unknown` |
| `macro_genre` | Script 2.2 | `macro_genre` | default `Pop` |
| `genre_scene` | Script 2.2 | `genre_scene` | default `Unknown` |
| `artists_found` | Script 2.2 | `artists_found` | default `0/0` |
| `error` | Metadata | `error` | sanitized; `""` on success |
| `processed_at` | SQLite | `CURRENT_TIMESTAMP` | auto |

### 5. Schema evolution and compatibility

| Change | Impact | Required updates |
| :--- | :--- | :--- |
| Add a metadata field to output | New column in every enriched table | Add to `metadata.schema.empty_metadata()`, extractors, `ENRICHED_COLUMNS`, `_build_output_row()`, docs/tests |
| Add an output column from chart | New output column | Add mapping in `INPUT_TO_OUTPUT_COLUMN_MAP`, `ENRICHED_COLUMNS`, docs/tests |
| Rename an output column | Breaks downstream stages | Update `ENRICHED_COLUMNS`, mapping, summary queries if indexed/filtered, workflow SQL, docs |
| Add an index | More write work per table | Add to `ENRICHED_INDEXES` |
| Add a new catalog column | Optional read field | Extend `PRAGMA`-aware `SELECT` in `CatalogRepository.load()` and fallback defaults |
| Add a new source chart table | Automatically discovered | No code change if name matches `chart_data_<suffix>`; output table auto-created |
| Output schema migration | Not implemented | Output DB is recreated per run, so schema changes apply on the next run; there is no `ALTER TABLE` migration for historical enriched DBs |

**No output migration:** because the output DB is generated fresh for one week and replaced atomically, old enriched DBs are not upgraded in place. A changed schema affects only newly generated weeks. Re-running an older week with the new code regenerates it with the new schema.

---

## 🌳 Decision Tree

This section expands every branching decision in the pipeline. Each diagram is Mermaid so it renders in GitHub, VS Code, and Mermaid-aware Markdown viewers.

### 1. Pipeline launch and top-level flow

```mermaid
flowchart TD
    START([Launch]) --> ENTRY{"Invoked via __main__?"}
    ENTRY -->|yes| MAIN["main()"]
    ENTRY -->|"programmatic"| RUN["run_pipeline()"]
    MAIN --> CHECK{"GITHUB_ACTIONS true<br/>OR API key set?"}
    CHECK -->|yes| RUN
    CHECK -->|no| TTY{"stdin is a TTY?"}
    TTY -->|no| WARN1["warn + continue automatically"] --> RUN
    TTY -->|yes| PROMPT["input('Continue anyway? (y/n): ')"]
    PROMPT --> EOF{"EOFError?"}
    EOF -->|yes| WARN2["warn + continue automatically"] --> RUN
    EOF -->|no| ANS{"answer in y/yes?"}
    ANS -->|no| CANCEL(["log 'Process cancelled.'<br/>return 0"])
    ANS -->|yes| RUN

    RUN --> P1["Phase 1: find_latest_chart_db()"]
    P1 --> P1OK{"found?"}
    P1OK -->|no| FAIL1(["log error<br/>return 1"])
    P1OK -->|yes| P2["Phase 2: load_song_catalog()"]
    P2 --> P3["Phase 3: ensure_ytdlp()"]
    P3 --> P4["Phase 4: load_chart_songs()"]
    P4 --> P5["Phase 5: prepare_output_database()<br/>temp DB + tables"]
    P5 --> P6["Phase 6: enrich_songs()<br/>+ output_repo.close()"]
    P6 --> P6OK{"enrichment succeeded?"}
    P6OK -->|no| ABORT["finally: output_repo.abort()<br/>previous output preserved"] --> FAIL6(["return 1"])
    P6OK -->|yes| P7["Phase 7: open_existing()<br/>print_summary(allowed_tables)"]
    P7 --> DONE(["return 0"])
```

**How to read it:**

- `main()` is only a prompt gate around `run_pipeline()`.
- A non-interactive environment never blocks: CI (`GITHUB_ACTIONS=true`), pipes, cron, or closed stdin continue without an API key.
- The only explicit non-zero returns in `run_pipeline()` are Phase 1 discovery failure and Phase 6 enrichment failure.
- Phases 2, 3, 4, 5, and 7 are not wrapped in `try/except` in `run_pipeline()`; exceptions there propagate. Phase 5 cleans up its temp repo before re-raising. When invoked through `__main__`, an uncaught exception results in a traceback and Python's non-zero exit (normally `1`).
- Phase 6 success must be followed by `output_repo.close()` **inside** the try block before Phase 7.

### 2. Chart database discovery

```mermaid
flowchart TD
    D0([find_latest_chart_db]) --> D1{"INPUT_DB_DIR exists?"}
    D1 -->|no| DE1(["raise FileNotFoundError<br/>Input directory not found"])
    D1 -->|yes| D2["glob('*.db') over top-level files"]
    D2 --> D3{"name full-matches<br/>^youtube_charts_(\\d{4})-W(\\d{1,3})\\.db$<br/>AND is_file?"}
    D3 -->|no| D2
    D3 -->|yes| D4["append ((year:int, week:int), path)"]
    D4 --> D5{"candidates non-empty?"}
    D5 -->|no| DE2(["raise FileNotFoundError<br/>No chart database matching ..."])
    D5 -->|yes| D6["sort by (year, week) descending"]
    D6 --> D7{"selected.latest is_file()?"}
    D7 -->|no| DE3(["raise FileNotFoundError<br/>selected chart DB no longer available"])
    D7 -->|yes| D8["log ✅ Found: name<br/>return latest Path"]
```

**Decisions explained:**

- The regex is anchored with `fullmatch` semantics; `youtube_charts_2026-W52_enriched.db`, `.tmp` files, and `build_song.db` are ignored.
- Sorting is numeric, not lexical: `(2026, 9) < (2026, 10) < (2026, 100)`; year rollover `(2025, 52) < (2026, 1)`.
- The second `is_file()` check is a best-effort race guard, not an atomic file handle. A file removed between check and SQLite open would still fail later in Phase 4.
- `FileNotFoundError` is caught in Phase 1 of `run_pipeline()`, logged, and mapped to return `1`.

### 3. Metadata retrieval (per song, `fetch_video_metadata`)

```mermaid
flowchart TD
    M0([fetch_video_metadata<br/>url, artists_csv, api_key]) --> M1{"url is non-empty str<br/>and url.strip() truthy?"}
    M1 -->|no| E0["empty_metadata()<br/>error = 'Invalid input: URL is empty, None, or not a string'"] --> R0(["return error<br/>NOT cached"])
    M1 -->|yes| M2["normalize_youtube_url(url)"]
    M2 --> M3{"canonical URL returned?"}
    M3 -->|no| E1["error = 'Invalid input: URL is not an allowed YouTube URL'"] --> R1(["return error<br/>NOT cached"])
    M3 -->|yes| M4["extract_video_id(safe_url)"]
    M4 --> M5{"video_id found?"}
    M5 -->|no| E2["error = 'Invalid input: could not extract a valid YouTube video ID'"] --> R2(["return error<br/>NOT cached"])
    M5 -->|yes| M6["get_cached(video_id)"]
    M6 --> M7{"cache hit?"}
    M7 -->|yes| R3(["return shallow copy<br/>(success OR cached failure)"])
    M7 -->|no| M8{"api_key truthy?"}
    M8 -->|yes| A1["Layer 1: fetch_metadata_via_api()"]
    A1 --> A2{"exception?"}
    A2 -->|yes| A3["errors.append('API layer exception: ' + sanitized)"]
    A2 -->|no| A4{"is_valid_result()?<br/>error empty AND duration > 0"}
    A4 -->|yes| C1["set_cached(video_id, api_metadata)"] --> R4(["return api_metadata"])
    A4 -->|no| A5["errors.append(sanitize(error or<br/>'API returned incomplete data'))"]
    A3 --> Y1
    A5 --> Y1
    M8 -->|no| Y1["Layer 2: fetch_metadata_via_ytdlp()"]

    Y1 --> Y2{"exception?"}
    Y2 -->|yes| Y3["errors.append('yt-dlp layer exception: ' + sanitized)"]
    Y2 -->|no| Y4{"is_valid_result()?"}
    Y4 -->|yes| C2["metadata.update(ytdlp_metadata)<br/>set_cached(video_id, metadata)"] --> R5(["return metadata"])
    Y4 -->|no| Y5["errors.append(sanitize(error or<br/>'yt-dlp returned no data (empty dict)'))"]
    Y3 --> S1
    Y5 --> S1["Layer 3: fetch_metadata_via_selenium()"]

    S1 --> S2{"exception?"}
    S2 -->|yes| S3["errors.append('Selenium layer exception: ' + sanitized)"]
    S2 -->|no| S4{"is_valid_result()?"}
    S4 -->|yes| C3["metadata.update(sel_metadata)<br/>set_cached(video_id, metadata)"] --> R6(["return metadata"])
    S4 -->|no| S5["errors.append(sanitize(error or<br/>'Selenium returned no data'))"]
    S3 --> F1
    S5 --> F1["join errors with ' | '<br/>sanitize once more<br/>metadata['error'] = joined"]
    F1 --> F2["if IN_GITHUB_ACTIONS: logger.warning(url + error)"]
    F2 --> F3["set_cached(video_id, metadata)"] --> R7(["return failure metadata"])
```

**How to read it:**

- Validation happens before cache because cache keys require a valid ID.
- Invalid inputs return early and are **not** cached. The flow does not call extractors.
- The cache is checked before any layer; a cached failure short-circuits all layers for this run.
- API layer is conditional on `api_key`; no error is appended when the key is absent.
- Each layer's validity gate is the same: empty error and positive duration.
- A successful layer is cached immediately and returned; later layers are skipped.
- Only after all applicable layers fail are the errors joined, sanitized, logged in CI, and cached as a failure.
- `metadata` on failure is the zero-default dict with `error` set.

### 4. yt-dlp client rotation

```mermaid
flowchart TD
    Y0([fetch_metadata_via_ytdlp]) --> Y1{"normalize_youtube_url(url) valid?"}
    Y1 -->|no| YE0(["error = 'yt-dlp: rejected non-YouTube URL'"])
    Y1 -->|yes| Y2{"import yt_dlp succeeds?"}
    Y2 -->|no| Y3["pip install yt-dlp<br/>timeout=PIP_INSTALL_TIMEOUT"] --> Y4
    Y2 -->|yes| Y4["errors = []<br/>clients = android, ios, android_web, web"]
    Y4 --> L{"next client?"}
    L -->|none left| YE1(["error = ' | '.join(errors)<br/>or 'yt-dlp: all clients failed'"])
    L -->|client| R["YoutubeDL(quiet, skip_download,<br/>socket_timeout=NETWORK_TIMEOUT,<br/>player_client=[client]).extract_info(download=False)"]
    R --> RX{"exception?"}
    RX -->|yes| RE["errors.append('yt-dlp (client): exc')"] --> L
    RX -->|no| RI{"info truthy?"}
    RI -->|no| RN["errors.append('no info returned')"] --> L
    RI -->|yes| RD["duration_s = int(info.get('duration') or 0)<br/>invalid/TypeError/ValueError -> 0"]
    RD --> RP{"duration_s > 0?"}
    RP -->|no| RM["errors.append('missing or invalid duration')"] --> L
    RP -->|yes| OK["set duration_s, duration_ms<br/>format upload_date if present<br/>detect video/channel/collaboration"] --> RET(["return metadata (valid)"])
```

**How to read it:**

- The loop always tries clients in the fixed order.
- An exception in one client does not abort the loop.
- Truthy `info` without a positive integer duration is a failed attempt (M-03), not a success.
- The first client with positive duration wins; later clients are not tried.
- If every client fails, the aggregate error is returned. The orchestrator will then try Selenium (or add its own default error if the extractor returned an empty error).
- The extractor mutates one shared `metadata` dict across attempts, but only writes duration/date/classification after the duration gate passes, so a failed attempt does not leave partial fields behind.

### 5. Catalog loading and resolution

```mermaid
flowchart TD
    C0([CatalogRepository.load]) --> C1{"catalog_path exists?"}
    C1 -->|no| CW["warnings:<br/>catalog not found;<br/>continuing with NULL id"] --> CE0(["return {}"])
    C1 -->|yes| C2["connect + check sqlite_master<br/>for table artist_track"]
    C2 --> C3{"table exists?"}
    C3 -->|no| CE1["log table not found"] --> CE2(["return {}"])
    C3 -->|yes| C4["PRAGMA table_info(artist_track)"]
    C4 --> C5["genre_expr = 'genre' if available else 'NULL'<br/>scene_expr = 'genre_scene' if available else 'NULL'"]
    C5 --> C6["SELECT artist_names, track_name, id, artist_country,<br/>genre_expr, macro_genre, scene_expr, artists_found"]
    C6 --> C7{"SQLite/type error?"}
    C7 -->|yes| CE3["log error reading catalog"] --> CE4(["return lookup (empty or partial)"])
    C7 -->|no| C8["for each row"]
    C8 --> C9{"artist_names or track_name is NULL?"}
    C9 -->|yes| CS["skipped += 1"] --> C8
    C9 -->|no| C10["key = (_as_text(artist_names), _as_text(track_name))<br/>value = (id, country, genre, macro, scene, found)<br/>with defaults"]
    C10 --> C11["lookup[key] = value<br/>(later duplicate overwrites earlier)"] --> C8
    C8 -->|done| C12["log loaded count, skipped count,<br/>first 5 raw rows"] --> CE5(["return lookup"])

    subgraph RESOLVE["resolve(lookup, artist_names, track_name)"]
        R0(["resolve"]) --> R1["entry = lookup.get((_as_text(artists), _as_text(track)))"]
        R1 --> R2{"entry truthy?"}
        R2 -->|yes| R3["re-coerce each field with defaults"] --> RE0(["return 6-tuple"])
        R2 -->|no| R4["return (None, 'Unknown', 'Unknown',<br/>'Pop', 'Unknown', '0/0')"]
    end
```

**How to read it:**

- Loading never raises for a missing file or missing table; enrichment degrades to defaults.
- Legacy column support is determined once per load by `PRAGMA table_info`; the query uses `NULL` expressions for missing optional columns.
- NULL natural-key rows are skipped and counted; all other NULL/blank fields are normalized to defaults during load and again during resolution.
- A catalog with duplicate natural keys silently keeps the last row's values (dict overwrite), because the lookup relies on key uniqueness in Script 2.2.
- Resolution always returns a six-tuple; a hit with `id=NULL` still returns the hit's other values.

### 6. Output table mapping and creation

```mermaid
flowchart TD
    O0([create_all_tables(chart_tables)]) --> O1["expected = {chart_table_to_enriched_table(t)<br/>for t in chart_tables}"]
    O1 --> O2["scan sqlite_master for tables<br/>matching enriched_songs_*"]
    O2 --> O3{"table is expected?"}
    O3 -->|yes| O4["keep"]
    O3 -->|no| O5["DROP TABLE IF EXISTS stale<br/>remove from _tables_created<br/>log 🧹 Removed stale table"]
    O4 --> O6{"more tables?"}
    O5 --> O6
    O6 -->|yes| O2
    O6 -->|no| O7["for each chart_table in order:<br/>enriched = chart_table_to_enriched_table(chart_table)"]
    O7 --> O8["DROP TABLE IF EXISTS enriched"]
    O8 --> O9["CREATE TABLE enriched (28 columns + FK)"]
    O9 --> O10["CREATE 4 indexes"]
    O10 --> O11["commit after this table<br/>_tables_created[chart] = enriched"]
    O11 --> O12{"more chart tables?"}
    O12 -->|yes| O7
    O12 -->|no| O13(["return copy of mapping"])

    subgraph MAP["chart_table_to_enriched_table examples"]
        N0["chart_data"] --> N1["enriched_songs_legacy"]
        N2["chart_data_global"] --> N3["enriched_songs_global"]
        N4["chart_data_us"] --> N5["enriched_songs_us"]
        N6["chart_data_br"] --> N7["enriched_songs_br"]
    end
```

**How to read it:**

- In the normal pipeline the temp DB is empty, so the stale scan finds nothing and the freshness guarantee comes from whole-file replacement. The stale path still works if the repository is used against an already populated connection.
- Table creation order matches `chart_tables`, which comes from `songs_by_table` insertion order: global, legacy, countries alphabetically.
- Each table is dropped (no-op on fresh temp DB), created, indexed, and committed. If a later table fails, the temp DB is aborted by `prepare_output`.
- The returned mapping is a copy; later `_tables_created` changes do not affect it.

### 7. Output row construction and persistence decision

```mermaid
flowchart TD
    R0([Per song]) --> R1["url = song.get('YouTube URL')<br/>track = _as_text(song.get('Track Name'))<br/>artists = _as_text(song.get('Artist Names'))"]
    R1 --> R2["print progress prefix"]
    R2 --> R3["fetch_video_metadata(url, artists, YOUTUBE_API_KEY)"]
    R3 --> R4["catalog_repo.resolve(lookup, artists, track)"]
    R4 --> R5["row = map_input_to_output_columns(song)<br/>(6 chart fields)"]
    R5 --> R6["row.update(metadata fields, catalog 6-tuple,<br/>sanitize_error(error, key if set))"]
    R6 --> R7["output_repo.insert_row(out_table, row)"]
    R7 --> R8{"insert raised?"}
    R8 -->|yes| R9(["exception propagates to run_pipeline<br/>→ abort temp DB → return 1"])
    R8 -->|no| R10["print format_status_badges(...)"]
    R10 --> R11["time.sleep(0.1)"]
    R11 --> R12{"more songs?"}
    R12 -->|yes| R0
    R12 -->|no| R13(["return total_songs"])
```

**How to read it:**

- Row construction is deterministic and uses only values already fetched; no network occurs after metadata retrieval for that row.
- If `fetch_video_metadata` fails all layers, it returns a metadata dict with defaults and an error string; row construction still succeeds.
- An insert error (missing key, SQLite error, disk error) propagates and aborts the entire run rather than skipping one row.
- No per-row commit occurs; all rows are in the temp DB transaction until `close()`.

### 8. API-key prompt decision table

| `GITHUB_ACTIONS` | `YOUTUBE_API_KEY` | TTY? | Prompt shown? | Outcome |
| :--- | :--- | :--- | :--- | :--- |
| `true` | any | any | No | Runs pipeline |
| `false` | non-empty | any | No | Runs pipeline with Layer 1 |
| `false` | empty | no | No; warning only | Continues without Layer 1 |
| `false` | empty | yes | Yes | `y`/`yes` runs; `n`/other exits `0`; EOF continues |

### 9. Catalog defaults used by every decision

| Condition | `id` | `artist_country` | `genre` | `macro_genre` | `genre_scene` | `artists_found` |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| Catalog hit | catalog value | catalog value | catalog value | catalog value | catalog value | catalog value |
| Catalog miss | `NULL` | `Unknown` | `Unknown` | `Pop` | `Unknown` | `0/0` |
| Legacy catalog (no genre/scene) | catalog value | catalog value | `Unknown` | catalog value | `Unknown` | catalog value |
| Catalog unavailable | `NULL` | `Unknown` | `Unknown` | `Pop` | `Unknown` | `0/0` |

---

## 🔄 Idempotency and Transactional Behavior

Script 3 is **idempotent at the file level**: running it again on the same latest chart database with the same catalog and metadata conditions produces an output database with the same tables, columns, and row values, except for `processed_at` timestamps (and except for metadata changes caused by external YouTube state or layer availability). It is also **transactionally safe at the output boundary**: a failed run does not corrupt or partially replace a previously published enriched database.

### Idempotency guarantees

1. **One output file per week determined by input stem.** The final path is derived from `chart_db_path.stem`; running the same week always targets `<stem>_enriched.db`.
2. **No append to previous rows.** `open()` creates a brand-new temp file; the final DB is replaced as a whole. Rows from a previous run cannot survive into a successful new run.
3. **Tables are dropped/recreated if creation is repeated.** `create_table()` executes `DROP TABLE IF EXISTS` before `CREATE TABLE` then recreates indexes, so repeated creation on the same connection is deterministic.
4. **Stale enriched tables cannot leak.** In a normal run the temp file is empty; `_drop_stale_enriched_tables()` additionally guards populated-connection usage. `os.replace()` swaps the whole file, so tables not present in the current source are absent after publication.
5. **Summary is restricted to the current run.** Phase 7 passes `allowed_tables=set(table_mapping.values())`; even if another enriched table existed in the reopened DB, it would not be counted.
6. **Input deduplication is stable.** Within each source table, the row with `MIN(rowid)` per `Rank` is selected, so duplicate ranks resolve consistently for a given input file. Ranking order is deterministic (numeric ascending, invalid last).
7. **Catalog resolution is pure.** The lookup is built deterministically from the catalog rows; the same key returns the same six-tuple with the same defaults. The catalog is never modified.
8. **Metadata cache is per run and keyed by video ID.** Repeated videos across charts share one result (success or failure), reducing external variance. The cache does not persist across processes, so each run starts clean.
9. **No random or time-dependent values except `processed_at`.** Metadata values are deterministic for identical external responses; `processed_at` is `CURRENT_TIMESTAMP`. A repeated run at a different second changes only timestamps (and potentially metadata if YouTube/API behavior changed).
10. **Errors are deterministic for identical failures** and sanitized identically; a cached failure is reused within a run.
11. **No side effects on inputs.** Source chart DB and catalog are opened read-only in behavior (ordinary connections, SELECT/PRAGMA only).

### What is *not* strictly idempotent

| Source of variation | Why | Impact |
| :--- | :--- | :--- |
| `processed_at` | SQLite `CURRENT_TIMESTAMP` | Timestamp differs between runs even with identical data |
| Live metadata | YouTube likes/comments/language/duration, API quota, bot checks, DOM changes | Same URL can yield different metadata or layer success on later runs |
| Failure caching vs. fresh run | A transient failure cached in one run is not retried until the next process | Later rows in the same run may differ from a fresh run |
| `artist_count` / detector heuristics | Deterministic for same inputs, but input metadata title/description may change | Different classification if external title/description changes |
| Chart file content | If Script 1 re-scrapes and rewrites the week DB, the same stem has different rows | Output changes accordingly (intended) |
| Catalog content | If Script 2.2 updates country/genre for a song | Output changes accordingly (intended) |
| File metadata / commit | Workflow commit and `git` file mtime | Not part of DB content |

### Transaction boundaries

| Phase | Operation | SQLite commit? | Scope |
| :--- | :--- | :--- | :--- |
| **1** | Read directory | No DB | None |
| **2** | Read catalog | No writes | SELECT/PRAGMA only |
| **3** | pip check/install | No DB | May modify Python environment |
| **4** | Read chart DB | No writes | SELECT/PRAGMA only |
| **5** | Temp DB open + create tables | **Commit per table** after DDL/indexes | Temp DB only; final DB untouched |
| **6** | Row inserts via `insert_row` | **No per-row commit** | Single pending transaction in temp DB |
| **6 end** | `OutputRepository.close()` | **One commit** then close then `os.replace` | Publishes all rows atomically |
| **6 failure** | `OutputRepository.abort()` | Rollback best-effort; close; unlink temp | Final DB untouched |
| **7** | Reopen final DB + SELECT summary | No writes | Read-only behavior |

**Important nuance:** Phase 5 commits table-creation DDL on the temp DB. That commit is invisible to anyone else because the temp file is hidden and not the final path. The meaningful publication boundary is the single `commit()` + `os.replace()` in `close()` after all rows are inserted. If the process crashes during Phase 6, the temp file may contain committed DDL and uncommitted rows (rolled back when the OS/SQLite cleans up or left in a journal), but it is still a temp file; the final DB is untouched.

### Temp database lifecycle

| State | `_conn` | `_temp_path` | `_output_path` | `_tables_created` | On-disk effect |
| :--- | :--- | :--- | :--- | :--- | :--- |
| After `__init__` | `None` | `None` | `None` | `{}` | Output dir ensured |
| After `open(stem)` | open connection | hidden temp path | final path | `{}` | Temp file exists (SQLite header after connect) |
| After `create_all_tables` | open | hidden temp path | final path | source→enriched map | Temp DB has tables/indexes; each DDL committed |
| During `insert_row` loop | open | hidden temp path | final path | map | Rows pending in temp DB transaction |
| After `close()` success | `None` | `None` | final path | map preserved | Temp renamed over final atomically |
| After `abort()` | `None` | `None` | final path | map preserved | Temp unlinked; previous final untouched |
| After `close()`/`abort()` called again | `None` | `None` | final path | map preserved | No-op |

**Idempotent close/abort:** both check for no connection and return/no-op; `_discard_temp()` handles a missing temp file (`FileNotFoundError` ignored). They are safe to call defensively more than once, although the pipeline does not need to.

### Failure matrix

| Failure point | What is caught? | Cleanup | Final DB | Exit / outcome |
| :--- | :--- | :--- | :--- | :--- |
| No input directory / no matching chart DB | Caught in `run_pipeline()` Phase 1 | None needed | Untouched | Return `1` |
| Invalid/unsupported URL for one song | Handled inside `fetch_video_metadata` | None | Row written with `error` | Run continues |
| All metadata layers fail for one song | Handled inside orchestrator; failure cached | None | Row written with defaults/error | Run continues |
| Catalog file missing | Logged; empty lookup returned | None | Rows written with defaults | Run continues |
| Catalog table missing / unreadable | Logged; empty lookup returned | Connections/cursors closed via `closing()` | Rows written with defaults | Run continues |
| Catalog missing some other column | `sqlite3.Error` caught; empty lookup | Connections/cursors closed | Rows written with defaults | Run continues |
| Chart table missing required column | Exception raised in Phase 4 | Input connection closed by `__exit__` | Untouched (Phase 5 never opened) | Uncaught in `run_pipeline()`; propagates |
| Chart DB has no chart tables | Exception raised in Phase 4 | Input connection closed | Untouched | Propagates |
| `yt-dlp` install fails/timeouts | `TimeoutExpired`/`CalledProcessError` from Phase 3 | None | Untouched | Propagates |
| Output table creation fails | `except` in `prepare_output` calls `abort()` | Temp DB rolled back/closed/unlinked | Previous final untouched | Re-raises; propagates |
| Enrichment exception (insert, row build, unexpected metadata error, badge formatting) | Caught in `run_pipeline()` Phase 6 | `finally` calls `abort()` if repo not None | Previous final untouched | Logs `Enrichment failed; previous output preserved`; return `1` |
| `close()` commit fails | Raises out of `enrich_songs` try into Phase 6 `except`; `close()` itself cleared `_conn` and discarded temp | `finally` sees `output_repo` still non-None? See nuance below | Previous final untouched | Return `1` |
| `os.replace()` fails | Raises; `close()` discarded temp and `_conn` already None | Temp deleted | Previous final untouched | Caught by Phase 6 `except` if it occurs inside try; return `1` |
| Process killed (SIGKILL/power loss) during Phase 6 | No Python exception handling runs | Hidden temp file and possibly `-journal` may remain; no automatic sweep | Previous final untouched (not replaced) | Process dead; next run creates a new temp file |
| Summary query fails | No catch in Phase 7; `finally` closes stats repo | Stats repo closed | Final DB already published and valid | Propagates (non-zero) |
| API key prompt answered `n` | Not an error | None | Untouched | Return `0` |

**Nuance on `close()` failure path:** `output_repo.close()` sets `self._conn = None` and discards the temp file before re-raising. In `run_pipeline()`, the local variable `output_repo` was **not** yet set to `None` (that happens after `close()` returns). So the `except` logs and returns `1`, and the `finally` calls `output_repo.abort()`. `abort()` sees `_conn is None`, tries no rollback, and calls `_discard_temp()` again (no-op/missing file ignored). This is safe. If `close()` had succeeded, `output_repo` would be `None` and no abort would occur.

### Crash consistency and leftover files

- **Normal success:** commit → close → `os.replace`. The final path points to a complete database with all rows and indexes.
- **Normal failure (caught exception):** rollback/close/unlink temp. Final path unchanged.
- **Hard kill during enrichment:** Python `finally` does not run. The final path still points to the previous successful DB (if any). The hidden temp file `.<stem>_enriched.<random>.tmp` may remain in `OUTPUT_DIR`, along with SQLite journal/WAL side files. These leftovers are not referenced by the pipeline and are ignored by `discover` (which only scans the Script 1 DB directory) and by summary (which opens only final `<stem>_enriched.db`). They still consume disk and should be cleaned manually if a run is killed. The workflow's `Clean old databases` step only matches `*_enriched.db`, not hidden `.tmp` files.
- **Hard kill after commit before `os.replace`:** SQLite temp DB is complete and committed; final DB is still the previous one. The temp file remains; a re-run produces a fresh temp and replaces normally. There is no recovery step that promotes orphaned temp files.
- **Hard kill immediately after `os.replace`:** final DB is the new complete DB; temp path no longer exists. Re-running simply regenerates it.

### Concurrency and locking

- **No application-level lock.** Two simultaneous Script 3 runs on the same week each create their own unique temp file (because `mkstemp` uses random names).
- Each run commits and calls `os.replace()` on the same final path. `os.replace` is atomic at the filesystem level, so the final file is always one complete run's output; the **last writer wins**.
- There is no detection of concurrent runs, no cooperation on metadata cache (each process has its own), and no guarantee that the last writer used the newest inputs if both started at different times.
- SQLite may serialize access to the same catalog/chart DB with shared read locks; reads are not blocked by other reads. A writer to the source DB (Script 1/2.2 running simultaneously) could cause `database is locked` errors or inconsistent reads; `sqlite3.connect` uses default timeout (5 s) and no retry logic.
- The GitHub Actions workflow has no `concurrency:` block. Manual dispatch could start overlapping runs; last push may race with `git pull --rebase`.

### Why this is safe enough for weekly batches

- Each run operates on a single immutable weekly chart snapshot and a slowly changing catalog.
- Work is done in an isolated temp file, so partial failure cannot corrupt the visible artifact.
- A full replacement avoids partial-row merges and makes re-running a failed week the standard recovery: simply re-run Script 3; it creates a fresh output and replaces the old one on success.
- The metadata cache saves repeated work across charts within the run; a re-run re-fetches metadata because the cache is in-memory only.

### Idempotency verification checklist

For a given weekly chart DB and catalog:

```bash
# Run twice and compare logical content ignoring processed_at
python -m scripts.3_enrich_chart_data
cp charts_archive/3_enrich-chart-data/youtube_charts_2026-W52_enriched.db /tmp/run1.db
python -m scripts.3_enrich_chart_data

python - <<'PY'
import sqlite3

def dump(path):
    conn = sqlite3.connect(path)
    tables = [r[0] for r in conn.execute(
        "SELECT name FROM sqlite_master WHERE type='table' AND name LIKE 'enriched_songs_%' ORDER BY name"
    )]
    out = {}
    for t in tables:
        cols = [r[1] for r in conn.execute(f'PRAGMA table_info("{t}")') if r[1] != "processed_at"]
        col_sql = ", ".join(f'"{c}"' for c in cols)
        out[t] = conn.execute(f'SELECT {col_sql} FROM "{t}" ORDER BY rank, artist_names, track_name').fetchall()
    conn.close()
    return out

a = dump("/tmp/run1.db")
b = dump("charts_archive/3_enrich-chart-data/youtube_charts_2026-W52_enriched.db")
assert a.keys() == b.keys(), (a.keys(), b.keys())
for t in a:
    assert a[t] == b[t], f"table {t} differs"
print("idempotent logical content (ignoring processed_at): OK")
PY
```

If metadata is cached or stubbed and inputs are unchanged, the comparison passes. In production, differences can come from live metadata drift; see "What is not strictly idempotent".

---

## ⚙️ GitHub Actions Workflow Analysis

The workflow file is [`.github/workflows/3_enrich-chart-data.yml`](https://github.com/adroguetth/youtube-music-charts-intelligence/blob/main/.github/workflows/3_enrich-chart-data.yml). This section follows the same structure used for Script 2.2: full workflow structure, job steps table, detailed step-by-step analysis, and a design summary plus caveats.

### Workflow Structure

```yaml
name: 3 - Enrich Chart Data

on:
  # No cron schedule: manual execution only (workflow_dispatch)
  workflow_dispatch:

env:
  RETENTION_WEEKS: 78

jobs:
  enrich-chart-data:
    name: Enrich YouTube Chart Data
    runs-on: ubuntu-latest
    timeout-minutes: 60

    permissions:
      contents: write

    steps:
    - name: 📚 Checkout repository
      uses: actions/checkout@v4
      with:
        fetch-depth: 0

    - name: 🐍 Setup Python
      uses: actions/setup-python@v5
      with:
        python-version: "3.12"
        cache: 'pip'

    - name: 📦 Install dependencies
      run: |
        pip install -r requirements.txt

    - name: 📁 Create directory structure
      run: |
        mkdir -p charts_archive/1_download-chart/databases
        mkdir -p charts_archive/3_enrich-chart-data

    - name: 🔍 Verify song catalog database exists
      run: |
        if [ ! -f "charts_archive/2_2.build-song-catalog/build_song.db" ]; then
          echo "❌ Song catalog database not found at charts_archive/2_2.build-song-catalog/build_song.db"
          echo "   Please ensure script 2_2 has run successfully before this workflow."
          exit 1
        fi
        echo "✅ Song catalog database found"
        SIZE=$(stat -c%s "charts_archive/2_2.build-song-catalog/build_song.db")
        echo "   Size: $((SIZE / 1024)) KB"

    - name: 🚀 Run enrichment script
      run: |
        python -m scripts.3_enrich_chart_data
      env:
        YOUTUBE_API_KEY: ${{ secrets.YOUTUBE_API_KEY }}
        GITHUB_ACTIONS: true

    - name: ✅ Verify results
      run: |
        echo "📊 Verifying execution results..."

        echo "📂 Contents of charts_archive/3_enrich-chart-data/:"
        ls -lah charts_archive/3_enrich-chart-data/

        echo -e "\n🗃️ Enriched databases:"
        ls -lah charts_archive/3_enrich-chart-data/*_enriched.db 2>/dev/null || echo "No enriched databases found"

        echo -e "\n📈 File statistics:"
        find charts_archive/3_enrich-chart-data -type f -exec ls -lh {} \; | awk '{print $5, $9}' 2>/dev/null || echo "No files found"

    - name: 📤 Commit and push changes
      run: |
        echo "📝 Preparing commit..."

        git config --global user.name "github-actions[bot]"
        git config --global user.email "github-actions[bot]@users.noreply.github.com"

        git add charts_archive/3_enrich-chart-data/

        if git diff --cached --quiet; then
          echo "🔭 No changes to commit"
        else
          DATE=$(date +'%Y-%m-%d')
          WEEK=$(date +'%Y-W%W')
          git commit -m "🤖 Enriched chart data (catalog-linked) ${DATE} (Week ${WEEK}) [Automated]"

          echo "⬇️ Pulling latest changes with rebase..."
          git pull --rebase origin main

          echo "⬆️ Pushing changes to repository..."
          git push origin HEAD:main
          echo "✅ Changes pushed successfully"
        fi

    - name: 📦 Upload artifacts (on failure)
      if: failure()
      uses: actions/upload-artifact@v4
      with:
        name: enrich-debug-${{ github.run_number }}
        path: |
          scripts/3_enrich_chart_data.py.log
          scripts/3_enrich_chart_data/
          charts_archive/3_enrich-chart-data/
        retention-days: 7

    - name: 🧹 Clean old databases
      run: |
        echo "🧹 Cleaning enriched databases older than ${{ env.RETENTION_WEEKS }} weeks..."

        find charts_archive/3_enrich-chart-data/ \
          -name "*_enriched.db" \
          -type f \
          -mtime +$((RETENTION_WEEKS * 7)) \
          -delete

        echo "✅ Cleanup completed"

    - name: 📋 Final report
      if: always()
      run: |
        echo "========================================"
        echo "🎵 ENRICHMENT EXECUTION REPORT"
        echo "========================================"
        echo "📅 Date: $(date)"
        echo "📌 Trigger: ${{ github.event_name }}"
        echo "🔗 Commit: ${{ github.sha }}"
        echo ""

        LATEST_DB=$(ls -t charts_archive/3_enrich-chart-data/*_enriched.db 2>/dev/null | head -1)

        if [ -f "$LATEST_DB" ]; then
          echo "✅ Latest enriched database: $(basename $LATEST_DB)"
          SIZE=$(stat -c%s "$LATEST_DB")
          echo "📊 Size: $((SIZE / 1024)) KB"

          if command -v sqlite3 &> /dev/null; then
            echo ""
            echo "📊 Database statistics:"
            TOTAL=$(sqlite3 "$LATEST_DB" "SELECT COUNT(*) FROM enriched_songs;" 2>/dev/null || echo "N/A")
            LINKED=$(sqlite3 "$LATEST_DB" "SELECT COUNT(*) FROM enriched_songs WHERE id IS NOT NULL;" 2>/dev/null || echo "N/A")
            MULTI=$(sqlite3 "$LATEST_DB" "SELECT COUNT(*) FROM enriched_songs WHERE artist_country = 'Multi-country';" 2>/dev/null || echo "N/A")
            ERROR=$(sqlite3 "$LATEST_DB" "SELECT COUNT(*) FROM enriched_songs WHERE error != '';" 2>/dev/null || echo "N/A")

            echo "   • Total songs: $TOTAL"
            if [ "$LINKED" != "N/A" ] && [ "$TOTAL" != "N/A" ] && [ "$TOTAL" -gt 0 ]; then
              LINKED_PCT=$(( LINKED * 100 / TOTAL ))
              echo "   • Linked to catalog: $LINKED ($LINKED_PCT%)"
            else
              echo "   • Linked to catalog: $LINKED"
            fi
            echo "   • Multi-country: $MULTI"
            echo "   • With errors: $ERROR"
          fi
        else
          echo "⚠️ No enriched database found"
        fi

        TOTAL_DBS=$(find charts_archive/3_enrich-chart-data -name "*_enriched.db" 2>/dev/null | wc -l)
        if [ "$TOTAL_DBS" -gt 0 ]; then
          echo ""
          echo "📦 Total enriched databases: $TOTAL_DBS"
          echo "📊 Retention policy: ${{ env.RETENTION_WEEKS }} weeks (1.5 years)"
        fi

        echo ""
        echo "✅ Process completed"
        echo "========================================"
```

### Job Steps

| Step | Name | Type | Purpose |
| :-: | :--- | :--- | :--- |
| 1 | 📚 Checkout repository | `actions/checkout@v4` | Clone repository with full history (`fetch-depth: 0`) for rebase/push. |
| 2 | 🐍 Setup Python | `actions/setup-python@v5` | Install Python 3.12 with pip cache. |
| 3 | 📦 Install dependencies | shell | `pip install -r requirements.txt` (installs dependencies for all stages, including Script 3's API/yt-dlp/Selenium packages). |
| 4 | 📁 Create directory structure | shell | Ensure Script 1 databases dir and Script 3 output dir exist. |
| 5 | 🔍 Verify song catalog database exists | shell | Fail early if `build_song.db` is absent; report its size. |
| 6 | 🚀 Run enrichment script | shell | Execute `python -m scripts.3_enrich_chart_data` with `YOUTUBE_API_KEY` secret and `GITHUB_ACTIONS=true`. |
| 7 | ✅ Verify results | shell | List output directory, `*_enriched.db` files, and file sizes. |
| 8 | 📤 Commit and push changes | shell | Stage output dir; if changed, commit, `git pull --rebase origin main`, push `HEAD:main`. |
| 9 | 📦 Upload artifacts (on failure) | `actions/upload-artifact@v4` | On failure only, upload configured paths with 7-day retention. |
| 10 | 🧹 Clean old databases | shell | Delete `*_enriched.db` older than `RETENTION_WEEKS * 7` days by file mtime. |
| 11 | 📋 Final report | shell | Always run; print trigger/commit, latest DB info, and attempt legacy-schema stats. |

### Detailed Steps

#### 1. 📚 Checkout Repository

```yaml
- name: 📚 Checkout repository
  uses: actions/checkout@v4
  with:
    fetch-depth: 0
```

Clones the repository with full history so the later `git pull --rebase origin main` and `git push origin HEAD:main` have the commit graph needed for a safe rebase. A shallow clone can make rebase/push fail.

#### 2. 🐍 Setup Python

```yaml
- name: 🐍 Setup Python
  uses: actions/setup-python@v5
  with:
    python-version: "3.12"
    cache: 'pip'
```

Installs Python 3.12 and enables pip dependency caching keyed on requirements/lock files. This matches the other workflows and the interpreter used for verification. The package itself requires Python 3.10+; the workflow pins 3.12 for reproducibility.

#### 3. 📦 Install Dependencies

```yaml
- name: 📦 Install dependencies
  run: |
    pip install -r requirements.txt
```

Installs the full repository `requirements.txt`, not a Script 3-only subset. That file contains sections for Scripts 1, 2.1, 3, 4, and 5. For Script 3 specifically, the relevant packages are:

```text
google-api-python-client==2.149.0
isodate==0.7.2
yt-dlp
selenium==4.27.1
webdriver-manager==4.0.2
```

`httplib2` is normally installed as a dependency of `google-api-python-client`/`google-auth-httplib2`; the API extractor uses it if importable to bound HTTP timeouts. Because the full requirements file is installed, the job also installs unrelated stage packages (Playwright, OpenAI, Groq, matplotlib, etc.), which increases install time and failure surface. That is a workflow-level optimization opportunity, not a correctness issue for the Python package, which also has on-demand installs for `yt-dlp`, `isodate`, `selenium`, and `webdriver-manager`.

**Runtime auto-install behavior:** if a package is missing at runtime, Script 3 attempts `pip install` using the active interpreter with `PIP_INSTALL_TIMEOUT=120` s. In CI the install should already be satisfied by this step, so runtime installs should not occur on normal runs. If the pip cache or network has issues, the job fails at this step before Python runs.

#### 4. 📁 Create Directory Structure

```yaml
- name: 📁 Create directory structure
  run: |
    mkdir -p charts_archive/1_download-chart/databases
    mkdir -p charts_archive/3_enrich-chart-data
```

- `charts_archive/1_download-chart/databases` is Script 1's input directory; on a fresh clone it may be empty or absent because Git does not track empty directories. `discover.find_latest_chart_db()` raises `FileNotFoundError` if the directory is missing, so creating it changes the error from "input directory not found" to "no chart database matching ... found" when no chart exists.
- `charts_archive/3_enrich-chart-data` is Script 3's output directory. `config.py` also creates it at import time; this step makes the intent explicit and fails early if the workspace is read-only.

#### 5. 🔍 Verify Song Catalog Database Exists

```yaml
- name: 🔍 Verify song catalog database exists
  run: |
    if [ ! -f "charts_archive/2_2.build-song-catalog/build_song.db" ]; then
      echo "❌ Song catalog database not found at charts_archive/2_2.build-song-catalog/build_song.db"
      echo "   Please ensure script 2_2 has run successfully before this workflow."
      exit 1
    fi
    echo "✅ Song catalog database found"
    SIZE=$(stat -c%s "charts_archive/2_2.build-song-catalog/build_song.db")
    echo "   Size: $((SIZE / 1024)) KB"
```

**Why this step exists:** although Script 3 can run without a catalog (using defaults), the workflow treats a missing catalog as a prerequisite failure so an operator does not accidentally publish a week where every song is `Unknown`/`Pop`/`NULL` id. This is a workflow policy, not a requirement of the Python package.

**What it does not check:**

- It does not verify that `build_song.db` contains an `artist_track` table or has the expected columns. If the file exists but is corrupt or wrong-schema, Script 3 logs catalog errors and continues with defaults; the workflow job still succeeds.
- It does not verify that at least one Script 1 chart database exists. That check happens in Python in Phase 1 (`discover`), which fails with exit code `1` and a logged error.
- It uses `stat -c%s`, a GNU coreutils option available on `ubuntu-latest`. It would not work on macOS local shells if copied there.
- Integer division `SIZE / 1024` reports KB; a zero-byte file would show 0 KB but still pass the `-f` check. Script 3's catalog reader would then fail to find the table and return an empty lookup.

#### 6. 🚀 Run Enrichment Script

```yaml
- name: 🚀 Run enrichment script
  run: |
    python -m scripts.3_enrich_chart_data
  env:
    YOUTUBE_API_KEY: ${{ secrets.YOUTUBE_API_KEY }}
    GITHUB_ACTIONS: true
```

**Key features of this step:**

- **Module invocation:** `python -m scripts.3_enrich_chart_data` ensures `__main__.py` runs and all relative imports resolve. Running the file path directly breaks relative imports.
- **API key injection:** `YOUTUBE_API_KEY` comes from repository/organization/environment secret `secrets.YOUTUBE_API_KEY`. If the secret is not configured, GitHub substitutes an empty string. `config.YOUTUBE_API_KEY` becomes `""`, Layer 1 is skipped, and Layers 2/3 run. The script does not fail; expect slower runs and missing likes/comments/language/region restrictions.
- **CI flag:** `GITHUB_ACTIONS: true` makes `config.IN_GITHUB_ACTIONS=True`. This skips the interactive API-key prompt (so the job never hangs on stdin) and enables warning logs for invalid URLs and failed metadata lookups.
- **No CLI arguments:** Script 3 accepts none; the latest week is discovered automatically.
- **Timeout:** the job-level `timeout-minutes: 60` applies to the whole job, not this step alone. A run with many distinct videos falling back to Selenium can approach this limit; GitHub cancels the job at 60 minutes. If cancelled during enrichment, the temp DB is not published and the previous final DB (if committed) remains.
- **Secret safety:** the key is passed only in this step's environment. The script never prints it; `sanitize_error()` redacts it from error strings before logging/persisting. GitHub also masks registered secrets in logs.
- **Process exit:** `sys.exit(main())` returns `0` on success, `1` on discovery or enrichment failure; other phase exceptions exit non-zero with a traceback. A non-zero exit fails the step and skips steps 7–10 except the `always()` final report and `failure()` artifact step.

#### 7. ✅ Verify Results

```yaml
- name: ✅ Verify results
  run: |
    echo "📊 Verifying execution results..."

    echo "📂 Contents of charts_archive/3_enrich-chart-data/:"
    ls -lah charts_archive/3_enrich-chart-data/

    echo -e "\n🗃️ Enriched databases:"
    ls -lah charts_archive/3_enrich-chart-data/*_enriched.db 2>/dev/null || echo "No enriched databases found"

    echo -e "\n📈 File statistics:"
    find charts_archive/3_enrich-chart-data -type f -exec ls -lh {} \; | awk '{print $5, $9}' 2>/dev/null || echo "No files found"
```

**What it checks:** only that the directory can be listed and shows files. It does not query SQLite, validate row counts, check table names, or fail if no enriched database was produced. The `|| echo "No enriched databases found"` swallows the missing-file error from `ls`, so this step passes even if the output DB is absent (unless an earlier step already failed).

**Why it still exists:** it gives the operator a quick artifact listing in the log. The Python final summary in step 6 is the authoritative report. For stronger CI validation, a future version could assert that a new `<stem>_enriched.db` exists and contains at least one current-run table; that is not implemented here.

**Note:** `ls -lah` shows hidden dotfiles too if they are in the directory? `ls` without `-A` does not show dotfiles, so leftover `.tmp` files from a crashed run are not listed. `find` does list them because it walks all entries. The `find ... -exec ls -lh` output would include any leftover temp DBs.

#### 8. 📤 Commit and Push Changes

```yaml
- name: 📤 Commit and push changes
  run: |
    echo "📝 Preparing commit..."

    git config --global user.name "github-actions[bot]"
    git config --global user.email "github-actions[bot]@users.noreply.github.com"

    git add charts_archive/3_enrich-chart-data/

    if git diff --cached --quiet; then
      echo "🔭 No changes to commit"
    else
      DATE=$(date +'%Y-%m-%d')
      WEEK=$(date +'%Y-W%W')
      git commit -m "🤖 Enriched chart data (catalog-linked) ${DATE} (Week ${WEEK}) [Automated]"

      echo "⬇️ Pulling latest changes with rebase..."
      git pull --rebase origin main

      echo "⬆️ Pushing changes to repository..."
      git push origin HEAD:main
      echo "✅ Changes pushed successfully"
    fi
```

| Aspect | Detail |
| :--- | :--- |
| What is staged | Only `charts_archive/3_enrich-chart-data/`; source code, workflow, catalog, and Script 1 DBs are not committed by this job. |
| No-op case | If the staged diff is empty (e.g. re-run produced identical binary content? SQLite may still differ in header/change counter; usually any new write changes bytes), logs `No changes to commit`. |
| Commit message | Includes current runner date and `date +'%Y-W%W'` week, which is not ISO week (`%W` weeks start Monday but week 00 exists and year boundary differs). The committed filename still reflects the actual chart week. |
| Rebase | `git pull --rebase origin main` before push; requires `contents: write` and full history. A rebase conflict fails the step. There is no `--autostash`, so a dirty working tree from other steps could block rebase (no other step modifies tracked files here). |
| Push | `git push origin HEAD:main` pushes the rebased HEAD to `main` regardless of the branch checked out (usually `main` on `workflow_dispatch`). |
| Concurrency | No `concurrency:` block; overlapping manual runs can race, with the later push potentially rejected or requiring another rebase. |
| Binary size | Enriched SQLite files grow with rows/columns but remain small (hundreds of KB at most for weekly 100-row tables). Git stores a new binary blob each week. |

**Permissions:** `contents: write` at job level is required for commit/push. No other permissions are requested. Branch protection may block the bot and fail this step; an operator would need an exemption or a PR-based flow.

#### 9. 📦 Upload Artifacts (on Failure)

```yaml
- name: 📦 Upload artifacts (on failure)
  if: failure()
  uses: actions/upload-artifact@v4
  with:
    name: enrich-debug-${{ github.run_number }}
    path: |
      scripts/3_enrich_chart_data.py.log
      scripts/3_enrich_chart_data/
      charts_archive/3_enrich-chart-data/
    retention-days: 7
```

**Purpose:** preserve debugging state when any previous step fails.

**What actually gets uploaded:**

| Path | Exists? | Contents |
| :--- | :--- | :--- |
| `scripts/3_enrich_chart_data.py.log` | **No** under the current package and logger | Nothing; the script logs to stdout, not to this file. This is a legacy path from the monolithic script. |
| `scripts/3_enrich_chart_data/` | Yes | Package source at the run commit. |
| `charts_archive/3_enrich-chart-data/` | Yes (created in step 4) | Enriched DBs, including any leftover hidden temp files (subject to upload-artifact glob behavior; hidden dotfiles may not be included by default). |

- `if: failure()` means the artifact is **not** uploaded on success. If you want the week's enriched DB as a downloadable artifact on success, that is not configured; the DB is committed to Git instead.
- Artifact name `enrich-debug-<run_number>`; retention 7 days.
- The action emits a warning if a path matches nothing (the log path never matches), but the existing package and output directories still upload. Missing individual path patterns generally produce warnings rather than failing the step unless every path is empty.
- The log file path does not exist because the modern package logs through `logger` to `sys.stdout`. For debugging, inspect the failed run's step logs and the uploaded package/output directories.

#### 10. 🧹 Clean Old Databases

```yaml
- name: 🧹 Clean old databases
  run: |
    echo "🧹 Cleaning enriched databases older than ${{ env.RETENTION_WEEKS }} weeks..."

    find charts_archive/3_enrich-chart-data/ \
      -name "*_enriched.db" \
      -type f \
      -mtime +$((RETENTION_WEEKS * 7)) \
      -delete

    echo "✅ Cleanup completed"
```

- `RETENTION_WEEKS=78` → `78 * 7 = 546` days (~1.5 years).
- `-mtime +546` matches files whose modification time is strictly older than 546 days. It is based on **filesystem mtime**, not on the week encoded in the filename. A freshly checked-out repository may have all files with the checkout time (mtime reset by clone/checkout), which means old weeks can appear "new" until enough time passes or Git preserves? Git does not preserve mtimes, so after a fresh clone/checkout all files typically get the current time. This weakens filename-based retention: old weeks may not be deleted until their checkout/commit checkout mtime ages or they are rewritten. A more robust approach would parse the week from the filename and compare dates. This is a workflow caveat, not a Script 3 code issue.
- The step runs **after** commit/push, so it deletes local files in the runner workspace but does **not** commit or push the deletions. The deletion therefore is not persisted to the repository by this job! On the next run, the old files are checked out again from Git. This means retention cleanup in this workflow does not actually remove old weeks from Git history/main unless a subsequent commit includes the deletions. Worth flagging clearly: `find -delete` modifies the working tree after the commit step, and there is no later `git add/commit/push`.
- It only matches `*_enriched.db`; hidden `.tmp` files and SQLite `-journal` files are not cleaned.
- It uses GNU `find -delete` semantics; safe on `ubuntu-latest` directories created by this job. The path is hardcoded.

#### 11. 📋 Final Report

```yaml
- name: 📋 Final report
  if: always()
  run: |
    ...
    LATEST_DB=$(ls -t charts_archive/3_enrich-chart-data/*_enriched.db 2>/dev/null | head -1)

    if [ -f "$LATEST_DB" ]; then
      ...
      if command -v sqlite3 &> /dev/null; then
        echo ""
        echo "📊 Database statistics:"
        TOTAL=$(sqlite3 "$LATEST_DB" "SELECT COUNT(*) FROM enriched_songs;" 2>/dev/null || echo "N/A")
        LINKED=$(sqlite3 "$LATEST_DB" "SELECT COUNT(*) FROM enriched_songs WHERE id IS NOT NULL;" 2>/dev/null || echo "N/A")
        MULTI=$(sqlite3 "$LATEST_DB" "SELECT COUNT(*) FROM enriched_songs WHERE artist_country = 'Multi-country';" 2>/dev/null || echo "N/A")
        ERROR=$(sqlite3 "$LATEST_DB" "SELECT COUNT(*) FROM enriched_songs WHERE error != '';" 2>/dev/null || echo "N/A")
        ...
```

**Purpose:** always print a final run summary (`if: always()`), even when an earlier step failed. It prints date, trigger, commit SHA, latest enriched DB by **modification time** (`ls -t`), size, and attempts per-database statistics via the `sqlite3` CLI if installed.

**Critical caveat — legacy table name:** the final report still queries `enriched_songs` (the deprecated flat table). The current package creates only per-source tables named `enriched_songs_<suffix>` such as `enriched_songs_global`, `enriched_songs_legacy`, and `enriched_songs_us`. In a fresh current-schema DB, `SELECT ... FROM enriched_songs` fails with `no such table: enriched_songs`. The command has `2>/dev/null || echo "N/A"`, so the report prints:

```text
   • Total songs: N/A
   • Linked to catalog: N/A
   • Multi-country: N/A
   • With errors: N/A
```

The report's file size, filename, total DB count, and retention line still work. To get per-source stats in the report, the SQL would need to iterate over `sqlite_master` tables matching `enriched_songs_%` (or query the latest week's expected suffix tables). This document flags the mismatch; the workflow code itself is not modified by the documentation task.

**Other caveats:**

- `LATEST_DB=$(ls -t ... | head -1)` picks the most recently modified file, which may be an older week with a newer mtime after re-checkout, or a file left over from a previous run, rather than the week just enriched. On a fresh runner after checkout, all files may share a similar checkout mtime; ordering is not guaranteed to match week order.
- Hidden temp files are not matched by `*_enriched.db`, so `LATEST_DB` is a final DB if any exists.
- The percentage calculation uses integer division; if `TOTAL` is `N/A`, the branch avoids arithmetic and prints `N/A` for linked. `TOTAL_DBS` uses `find`, unaffected by the legacy table.
- `sqlite3` CLI is preinstalled on GitHub-hosted `ubuntu-latest`; locally it may not be. The guard `command -v sqlite3` skips stats when absent.
- The report does not run `PRAGMA integrity_check`; it only reads metadata and (attempts) counts.

### Workflow design summary

| Aspect | Value |
| :--- | :--- |
| Workflow file | `.github/workflows/3_enrich-chart-data.yml` |
| Workflow name | `3 - Enrich Chart Data` |
| Trigger | `workflow_dispatch` only (manual execution; no cron, no push/PR trigger) |
| Runner | `ubuntu-latest` |
| Python | 3.12 (setup-python v5, pip cache) |
| Job | `enrich-chart-data` / `Enrich YouTube Chart Data` |
| Job timeout | 60 minutes |
| Permissions | `contents: write` |
| Environment variables | `RETENTION_WEEKS=78` at workflow level; step-level `YOUTUBE_API_KEY` secret and `GITHUB_ACTIONS=true` |
| Secrets | `YOUTUBE_API_KEY` (optional in code, required for Layer 1 completeness; not enforced by a precheck) |
| External Python packages | Full `requirements.txt`; Script 3 uses google-api-python-client, isodate, yt-dlp, selenium, webdriver-manager, optionally httplib2 |
| Network calls | Yes (YouTube Data API if key, yt-dlp, Chrome/YouTube watch page, pip install) |
| AI usage | None |
| Artifact | `enrich-debug-<run_number>` on failure only; 7-day retention; configured paths include a nonexistent legacy log path |
| Retention cleanup | `*_enriched.db` older than 546 days by mtime, after commit, not pushed |
| Commit target | `charts_archive/3_enrich-chart-data/` only |
| Concurrency control | None |

### Workflow caveats and recommended future hardening

These are observations from comparing the workflow to the current package; they are documented for the operator and are **not** applied by this documentation rewrite:

1. **Final report uses legacy table name `enriched_songs`.** Update SQL to enumerate `enriched_songs_%` tables or accept a week-specific table set. Until then, DB statistics in step 11 print `N/A` even on a successful run.
2. **Artifact log path `scripts/3_enrich_chart_data.py.log` does not exist.** Remove it from the path list or implement file logging. Package source and output DB paths still upload.
3. **Retention deletions are not committed.** Step 10 runs after step 8, so deleting old DB files does not remove them from Git. Move cleanup before commit (and stage deletions) or add a separate cleanup commit/push if repository retention is intended.
4. **Retention uses mtime, not week filename.** Compare filename week/year to a cutoff date for deterministic retirement across fresh clones.
5. **`ls -t` latest DB heuristic** may not select the week just enriched. Use the current week stem (discovered from the Script 1 DB directory) or run Python's discovery helper.
6. **No verification of `artist_track` schema** in step 5. A corrupt/wrong-schema catalog passes the existence check but degrades enrichment silently.
7. **No CI assertions in step 7.** The step lists files but does not fail on missing output or zero rows. Python exits non-zero only for discovery/enrichment exceptions; a zero-row chart still exits `0`.
8. **No `concurrency` block.** Overlapping manual dispatches can race on output commits and waste API quota; add a concurrency group with `cancel-in-progress: false` if needed.
9. **`git pull --rebase` lacks `--autostash`** and no explicit conflict handling. Usually fine because only the output directory is modified, but a dirty tree fails.
10. **Commit week uses `%W`**, not ISO `%V`/`%G`; it can disagree with the actual chart week label. Cosmetic if operators read the week from the DB filename.
11. **Step 6 timeout is job-level 60 min.** Layer 3 browser fallbacks across hundreds of distinct videos can exceed it. Monitor run duration; prefer configuring `YOUTUBE_API_KEY` and preinstalled dependencies.
12. **Full requirements install** slows the job and installs unrelated stage dependencies. A Script 3-specific requirements file would be leaner.

---

## ⏰ Manual Execution

This workflow is triggered **manually** through `workflow_dispatch` (manual execution only):

```yaml
on:
  # No cron schedule: manual execution only
  workflow_dispatch:
```

This stage is executed on demand; there is no automatic trigger from `push`, `pull_request`, or `schedule`. **GitHub Actions is the primary execution environment.** The Python package can also be run locally with the same module command for development or debugging, but local execution is optional and not the purpose of this stage.

### How to run it in GitHub Actions

1. Make sure Script 1 has run and committed at least one `charts_archive/1_download-chart/databases/youtube_charts_YYYY-Www.db`, and Script 2.2 has run and committed `charts_archive/2_2.build-song-catalog/build_song.db`.
2. Confirm the repository secret `YOUTUBE_API_KEY` exists (optional but recommended). Go to **Settings → Secrets and variables → Actions** and add/rotate it if needed. If it is absent, the job still runs Layers 2 and 3, but expects slower execution and incomplete likes/comments/language/region fields.
3. Open the repository's **Actions** tab.
4. Select **3 - Enrich Chart Data** in the left workflow list.
5. Click **Run workflow**.
6. Choose the branch (normally `main`) and confirm with **Run workflow**. The workflow takes no inputs.
7. Monitor the run:
   - Watch `🚀 Run enrichment script` for the phase logs and final summary.
   - Check `✅ Verify results` for the output directory listing.
   - Check `📤 Commit and push changes` to confirm the week's `*_enriched.db` was committed.
   - On failure, download the `enrich-debug-<run_number>` artifact and inspect the step logs; note that the configured legacy `.log` path will not be present.
   - `📋 Final report` runs always, but its database statistics currently print `N/A` because it queries the legacy `enriched_songs` table.
8. Verify the committed output under `charts_archive/3_enrich-chart-data/` on `main` or pull it locally.

**CLI alternative (GitHub CLI):**

```bash
gh workflow run "3 - Enrich Chart Data" --ref main
gh run list --workflow "3 - Enrich Chart Data" --limit 5
gh run watch <run-id>
```

> **Note:** There is no automatic trigger on `git push` for this workflow. Changes to the script do not trigger it automatically; run it manually to test changes or produce a new week.

### Optional: how to run it locally (development/debugging only)

1. **Activate the environment and set the working directory:**

   ```bash
   cd youtube-music-charts-intelligence
   source .venv/bin/activate   # if you use a virtual environment
   ```

2. **Ensure upstream inputs exist:**

   ```bash
   ls -lah charts_archive/1_download-chart/databases/youtube_charts_*_W*.db
   ls -lah charts_archive/2_2.build-song-catalog/build_song.db
   ```

   The chart with the numerically highest `(year, week)` is selected automatically. You do not choose the week.

3. **Optional: export the YouTube API key** (recommended for complete metadata and faster runs):

   ```bash
   export YOUTUBE_API_KEY="your_youtube_data_api_v3_key"
   ```

   For macOS/Linux in a shell profile, persist it there only if appropriate for your security posture. Never commit the key.

4. **Run the module from the repository root:**

   ```bash
   python -m scripts.3_enrich_chart_data
   ```

   Do **not** run `python scripts/3_enrich_chart_data/__main__.py`; relative imports fail.

5. **Handle the API-key prompt** if no key is set:
   - In an interactive terminal, the script warns and asks `Continue anyway? (y/n):`.
   - Answer `y` or `yes` to continue with Layers 2 and 3.
   - Answer `n` (or anything else) to cancel; exit code is `0` and no output file is written.
   - Piped/non-TTY runs continue automatically without prompting.
   - Ctrl-D / EOF continues automatically.

6. **Check the result:**

   ```bash
   ls -lah charts_archive/3_enrich-chart-data/
   ```

   The latest week's output is `<latest_stem>_enriched.db`. Open it with `sqlite3` or Python to inspect per-source tables.

### Local run without an API key

```bash
unset YOUTUBE_API_KEY
python -m scripts.3_enrich_chart_data
```

- `YOUTUBE_API_KEY` is read at import time. If you exported a key earlier in the same shell and unset it before launching a new Python process, the new process sees it unset. If you change the environment inside a running Python process, `config.YOUTUBE_API_KEY` does not update.
- Layer 1 (API) is skipped. Layer 2 (yt-dlp) runs for every unique video; Layer 3 (Selenium) runs for videos where all yt-dlp clients fail.
- Expect per-song latency in the seconds for yt-dlp and tens of seconds for Selenium (consent + waits). A cache hit for a repeated video avoids re-fetching.

### Local run with programmatic control

```python
import importlib

pipe = importlib.import_module("scripts.3_enrich_chart_data.pipeline")

# Non-interactive: never prompts, skips Layer 1 if config.YOUTUBE_API_KEY is empty
exit_code = pipe.run_pipeline()
print("exit code:", exit_code)

# CLI-equivalent with the API-key prompt gate
exit_code = pipe.main()
```

Because the package directory starts with a digit, use `importlib.import_module("scripts.3_enrich_chart_data")`, not a literal `import 3_enrich_chart_data`.

### Exit codes

| Code | Meaning | Typical cause |
| :-: | :--- | :--- |
| `0` | Success, or interactive cancel | All phases completed; or operator answered `n` to the API-key prompt |
| `1` | Discovery failure | Input directory missing, no `youtube_charts_YYYY-Www.db`, selected file vanished |
| `1` | Enrichment failure | Exception in Phase 6; temp DB aborted; previous output preserved |
| non-zero (Python default, usually `1`) | Uncaught phase exception | Catalog/chart read error, yt-dlp install failure/timeout, output preparation failure, summary failure, uncaught traceback |
| `130` (shell convention) | Interrupted | Ctrl+C raises `KeyboardInterrupt`; not caught by the pipeline; temp DB may remain |

**Enrichment failure message:**

```text
   ❌ Enrichment failed; previous output preserved: <exception text>
```

### What to do after a manual run

- Inspect the console summary for `Total songs`, `Multi-song` table breakdown, `unknown country`, `metadata errors`, and `catalog ID` coverage.
- If `metadata errors` is high, check whether the API key is configured/exhausted, whether yt-dlp is being blocked, and whether Chrome/ChromeDriver is installed for Layer 3.
- If `catalog ID` coverage is low, re-run Script 2.2 to refresh the catalog for the latest chart, then re-run Script 3.
- If running in Actions, ensure the output commit was pushed; if the workflow failed after publishing but before commit, the DB may exist only in the runner workspace (and in the failure artifact if uploaded).
- Do not edit the generated enriched DB by hand as a fix; re-run Script 3 to regenerate it from inputs.

### Manual execution checklist

| Check | Command / action |
| :--- | :--- |
| Python 3.10+ | `python --version` |
| Dependencies installed | `pip install -r requirements.txt` |
| Script 1 input present | `ls charts_archive/1_download-chart/databases/youtube_charts_*.db` |
| Script 2.2 catalog present | `ls -lh charts_archive/2_2.build-song-catalog/build_song.db` |
| Output directory present | `ls -ld charts_archive/3_enrich-chart-data` (also created at import) |
| API key (optional) | `test -n "$YOUTUBE_API_KEY" && echo set || echo unset` |
| Compile check | `python -m compileall -q scripts/3_enrich_chart_data` |
| Run | `python -m scripts.3_enrich_chart_data` |
| Inspect output | `ls -lah charts_archive/3_enrich-chart-data/` |

---

## 🔐 Environment Variables and Secrets

### Required secrets

**None are strictly required by the Python package.** Script 3 can run without credentials using Layers 2 and 3. However, the workflow references `secrets.YOUTUBE_API_KEY`, and Layer 1 (the richest and fastest metadata source) requires it, so treat it as **recommended, optional** rather than mandatory.

### Optional secrets

| Secret | Required? | Consumed by | Effect when missing |
| :--- | :--- | :--- | :--- |
| `YOUTUBE_API_KEY` | No (recommended) | Workflow step `🚀 Run enrichment script` → `config.YOUTUBE_API_KEY` → `fetch_video_metadata(..., api_key)` | Layer 1 skipped; Layers 2 and 3 used; `likes`, `comment_count`, `audio_language`, `region_restricted` stay at defaults |

### Workflow environment

| Variable | Where set | Value | Used by |
| :--- | :--- | :--- | :--- |
| `YOUTUBE_API_KEY` | Step `env` from `${{ secrets.YOUTUBE_API_KEY }}` | Secret value or empty string | `config.py` → orchestrator/Layer 1/redaction |
| `GITHUB_ACTIONS` | Step `env` | `true` | `config.IN_GITHUB_ACTIONS`; skips prompt; enables metadata warnings |
| `RETENTION_WEEKS` | Workflow-level `env` | `78` | Cleanup step (`RETENTION_WEEKS * 7` days) and final report text |
| GitHub context values | Provided automatically by Actions | — | Used by shell via `${{ github.* }}`, not read by Python |

### Local environment

| Variable | Required? | Example | Notes |
| :--- | :--- | :--- | :--- |
| `YOUTUBE_API_KEY` | No | `export YOUTUBE_API_KEY="..."` | Read once when `config.py` is imported. Changing it later in the same process does not update the constant. |
| `GITHUB_ACTIONS` | No | Leave unset locally | Setting `GITHUB_ACTIONS=true` disables the local API-key prompt and enables CI warning logs. |

### How to configure the secret

1. In GitHub, open **Settings → Secrets and variables → Actions**.
2. Under **Repository secrets** (or organization/environment secrets, depending on your setup), add `YOUTUBE_API_KEY`.
3. Paste a YouTube Data API v3 key with the YouTube Data API enabled in Google Cloud Console.
4. Save. Secrets are write-only after creation; to change it, replace the value.
5. Re-run the workflow manually. The key is injected only into the run step's environment.

### Permissions

```yaml
permissions:
  contents: write
```

`contents: write` is required for the commit/push step to publish `charts_archive/3_enrich-chart-data/` to `main`. No other permissions are requested. Branch protection may block the bot; configure an exemption or use a PR-based flow if needed.

### Secret handling guarantees

- `YOUTUBE_API_KEY` is never logged or written to SQLite in plain text by the Python package.
- `metadata.redaction.sanitize_error()` replaces the explicit key (raw, URL-quoted, and plus-quoted variants) and credential query parameters (`key`, `api_key`, `apikey`, `access_token`, `token`) with `[REDACTED]` before errors are cached, logged, or persisted.
- API extractor errors are sanitized at the extractor and again by the orchestrator's aggregate/final sanitization.
- Workflow step logs use GitHub's secret masking in addition to the script's redaction.
- The `error` column in enriched tables may contain `[REDACTED]` markers but should never contain the raw key. Failure artifacts include enriched DBs whose error strings are already sanitized.
- Redaction is best-effort, not a general DLP system: never print environment dumps, raw request headers, or arbitrary config objects into logs.

### What the script imports

**Standard library:**

```text
logging, os, sys, pathlib, re, urllib.parse, sqlite3, contextlib,
tempfile, dataclasses, typing, datetime, subprocess, threading, time, platform
```

**Third-party, Script 3 relevant:**

| Package | Used by | Import behavior | Auto-installed? |
| :--- | :--- | :--- | :--- |
| `google-api-python-client` (`googleapiclient`) | `api_extractor.py` | Imported inside function (after `isodate`) | **No**; must be installed via `requirements.txt` |
| `isodate` | `api_extractor.py` | Imported inside function | Yes, pip with `PIP_INSTALL_TIMEOUT` |
| `yt-dlp` | `pipeline/runtime.py`, `ytdlp_extractor.py` | Imported inside function | Yes, pip with `PIP_INSTALL_TIMEOUT` |
| `selenium` | `metadata/selenium/browser.py`, `consent.py`, `parser.py` | Imported inside functions | Yes, pip with `PIP_INSTALL_TIMEOUT` |
| `webdriver-manager` | `metadata/selenium/browser.py` | Imported inside function | Yes, pip with `PIP_INSTALL_TIMEOUT` |
| `httplib2` | `api_extractor.py` | Optional import inside function | Not installed by Script 3; usually a dependency of google-api-python-client |

`googleapiclient` is the exception to on-demand install: if it is missing, the API layer raises `ModuleNotFoundError`, which the orchestrator catches as an `API layer exception` and continues with Layers 2/3. This is why `pip install -r requirements.txt` is the recommended setup.

### Environment variables summary

| Variable | Set by workflow? | Required? | Secret? | Effect |
| :--- | :--- | :--- | :--- | :--- |
| `YOUTUBE_API_KEY` | Yes, from secret | No | **Yes** | Non-empty enables Layer 1 |
| `GITHUB_ACTIONS` | Yes (`true`) | No | No | Skips prompt; enables CI warnings |
| `RETENTION_WEEKS` | Yes (`78`) | No | No | Cleanup window and report text only |

---

## 🚀 Installation and Local Setup

### Prerequisites

| Requirement | Why | Notes |
| :--- | :--- | :--- |
| GitHub Actions `ubuntu-latest` | Primary execution environment (CI/CD) | Workflow targets this runner; local execution is secondary |
| Linux, macOS, or Windows (optional local run) | Development/debugging only | No POSIX-only dependency; local Windows can run, though CI is the intended environment |
| Python 3.10+ (3.12 recommended) | Modern type syntax (`int | None`, `dict[str, dict]`) | Workflow pins 3.12 |
| pip and venv | Install dependencies and optional runtime auto-installs | Use a virtual environment |
| Network access | API, yt-dlp, Chrome/ChromeDriver downloads, watch pages | Offline runs fail metadata layers and mark errors |
| Google Chrome | Layer 3 browser | The code uses `webdriver-manager` for the driver; Chrome itself must be installed |
| `requirements.txt` packages | API client, isodate, yt-dlp, selenium, webdriver-manager | Full repo requirements includes other stages |
| Script 1 latest chart DB | Discovery input | At least one `youtube_charts_YYYY-Www.db` |
| Script 2.2 catalog DB | Catalog join input | Optional at runtime, but workflow precheck requires it |
| `sqlite3` CLI (optional) | Manual inspection and workflow final report | Python's `sqlite3` module is always available |

### Step-by-step installation

#### 1. Clone the repository

```bash
git clone https://github.com/adroguetth/youtube-music-charts-intelligence.git
cd youtube-music-charts-intelligence
```

#### 2. Create a virtual environment (recommended)

```bash
# Linux / macOS
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
```

#### 3. Install Python dependencies

```bash
pip install -r requirements.txt
```

Script 3-relevant pins in the current file:

```text
google-api-python-client==2.149.0
isodate==0.7.2
yt-dlp
selenium==4.27.1
webdriver-manager==4.0.2
```

Notes:

- The full requirements file also installs Scripts 1, 2.1, 4, and 5 dependencies. That is convenient but heavier than a Script 3-only install.
- On-demand auto-installs exist for `isodate`, `yt-dlp`, `selenium`, and `webdriver-manager`, but preinstalling avoids runtime network variance and PEP 668 externally-managed environment failures.
- `google-api-python-client` is required for Layer 1; it is not auto-installed by Script 3.

#### 4. Verify Chrome and Selenium prerequisites

```bash
google-chrome --version
python -c "import selenium, webdriver_manager, yt_dlp, isodate; print('ok')"
```

- Layer 3 needs a working Chrome installation. `get_user_agent()` runs `google-chrome --version` with a 2-second timeout and falls back to version `126` if detection fails.
- ChromeDriver is downloaded by `webdriver-manager` on first Layer 3 use; the download is bounded by `DRIVER_INSTALL_TIMEOUT=120` s.
- Layers 1 and 2 work without Chrome/Selenium installed; Selenium imports are lazy.

#### 5. Verify upstream inputs exist

```bash
ls -lah charts_archive/1_download-chart/databases/youtube_charts_*.db
ls -lah charts_archive/2_2.build-song-catalog/build_song.db
```

You need at least one matching weekly chart database. The catalog is optional for the Python package but required by the GitHub Actions precheck; without it all rows receive default country/genre/id values.

#### 6. Optional: configure the API key

```bash
export YOUTUBE_API_KEY="your_youtube_data_api_v3_key"
```

Without it, Layers 2 and 3 still enrich metadata, but likes, comments, audio language, and region restriction remain at defaults.

#### 7. Compile and run

```bash
python -m compileall -q scripts/3_enrich_chart_data
python -m scripts.3_enrich_chart_data
```

### Why `-m` and not a file path?

```bash
# Correct
python -m scripts.3_enrich_chart_data

# Incorrect: relative imports fail
python scripts/3_enrich_chart_data/__main__.py
```

`__main__.py` uses `from .pipeline import main`, which only works when the package is executed as a module. The directory name begins with a digit, so ordinary `import 3_enrich_chart_data` syntax is invalid; use `python -m` or `importlib.import_module("scripts.3_enrich_chart_data")`.

### First run

On a fresh setup with inputs present:

1. `config.py` creates `charts_archive/3_enrich-chart-data/` at import.
2. Phase 1 finds the latest weekly chart DB.
3. Phase 2 loads `artist_track` (or logs warnings and continues with `{}`).
4. Phase 3 imports/installs `yt-dlp`.
5. Phase 4 reads every chart table.
6. Phase 5 creates the temp DB and per-source enriched tables.
7. Phase 6 fetches metadata and resolves catalog fields; progress lines and badges stream to stdout.
8. `close()` publishes `<stem>_enriched.db`; Phase 7 prints the summary.

### Disk usage expectations

| Item | Typical size | Notes |
| :--- | :--- | :--- |
| Enriched DB for one week | tens to low hundreds of KB | One table per chart; 100 rows each |
| Temp DB during a run | similar to final DB | Hidden `.tmp` in output dir; removed on close/abort |
| ChromeDriver cache | tens of MB | Managed by `webdriver-manager` outside the repo |
| Full `requirements.txt` environment | hundreds of MB | Includes unrelated stages and browser packages |

---

## ▶️ Running the Pipeline

### Common commands

```bash
# Standard local run from the repository root
python -m scripts.3_enrich_chart_data

# With API key for Layer 1 (recommended)
YOUTUBE_API_KEY="your_key" python -m scripts.3_enrich_chart_data

# Explicitly without API key (Layers 2 and 3; non-TTY auto-continues)
env -u YOUTUBE_API_KEY python -m scripts.3_enrich_chart_data

# Compile check without running
python -m compileall -q scripts/3_enrich_chart_data

# Inspect the output directory
ls -lah charts_archive/3_enrich-chart-data/

# Dispatch the manual workflow (GitHub CLI)
gh workflow run "3 - Enrich Chart Data" --ref main
gh run list --workflow "3 - Enrich Chart Data" --limit 5
gh run watch <run-id>
```

**No CLI flags:** Script 3 has no `argparse` or CLI options. Week selection, paths, timeouts, and prompt behavior are controlled by files and environment variables. Arguments passed to `python -m scripts.3_enrich_chart_data` are not parsed and have no effect.

### Programmatic invocation

```python
import importlib

pkg = importlib.import_module("scripts.3_enrich_chart_data")
pipe = importlib.import_module("scripts.3_enrich_chart_data.pipeline")

print("version:", pkg.__version__)
print("fetch_video_metadata:", callable(pkg.fetch_video_metadata))

exit_code = pipe.run_pipeline()   # never prompts
# exit_code = pipe.main()         # prompts locally if no key and TTY
print("exit code:", exit_code)
```

Because the package path begins with a digit, a literal `import scripts.3_enrich_chart_data` is a syntax error; use `importlib.import_module()` or `python -m`.

### GitHub Actions dispatch

1. Go to **Actions → 3 - Enrich Chart Data**.
2. Click **Run workflow**, choose the branch (normally `main`), and confirm.
3. Monitor the run; enriched DBs are committed to `main` on success by the workflow's commit step.
4. There are no inputs to provide.

### Exit codes

| Code | Meaning | Typical cause / action |
| :-: | :--- | :--- |
| `0` | Success or interactive cancel | Check the summary; if cancelled, re-run with a key or answer `y` |
| `1` | Discovery failure | No chart DB in `charts_archive/1_download-chart/databases`; run Script 1 or fix path |
| `1` | Enrichment failure | Phase 6 exception; previous output preserved; read the `Enrichment failed` line |
| non-zero (uncaught) | Phase 2/3/4/5/7 exception | Catalog/chart read failure, yt-dlp install failure, output prep failure, summary failure; inspect traceback |
| `130` (shell) | Interrupted | Ctrl+C; temp DB may remain; re-run after checking disk |

### What happens if there is no API key?

- Interactive TTY: warning + prompt; `y`/`yes` continues, anything else returns `0` without writing output.
- Non-TTY / CI: automatic continuation; Layer 1 skipped. Expect slower runs and default values for likes, comments, language, and region restriction.
- Programmatic `run_pipeline()`: never prompts; runs without Layer 1 when `config.YOUTUBE_API_KEY` is empty.

### What happens if the catalog is missing?

`CatalogRepository.load()` logs warnings and returns `{}`. Enrichment continues; every row receives `id=NULL`, `artist_country='Unknown'`, `genre='Unknown'`, `macro_genre='Pop'`, `genre_scene='Unknown'`, and `artists_found='0/0'`. The workflow's precheck prevents this in CI by failing before the Python script, but local runs allow it.

### What happens if there is no new chart?

If the latest chart file is the same week as a previous run, Script 3 still runs and regenerates `<stem>_enriched.db`. It does not skip already-processed weeks because there is no per-week state. The final binary may be logically similar (except `processed_at`) or byte-different; the workflow commit step decides whether Git sees a change.

### Re-running after a failure

Fix the cause (missing input, catalog schema, network, disk space, dependency) and run the same command again. The temp DB is new each run; the previous final DB (if any) remains until a successful run replaces it. No manual cleanup of the previous output is required unless hidden `.tmp` leftovers consume disk; they are ignored by the pipeline and can be removed safely when no Script 3 process is running.

### Inspecting the output

```bash
python - <<'PY'
import sqlite3, glob, os
path = sorted(glob.glob("charts_archive/3_enrich-chart-data/*_enriched.db"))[-1]
print("DB:", path)
conn = sqlite3.connect(path)
tables = [r[0] for r in conn.execute(
    "SELECT name FROM sqlite_master WHERE type='table' AND name LIKE 'enriched_songs_%' ORDER BY name"
)]
for t in tables:
    n = conn.execute(f'SELECT COUNT(*) FROM "{t}"').fetchone()[0]
    print(f"{t}: {n} rows")
conn.close()
PY
```

---

## 📤 Expected Output

### Console output

A successful run prints numbered phases. The exact metadata lines depend on whether `YOUTUBE_API_KEY` is set, how many songs hit the cache, and which layers succeed. Representative output:

```text
======================================================================
🎵 CHART ENRICHMENT PIPELINE (API → yt-dlp → Selenium)
   METADATA EXTRACTION + CATALOG INTEGRATION
📅 2026-12-24 10:00:00
======================================================================

1. 📂 LOCATING LATEST CHART DATABASE...
   ✅ Found: youtube_charts_2026-W52.db

2. 📀 LOADING SONG CATALOG...
📀 Loading song catalog for ID mapping from: .../charts_archive/2_2.build-song-catalog/build_song.db
   ✅ Loaded 1234 songs from catalog.
   📋 Sample entries from catalog (first 5):
      1. ID    1 | Artist A - Track A
         🌍 United States | 🎵 Pop / Pop / Global Pop/Rock | 👥 1/1
      ...

3. 🔧 CHECKING DEPENDENCIES...
   ✅ yt-dlp available

4. 📖 READING CHART DATA FROM youtube_charts_2026-W52.db...
   📊 Found 6 chart table(s): chart_data_global, chart_data_gb, chart_data_in, chart_data_kr, chart_data_mx, chart_data_us
      📋 chart_data_global: 100 songs
      ...
   ✅ 600 songs loaded across 6 table(s)

5. 🗃️  PREPARING OUTPUT DATABASE...
   ✅ Output database: .../charts_archive/3_enrich-chart-data/youtube_charts_2026-W52_enriched.db
   📋 Created table: enriched_songs_global
   ...

6. 🎬 ENRICHING 600 SONGS...
   ⏱️  This may take several minutes depending on the retrieval layer used...

   📊 Processing chart_data_global → enriched_songs_global (100 songs)
   [ 1/600] Track Name Prefix...              (⏱️3:47 📀 🌍US 🆔1842) → United States, Pop
   ...

7. 📊 FINAL SUMMARY:
   💾 Output database: .../charts_archive/3_enrich-chart-data/youtube_charts_2026-W52_enriched.db
      📊 Total songs:              600
      🌐 Multi-country collabs:    12 (2.0%)
      🗺️  Distinct countries:      45
      🎵 Distinct genres:          18
      ❓ Songs with unknown country: 3 (0.5%)
      ⚠️  Songs with metadata errors: 0 (0.0%)
      🆔 Songs with catalog ID:      580 (96.7%)
      📋 Per-table breakdown:
         enriched_songs_global: 100 songs
         enriched_songs_gb: 100 songs
         ...

======================================================================
✅ ENRICHMENT PIPELINE COMPLETED SUCCESSFULLY
======================================================================
```

Notes on console lines:

- `✅ Found: ...` comes from `discover.py`.
- Catalog sample logging only happens when `rows` is non-empty; if the catalog is empty or unavailable, those lines are absent or replaced by warnings.
- `PREPARING OUTPUT DATABASE` logs the **final** path, even though writes go to a hidden temp file; the temp file is an implementation detail.
- Per-song badge examples: `⏱️` duration, `📀` official, `📝` lyric, `🎤` live, `👥N` collaboration, `🌍CC` country abbreviation, `🌐` multi-country, `🆔N` catalog ID. If no badge applies, the suffix is `(<error first 20 chars>)` or `(No data)`.
- Final summary percentages are 1 decimal; distinct genres counts distinct `macro_genre` values excluding `Multi-genre` and NULL.

### Files written

| Item | Location | Notes |
| :--- | :--- | :--- |
| Enriched database | `charts_archive/3_enrich-chart-data/<chart_db_stem>_enriched.db` | Replaced atomically on success |
| Temp database (transient) | `charts_archive/3_enrich-chart-data/.<stem>_enriched.<random>.tmp` | Hidden; removed on close/abort; may remain after hard kill |
| SQLite journal (transient) | Next to temp DB while writing | Normally removed on commit/close |
| Console | stdout | Not written to a log file by the Python package |
| Workflow artifact (failure) | `enrich-debug-<run_number>` ZIP | 7-day retention; configured paths include legacy log, package, output dir |
| Workflow commit (success) | `charts_archive/3_enrich-chart-data/` | Only when changed |

Script 3 writes **no** files into `charts_archive/1_download-chart/` or `charts_archive/2_2.build-song-catalog/`.

### Output database content

One table per source chart table:

| Source table | Output table |
| :--- | :--- |
| `chart_data` | `enriched_songs_legacy` |
| `chart_data_global` | `enriched_songs_global` |
| `chart_data_<country>` | `enriched_songs_<country>` |

Each table has 28 columns in the fixed order documented in [Data Model and Schemas](#-data-model-and-schemas), plus four indexes. No flat `enriched_songs` table is created by the current package.

### Summary metric definitions

| Summary label | Calculation | Notes |
| :--- | :--- | :--- |
| `Total songs` | Sum of `COUNT(*)` across current-run tables | Counts per-table rows, not distinct songs |
| `Multi-country collabs` | Sum of rows where `artist_country = 'Multi-country'` | Percentage of total |
| `Distinct countries` | Union of distinct `artist_country` excluding `Unknown`/`Multi-country` | Integer |
| `Distinct genres` | Union of distinct `macro_genre` excluding `Multi-genre`/NULL | Uses macro genre, not detailed `genre` |
| `Songs with unknown country` | Sum of rows where `artist_country = 'Unknown'` | Includes catalog misses |
| `Songs with metadata errors` | Sum of rows where `error != ''` | NULL errors not counted |
| `Songs with catalog ID` | Sum of rows where `id IS NOT NULL` | Catalog coverage |
| Per-table breakdown | `COUNT(*)` per allowed table | Ordered by table discovery |

### Mocked end-to-end verification results

Local verification used SQLite fixtures and stubbed optional dependencies; no live YouTube API calls were made:

| Fixture | Source tables | Output tables | Rows |
| :--- | :--- | :--- | :--- |
| `youtube_charts_2026-W48.db` (legacy) | `chart_data` | `enriched_songs_legacy` | 100 |
| `youtube_charts_2026-W52.db` (multi-country) | `chart_data_global`, `chart_data_gb`, `chart_data_in`, `chart_data_kr`, `chart_data_mx`, `chart_data_us` | Matching six `enriched_songs_*` tables | 100 each, 600 total |
| Minimal required-column fixture | One or more chart tables with only required columns | Matching tables | Rows written with `NULL` for absent optional chart fields |

These results validate table mapping, row persistence, schema order (`artist_country, genre, macro_genre, genre_scene, artists_found, error, processed_at`), and summary aggregation. They do not validate live API/yt-dlp/Selenium behavior against YouTube; see limitations.

---

## ⚙️ Customization and Configuration

### 1. Paths (`config.py`)

| Setting | Default | Change when |
| :--- | :--- | :--- |
| `INPUT_DB_DIR` | `charts_archive/1_download-chart/databases` | Script 1 output location changes |
| `SONG_CATALOG_DB_PATH` | `charts_archive/2_2.build-song-catalog/build_song.db` | Catalog location/name changes |
| `OUTPUT_DIR` | `charts_archive/3_enrich-chart-data` | You want a different output directory |

All paths derive from `REPO_ROOT = Path(__file__).parent.parent.parent`. Moving the package within the repository changes where it looks for inputs/outputs. `OUTPUT_DIR` is created at import time. For tests, prefer passing explicit paths to `ChartInputRepository`, `CatalogRepository(path)`, and `OutputRepository(output_dir)` rather than editing global paths.

### 2. Environment variables (`config.py`)

```python
YOUTUBE_API_KEY = os.environ.get("YOUTUBE_API_KEY", "")
IN_GITHUB_ACTIONS = os.environ.get("GITHUB_ACTIONS") == "true"
```

- Both are read once at import. To change behavior in tests, patch `config.YOUTUBE_API_KEY` / `config.IN_GITHUB_ACTIONS` or reload the module.
- `IN_GITHUB_ACTIONS` matches only the exact lowercase value `"true"`.

### 3. Timeout constants (`config.py`)

| Constant | Default | Applies to | Increase if |
| :--- | :--- | :--- | :--- |
| `PIP_INSTALL_TIMEOUT` | `120` s | All `pip install` subprocesses | pip is slow on your network |
| `NETWORK_TIMEOUT` | `15` s | `httplib2.Http(timeout=...)` for API and `socket_timeout` for yt-dlp | API/yt-dlp responses are consistently slow |
| `DRIVER_INSTALL_TIMEOUT` | `120` s | ChromeDriver download thread | ChromeDriver download is slow |

Other hardcoded timeouts not in `config.py`:

| Location | Timeout |
| :--- | :--- |
| `selenium/browser.py` | 30 s page load (`set_page_load_timeout(30)`) |
| `selenium/parser.py` | 10 s per DOM element wait |
| `selenium/consent.py` | 3 s per consent selector wait (up to ~11 waits on no-dialog pages) |
| `selenium/utils.py` | 2 s Chrome version probe |

### 4. Throttling (`pipeline/phases/enrich.py`)

```python
time.sleep(0.1)
```

Executed after every song unconditionally (not only non-API layers, despite the comment). Increase to reduce request pressure; decrease for faster cached/API runs. For 600 songs this adds ~60 seconds total. API quota is better controlled by configuring the key and reducing distinct videos; there is no separate API rate limiter.

### 5. yt-dlp client rotation (`ytdlp_extractor.py`)

```python
YT_DLP_CLIENTS = ["android", "ios", "android_web", "web"]
```

Reorder to prefer a different client, or remove a client that is consistently blocked. Each entry is passed as `extractor_args.youtube.player_client`. Keep at least one valid client; an empty list produces `"yt-dlp: all clients failed"` with no network attempt.

### 6. YouTube URL allowlist (`utils/__init__.py`)

`_YOUTUBE_HOSTS` and `_YOUTUBE_PATH_PREFIXES` control accepted URLs. Add a host only when YouTube officially introduces one, and update path prefixes only with corresponding validation. Do not add arbitrary domains: the allowlist is a security boundary that prevents metadata layers from being pointed at non-YouTube URLs.

### 7. Catalog defaults (`storage/catalog_repository.py`)

| Field | Default |
| :--- | :--- |
| `song_id` | `None` |
| `artist_country` | `"Unknown"` |
| `genre` | `"Unknown"` |
| `macro_genre` | `"Pop"` |
| `genre_scene` | `"Unknown"` |
| `artists_found` | `"0/0"` |

Applied during `load()` normalization and again in `resolve()` for misses/NULL/empty values. If you change the policy, update both places and this document; also consider alignment with Script 2.2's defaults (`Multi-genre`/`Multi-scene` for new catalog rows).

### 8. Detector keyword lists (`metadata/detector.py`)

Add keywords to `detect_video_type`, collaboration regex patterns, channel type word lists, or the quarter rules. Keep Spanish keywords as functional data. Because classification is substring-based, test additions for false positives (e.g. short English words inside longer words). `detect_region_restrictions()` exists if you want the API extractor to call it instead of its inline equivalent.

### 9. Output schema (`storage/schema.py`)

The output is generated fresh each run, so there is no migration. To add a column:

1. Add `Column(...)` to `ENRICHED_COLUMNS` in the correct position.
2. Add a mapping in `INPUT_TO_OUTPUT_COLUMN_MAP` if the value comes from the chart row.
3. Populate it in `pipeline/phases/enrich.py::_build_output_row()`.
4. If derived from metadata, add the field to `metadata/schema.py::empty_metadata()` and every extractor path.
5. Update `README`/docs, summary queries if relevant, and workflow SQL if the report is fixed.
6. Ensure modules stay under 300 lines.

Adding a chart table is automatic; no schema change is needed.

### 10. Redaction patterns (`metadata/redaction.py`)

Add credential query parameter names to `_CREDENTIAL_PARAM_PATTERN` if new services use other parameter names. Keep the regex anchored on parameter boundaries and the value character class excluding `&`, whitespace, and quotes. Pass new explicit secrets through `sanitize_error(error, secrets)` at the layer that knows them.

### 11. Output naming (`storage/naming.py`)

`chart_table_to_suffix()` maps `chart_data` → `legacy`, `chart_data_global` → `global`, and any other `chart_data_<suffix>` → `<suffix>`. Changing these rules affects output table names, summary discovery, workflow SQL, and downstream stages; update them together.

### 12. Workflow trigger and retention (`.github/workflows/3_enrich-chart-data.yml`)

```yaml
on:
  workflow_dispatch:

env:
  RETENTION_WEEKS: 78
```

- Keep `workflow_dispatch` for manual runs. Adding cron would reintroduce automated external API and browser usage against shared runner IPs; this was intentionally removed.
- `RETENTION_WEEKS` controls the shell cleanup window (`* 7` days) and report text, not Python behavior.
- If you fix the workflow report, query `sqlite_master` for `enriched_songs_%` tables or discover the current week from the chart DB directory instead of hardcoding `enriched_songs`.
- If you change artifact expectations, update/remove the nonexistent `scripts/3_enrich_chart_data.py.log` path.

### 13. Add a new metadata layer

To insert a layer or change the order:

1. Add an extractor function returning the canonical `empty_metadata()` schema with a structured `error` on failure.
2. Export it from `metadata/extractors/__init__.py`.
3. Call it in `metadata/orchestrator.py` following the existing pattern: validate result with `is_valid_result()`, cache on success, append sanitized error on failure.
4. Ensure exceptions are caught so the chain continues.
5. Add timeout constants to `config.py` if it performs new external I/O.
6. Verify with stubs/mocks; no live API calls in tests.

### 14. What not to change lightly

| Setting / behavior | Why |
| :--- | :--- |
| `ENRICHED_INSERT_COLUMNS` order | `insert_row()` indexes row dicts by these names; schema/order changes must be coordinated |
| `METADATA_FIELDS`/`empty_metadata()` | Every extractor and `_build_output_row()` assumes the canonical keys |
| Default tuple `(None, "Unknown", "Unknown", "Pop", "Unknown", "0/0")` | Downstream SQL and workflow checks rely on these sentinel values |
| Atomic temp + `os.replace()` | Prevents partial/failed runs from corrupting published DB |
| Per-source table mapping | Downstream reports and Script 3 summary expect one table per source chart |
| Manual-only workflow | Avoids uncontrolled API quota use and CI browser blocking |

---

## 🐛 Troubleshooting

### Common issues and solutions

| Symptom | Likely cause | Solution |
| :--- | :--- | :--- |
| `FileNotFoundError: Input directory not found` | `charts_archive/1_download-chart/databases` missing | Run Script 1 or fix `INPUT_DB_DIR` |
| `FileNotFoundError: No chart database matching ...` | No filename matches `^youtube_charts_\d{4}-W\d{1,3}\.db$`, or matches are not regular files | Check uppercase `W`, `.db` suffix, no extra suffix; run Script 1 |
| `Missing columns in chart_data_x: {...}` | Source table lacks a required column | Required: `Rank`, `Artist Names`, `Track Name`, `YouTube URL`; restore/re-run Script 1 |
| `No chart_data tables found in ...` | Wrong DB selected or no matching tables | Inspect `sqlite_master`; fix Script 1 output |
| Catalog warnings `Song catalog not found` / `Continuing with id = NULL` | `build_song.db` absent/path wrong | Run Script 2.2; confirm path |
| `Table 'artist_track' not found in catalog database` | Wrong schema or empty catalog file | Re-run Script 2.2; inspect `sqlite_master` |
| `Error reading song catalog: no such column: ...` | Missing column other than legacy `genre`/`genre_scene` | Rebuild catalog with current Script 2.2; only those two columns are tolerated |
| Many `Unknown` countries / `id=NULL` | Catalog misses, absent catalog, or name mismatch | Re-run Script 2.2; compare exact `Artist Names`/`Track Name` strings |
| `API layer exception: No module named 'googleapiclient'` | API client not installed | `pip install -r requirements.txt`; Script 3 does not auto-install it |
| API layer errors/quota | Missing/invalid key, quota exhausted, API disabled | Check secret, Google Cloud API enablement, quota; Layers 2/3 continue |
| All metadata errors | Network blocked, yt-dlp blocked, Chrome/Driver missing, or invalid chart URLs | Inspect `error` values; test URL normalization; verify Chrome; configure API key |
| `yt-dlp` install fails or `TimeoutExpired` | pip network issue, externally managed env, timeout | Use venv, preinstall requirements, increase `PIP_INSTALL_TIMEOUT` |
| Slow runs | Layer 2/3 fallbacks for many unique videos, consent × selector waits, 0.1 s per-song sleep | Set `YOUTUBE_API_KEY`; ensure dependencies preinstalled; cache hits only help repeated videos |
| Selenium/ChromeDriver `TimeoutError` | ChromeDriver download > 120 s | Preinstall Chrome/ChromeDriver or increase `DRIVER_INSTALL_TIMEOUT` |
| Selenium errors / browser fails | Chrome missing, sandbox unavailable, DOM changed, consent selector mismatch | Run `google-chrome --version`; test headed/Chrome locally; update selectors/timeouts |
| `Enrichment failed; previous output preserved: ...` | Phase 6 exception (insert/row build/unexpected) | Read exception, fix cause, re-run; existing final DB is intact |
| `python scripts/.../__main__.py` ImportError | Relative imports need package execution | Use `python -m scripts.3_enrich_chart_data` |
| Arguments seem ignored | Script 3 has no CLI flags | Use env vars / config paths, not CLI args |
| Workflow final report shows `N/A` | Report queries legacy `enriched_songs` table | Expected mismatch with per-source tables; use Python summary or fix workflow SQL |
| Workflow artifact missing log | Configured `scripts/3_enrich_chart_data.py.log` is not created | Inspect step logs; upload package/output dirs only |
| Workflow commit/push fails | Branch protection, permissions, rebase conflict, concurrency | Check `contents: write`, branch rules, rerun; avoid overlapping dispatches |
| Hidden `.tmp` files remain | Process was killed before close/abort | Confirm no Script 3 running, then delete `.youtube_charts_*_enriched.*.tmp`; previous final DB remains valid |
| `database is locked` | Concurrent writer to chart/catalog DB or another process on output | Wait/stop other process; SQLite default 5 s timeout; no retry logic |
| `pip` PEP 668 externally-managed error | System Python without venv | Create/activate venv or preinstall in CI |
| Zero rows / empty tables | Chart tables empty or all ranks filtered unexpectedly | Check source row counts; summary prints 0 and still exits 0 |

### Debugging with logs

- The logger writes to `stdout` with a message-only format (`%(message)s`); redirect with `python -m scripts.3_enrich_chart_data 2>&1 | tee enrich_run.log`.
- Per-song `print()` output is interleaved with logger lines; a failed row's badge shows an error snippet, and the full sanitized error is in the output DB's `error` column.
- In GitHub Actions, expand `🚀 Run enrichment script`; if the job failed, download the `enrich-debug-<run_number>` artifact (7 days).
- Set `GITHUB_ACTIONS=true` locally to enable the orchestrator's CI warning lines for invalid URLs and failed metadata lookups.

### Inspecting the output database

```python
import sqlite3

db = "charts_archive/3_enrich-chart-data/youtube_charts_2026-W52_enriched.db"
conn = sqlite3.connect(db)
cur = conn.cursor()

tables = [r[0] for r in cur.execute(
    "SELECT name FROM sqlite_master WHERE type='table' AND name LIKE 'enriched_songs_%' ORDER BY name"
)]
for table in tables:
    count = cur.execute(f'SELECT COUNT(*) FROM "{table}"').fetchone()[0]
    errors = cur.execute(f'SELECT COUNT(*) FROM "{table}" WHERE error != \'\'').fetchone()[0]
    linked = cur.execute(f'SELECT COUNT(*) FROM "{table}" WHERE id IS NOT NULL').fetchone()[0]
    print(f"{table}: rows={count} linked={linked} errors={errors}")

for row in cur.execute("""
    SELECT rank, artist_names, track_name, artist_country, genre, macro_genre, genre_scene, error
    FROM enriched_songs_global
    ORDER BY rank
    LIMIT 10
"""):
    print(row)
conn.close()
```

### Isolating metadata layers

| Check | How |
| :--- | :--- |
| URL validation | Call `normalize_youtube_url()` / `extract_video_id()` with accepted and rejected forms |
| Cache behavior | Call `clear_cache()`, fetch a video once with stubs, fetch again, assert `cache_size()` |
| Layer fallback | Monkeypatch `fetch_metadata_via_api` (invalid result) and `fetch_metadata_via_ytdlp` (valid) in `metadata.orchestrator`, then call `fetch_video_metadata` with a key |
| Valid gate | Return a dict with `Duration (s)=0` and no error; confirm orchestrator treats it as failed |
| yt-dlp rotation | Stub `yt_dlp.YoutubeDL` to return duration 0 for first client and positive for second; confirm second client is used |
| Redaction | `sanitize_error("https://x?key=SECRET&a=1", ("SECRET",))` must not contain `SECRET` |
| Output failure safety | Create a previous final DB, raise during enrichment, confirm final bytes unchanged and temp removed |
| Stale/current summary | Reopen a DB with an extra `enriched_songs_old` table and pass `allowed_tables`; old table must not be counted |

### Common misconfigurations

- **Editing the catalog manually without Script 2.2:** fine for debugging, but the next Script 2.2 run may overwrite/repair it; keep `build_song.db` as Script 2.2's owned artifact.
- **Using a future-dated chart filename:** numeric week sort will select it; the week is not validated against the real calendar.
- **Adding parameters to chart URLs:** harmless; normalization strips extras for metadata calls and the raw URL is kept in output.
- **Expecting `youtube_url` to be canonicalized in output:** it is not; only the internal metadata URL is canonicalized.
- **Expecting SQLite to enforce the declared FK:** it does not; see Data Model.

---

## 📈 Monitoring and Maintenance

### Health indicators

| Indicator | Where to read | Healthy | Investigate if |
| :--- | :--- | :--- | :--- |
| Run exit/status | Workflow job / shell exit | `0` | `1` or traceback |
| Total rows | Final summary per table | 100 per source chart (or expected count) | Lower/zero (source empty or truncated) |
| Metadata error rate | Summary `Songs with metadata errors` | Low | High (key/quota/network/blocking/Chrome) |
| Catalog ID coverage | Summary `Songs with catalog ID` | High | Low (re-run Script 2.2 for the week) |
| Unknown country | Summary `Songs with unknown country` | Low | High due to missing/incomplete catalog |
| Distinct countries/genres | Summary | Plausible vs previous weeks | Collapse to `Unknown`/`Pop` (catalog problem) |
| Table set | Output `sqlite_master` | Matches source chart tables | Missing/extra tables |
| Run duration | Workflow run log | Well under 60 min | Approaching timeout (Selenium/yt-dlp fallback) |
| Failure artifact | Actions artifacts | Only on failure | Upload warnings/missing log expected |

### Useful SQL

```sql
-- List current-run tables and row counts (repeat per table)
SELECT name FROM sqlite_master
WHERE type = 'table' AND name LIKE 'enriched_songs_%' ORDER BY name;

SELECT COUNT(*) AS rows,
       SUM(CASE WHEN error != '' THEN 1 ELSE 0 END) AS errors,
       SUM(CASE WHEN id IS NOT NULL THEN 1 ELSE 0 END) AS with_id,
       SUM(CASE WHEN artist_country = 'Unknown' THEN 1 ELSE 0 END) AS unknown_country
FROM enriched_songs_us;

-- Top error messages (sanitized) in one table
SELECT substr(error, 1, 120) AS err, COUNT(*) AS n
FROM enriched_songs_global
WHERE error != ''
GROUP BY err ORDER BY n DESC LIMIT 10;

-- Country/genre distribution in one table
SELECT artist_country, COUNT(*) AS n
FROM enriched_songs_global
GROUP BY artist_country ORDER BY n DESC LIMIT 10;

SELECT genre, macro_genre, genre_scene, COUNT(*) AS n
FROM enriched_songs_global
GROUP BY genre, macro_genre, genre_scene ORDER BY n DESC LIMIT 10;

-- Rows that used Selenium-only/short metadata defaults (example signal)
SELECT COUNT(*) FROM enriched_songs_us
WHERE likes = 0 AND comment_count = 0 AND audio_language = '';
```

Remember to replace the table name for each source table; there is no flat `enriched_songs` table in the current schema.

### Regular maintenance

| Cadence | Task |
| :--- | :--- |
| **Each run** | Inspect the Python summary for row counts, error rate, unknown country, and catalog coverage. Confirm the workflow commit contains the expected week's DB. |
| **Weekly (if producing weekly data)** | Run Script 1, then Script 2.2 to refresh catalog coverage, then dispatch Script 3 manually. Check `error` patterns after any YouTube/API change. |
| **Monthly** | Review metadata error trends and layer behavior; verify Chrome/ChromeDriver still launch; check disk usage of enriched DBs and hidden `.tmp` leftovers. |
| **Quarterly** | Rotate `YOUTUBE_API_KEY` if quota/security policy requires; review retention (workflow currently deletes only local files after commit); update dependency pins (`google-api-python-client`, `yt-dlp`, `selenium`, `webdriver-manager`). |
| **Yearly** | Review schema/downstream compatibility, docs, and known limitations; clean old Git history only with a separate policy. |

### Operational alerts to consider

- Non-zero workflow conclusion or missing expected output commit.
- Metadata error rate above a threshold (e.g. >10% of rows).
- Catalog ID coverage drop below a threshold (e.g. <80%).
- Zero-row output or missing per-source tables.
- Job duration approaching the 60-minute timeout.
- Unexpected fallback to Selenium for a large share of rows (orchestrator logs only failures in CI; detect via fields like zero likes/language and long runtime).

### Retention notes

The workflow's cleanup step deletes local `*_enriched.db` older than `RETENTION_WEEKS` by mtime after the commit step; those deletions are not pushed, so they do not prune Git history. To actually retire old weeks from the repository, add a commit/push stage after cleanup (with filename-based cutoff) and coordinate with downstream consumers. Script 3 itself never deletes any week's output; it only replaces the week it is run on.

---

## 🧪 Testing and Validation

No `tests/` directory or pytest suite is checked into the repository for Script 3. Verification is done with inline Python scripts using SQLite fixtures and stubbed optional dependencies. No live YouTube API calls are required.

### 1. Compile every module

```bash
python -m compileall -q scripts/3_enrich_chart_data
```

Catches syntax errors without executing the pipeline. The current package compiles cleanly.

### 2. Module size guard

```bash
find scripts/3_enrich_chart_data -name '*.py' -print0 | xargs -0 wc -l | sort -nr | head -10
```

Every module must stay below 300 lines. Current maximum is `storage/output_repository.py` at 270.

### 3. Import smoke test

```python
import importlib

pkg = importlib.import_module("scripts.3_enrich_chart_data")
assert pkg.__version__ == "1.0.0"
assert callable(pkg.fetch_video_metadata)

meta = importlib.import_module("scripts.3_enrich_chart_data.metadata")
assert callable(meta.fetch_video_metadata)
assert callable(meta.get_cached)

cfg = importlib.import_module("scripts.3_enrich_chart_data.config")
orch = importlib.import_module("scripts.3_enrich_chart_data.metadata.orchestrator")
assert orch.logger is cfg.logger

pipe = importlib.import_module("scripts.3_enrich_chart_data.pipeline")
assert callable(pipe.main) and callable(pipe.run_pipeline)
print("import smoke OK")
```

This also confirms the metadata package imports without requiring Selenium, yt-dlp, or googleapiclient at module import time.

### 4. Pure helper checks (URL and detector)

```python
import importlib
u = importlib.import_module("scripts.3_enrich_chart_data.utils")

assert u.extract_video_id("https://youtu.be/dQw4w9WgXcQ") == "dQw4w9WgXcQ"
assert u.extract_video_id("https://www.youtube.com/watch?v=dQw4w9WgXcQ") == "dQw4w9WgXcQ"
assert u.extract_video_id("https://youtu.be/dQw4w9WgXcQEXTRA") is None  # >11 chars rejected
assert u.normalize_youtube_url("https://youtu.be/dQw4w9WgXcQ?si=x") == "https://www.youtube.com/watch?v=dQw4w9WgXcQ"
assert u.normalize_youtube_url("http://m.youtube.com/shorts/dQw4w9WgXcQ") == "https://www.youtube.com/watch?v=dQw4w9WgXcQ"
assert u.normalize_youtube_url("https://evil.example/watch?v=dQw4w9WgXcQ") is None
assert u.normalize_youtube_url("https://user:pass@youtube.com/watch?v=dQw4w9WgXcQ") is None
assert u.normalize_youtube_url("https://youtube.com:443/watch?v=dQw4w9WgXcQ") is None
assert u.normalize_youtube_url("ftp://youtube.com/watch?v=dQw4w9WgXcQ") is None

det = importlib.import_module("scripts.3_enrich_chart_data.metadata.detector")
assert det.detect_video_type("Song (Official Video)", "")["is_official_video"] is True
assert det.detect_video_type("Song (Lyric Video)", "")["is_lyric_video"] is True
assert det.detect_video_type("Song (Live)", "")["is_live_performance"] is True
assert det.detect_video_type("Song (Remix)", "")["is_special_version"] is True
assert det.detect_collaboration("A feat. B", "A & B")["artist_count"] == 2
assert det.detect_channel_type("ArtistVEVO")["channel_type"] == "VEVO"
assert det.detect_channel_type("Artist - Topic")["channel_type"] == "Topic"
assert det.detect_channel_type("")["channel_type"] == "unknown"
assert det.parse_upload_season("2026-12-24T00:00:00Z")["upload_season"] == "Q4"
assert det.parse_upload_season("bad")["upload_season"] == "unknown"
assert det.detect_region_restrictions({"regionRestriction": {"blocked": ["US"]}})["region_restricted"] is True
print("URL + detector checks OK")
```

### 5. Catalog checks (current, legacy, missing)

```python
import importlib, sqlite3, tempfile
from pathlib import Path

cat_mod = importlib.import_module("scripts.3_enrich_chart_data.storage.catalog_repository")
CatalogRepository = cat_mod.CatalogRepository

with tempfile.TemporaryDirectory() as td:
    p = Path(td) / "build_song.db"
    conn = sqlite3.connect(p)
    conn.execute("""CREATE TABLE artist_track (
        id INTEGER PRIMARY KEY, artist_names TEXT, track_name TEXT,
        artist_country TEXT, genre TEXT, macro_genre TEXT,
        genre_scene TEXT, artists_found TEXT)""")
    conn.execute("INSERT INTO artist_track VALUES (1,'A & B','Song','Chile','Pop','Pop','Global Pop/Rock','2/2')")
    conn.execute("INSERT INTO artist_track VALUES (2,NULL,'Bad','Chile','Pop','Pop','Global Pop/Rock','0/1')")
    conn.commit(); conn.close()

    repo = CatalogRepository(p)
    lookup = repo.load()
    assert len(lookup) == 1
    assert repo.resolve(lookup, "A & B", "Song") == (1, "Chile", "Pop", "Pop", "Global Pop/Rock", "2/2")
    assert repo.resolve(lookup, "missing", "Song") == (None, "Unknown", "Unknown", "Pop", "Unknown", "0/0")

    legacy = Path(td) / "legacy.db"
    conn = sqlite3.connect(legacy)
    conn.execute("""CREATE TABLE artist_track (
        id INTEGER, artist_names TEXT, track_name TEXT, artist_country TEXT,
        macro_genre TEXT, artists_found TEXT)""")
    conn.execute("INSERT INTO artist_track VALUES (5,'X','Y','Brazil','Latin','1/1')")
    conn.commit(); conn.close()
    lk = CatalogRepository(legacy).load()
    assert lk[("X", "Y")] == (5, "Brazil", "Unknown", "Latin", "Unknown", "1/1")

    assert CatalogRepository(Path(td) / "missing.db").load() == {}
print("catalog checks OK")
```

### 6. Output repository: temp, abort, stale, summary

```python
import importlib, sqlite3, tempfile
from pathlib import Path

out_mod = importlib.import_module("scripts.3_enrich_chart_data.storage.output_repository")
OutputRepository = out_mod.OutputRepository

with tempfile.TemporaryDirectory() as td:
    d = Path(td)
    repo = OutputRepository(d)
    final = repo.open("week_test")
    mapping = repo.create_all_tables(["chart_data", "chart_data_us"])
    assert mapping == {"chart_data": "enriched_songs_legacy", "chart_data_us": "enriched_songs_us"}
    assert final.name == "week_test_enriched.db"
    assert not final.exists()  # still temp
    repo.abort()
    assert not final.exists()
    assert not list(d.glob(".*.tmp"))

    repo = OutputRepository(d)
    repo.open("week_test")
    repo.create_all_tables(["chart_data_us"])
    repo.close()
    conn = sqlite3.connect(final)
    assert conn.execute("SELECT name FROM sqlite_master WHERE name='enriched_songs_us'").fetchone()
    assert not conn.execute("SELECT name FROM sqlite_master WHERE name='enriched_songs_legacy'").fetchone()
    conn.close()

    stats = OutputRepository(d)
    stats.open_existing("week_test")
    s = stats.get_summary_stats(allowed_tables={"enriched_songs_us"})
    assert s["total"] == 0 and set(s["per_table"]) == {"enriched_songs_us"}
    stats.close()
print("output repository checks OK")
```

### 7. Metadata orchestrator with stubs

```python
import importlib
orch = importlib.import_module("scripts.3_enrich_chart_data.metadata.orchestrator")
cache = importlib.import_module("scripts.3_enrich_chart_data.metadata.cache")
red = importlib.import_module("scripts.3_enrich_chart_data.metadata.redaction")

cache.clear_cache()
url = "https://www.youtube.com/watch?v=dQw4w9WgXcQ"

# Invalid URL: error returned and NOT cached
bad = orch.fetch_video_metadata("https://evil.example/watch?v=dQw4w9WgXcQ")
assert bad["error"].startswith("Invalid input") and cache.cache_size() == 0

# API invalid -> yt-dlp valid -> stops before Selenium, caches success
calls = {"api": 0, "ytdlp": 0, "selenium": 0}
def fake_api(u, a, k):
    calls["api"] += 1
    return {"error": "API: quota", "Duration (s)": 0}
def fake_ytdlp(u, a=""):
    calls["ytdlp"] += 1
    d = orch.empty_metadata()
    d.update({"Duration (s)": 227, "duration (m:s)": "3:47"})
    return d
def fake_sel(u, a=""):
    calls["selenium"] += 1
    raise AssertionError("Selenium should not run")

orch.fetch_metadata_via_api = fake_api
orch.fetch_metadata_via_ytdlp = fake_ytdlp
orch.fetch_metadata_via_selenium = fake_sel

res = orch.fetch_video_metadata(url, "A", "SECRET_KEY")
assert res["Duration (s)"] == 227
assert calls == {"api": 1, "ytdlp": 1, "selenium": 0}
orch.fetch_video_metadata(url, "A", "SECRET_KEY")
assert calls == {"api": 1, "ytdlp": 1, "selenium": 0}  # cache hit

assert "SECRET_KEY" not in red.sanitize_error("https://x?key=SECRET_KEY&a=1", ("SECRET_KEY",))
print("metadata orchestrator checks OK")
```

Note: `orch.empty_metadata` is imported into the orchestrator module from `metadata.schema`, so it is available as an attribute in this test. Stubs replace module-level functions; `fetch_video_metadata` looks them up as globals at call time.

### 8. Secret redaction checks

```python
red = importlib.import_module("scripts.3_enrich_chart_data.metadata.redaction")
s = red.sanitize_error("request failed https://api?key=ABC123&token=TOK", ("ABC123", "TOK"))
assert "ABC123" not in s and "TOK" not in s
assert "[REDACTED]" in s
assert red.sanitize_error("plain error") == "plain error"
print("redaction checks OK")
```

### 9. End-to-end pipeline verification (mock)

The local verification created temporary Script 1 chart DBs and a catalog, patched `config` constants and metadata functions to return deterministic stubs, and ran `run_pipeline()`. Results:

| Fixture | Verified outcome |
| :--- | :--- |
| `youtube_charts_2026-W48.db` legacy `chart_data` | `run_pipeline()` returns `0`; `enriched_songs_legacy` has 100 rows; no other enriched tables |
| `youtube_charts_2026-W52.db` six country/global tables | Returns `0`; matching six `enriched_songs_*` tables, 100 rows each, 600 total |
| Minimal required-column chart (no `Periods on Chart`/`Views`) | Runs end-to-end; optional output fields are `NULL` |
| New catalog schema | Country, genre, macro_genre, genre_scene, artists_found resolved |
| Legacy catalog missing `genre`/`genre_scene` | Loads; missing fields become `Unknown` |
| `PRAGMA table_info` on output | Order ends `..., artist_country, genre, macro_genre, genre_scene, artists_found, error, processed_at` |
| Secret redaction | Key and `key=`/`token=` params replaced with `[REDACTED]` |
| URL allowlist | Non-YouTube hosts/credentials/ports rejected; canonical watch URL returned |
| Timeouts | pip/network/yt-dlp/ChromeDriver calls use configured bounds |
| Lazy Selenium | Package imports without Selenium; browser/parser/consent import Selenium inside functions |
| Output freshness/atomicity | Stale tables absent; `abort()` preserves previous DB and removes temp |
| Cleanup | Cursors via `closing()`; connections/WebDriver closed on failure; driver quit on setup failure |

To re-run an equivalent E2E check locally, stub `metadata.orchestrator.fetch_video_metadata` (or monkeypatch `pipeline.phases.enrich.fetch_video_metadata`), point `config.INPUT_DB_DIR` / `SONG_CATALOG_DB_PATH` / `OUTPUT_DIR` at temp directories, and call `run_pipeline()`. Always assert no temp files remain and that the final DB opens cleanly.

### 10. Workflow dry run (manual)

There is no `act`-based CI test in the repository. To validate the workflow:

1. Push changes to a branch or use the Actions tab on `main`.
2. Manually dispatch **3 - Enrich Chart Data**.
3. Verify steps 5–8 (catalog check, Python run, results listing, commit).
4. Check the Python summary in step 6 (authoritative); expect step 11 DB stats to print `N/A` due to the legacy `enriched_songs` query.
5. If testing failure handling, temporarily remove the catalog locally? Do not push destructive changes; use a draft branch or a locally simulated failure.

### Test approach summary

- **No live network or YouTube API calls** during verification.
- Stubs/mocks cover `isodate`, `googleapiclient`, `yt_dlp`/`yt-dlp`, Selenium, and metadata layer functions.
- SQLite fixtures cover legacy and multi-table charts, current and legacy catalogs, and missing inputs.
- Confirm module count/line guard and compile after any change.
- If a pytest suite is added later, mirror these fixtures under `tests/` and keep it offline by default.

---

## ❓ FAQ

### Do I need a YouTube API key?

No. Layers 2 (yt-dlp) and 3 (Selenium) work without one. The key enables Layer 1, which is faster and returns likes, comments, audio language, and region restrictions.

### Can Script 3 run on Windows?

Yes, locally. The script is designed primarily for GitHub Actions (`ubuntu-latest`), where it is supposed to run, but the Python package has no POSIX-only dependency and can run locally on Windows as well. On Windows the Chrome-version probe is skipped and the user-agent falls back to a default Chrome version; local execution is still possible, just not the intended purpose of this stage.

### Does it modify the source chart DB or catalog?

No. Both are opened with ordinary connections but only queried (`SELECT`/`PRAGMA`). No writes, DDL, or deletes target those files.

### What happens if the catalog is missing?

Enrichment continues with defaults: `id=NULL`, `artist_country='Unknown'`, `genre='Unknown'`, `macro_genre='Pop'`, `genre_scene='Unknown'`, `artists_found='0/0'`. The workflow's precheck fails earlier if `build_song.db` is absent in CI.

### Are videos re-fetched if they appear in multiple charts?

No, as long as they share the same canonical 11-character video ID. Successes and final failures are cached for the run, so repeated appearances reuse the cached result.

### Is the output atomic?

Yes. All writes go to a hidden temp DB in the output directory; `close()` commits and atomically replaces the final DB with `os.replace()`. Failures call `abort()` and preserve the previous final DB.

### What happens if the process is killed?

The previous final DB remains untouched, but a hidden `.tmp` file (and possibly journal side files) may remain because Python cleanup does not run. Delete leftovers when no Script 3 process is running.

### Can I run this on a schedule?

Not through this workflow; cron was removed intentionally and only `workflow_dispatch` remains. You can schedule it locally via cron/systemd or dispatch the workflow via API/CLI if you accept the external API/browser load.

### Are secrets safe in logs and the DB?

`YOUTUBE_API_KEY` is never logged or stored in plain text; `sanitize_error()` redacts explicit key variants and listed credential query parameters before errors are cached, logged, or persisted. Redaction is best-effort, not a general DLP system.

### What if Selenium is not installed?

The package imports fine; Selenium is imported lazily and auto-installed on first Layer 3 use. Chrome itself must be present for the driver to work.

### How are legacy catalogs handled?

`PRAGMA table_info(artist_track)` detects missing `genre`/`genre_scene`; those columns are selected as `NULL` and normalized to `Unknown`. All other missing read columns cause the catalog load to fail gracefully and return an empty lookup (all defaults).

### Why is `duration_ms` a string like `"3:47"`?

Historical naming: the field stores the formatted `duration (m:s)` display string, while `duration_s` stores total seconds. Downstream code should use `duration_s` for numeric calculations.

### Why are some fields always 0 or empty?

`likes`, `comment_count`, `audio_language`, and `region_restricted` are populated only by Layer 1 (YouTube Data API). Without a valid key or if the API fails, they remain at defaults even if yt-dlp or Selenium succeeded.

### Why does `error` exist if all layers failed and defaults were written?

The row is still kept for chart completeness. `error` explains why metadata is missing (joined sanitized layer errors), and the summary reports how many rows have errors. Filter `error = ''` to use only fully enriched rows.

### Does the output preserve all chart columns?

No. It maps only `Rank`, `Artist Names`, `Track Name`, `YouTube URL`, `Periods on Chart`, and `Views`. Other Script 1 columns (`Previous Rank`, `Views Raw`, `Growth`, dates, `week_id`, `is_synthetic`) are dropped. The original chart DB remains available if you need them.

### Does Script 3 pick the newest week by filename or modification time?

By filename: numeric `(year, week)` parsed from `youtube_charts_YYYY-Www.db`. Modification time is not used. The workflow's final report uses `ls -t` only for display and can disagree with the actual selected week.

### Why are there multiple enriched tables instead of one?

To mirror the Script 1 multi-country layout and preserve which chart each row came from. `chart_data` (legacy) maps to `enriched_songs_legacy`; `chart_data_global` to `enriched_songs_global`; country tables map by suffix. A flat `enriched_songs` table is not created by the current package.

### Does it enforce the foreign key to `artist_track`?

No. SQLite foreign keys are off by default, the code never enables `PRAGMA foreign_keys=ON`, and the enriched DB is a separate file from `build_song.db`. The `id` is a copied integer, not an enforced reference.

### Will re-running the same week produce the same file?

Logically yes for identical inputs/catalog/metadata (except `processed_at`), and the file is replaced atomically. Byte-for-byte output may differ due to timestamp and SQLite metadata; live metadata changes can also alter values.

### Why does the workflow final report print `N/A` for database statistics?

The report still queries the deprecated flat table `enriched_songs`, while the current package creates `enriched_songs_<suffix>` tables. The Python summary printed in the run step is correct. Fixing the workflow query is a documented future improvement.

### Why are old databases not being removed from Git despite cleanup?

The cleanup step runs after commit/push and deletes local files only; the deletions are not staged/committed/pushed. It also uses file mtime, which is reset by checkout. Real repository retention needs a committed cleanup step with filename-based week cutoff.

### Can I reprocess an older week?

The pipeline always selects the latest matching chart DB in `INPUT_DB_DIR`. To reprocess an older week locally, temporarily point `INPUT_DB_DIR` to a directory containing only that week's DB (or copy/rename), run, then restore. Do not rename old files in the main input directory unless you intend future runs to pick the renamed week. The workflow does not accept a week input.

### Does this stage use AI?

No. It uses YouTube Data API, yt-dlp, and Selenium for metadata; no LLM or AI service is called.

---

## 🧱 Known Limitations and Future Improvements

### Current limitations

1. **No persistent metadata cache.** Cache is process-local; every run refetches all distinct videos. A SQLite/disk cache with TTL would reduce API quota and browser time.
2. **Failure caching for the whole run.** A transient failure is not retried within the same run; there is no per-layer retry/backoff.
3. **No concurrency control or locking.** Parallel runs both write temp files; last `os.replace()` wins. The workflow has no `concurrency` group, and there is no retry if a source DB is locked.
4. **Hard-kill leftovers.** A killed process can leave hidden `.tmp`/journal files; there is no startup sweep.
5. **Foreign key not enforced.** Declared only; SQLite enforcement is off by default and the target table is in another database file.
6. **No output schema migration.** Old enriched DBs are not upgraded; only newly run weeks use the current schema.
7. **Only the latest week is processed.** No week argument; historical reprocessing requires pointing `INPUT_DB_DIR` at a directory with only that week or similar temporary arrangement.
8. **Dropped chart columns.** Only six Script 1 fields are mapped; `Previous Rank`, `Views Raw`, `Growth`, dates, `week_id`, `is_synthetic` are not persisted.
9. **Synthetic chart rows are not filtered.** `is_synthetic` is not checked; synthetic fallback rows would be enriched.
10. **Layer 3 is slow and DOM-dependent.** Consent waits can add up to ~33 s on pages without a dialog; parser waits up to ~40 s total per element miss; selectors may break when YouTube changes its DOM. Selenium cannot supply likes/comments/language/region.
11. **Metadata completeness depends on Layer 1.** Without a key or with API failure, four fields remain at defaults and `region_restricted` is false.
12. **Catalog coverage depends on Script 2.2.** Missing songs or legacy columns silently degrade to `Unknown`/`Pop`/`0/0`; only the summary exposes coverage.
13. **Catalog duplicate keys.** Lookup overwrites earlier catalog rows with later rows silently (no uniqueness check in Script 3).
14. **Detector heuristics are substring-based and English/Spanish-centric.** Keyword matching can produce false positives (e.g. `"live"` inside another word; `"music"` classifying channels as `Label/Studio`); `is_special_version` is computed but not persisted.
15. **Workflow/report mismatches.** Final report queries legacy `enriched_songs`; artifact references a nonexistent log file; cleanup deletions are not committed; cleanup uses mtime; `ls -t` may not reflect the selected week. See [Workflow caveats](#workflow-caveats-and-recommended-future-hardening).
16. **No CI output assertions.** Step 7 lists files but does not fail on missing output or zero rows; summary success prints even for zero songs.
17. **Uncaught phase errors.** Only Phase 1 and Phase 6 are translated to return `1`; other phase exceptions surface as tracebacks (non-zero via CLI, but programmatic callers must handle them).
18. **No repository test suite.** Verification is manual inline scripts/stubs; there is no checked-in pytest suite or CI test job.
19. **Primary target is GitHub Actions; local execution is optional** (including Windows, which works locally but is not the intended operating model). There is no schema/versioning field in output to let consumers detect schema changes automatically.
20. **`googleapiclient` not auto-installed**, unlike `isodate`/`yt-dlp`/Selenium; a missing API client downgrades to a Layer 1 exception per song.

### Future improvements

- **Persistent metadata cache** (SQLite or JSON) keyed by video ID with configurable TTL, storing both successes and failures; invalidate on schema/field changes.
- **Retry/backoff policy** for transient API/yt-dlp failures, distinct from permanent "video not found" errors.
- **Output schema version column** (e.g. `schema_version`) and migration/backfill tooling for historical enriched DBs.
- **Section-specific workflow fixes:** enumerate `enriched_songs_%` in the final report, remove/fix the legacy log artifact path, commit retention deletions with filename-based week cutoff, add `concurrency`, and add output assertions.
- **Script 3-specific requirements file** to shrink CI install time.
- **Configuration via CLI/env** for choosing a week, output path, sleep interval, client list, and layer enablement (e.g. `--no-selenium`).
- **Per-artist metadata table** for collaborations (artist-level country/genre/metadata), rather than only aggregate song fields.
- **Improve Layer 3** (reuse a single browser session/driver across videos, block images/media, use YouTube transcript/metadata API where permitted) to reduce per-song overhead.
- **Structured JSON logging** and a run report artifact with per-layer success/failure counts.
- **Pytest suite** built from the inline checks in [Testing and Validation](#-testing-and-validation), entirely offline via fixtures/stubs.
- **Detector tuning** with word-boundary regexes and locale-aware keyword lists; optionally persist `is_special_version` if downstream needs it.
- **SQLite FK document/cleanup:** either remove the unenforceable FK from DDL or attach `build_song.db` and validate IDs at insert time.

---

## 📐 Performance Reference

### Typical run characteristics

| Metric | Value / behavior |
| :--- | :--- |
| Package size | 37 Python files, 4,361 lines; largest module 270 lines |
| Chart fixtures | W48 legacy: 100 rows → 1 table; W52: 6 tables × 100 = 600 rows |
| Cache lookup | O(1) dict lookup by 11-char `video_id` |
| Catalog load | One pass over `artist_track`; O(n) to load |
| Catalog resolution | O(1) dict lookup by `(artist_names, track_name)` per row |
| Table discovery / mapping | O(T log T) for T chart tables; T is tiny (1–7) |
| Chart dedup query | One grouped scan per chart table (`GROUP BY Rank`) |
| Output insert | One parameterized INSERT per row; one commit at `close()` |
| Summary | ~8 `COUNT`/`DISTINCT` queries per enriched table |

### Timeout and latency constants

| Constant / wait | Value |
| :--- | :--- |
| Per-song sleep | `0.1` s (unconditional) |
| `PIP_INSTALL_TIMEOUT` | 120 s |
| `NETWORK_TIMEOUT` (API HTTP / yt-dlp socket) | 15 s |
| `DRIVER_INSTALL_TIMEOUT` | 120 s |
| Chrome page-load timeout | 30 s |
| Selenium consent wait | 3 s per selector (up to 11 selectors; potentially ~33 s if none match) |
| Selenium DOM waits | 10 s per field (4 fields; potentially ~40 s if all absent) |
| Workflow job timeout | 60 min |
| Cleanup retention | `RETENTION_WEEKS=78` → 546 days by mtime |

### Bottlenecks and optimization tips

1. **Metadata retrieval dominates runtime.** Layer 1 API calls are fast but quota-limited; Layer 2 yt-dlp takes seconds per unique video; Layer 3 Selenium launches Chrome and waits on consent/DOM. Configure `YOUTUBE_API_KEY` and preinstall dependencies to stay on Layers 1–2.
2. **Repeated videos are cheap.** The video-ID cache means a song in six country tables is fetched once, then five O(1) cache hits (plus 0.1 s sleep each).
3. **Per-row cursor creation.** `insert_row()` opens/closes a cursor for every row. For 600 rows this is negligible; for much larger charts, reuse a cursor or use `insert_batch()` (which commits per batch though, so adapt if a single final commit matters).
4. **Single transaction growth.** All rows are inserted in one transaction in the temp DB. For very large tables, SQLite memory/journal growth may matter; weekly 100-row tables are tiny.
5. **Summary queries scan each table multiple times.** Fine at weekly scale; for large outputs consider one aggregate query per table.
6. **Consent/DOM wait overhead.** Layer 3 can spend tens of seconds per video even before extraction; reducing selector wait timeouts or checking for consent presence once could help, at the cost of selector coverage.
7. **Workflow install time.** Installing full `requirements.txt` is slower than a Script 3-specific subset; the actual Python run is usually far shorter than install time unless Layer 3 dominates.

### Scaling notes

- Time grows roughly linearly with the number of **distinct** video IDs and with chart tables/rows.
- Catalog load time grows linearly with catalog rows; memory holds one dict entry per unique `(artist_names, track_name)`.
- Output size grows linearly with total chart rows per week and number of tables.
- GitHub Actions job has a hard 60-minute ceiling; for large backfills or many Selenium fallbacks, run locally or split the work.

---
## 📄 License and Attribution

### License

MIT License. See the repository's [`LICENSE`](https://github.com/adroguetth/youtube-music-charts-intelligence/blob/main/LICENSE) file.

### Author

**Alfonso Droguett**

- Repository: [adroguetth/youtube-music-charts-intelligence](https://github.com/adroguetth/youtube-music-charts-intelligence)
- Email: [adroguett.consultor@gmail.com](mailto:adroguett.consultor@gmail.com)

### External data sources and services

- **Script 1 weekly chart databases** (`youtube_charts_YYYY-Www.db`) — produced by this repository's downloader; subject to YouTube Charts terms.
- **Script 2.2 song catalog** (`build_song.db`) — produced by this repository; artist metadata sourced upstream by Script 2.1 (MusicBrainz/Wikidata/infobox matching in Script 2.2's domain).
- **YouTube Data API v3** — optional; subject to Google API terms and quota.
- **yt-dlp** — optional third-party tool; subject to its license and YouTube terms.
- **Google Chrome / ChromeDriver / Selenium / webdriver-manager** — optional Layer 3 stack; subject to their licenses.
- **YouTube watch pages** — fetched only when Layer 3 runs; respect YouTube terms and rate limits.

### Key dependencies and licenses (informational)

| Package | Role | License (upstream) |
| :--- | :--- | :--- |
| `google-api-python-client` | YouTube Data API client | Apache-2.0 |
| `isodate` | ISO 8601 duration parsing | BSD |
| `yt-dlp` | Metadata extraction | Unlicense |
| `selenium` | Browser automation | Apache-2.0 |
| `webdriver-manager` | ChromeDriver management | Apache-2.0 |
| `httplib2` | Optional HTTP transport | MIT |

Verify licenses against the pinned versions before redistribution. The repository's own code is MIT.

### Data license and responsible use

Chart data, video metadata, thumbnails/titles, and YouTube content remain subject to YouTube's terms and applicable rights holders. This repository's MIT license covers the code, not YouTube data. Do not redistribute scraped content or API data in ways that violate platform terms or copyright; use the pipeline for personal/analytical use consistent with those terms.

---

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
# 1. Fork the repository on GitHub, then clone your fork
git clone https://github.com/<your-user>/youtube-music-charts-intelligence.git
cd youtube-music-charts-intelligence

# 2. Create a branch
git checkout -b fix/enrichment-something

# 3. Make changes following the conventions above

# 4. Validate (offline)
python -m compileall -q scripts/3_enrich_chart_data
find scripts/3_enrich_chart_data -name '*.py' -print0 | xargs -0 wc -l | sort -nr | head
python - <<'PY'
import importlib
p = importlib.import_module("scripts.3_enrich_chart_data.pipeline")
assert callable(p.main) and callable(p.run_pipeline)
print("smoke OK")
PY

# 5. Commit and push
git add scripts/3_enrich_chart_data doc_en/3_enrich_chart_data.md
git commit -m "fix(script3): ..."
git push origin fix/enrichment-something
```

### Priority contribution areas

1. Persistent metadata cache with TTL and explicit invalidation.
2. Workflow hardening listed in [Workflow caveats](#workflow-caveats-and-recommended-future-hardening) (report SQL, artifact path, committed retention, concurrency, output assertions).
3. Offline pytest suite with SQLite fixtures and layer stubs.
4. Layer 3 performance improvements (browser reuse, reduced waits, robust selectors).
5. Detector precision (word boundaries, more locale-aware patterns, tests).
6. Output schema versioning/migration and optional CLI flags for week/layer selection.
7. Documentation corrections when behavior diverges from workflow or downstream expectations.

### Definition of done for a change

- Code compiles and all modules remain under 300 lines.
- Layer boundaries and public APIs remain intact (or are documented as breaking).
- No live YouTube/API calls in tests; fixtures/stubs used.
- Output schema changes update `ENRICHED_COLUMNS`, row builder, docs, and any downstream/workflow SQL.
- Secrets never appear in logs, errors, fixtures, or docs.
- `doc_en/3_enrich_chart_data.md` is updated to match the new behavior and limitations.

---

**⭐ If you find this project useful, please consider starring it on GitHub!**
