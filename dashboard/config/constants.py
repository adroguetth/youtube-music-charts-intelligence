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
GENRE_MULTI_GENRE = "Multi-genre"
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

# Genre color groups for the Top genres treemap: red for the market's core
# macro genres, blue for global genres (pop, rock, hip-hop, etc., Multi-genre
# and the non-core Latin scene: reggaeton, tropical, cumbia...), green for
# other world scenes (K-pop, OPM, etc.) and grey for Other.
INSIGHT_GROUP_RED = "red"
INSIGHT_GROUP_BLUE = "blue"
INSIGHT_GROUP_GREEN = "green"
INSIGHT_GROUP_OTHER = "other"

# Concentration buckets (keys match i18n labels), in donut order.
INSIGHT_TOP1 = "insight_top1"
INSIGHT_TOP2_3 = "insight_top2_3"
INSIGHT_TOP4_10 = "insight_top4_10"
INSIGHT_TOP11_25 = "insight_top11_25"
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

# Artist-origin split buckets (match i18n labels).
INSIGHT_ORIGIN_COLOMBIAN = "insight_origin_colombian"
INSIGHT_ORIGIN_MEXICAN = "insight_origin_mexican"
INSIGHT_ORIGIN_UNITED_STATES = "insight_origin_united_states"
INSIGHT_ORIGIN_UNITED_KINGDOM = "insight_origin_united_kingdom"
INSIGHT_ORIGIN_LATIN = "insight_origin_latin"
INSIGHT_ORIGIN_AFRICA_ASIA = "insight_origin_africa_asia"
INSIGHT_ORIGIN_INDIA = "insight_origin_india"
INSIGHT_ORIGIN_SOUTH_ASIA = "insight_origin_south_asia"
INSIGHT_ORIGIN_OTHER = "insight_origin_other"

# Latin American countries used to classify artist origin into Latin scenes.
LATIN_COUNTRIES = frozenset(
    {
        "Argentina",
        "Bolivia",
        "Brazil",
        "Chile",
        "Colombia",
        "Costa Rica",
        "Cuba",
        "Dominican Republic",
        "Ecuador",
        "El Salvador",
        "Guatemala",
        "Honduras",
        "Mexico",
        "Nicaragua",
        "Panama",
        "Paraguay",
        "Peru",
        "Puerto Rico",
        "Uruguay",
        "Venezuela",
    }
)

# African and Asian countries used by the UK market to classify artist origin
# into its proximity scenes (Africa, Asia and the Middle East).
AFRICA_ASIA_COUNTRIES = frozenset(
    CONTINENTS["africa"] + CONTINENTS["asia"] + CONTINENTS["middle_east"]
)

# South Asian countries used by the India market to classify artist origin
# into its proximity scenes.
SOUTH_ASIA_COUNTRIES = frozenset(
    {
        "Afghanistan",
        "Bangladesh",
        "Bhutan",
        "India",
        "Maldives",
        "Nepal",
        "Pakistan",
        "Sri Lanka",
    }
)

# Artist-count split buckets (match i18n labels).
INSIGHT_SOLO = "insight_solo"
INSIGHT_TWO_ARTISTS = "insight_two_artists"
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

# Market-specific core metrics: market key, home country as stored in
# artist_country, and the macro genres that make up each market's core.
# Core rows are highlighted red in Top genres and summed in the core KPI block.
BRAZIL_MARKET = "br"
BRAZIL_COUNTRY = "Brazil"
BRAZIL_CORE_GENRES = ("Brazilian Regional", "Funk Brasileiro")

COLOMBIA_MARKET = "co"
COLOMBIA_CORE_GENRES = (
    "Reggaetón/Trap Latino",
    "Cumbia",
    "Tropical/Salsa/Merengue/Bolero",
    "Vallenato",
)

MEXICO_MARKET = "mx"
US_MARKET = "us"
GB_MARKET = "gb"
INDIA_MARKET = "in"
# Matches scripts/genres/regional/americas/regional_mexicano.py: every
# regional Mexican subgenre (Norteño, Sierreño, Corridos, Banda...) shares
# this macro genre.
MEXICO_CORE_GENRES = ("Regional Mexicano",)

# Indian Pop collects Bollywood, Punjabi/Bhangra, Bhojpuri, Haryanvi and the
# other Indian film and regional pop subgenres.
INDIA_CORE_GENRES = ("Indian Pop",)

MARKET_CORE_GENRES = {
    BRAZIL_MARKET: BRAZIL_CORE_GENRES,
    COLOMBIA_MARKET: COLOMBIA_CORE_GENRES,
    MEXICO_MARKET: MEXICO_CORE_GENRES,
    INDIA_MARKET: INDIA_CORE_GENRES,
}

# Markets whose Top genres red group is the global scenes (plus Multi-genre)
# instead of a local core; blue is the Latin scene, green other world scenes.
GLOBAL_CORE_MARKETS = frozenset({US_MARKET, GB_MARKET})

# Market key -> i18n prefix for the core block title/subtitle.
CORE_LABEL_KEYS = {
    BRAZIL_MARKET: "brazil_core",
    COLOMBIA_MARKET: "colombia_core",
    MEXICO_MARKET: "mexico_core",
    US_MARKET: "global_core",
    GB_MARKET: "global_core",
    INDIA_MARKET: "india_core",
}

# Top genres legend i18n keys in red/blue/green/grey order. US uses the
# global/Latin wording; every other market keeps the default local wording.
GENRE_LEGEND_KEYS_DEFAULT = (
    "genre_legend_red",
    "genre_legend_blue",
    "genre_legend_green",
    "genre_legend_grey",
)
GENRE_LEGEND_KEYS_GLOBAL = (
    "genre_legend_global",
    "genre_legend_latin",
    "genre_legend_green",
    "genre_legend_grey",
)
GENRE_LEGEND_KEYS_AFRICA_ASIA = (
    "genre_legend_global",
    "genre_legend_africa_asia",
    "genre_legend_green",
    "genre_legend_grey",
)
MARKET_GENRE_LEGEND_KEYS = {
    US_MARKET: GENRE_LEGEND_KEYS_GLOBAL,
    GB_MARKET: GENRE_LEGEND_KEYS_AFRICA_ASIA,
}

# Market key -> i18n key used for the home bucket in Artist origin.
MARKET_ORIGIN_LABEL_KEYS = {
    COLOMBIA_MARKET: INSIGHT_ORIGIN_COLOMBIAN,
    MEXICO_MARKET: INSIGHT_ORIGIN_MEXICAN,
    US_MARKET: INSIGHT_ORIGIN_UNITED_STATES,
    GB_MARKET: INSIGHT_ORIGIN_UNITED_KINGDOM,
    INDIA_MARKET: INSIGHT_ORIGIN_INDIA,
}

# Market key -> (bucket label key, countries) for the blue regional origin
# bucket in Artist origin. Markets absent here use the Latin scenes bucket.
MARKET_ORIGIN_GROUPS = {
    GB_MARKET: (INSIGHT_ORIGIN_AFRICA_ASIA, AFRICA_ASIA_COUNTRIES),
    INDIA_MARKET: (INSIGHT_ORIGIN_SOUTH_ASIA, SOUTH_ASIA_COUNTRIES),
}

# Markets that show the Audio language card at the end of Country Insights.
LANGUAGE_INSIGHT_MARKETS = frozenset(
    {US_MARKET, GB_MARKET, INDIA_MARKET}
)

# i18n keys of the Indian language glossary shown below Audio language in
# India (one line per language: name, family and where it is spoken).
INDIAN_LANGUAGE_GLOSSARY_KEYS = (
    "india_lang_hindi",
    "india_lang_tamil",
    "india_lang_telugu",
    "india_lang_punjabi",
    "india_lang_bihari",
)

# Market key -> (country, bucket label key) for markets that split only home
# (red), one highlighted country (blue) and every other origin (grey). The UK
# highlights the United States, matching the wording requested for its card.
MARKET_ORIGIN_SIMPLE_SECONDARY = {
    GB_MARKET: ("United States", INSIGHT_ORIGIN_UNITED_STATES),
}

# Market key -> (country, i18n key) split out as the blue bucket in Artist
# origin. Mexico highlights United States artists before the Latin bucket;
# other markets keep home (red), Latin (blue) and other scenes (green).
MARKET_ORIGIN_SECONDARY = {
    MEXICO_MARKET: ("United States", INSIGHT_ORIGIN_UNITED_STATES),
}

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

# Readable language names treated as Indian languages in the India Audio
# language chart (red); every other language is blue and Other stays grey.
INDIAN_LANGUAGES = frozenset(
    {
        "Assamese",
        "Bengali",
        "Bihari",
        "Gujarati",
        "Hindi",
        "Kannada",
        "Kashmiri",
        "Malayalam",
        "Marathi",
        "Odia",
        "Oriya",
        "Punjabi",
        "Sanskrit",
        "Sindhi",
        "Tamil",
        "Telugu",
        "Urdu",
    }
)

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
