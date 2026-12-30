"""
Global Constants
============================================================================
Single source of truth for URLs, countries, ranges, and cache TTLs.
Data only: no logic, no imports, no side effects.

Features
--------
- GitHub repository location and derived raw/API base URLs.
- File naming contract for the weekly enriched SQLite databases.
- Country mode (none/filename/column) plus active and future countries.
- Continent buckets, cutoff threshold and derived continent-frame columns.
- Genre bucket, cutoff threshold and derived genre-frame column.
- Language bucket, cutoff threshold, ISO name map and derived language-frame column.
- Video type contract (logical keys, totals and average views).
- Collaboration contract (solo/collaboration keys and average metrics).
- Channel type contract (category, song count and average views).
- Range definitions (7d active, 30d/90d reserved).
- Cache TTLs for the file listing and the database payloads.
- Network request timeout and temporary download file prefix.
- Default filters shared by the sidebar and every page.
- Session-state keys for the shared UI controls.

Dependencies
------------
- Internal: none.
- External: none.
- Downstream: extractor, data_loader, app, pages.

Requirements
------------
- None.

Author: Alfonso Droguett
Repository: https://github.com/adroguetth/youtube-music-charts-intelligence
Email: adroguett.consultor@gmail.com
"""

# ============================================================================
# GITHUB REPOSITORY
# ============================================================================
# Single place to change when the repository, archive path or branch moves.
GITHUB_OWNER = "adroguetth"
GITHUB_REPO = "youtube-music-charts-intelligence"
GITHUB_PATH = "charts_archive/3_enrich-chart-data"
GITHUB_BRANCH = "main"

# Seconds before an HTTP request to GitHub is aborted.
REQUEST_TIMEOUT = 30

# RAW_BASE downloads the .db file; API_BASE lists the directory contents.
RAW_BASE = (
    f"https://raw.githubusercontent.com/"
    f"{GITHUB_OWNER}/{GITHUB_REPO}/{GITHUB_BRANCH}/{GITHUB_PATH}"
)
API_BASE = (
    f"https://api.github.com/repos/{GITHUB_OWNER}/{GITHUB_REPO}"
    f"/contents/{GITHUB_PATH}"
)

# ============================================================================
# FILE FORMAT
# ============================================================================
# Weekly archives are named: youtube_charts_<YYYY>-W<W>_enriched.db
FILE_PATTERN = "youtube_charts_{week}_enriched.db"
FILE_EXTENSION = ".db"

# Captures year and week so names can be sorted chronologically
# (2027-W1 must rank above 2026-W52, which plain string sort gets wrong).
WEEK_REGEX = r"(\d{4})-W(\d{1,2})"

# ============================================================================
# COUNTRIES / MARKETS
# ============================================================================
# "none"     -> one global database.
# "filename" -> one database per country, country encoded in the file name.
# "column"   -> one database, country encoded in a column.
# "table"    -> one table per market inside every weekly database.
COUNTRY_MODE = "table"

# Default used when no filter is set; ACTIVE_COUNTRIES derives from it so the
# default can never drift out of the active list. Keys map to physical tables
# in schema.MARKET_TABLES.
DEFAULT_COUNTRY = "global"

ACTIVE_COUNTRIES = [
    DEFAULT_COUNTRY, "br", "co", "gb", "in", "jp", "kr", "mx", "us",
]
FUTURE_COUNTRIES = []

# ============================================================================
# CONTINENTS
# ============================================================================
# Country-to-continent buckets used by calculations.continent_distribution().
# Keys are the suffixes of the continent_* i18n labels. Any country missing
# from this map falls into CONTINENT_OTHER instead of breaking the chart.
CONTINENT_OTHER = "other"

# Cumulative share kept as individual slices; the remaining buckets are
# merged into CONTINENT_OTHER.
CONTINENT_THRESHOLD = 0.80

CONTINENTS = {
    "north_america": [
        "Canada", "Costa Rica", "Cuba", "Dominican Republic", "El Salvador",
        "Guatemala", "Honduras", "Jamaica", "Mexico", "Nicaragua", "Panama",
        "Puerto Rico", "United States",
    ],
    "south_america": [
        "Argentina", "Bolivia", "Brazil", "Chile", "Colombia", "Ecuador",
        "Paraguay", "Peru", "Uruguay", "Venezuela",
    ],
    "europe": [
        "Austria", "Belgium", "Czechia", "Czech Republic", "Denmark",
        "Finland", "France", "Germany", "Greece", "Hungary", "Ireland",
        "Italy", "Netherlands", "Norway", "Poland", "Portugal", "Romania",
        "Slovakia", "Spain", "Sweden", "Switzerland", "Turkey", "Ukraine",
        "United Kingdom",
    ],
    "asia": [
        "Bangladesh", "China", "India", "Indonesia", "Japan", "Kazakhstan",
        "Malaysia", "Nepal", "Pakistan", "Philippines", "Singapore",
        "South Korea", "Sri Lanka", "Taiwan", "Thailand", "Uzbekistan",
        "Vietnam",
    ],
    "africa": [
        "Algeria", "Egypt", "Ghana", "Kenya", "Morocco", "Nigeria",
        "South Africa", "Tanzania", "Tunisia", "Uganda",
    ],
    "oceania": ["Australia", "New Zealand"],
    "middle_east": [
        "Bahrain", "Israel", "Jordan", "Kuwait", "Lebanon", "Oman", "Qatar",
        "Saudi Arabia", "UAE", "United Arab Emirates",
    ],
}

# Contract of the frame returned by calculations.continent_distribution();
# components/charts.py consumes the same names.
CONTINENT_COLUMN = "continent"
TOTAL_SONGS_COLUMN = "total_songs"

# Contract of the frame returned by calculations.top_countries();
# components/charts.py consumes the same names.
COUNTRY_COLUMN = "country"

# ============================================================================
# GENRES
# ============================================================================
# Frame contract shared by calculations.genre_distribution() and
# components/charts.py. GENRE_COLUMN mirrors the macro_genre logical key in
# config.schema; GENRE_OTHER is the sentinel for the aggregated tail and is
# translated with the genre_other i18n key.
GENRE_COLUMN = "macro_genre"
GENRE_SCENE_COLUMN = "genre_scene"
GENRE_OTHER = "other"
GENRE_THRESHOLD = 0.80

# Minimum songs for a macro-genre to keep its own block in the Genre
# distribution treemap; smaller genres are merged into GENRE_OTHER.
GENRE_MIN_SONGS = 5

# ============================================================================
# COUNTRY INSIGHTS
# ============================================================================
# Shared contract for the fourth tab, shown only on country markets. Every
# share frame carries bucket (logical label key), total_songs, views and
# view_share (0-100). Metric frames carry metric and value.
INSIGHT_BUCKET_COLUMN = "bucket"
INSIGHT_VIEWS_COLUMN = "views"
INSIGHT_SHARE_COLUMN = "view_share"
INSIGHT_METRIC_COLUMN = "metric"
INSIGHT_VALUE_COLUMN = "value"
INSIGHT_GROUP_COLUMN = "group"

# Genre color groups for the Top genres donut: red for Brazilian Regional
# and Funk Brasileiro, blue for every other detailed genre, grey for Other.
INSIGHT_GROUP_RED = "red"
INSIGHT_GROUP_BLUE = "blue"
INSIGHT_GROUP_OTHER = "other"

# Concentration buckets (keys match i18n labels).
INSIGHT_TOP1 = "insight_top1"
INSIGHT_TOP2_10 = "insight_top2_10"
INSIGHT_REST = "insight_rest"

# Tenure buckets: (label key, minimum weeks, maximum weeks or None).
TENURE_BUCKETS = (
    ("insight_tenure_1_4", 1, 4),
    ("insight_tenure_5_12", 5, 12),
    ("insight_tenure_13_52", 13, 52),
    ("insight_tenure_53_plus", 53, None),
)

# Domestic/international artist split keys (match i18n labels).
INSIGHT_DOMESTIC = "insight_domestic"
INSIGHT_INTERNATIONAL = "insight_international"

# Artist-count split buckets (match i18n labels).
INSIGHT_SOLO = "insight_solo"
INSIGHT_MULTI_ARTIST = "insight_multi_artist"

# Engagement-quality metric keys (match i18n labels).
INSIGHT_VALID_ENGAGEMENT = "insight_valid_engagement"
INSIGHT_COMMENTS_PER_1K = "insight_comments_per_1k"

# Brazil-specific metric keys (match i18n labels).
INSIGHT_CORE_SONGS = "insight_core_songs"
INSIGHT_CORE_VIEW_SHARE = "insight_core_view_share"
INSIGHT_CORE_AVG_VIEWS = "insight_core_avg_views"

# Granular genre and raw scene rankings: how many buckets stay visible
# before the tail is folded into GENRE_OTHER.
INSIGHT_TOP_GENRES = 8
INSIGHT_TOP_SCENES = 6

# Brazil-specific metrics: market key, home country as stored in
# artist_country, and the macro genres that make up the Brazilian core.
BRAZIL_MARKET = "br"
BRAZIL_COUNTRY = "Brazil"
BRAZIL_CORE_GENRES = ("Brazilian Regional", "Funk Brasileiro")

# Market key -> home country as stored in artist_country. Global is absent
# because the fourth tab only renders on country markets.
MARKET_COUNTRIES = {
    "br": "Brazil",
    "co": "Colombia",
    "gb": "United Kingdom",
    "in": "India",
    "jp": "Japan",
    "kr": "South Korea",
    "mx": "Mexico",
    "us": "United States",
}

# ============================================================================
# LANGUAGES
# ============================================================================
# Frame contract shared by calculations.language_distribution() and
# components/charts.py. LANGUAGE_OTHER is the aggregated tail and is
# translated with the language_other i18n key.
LANGUAGE_COLUMN = "language"
LANGUAGE_OTHER = "other"
LANGUAGE_THRESHOLD = 0.80

# ISO 639-1 codes mapped to readable language names. Values are data labels,
# not UI copy: they keep the same spelling in every locale. Unmapped codes are
# returned unchanged by calculations.language_distribution().
LANGUAGE_MAP = {
    "AF": "Afrikaans",
    "AR": "Arabic",
    "AZ": "Azerbaijani",
    "BE": "Belarusian",
    "BG": "Bulgarian",
    "BH": "Bihari",
    "BN": "Bengali",
    "BS": "Bosnian",
    "CA": "Catalan",
    "CS": "Czech",
    "DA": "Danish",
    "DE": "German",
    "EL": "Greek",
    "EN": "English",
    "ES": "Spanish",
    "ET": "Estonian",
    "EU": "Basque",
    "FA": "Persian",
    "FI": "Finnish",
    "FR": "French",
    "GA": "Irish",
    "GL": "Galician",
    "GU": "Gujarati",
    "HE": "Hebrew",
    "HI": "Hindi",
    "HR": "Croatian",
    "HU": "Hungarian",
    "HY": "Armenian",
    "ID": "Indonesian",
    "IS": "Icelandic",
    "IT": "Italian",
    "JA": "Japanese",
    "KA": "Georgian",
    "KK": "Kazakh",
    "KM": "Khmer",
    "KN": "Kannada",
    "KO": "Korean",
    "LA": "Latin",
    "LO": "Lao",
    "LT": "Lithuanian",
    "LV": "Latvian",
    "MK": "Macedonian",
    "ML": "Malayalam",
    "MN": "Mongolian",
    "MR": "Marathi",
    "MS": "Malay",
    "MT": "Maltese",
    "NE": "Nepali",
    "NL": "Dutch",
    "NO": "Norwegian",
    "PA": "Punjabi",
    "PL": "Polish",
    "PT": "Portuguese",
    "RO": "Romanian",
    "RU": "Russian",
    "SI": "Sinhala",
    "SK": "Slovak",
    "SL": "Slovenian",
    "SQ": "Albanian",
    "SR": "Serbian",
    "SV": "Swedish",
    "SW": "Swahili",
    "TA": "Tamil",
    "TE": "Telugu",
    "TH": "Thai",
    "TR": "Turkish",
    "UK": "Ukrainian",
    "UR": "Urdu",
    "UZ": "Uzbek",
    "VI": "Vietnamese",
    "ZH": "Chinese",
    "ZU": "Zulu",
}

# ============================================================================
# VIDEO TYPES
# ============================================================================
# Frame contract shared by calculations.video_type_stats() and
# components/charts.py. The type keys are stable logical identifiers; charts
# resolve their visible labels through i18n.
VIDEO_TYPE_COLUMN = "video_type"
VIDEO_TYPE_TOTAL_COLUMN = "total_videos"
VIDEO_TYPE_AVG_VIEWS_COLUMN = "avg_views"
VIDEO_TYPE_OFFICIAL = "official"
VIDEO_TYPE_LYRIC = "lyric"
VIDEO_TYPE_LIVE = "live"
VIDEO_TYPE_OTHER = "other"

# ============================================================================
# COLLABORATIONS
# ============================================================================
# Frame contract shared by calculations.collaboration_stats() and
# components/charts.py. The type keys are stable logical identifiers; charts
# resolve their visible labels through i18n.
COLLAB_TYPE_COLUMN = "type"
COLLAB_AVG_VIEWS_COLUMN = "avg_views"
COLLAB_AVG_ENGAGEMENT_COLUMN = "avg_engagement"
COLLAB_SOLO = "solo"
COLLAB_COLLAB = "collaboration"

# ============================================================================
# CHANNEL TYPES
# ============================================================================
# Frame contract shared by calculations.channel_type_stats() and
# components/charts.py. Channel values are data categories and keep their
# source spelling; only the chart title and subtitle are translated.
CHANNEL_TYPE_COLUMN = "channel_type"
CHANNEL_TYPE_AVG_VIEWS_COLUMN = "avg_views"

# ============================================================================
# RANGES
# ============================================================================
# label_key resolves through config/i18n.py; weeks is how many weekly files
# the range spans backwards from the latest available week.
RANGES = {
    "7d": {"label_key": "range_7d", "active": True, "weeks": 1},
    "30d": {"label_key": "range_30d", "active": False, "weeks": 4},
    "90d": {"label_key": "range_90d", "active": False, "weeks": 13},
}

# ============================================================================
# CACHE TTL
# ============================================================================
CACHE_TTL_WEEKS = 3600   # 1 hour -> GitHub file listing
CACHE_TTL_DATA = 86400   # 1 day  -> parsed .db contents

# ============================================================================
# DEFAULT FILTERS
# ============================================================================
DEFAULT_LANGUAGE = "en"
DEFAULT_RANGE = "7d"

# Defaults are composed from the constants above, never retyped.
DEFAULT_FILTERS = {
    "week": None,
    "country": DEFAULT_COUNTRY,
    "range": DEFAULT_RANGE,
}

# ============================================================================
# SESSION STATE
# ============================================================================
# Key that stores the active UI language chosen in the sidebar.
STATE_LANGUAGE = "language"

# Key that stores the active market chosen in the sidebar.
STATE_COUNTRY = "selected_country"

# ============================================================================
# RUNTIME PATHS
# ============================================================================
# Prefix for temporary .db files created while downloading from GitHub. Kept
# here so orphaned temporaries can be identified and swept in one place.
TEMP_DB_PREFIX = "ymc_"
