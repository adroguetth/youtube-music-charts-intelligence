# 🎵 YouTube Music Charts Intelligence

> **Project status:** under active development. This README is a **draft in construction**: several scripts are still being tested or are pending audit. Content will change as the project progresses.

[![MIT License](https://img.shields.io/badge/license-MIT-9ecae1?style=flat-square&logo=open-source-initiative&logoColor=white)](LICENSE)
[![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white)](https://www.python.org/)
[![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?style=flat-square&logo=streamlit&logoColor=white)](https://streamlit.io/)
[![SQLite](https://img.shields.io/badge/SQLite-07405e?style=flat-square&logo=sqlite&logoColor=white)](https://www.sqlite.org/)
[![Playwright](https://custom-icon-badges.demolab.com/badge/Playwright-2EAD33?logo=playwright&logoColor=white&style=flat-square)](https://playwright.dev/)
[![YouTube Charts](https://img.shields.io/badge/YouTube-Charts-FF0000?style=flat-square&logo=youtube&logoColor=white)](https://charts.youtube.com/)

---

## 📑 Table of Contents

- [General Description](#-general-description)
- [Position in the Pipeline](#-position-in-the-pipeline)
- [Repository Structure](#-repository-structure)
- [Current Status (Draft in Construction)](#-current-status-draft-in-construction)
- [Daily Log](#-daily-log)
- [Quick Installation](#-quick-installation)
- [How to Run the Pipeline](#-how-to-run-the-pipeline)
- [Dashboard (Streamlit)](#-dashboard-streamlit)
- [Documentation](#-documentation)
- [License](#-license)
- [Contributing](#-contributing)

---

## 📋 General Description

**YouTube Music Charts Intelligence** is a data intelligence system that downloads, enriches, and analyzes the weekly YouTube Music Charts.

The goal is to obtain, for each week and country:

1. The chart songs with views, position, growth, and URL.
2. The country of origin, specific genre, and macro-genre of each artist.
3. A consolidated song catalog with resolved metadata.
4. Video metadata enrichment (YouTube Data API, yt-dlp, Selenium).
5. An interactive dashboard with KPIs, charts, and tables to explore the data.

The entire flow is designed to be **idempotent**: re-running a stage does not duplicate data or break what was already processed.

---

## 🔄 Position in the Pipeline

```text
1_download_chart  →  2_1_country_genre  →  2_2_song_catalog  →  3_enrich_chart_data  →  4_report_generator  →  5_export
     ↓                 ↓                     ↓                     ↓                     ↓                   ↓
  Weekly charts    Countries & genres   Song catalog        Video metadata     Reports/notebooks   Export
  from YouTube     per artist           (artist → song)       enrichment         and final analysis   of results
```

| Stage | Script | Purpose | Status |
| :--- | :--- | :--- | :--- |
| **1** | `scripts/1_download_chart` | Download weekly charts from YouTube and save to SQLite + CSV | 🧪 Testing |
| **2.1** | `scripts/2_1_country_genre` | Resolve country, canonical genre, and macro-genre per artist | ✅ Full / Operational |
| **2.2** | `scripts/2_2_song_catalog` | Build the idempotent artist → song catalog | 🧪 Testing — Pending audit |
| **3** | `scripts/3_enrich_chart_data` | Enrich each chart row with video metadata | 🧪 Testing |
| **4** | `scripts/4_report_generator` | Generate reports and notebooks | ❌ Not operational |
| **5** | `scripts/5_export` | Export and publish final artifacts | ❌ Not operational |

---

## 📁 Repository Structure

```text
youtube-music-charts-intelligence-main/
├── README.md                      # This file (draft in construction)
├── LICENSE
├── requirements.txt               # Python project dependencies
├── AGENTS.md                      # Context for AI agents (source of truth)
├── docs/                          # General documentation (if applicable)
├── scripts/
│   ├── 1_download_chart/          # Script 1: chart download (YouTube → SQLite/CSV)
│   ├── 2_1_country_genre/         # Script 2.1: country, genre, and macro-genre per artist
│   ├── 2_2_song_catalog/          # Script 2.2: idempotent artist → song catalog
│   ├── 3_enrich_chart_data/       # Script 3: video metadata enrichment
│   ├── 4_report_generator/        # Script 4: reports and notebooks (not operational)
│   ├── 5_export/                  # Script 5: final export (not operational)
│   └── genres/                    # Shared music genre taxonomy (under review)
├── scripts_deprecated/            # Previously published obsolete code
├── dashboard/                     # Streamlit dashboard (KPIs, charts, tables)
│   ├── app.py                     # Dashboard entry point
│   ├── components/                # Cards, KPIs, charts, tables, theme
│   ├── config/                    # Constants, schema, design, EN/ES i18n
│   ├── utils/                     # Extractor, data loader, calculations
│   ├── requirements.txt           # Dashboard dependencies
│   └── AGENTS.md                  # Context for agents (dashboard)
├── charts_archive/                # Weekly SQLite databases and enriched files
│   ├── 1_download-chart/          # Script 1 output
│   ├── 2_1.countries-genres-artist/  # Script 2.1 output
│   ├── 2_2.build-song-catalog/    # Script 2.2 output
│   └── 3_enrich-chart-data/       # Script 3 output
├── logs/                          # Execution logs
├── notebook_en/                   # English notebooks (pending)
├── notebook_es/                   # Spanish notebooks (pending)
└── .browser-profile/              # Persistent browser profile (Script 1)
```

---

## ⚠️ Current Status (Draft in Construction)

This README is a **draft in construction**. The following table reflects the current operational state:

| Component | Status | Notes |
| :--- | :--- | :--- |
| Script 1 — Chart download | 🧪 Testing | Under active testing |
| Script 2.1 — Countries and genres | ✅ Full | Execution without errors; Gemma 4 issue resolved |
| Script 2.2 — Song catalog | 🧪 Testing | Reviewed; only audit stage remains; may show limit-type errors |
| Script 3 — Enrichment | 🧪 Testing | Video metadata enrichment under validation |
| Script 4 — Reports | ❌ Not operational | Not implemented yet |
| Script 5 — Export | ❌ Not operational | Not implemented yet |
| Streamlit dashboard | ❌ Currently non-operational due to an error in app.py (🚧 Code in progress)  | 9 analyses implemented; visual adjustments pending |
| Documentation `doc_en/` | 📄 Subject to change | English docs may be revised |
| Documentation `doc_es/` | ❌ Not available | Spanish documentation not available / not updated |
| Genre dictionaries `scripts/genres/` | 🔍 Under review | Duplicate genres removed from database and dictionaries |
| Main README | 📄 Draft | This file; will be replaced when the project stabilizes |

---

## 📅 Daily Log

### Thu Dec 31 2026 — Latest updates

**Dashboard: Country Insights — Cross-sectional base**

- Fourth tab **Country Insights / Análisis del País** visible only in the 8 country markets; Global keeps its 3 tabs (Summary, Deep Dive, Full Data).
- Universal cards for all countries:
  - Top 10 concentration: donut in 5 fixed bands (#1 song, Ranks 2–3, Ranks 4–10, Ranks 11–25, Rest of chart).
  - Tenure on chart: stepped area by weeks on chart.
  - Solo vs multi-artist: 3 bands (Solo, 2 artists, 3+ artists).
  - Domestic vs international: donut (red domestic / blue international).
  - Engagement quality: KPIs of valid engagement and comments per 1K views.
  - Views by scene: bars by market scenes.
  - Top scenes: bars with real `genre_scene` values (top 6 + Other).
  - Top genres: treemap by detailed genre (top 8 + Other) with colors by groups.
- Visual conventions: white cards with border, title and subtitle; charts without their own title; cards in the same row with equal height; UI text in English/Spanish via `config/i18n.py`.

**1. Brazil — First scene analyzed**

- Brazilian core / Núcleo brasileño: KPIs of songs, % of views and average views for Brazilian Regional and Funk Brasileiro.
- Top genres as treemap with local core in red and the rest in blue/gray.
- Top scenes and Views by scene with market scenes.
- First universal cards for concentration, tenure, artists, internationalization and engagement.
- Reference W53: core with 72 songs and ~74.5% of views.

**2. Colombia**

- Generalization of the local core block:
  - Colombian core / Núcleo colombiano with Reggaetón/Trap Latino, Cumbia, Tropical/Salsa/Merengue/Bolero and Vallenato.
- Top genres with 4 color groups:
  - Red: local core genres.
  - Blue: global genres + Multi-genre + other Latin genres.
  - Green: other world scenes.
  - Gray: Other.
- Artist origin / Origen de los artistas (first 3-band scheme):
  - Red: Colombia.
  - Blue: Latin scenes.
  - Green: Other scenes.
- W53 values: Colombians 54.1%, Latin scenes 30.4%, other scenes 15.6%.

**3. Mexico**

- Mexican core / Núcleo mexicano with Regional Mexicano.
- Top genres: the non-core Latin macro moves to the blue group; the Mexican core stays in red.
- Artist origin with 4 bands:
  - Red: Mexicans.
  - Blue: United States.
  - Green: Latin scenes.
  - Gray: Other scenes.
- Regional Mexican subgenres / Subgéneros regionales mexicanos: distribution of 100% of core views by subgenre (`core_genre_share`).
- Regional Mexican origin / Origen del regional mexicano: origin of artists only within the core (`core_artist_origin_share`).
- Top 10 concentration expanded from 4 to 5 bands.
- Review of prompts in `scripts/2_1_country_genre` to reduce country/genre false positives; prompts centralized and consumed by AI clients.
- W53 values: core 48 songs / 48.2% of views / 4.0M average; subgenres Regional Mexicano 46.9%, Norteño 16.7%, Sierreño 16.4%, Corridos 13.7%, Banda 4.8%, Grupero 1.6%; core origin 89.3% Mexicans, 1.7% USA, 9.0% other scenes.

**4. United States**

- Top genres with global scenes scheme:
  - Red: global scenes + Multi-genre.
  - Blue: Latin.
  - Green: other world scenes.
  - Gray: Other.
- Global core / Núcleo global: KPIs of global scenes + Multi-genre.
  - W53: 84 songs, 88.1% of views, 2.43M average views.
- Artist origin: United States red, Latin scenes blue, Other scenes green.
  - W53: USA 61.5%, Latin scenes 12.5%, Other scenes 26.0%.
- Latin scene in the US / Escena latina en EE. UU.:
  - Subgenres of the Latin scene (Regional Mexicano, Sierreño, Reggaeton, Grupero, Corridos, Cumbia, Norteño…).
  - Latin scene origin / Origen de la escena latina.
- Audio language / Idioma del audio: reused treemap at the end of Country Insights, with unique key to avoid clash with Deep Dive.

**5. United Kingdom**

- Took USA as reference, adapting the proximity scene to Africa and Asia instead of Latin America.
- Global core / Núcleo global shared with USA.
  - W53: 94 songs, 97.4% of views, 629.5K average views.
- Artist origin final 3 bands:
  - Red: United Kingdom.
  - Blue: United States.
  - Gray: Other scenes.
  - W53: UK 47.2%, USA 32.5%, Other scenes 20.4%.
- Top genres:
  - Red: global scenes + Multi-genre.
  - Blue: African and Asian scenes.
  - Green: other world scenes.
  - Gray: Other.
- Other scenes in the UK / Otras escenas en Reino Unido: genre breakdown of all non-global scenes (regional + Multi-scene).
  - W53: Multi-genre 25.9%, Pakistani Pop 15.7%, K-Pop 12.9%, Afrobeats 12.1%, Indigenous Australian Pop 11.4%, Bollywood 11.3%, Punjabi/Bhangra 10.8%.
  - Specific African/Asian origin scene card discarded (low value: 5 songs, 100% of that origin).
- Views by scene with third explicit band for UK:
  - Red: Global scenes.
  - Blue: African & Asian scenes.
  - Green: Latin scenes.
  - Gray: Other (Oceanian, Multi-scene, empty).
- Audio language / Idioma del audio at the end of Country Insights.

**6. India**

- Indian core / Núcleo indio with macro Indian Pop.
  - W53: 74 songs, 69.4% of views, 9.39M average views.
- Artist origin with 4 bands:
  - Red: India.
  - Blue: South Asian scenes.
  - Green: Latin scenes.
  - Gray: Other scenes.
  - W53: India 81.5%, South Asian scenes 7.7%, Latin scenes 4.1%, Other scenes 6.6%.
- Top genres with local scheme:
  - Red: Indian core genres (Bollywood, Indian Pop, Punjabi/Bhangra, Bhojpuri, Haryanvi, Indian Film Industry).
  - Blue: global + Latin (Hip-Hop, Sertanejo).
  - Green: other scenes.
  - Gray: Other.
- Indian core subgenres / Subgéneros del núcleo indio (`core_genre_share`):
  - W53: Bollywood 26.1%, Indian Pop 26.0%, Punjabi/Bhangra 13.1%, Bhojpuri 11.4%, Haryanvi 9.9%, Indian Film Industry 6.0%, Marathi 3.1%, Telugu 2.6%, Other 1.9%.
- Audio language / Idioma del audio:
  - Solid colors, no gradient: red Indian languages, blue other languages (e.g. English), gray Other.
  - Legend Red: Indian languages / Blue: Other languages / Grey: Other.
  - Applies in Deep Dive and Country Insights for India.
- Indian language dictionary / Diccionario de lenguas indias: card below Audio language with explanation of Hindi, Tamil, Telugu, Punjabi and Bihari (family, region, Bihari/Bhojpuri clarification).

**7. Reusable infrastructure created for the prototype**

- `dashboard/config/constants.py`: core markets, origin countries (Latin America, Africa/Asia, South Asia), Indian languages, legends and origin keys per market.
- `dashboard/config/scenes.py`: scene taxonomy, tiers per market, proximity scenes per market and `OTHER_SCENES`.
- `dashboard/utils/calculations.py`:
  - `artist_origin_share`, `core_artist_origin_share`, `scene_artist_origin_share`.
  - `core_genre_share`, `core_stats`.
  - `scene_genre_share`.
  - `granular_genre_share` with `global_core`/`secondary_scenes`.
  - `view_concentration` in 5 bands.
  - `language_distribution` and `scene_view_share`.
- `dashboard/components/charts.py`:
  - `render_artist_origin_chart`.
  - `render_genre_share_treemap` with per-market legends.
  - `render_share_bar_chart`.
  - `render_language_treemap` with solid colors per market.
- `dashboard/config/i18n.py`: EN/ES parity and all new keys.
- `scripts/2_1_country_genre/apis/prompt.py`: shared prompt for future country/genre detections.

**8. Pending and prototype notes**

- Country/genre labels of some artists have known errors in `artist_countries_genres.db`; the user will correct them manually later. The dashboard does not rewrite those data.
- Coloring and India-specific cards apply only when the market is India; the rest keeps its previous schemes.
- Japan and South Korea still do not have core, artist origin or language-specific cards; they keep the universal Country Insights cards.

### Wed Dec 30 2026 — Latest updates

**Streamlit dashboard — Public (primitive version)**
- Available at: https://youtube-music-charts-intelligence.streamlit.app/
- Still missing **metrics and trend charts**.
- Markets to be analyzed: **Global, Brazil, Colombia, United Kingdom, India, Japan, South Korea, Mexico, and United States**.
- Directory structure (testing and updates phase):

```
/dashboard/
├── components/
├── config/
├── utils/
├── app.py
└── requirements.txt   # Minimum versions used by the dashboard.
```

### Mon Dec 28 2026 — Latest updates

**Script 3 — Operational (pending audit)**
- Operational using **YouTube Data API v3**.
- Daily quota of **2,000 requests**, sufficient for the project (at most ~900 scans required).
- A **cache system** was implemented to store variants, avoiding two or more queries to the same song within the chart.

### Sun Dec 27 2026 — Latest updates

**Script 2.1 — Tests**
- Execution completed without errors.
- Gemma 4: failures are caused only by high model demand on Google AI Studio, not by an error in the script. It is a free model hosted on Google's servers.

**Script 2.2 — Review**
- Code reviewed; only the audit stage remains.
- May work but could present limit-type errors.

**Genre dictionaries — `scripts/genres/`**
- Dictionaries reviewed; duplicate genres found and removed from the database and dictionaries.
- Corrections made:
  - `balada romántica` appears in both Latin Pop and Ballad; the first is preferred since the romantic genre refers to Latin Pop.
  - `experimental rock` and `experimental pop` appeared twice in `scripts/genres/global/experimental_prog_art.py`; fixed.
  - In `scripts/genres/regional/oriental_asia/j_pop_j_rock.py`: `kayokyoku` appeared twice (in Showa pop and in Enka); the first label is preferred.

---

## 🚀 Quick Installation

From the repository root:

```bash
# 1. Create and activate virtual environment
python3 -m venv .venv
source .venv/bin/activate

# 2. Install project dependencies
pip install -r requirements.txt

# 3. Install dashboard dependencies
cd dashboard
pip install -r requirements.txt
cd ..

# 4. (Script 1 only) Install Chromium for Playwright
python -m playwright install chromium --with-deps
```

> The project is **pure Python + SQLite**. Only Script 1 requires a browser (Playwright/Chrome) and only runs on a local host (not on GitHub Actions).

---

## ▶️ How to Run the Pipeline

### Script 1 — Chart download (local host, browser)

```bash
# All default countries, headed browser, no prompts
python -m scripts.1_download_chart --terminal --use-chrome

# One specific country
python -m scripts.1_download_chart --terminal --use-chrome --country us

# Force re-download even if the country is already complete
python -m scripts.1_download_chart --terminal --use-chrome --force
```

### Script 2.1 — Countries and genres per artist (full operational mode)

```bash
python -m scripts.2_1_country_genre
```

> Script 2.1 is now fully operational. Make sure `config.TEST_ONLY_FIRST_N_ARTISTS` is set to `None` for a full production run.

### Script 2.2 — Song catalog (testing, pending audit)

```bash
python -m scripts.2_2_song_catalog
```

> Reviewed; only the audit stage remains. May present limit-type errors.

### Script 3 — Video metadata enrichment (testing)

```bash
python -m scripts.3_enrich_chart_data
```

> Designed primarily to run in GitHub Actions (`workflow_dispatch`). Local execution is possible for development but is not the primary operating model.

### Scripts 4 and 5

Not operational yet.

### Dashboard (Streamlit)

```bash
cd dashboard
streamlit run app.py --server.port 8502
```

> Use port 8502 for local testing and do not touch port 8501 if another user is using it.

---

## 📊 Dashboard (Streamlit)

The dashboard lives in `dashboard/` and offers:

- **Language selector** ES/EN in real time.
- **KPIs:** songs, artists, plays, countries.
- **9 implemented analyses:**
  1. Global KPIs
  2. Continents donut (80% rule)
  3. Genres treemap (80% rule)
  4. Top 10 countries (horizontal bars)
  5. Top 10 songs (table with engagement)
  6. Views by video type (Official / Lyric / Live / Other)
  7. Engagement by genre (bars + mean line)
  8. Top songs by engagement (table)
  9. Collaborations (Solo vs Collaboration)
- **Additional analyses already mounted:** chart longevity, channel type, and audio language.
- **Tabs:** Summary, Deep Dive, and Full Data.

> Note: the dashboard is still being visually adjusted (responsiveness below 1200 px, table width, etc.).

---

## 📚 Documentation

| Language | Path | Status |
| :--- | :--- | :--- |
| English | `doc_en/` | 📄 Subject to change |
| Spanish | `doc_es/` | ❌ Not available / not updated |

Each implemented stage has its own detailed document in `doc_en/`:

| Document | Script | Description |
| :--- | :--- | :--- |
| `doc_en/1_download.md` | 1 | Automated download of YouTube Charts |
| `doc_en/2_1.build_artist_db.md` | 2.1 | Artist database: country and genre |
| `doc_en/2_2.song_catalog.md` | 2.2 | Idempotent artist → song catalog |
| `doc_en/3_enrich_chart_data.md` | 3 | Video metadata enrichment |

> All documents follow the same style: badges, pipeline position, data model, flow diagram, execution, environment variables, troubleshooting, and FAQ. Content may change as the project evolves.

---

## 📄 License

This project is under the **MIT License**. See the `LICENSE` file for more details.

---

## 🤝 Contributing

1. Read `AGENTS.md` before touching any file (it is the source of truth for the project status).
2. Do not modify files outside the scope of your task without asking.
3. Code and docstrings go in **English**; Spanish only for user-visible texts in `config/i18n.py`.
4. Run `compileall` and dashboard `AppTest` tests before submitting changes.
5. Update `AGENTS.md` (section 14) when finishing a work session.

---

> **Important note:** this README is a **draft in construction**. It will be replaced by a definitive version once the scripts reach stable status and the documentation is finalized.
