# 🎵 YouTube Music Charts Intelligence

> **Project status:** under active development. This README is **provisional**: the dashboard and several pipeline scripts still have parts to finish. It will be updated as the pending modules are completed.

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
- [Current Status (Provisional)](#-current-status-provisional)
- [Quick Installation](#-quick-installation)
- [How to Run the Pipeline](#-how-to-run-the-pipeline)
- [Dashboard (Streamlit)](#-dashboard-streamlit)
- [Documentation per Script](#-documentation-per-script)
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
| **1** | `scripts/1_download_chart` | Download weekly charts from YouTube and save to SQLite + CSV | ✅ Functional |
| **2.1** | `scripts/2_1_country_genre` | Resolve country, canonical genre, and macro-genre per artist | ✅ Functional |
| **2.2** | `scripts/2_2_song_catalog` | Build the idempotent artist → song catalog | ✅ Functional |
| **3** | `scripts/3_enrich_chart_data` | Enrich each chart row with video metadata | 🚧 In progress |
| **4** | `scripts/4_report_generator` | Generate reports and notebooks | ⏳ Pending |
| **5** | `scripts/5_export` | Export and publish final artifacts | ⏳ Pending |

> Stages 4 and 5 are not yet documented or implemented in this provisional version.

---

## 📁 Repository Structure

```text
youtube-music-charts-intelligence-main/
├── README.md                      # This file (provisional)
├── LICENSE
├── requirements.txt               # Python project dependencies
├── AGENTS.md                      # Context for AI agents (source of truth)
├── docs/                          # General documentation (if applicable)
├── scripts/
│   ├── 1_download_chart/          # Script 1: chart download (YouTube → SQLite/CSV)
│   ├── 2_1_country_genre/         # Script 2.1: country, genre, and macro-genre per artist
│   ├── 2_2_song_catalog/          # Script 2.2: idempotent artist → song catalog
│   ├── 3_enrich_chart_data/       # Script 3: video metadata enrichment
│   ├── 4_report_generator/        # Script 4: reports and notebooks (pending)
│   ├── 5_export/                  # Script 5: final export (pending)
│   ├── genres/                    # Shared music genre taxonomy
│   ├── deprecated/                # Previously published obsolete code
│   └── obsolete_scripts/          # Historical implementations for reference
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

## ⚠️ Current Status (Provisional)

This README is **provisional** because parts of the system still need to be finished:

| Component | Status | Notes |
| :--- | :--- | :--- |
| Script 1 — Chart download | ✅ Complete | Headed download, persistent profile, anti-bot, SQLite per week |
| Script 2.1 — Countries and genres | ✅ Complete | Cascade resolution, cumulative database, idempotent |
| Script 2.2 — Song catalog | ✅ Complete | Artist → song catalog, row repair, versioning |
| Script 3 — Enrichment | 🚧 In progress | Documented in `doc_en/3_enrich_chart_data.md`; some parts pending closure |
| Script 4 — Reports | ⏳ Pending | Not implemented yet |
| Script 5 — Export | ⏳ Pending | Not implemented yet |
| Streamlit dashboard | 🚧 In progress | 9 analyses implemented (KPIs, donut, treemap, bars, scatter, tables) |
| Documentation `doc_en/` | ✅ Complete | One document per script (`1_download.md` to `3_enrich_chart_data.md`) |
| Documentation `doc_es/` | ⏳ Pending | Unwritten documentation in Spanish |
| Main README | 📄 Provisional | This file; will be replaced by the definitive version when the project closes |

If you are going to continue the work, first read **`AGENTS.md`** in the root (source of truth for AI agents) and **`dashboard/AGENTS.md>`** (dashboard context).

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

### Script 2.1 — Countries and genres per artist (GitHub Actions or local)

```bash
python -m scripts.2_1_country_genre
```

> ⚠️ In this checkout, `config.TEST_ONLY_FIRST_N_ARTISTS` may be limited (test mode). Set it to `None` for a full production run.

### Script 2.2 — Song catalog

```bash
python -m scripts.2_2_song_catalog
```

### Script 3 — Video metadata enrichment

```bash
python -m scripts.3_enrich_chart_data
```

> Designed primarily to run in GitHub Actions (`workflow_dispatch`). Local execution is possible for development but is not the primary operating model.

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

## 📚 Documentation per Script

Each stage has its own detailed document in `doc_en/`:

| Document | Script | Description |
| :--- | :--- | :--- |
| `doc_en/1_download.md` | 1 | Automated download of YouTube Charts |
| `doc_en/2_1.build_artist_db.md` | 2.1 | Artist database: country and genre |
| `doc_en/2_2.song_catalog.md` | 2.2 | Idempotent artist → song catalog |
| `doc_en/3_enrich_chart_data.md` | 3 | Video metadata enrichment |

> All follow the same style: badges, pipeline position, data model, flow diagram, execution, environment variables, troubleshooting, and FAQ.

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

> **Important note:** this README is **provisional**. It will be replaced by a definitive version once Script 3 (closure), Scripts 4 and 5 are completed, and pending dashboard details are adjusted.
