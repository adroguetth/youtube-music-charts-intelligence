"""
Database Schema Contract
============================================================================
Single source of truth for the enriched SQLite database structure:
table names, logical-to-physical column mapping, join keys, range-to-table
resolution and required-column validation.

Data only: no logic, no imports, no side effects.

Features
--------
- Market-to-table mapping for the global chart and the eight country charts.
- Logical-to-physical column mapping shared by every enriched_songs table.
- Primary table name used by the extractor as the default SELECT target.
- Stable join key used to merge weekly snapshots.
- Range-to-table resolution (every active range reads enriched_songs_global).
- Required and optional columns for validation.

Dependencies
------------
- Internal: none.
- External: none.
- Downstream: extractor, calculations, data_loader.

Requirements
------------
- None.

Notes
-----
- Keys are logical names used by the dashboard; values are the physical
  column names found in the weekly .db files. A rename in the source only
  changes this file.
- REQUIRED_COLUMNS and OPTIONAL_COLUMNS use logical names; extractor.py
  maps them to physical columns, validates, then normalises the DataFrame.
- artist_track belongs to the catalog database (charts_archive/
  2_2.build-song-catalog), not to the weekly archives, so it is out of this
  contract. Add it here only if a range ever needs that join.

Author: Alfonso Droguett
Repository: https://github.com/adroguetth/youtube-music-charts-intelligence
Email: adroguett.consultor@gmail.com
"""

# ============================================================================
# TABLES
# ============================================================================
# Market key -> physical table in each weekly .db. Every enriched_songs_*
# table shares the same schema; the market key is what the sidebar selector
# stores and what constants.ACTIVE_COUNTRIES lists.
MARKET_TABLES = {
    "global": "enriched_songs_global",
    "br": "enriched_songs_br",
    "co": "enriched_songs_co",
    "gb": "enriched_songs_gb",
    "in": "enriched_songs_in",
    "jp": "enriched_songs_jp",
    "kr": "enriched_songs_kr",
    "mx": "enriched_songs_mx",
    "us": "enriched_songs_us",
}

# Default table read by the extractor and used by every mapping below.
PRIMARY_TABLE = "enriched_songs_global"

_COLUMNS = {
    "rank": "rank",
    "id": "id",
    "artist": "artist_names",
    "song": "track_name",
    "periods_on_chart": "periods_on_chart",
    "views": "views",
    "url": "youtube_url",
    "duration_s": "duration_s",
    "duration_ms": "duration_ms",
    "upload_date": "upload_date",
    "likes": "likes",
    "comments": "comment_count",
    "audio_language": "audio_language",
    "is_official": "is_official_video",
    "is_lyric": "is_lyric_video",
    "is_live": "is_live_performance",
    "upload_season": "upload_season",
    "channel_type": "channel_type",
    "is_collab": "is_collaboration",
    "artist_count": "artist_count",
    "region_restricted": "region_restricted",
    "artist_country": "artist_country",
    "genre": "genre",
    "macro_genre": "macro_genre",
    "genre_scene": "genre_scene",
    "artists_found": "artists_found",
    "error": "error",
    "processed_at": "processed_at",
}

TABLES = {
    table: dict(_COLUMNS)
    for table in MARKET_TABLES.values()
}

# ============================================================================
# JOIN
# ============================================================================
# id is the catalog song id: unique inside a week and stable across weeks.
# Reserved for future cross-week aggregation (30d/90d); the current flow
# concatenates weekly files and does not join them yet.
JOIN_KEY = "id"

# Every range reads the default global table; ranges differ only in how many
# weekly files they span (constants.RANGES["<range>"]["weeks"]).
RANGE_TABLES = {
    "7d": [PRIMARY_TABLE],
    "30d": [PRIMARY_TABLE],
    "90d": [PRIMARY_TABLE],
}

# ============================================================================
# VALIDATION
# ============================================================================
# Logical names the dashboard cannot work without.
_REQUIRED = ["rank", "id", "artist", "song", "views"]

# Logical names consumed when present and skipped when absent, so the .db
# can evolve without breaking the dashboard.
_OPTIONAL = [
    "periods_on_chart",
    "url",
    "duration_s",
    "duration_ms",
    "upload_date",
    "likes",
    "comments",
    "audio_language",
    "is_official",
    "is_lyric",
    "is_live",
    "upload_season",
    "channel_type",
    "is_collab",
    "artist_count",
    "region_restricted",
    "artist_country",
    "genre",
    "macro_genre",
    "genre_scene",
    "artists_found",
    "error",
    "processed_at",
]

REQUIRED_COLUMNS = {
    table: list(_REQUIRED)
    for table in MARKET_TABLES.values()
}

OPTIONAL_COLUMNS = {
    table: list(_OPTIONAL)
    for table in MARKET_TABLES.values()
}
