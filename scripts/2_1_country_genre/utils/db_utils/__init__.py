"""
DB Utils - SQLite Operations for Artist and Chart Databases
============================================================================
Package initialization for the persistent artist database and the weekly
chart databases produced by the downloader.

The former single-module implementation is split into seven focused layers:

- `artist_schema`: artist table creation and idempotent migration.
- `artist_lookup`: exact, normalized and conservative fuzzy lookups.
- `artist_records`: selective upsert and row count.
- `chart_discovery`: latest database discovery and chart-table enumeration.
- `artist_extraction`: per-table and flat artist extraction.
- `artist_cleanup`: merge spelling variants of one artist.
- `genre_cleanup`: taxonomy-aware repair of stored genre/macro values.

Features
--------
- Idempotent schema creation and migration for the `artist` table.
- Stable normalized artist keys that merge punctuation, accent and case
  variants while preserving intentionally mixed-case names.
- Selective upsert that only fills missing or `Unknown` fields.
- Discovery of the legacy `chart_data` table and the multi-country
  `chart_data_<country>` family.
- Tolerant artist-column detection and collaborator-aware splitting.

Dependencies
------------
- Internal: `.artist_schema`, `.artist_lookup`, `.artist_records`,
  `.chart_discovery`, `.artist_extraction`, `.artist_cleanup`,
  `.genre_cleanup`.
- External: none directly (re-export only).
- Downstream: `__main__`, `utils/__init__.py`.

Notes
-----
- All database paths are read from `config` at call time, so pointing
  `config.ARTIST_DB_PATH` or `config.CHARTS_DB_DIR` at a temporary location
  is enough to redirect the whole package (useful for tests).
- Private helpers are re-exported for backward compatibility with callers
  that imported them from the former single module.

Author: Alfonso Droguett
Repository: https://github.com/adroguetth/youtube-music-charts-intelligence
Email: adroguett.consultor@gmail.com
"""

from ...config import ARTIST_DB_PATH, CHARTS_DB_DIR
from .artist_cleanup import merge_duplicate_artists
from .artist_extraction import (
    _detect_artist_column,
    get_artists_by_chart_table,
    get_artists_from_chart_db,
)
from .chart_first_artists import get_first_chart_artists
from .artist_lookup import (
    find_artist_row,
    get_artists_by_macro_genre,
    get_first_artists,
)
from .artist_records import (
    artist_in_database,
    count_artists_in_database,
    insert_artist,
)
from .artist_schema import (
    _MIGRATION_COLUMNS,
    _ARTIST_TABLE_NAME,
    _utc_now,
    create_database,
)
from .chart_discovery import (
    _chart_table_sort_key,
    _is_chart_table,
    _quote_identifier,
    get_chart_tables,
    get_latest_chart_database,
)
from .genre_cleanup import clean_invalid_artist_genres

__all__ = [
    "create_database",
    "artist_in_database",
    "insert_artist",
    "count_artists_in_database",
    "find_artist_row",
    "get_artists_by_macro_genre",
    "get_first_artists",
    "merge_duplicate_artists",
    "clean_invalid_artist_genres",
    "get_latest_chart_database",
    "get_chart_tables",
    "get_artists_by_chart_table",
    "get_artists_from_chart_db",
    "get_first_chart_artists",
]
