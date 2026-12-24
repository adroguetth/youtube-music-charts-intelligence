"""
Storage Schema - SQLite DDL Definitions
============================================================================
Single source of truth for chart, catalog, and enriched table definitions.

Features
--------
- Immutable `Column` specification with name, type, and constraints.
- Required/optional chart column validation sets.
- Enriched output column order, indexes, and foreign-key definition.
- Includes catalog `genre` and `genre_scene` between country/macro/found.
- DDL builders for CREATE TABLE, CREATE INDEX, and DROP TABLE statements.
- Input-to-output column name mapping.

Dependencies
------------
- Internal: None.
- External: `dataclasses`, `typing` (stdlib).
- Downstream: `storage.input_repository`, `storage.output_repository`,
  `storage.utils`, and `storage.__init__`.

Requirements
------------
- Python 3.10+

Notes
-----
- `processed_at` relies on SQLite's DEFAULT CURRENT_TIMESTAMP and is therefore
  excluded from `ENRICHED_INSERT_COLUMNS`.
- `ENRICHED_INSERT_COLUMNS` is derived from `ENRICHED_COLUMNS` to keep INSERT
  statements and DDL column order synchronized.

Author: Alfonso Droguett
Repository: https://github.com/adroguetth/youtube-music-charts-intelligence
Email: adroguett.consultor@gmail.com
"""

from dataclasses import dataclass
from typing import List

from .naming import quote_ident


# ============================================================================
# COLUMN DEFINITION
# ============================================================================
@dataclass(frozen=True)
class Column:
    """Immutable column specification: name, SQL type, optional constraints."""
    name: str
    type: str
    constraints: str = ""


# ============================================================================
# INPUT CHART TABLE SCHEMA
# ============================================================================
# Chart tables are discovered dynamically; these sets validate their shape.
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


# ============================================================================
# CATALOG TABLE SCHEMA
# ============================================================================
# Song catalog produced by Script 2.2 (build_song.db).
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


# ============================================================================
# OUTPUT ENRICHED TABLE SCHEMA
# ============================================================================
# One enriched table is created per source chart table.
ENRICHED_COLUMNS = (
    Column("rank", "INTEGER"),
    Column("id", "INTEGER", "UNIQUE"),
    Column("artist_names", "TEXT"),
    Column("track_name", "TEXT"),
    Column("periods_on_chart", "INTEGER"),
    Column("views", "INTEGER"),
    Column("youtube_url", "TEXT"),
    Column("duration_s", "INTEGER"),
    Column("duration_ms", "TEXT"),
    Column("upload_date", "TEXT"),
    Column("likes", "INTEGER"),
    Column("comment_count", "INTEGER"),
    Column("audio_language", "TEXT"),
    Column("is_official_video", "BOOLEAN"),
    Column("is_lyric_video", "BOOLEAN"),
    Column("is_live_performance", "BOOLEAN"),
    Column("upload_season", "TEXT"),
    Column("channel_type", "TEXT"),
    Column("is_collaboration", "BOOLEAN"),
    Column("artist_count", "INTEGER"),
    Column("region_restricted", "BOOLEAN"),
    Column("artist_country", "TEXT"),
    Column("genre", "TEXT"),
    Column("macro_genre", "TEXT"),
    Column("genre_scene", "TEXT"),
    Column("artists_found", "TEXT"),
    Column("error", "TEXT"),
    Column("processed_at", "TIMESTAMP", "DEFAULT CURRENT_TIMESTAMP"),
)

ENRICHED_INDEXES = (
    "artist_country",
    "macro_genre",
    "upload_date",
    "error",
)

ENRICHED_FK = "FOREIGN KEY (id) REFERENCES artist_track(id)"


# ============================================================================
# DDL BUILDERS
# ============================================================================
def build_create_table_sql(table_name: str) -> str:
    """Generate CREATE TABLE SQL for an enriched output table."""
    cols_sql = ", ".join(
        f"{c.name} {c.type}" + (f" {c.constraints}" if c.constraints else "")
        for c in ENRICHED_COLUMNS
    )
    fk_sql = f", {ENRICHED_FK}" if ENRICHED_FK else ""
    return f"CREATE TABLE {quote_ident(table_name)} ({cols_sql}{fk_sql})"


def build_create_indexes_sql(table_name: str) -> List[str]:
    """Generate CREATE INDEX statements for an enriched table."""
    quoted_table = quote_ident(table_name)
    return [
        f"CREATE INDEX {quote_ident(f'idx_{table_name}_{col}')} "
        f"ON {quoted_table}({quote_ident(col)})"
        for col in ENRICHED_INDEXES
    ]


def build_drop_table_sql(table_name: str) -> str:
    """Generate DROP TABLE IF EXISTS SQL."""
    return f"DROP TABLE IF EXISTS {quote_ident(table_name)}"


# ============================================================================
# INPUT-TO-OUTPUT COLUMN MAPPING
# ============================================================================
# Maps snake_case-ish input chart columns to output schema columns.
INPUT_TO_OUTPUT_COLUMN_MAP = {
    "Rank": "rank",
    "Artist Names": "artist_names",
    "Track Name": "track_name",
    "YouTube URL": "youtube_url",
    "Periods on Chart": "periods_on_chart",
    "Views": "views",
}

# Output column order for INSERT statements (processed_at is auto-generated).
ENRICHED_INSERT_COLUMNS = [c.name for c in ENRICHED_COLUMNS if c.name != "processed_at"]
