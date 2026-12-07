"""
SQLite Schema Helpers
============================================================================
Identifier quoting, table creation, legacy migration and index management for
the per-country weekly tables.

Features
--------
- Canonical 14-column table definition.
- Quoted identifiers for columns with spaces.
- Legacy ``chart_data`` migration to ``chart_data_global``.
- Idempotent synthetic-column and index upgrades.

Dependencies
------------
- Internal: config (canonical columns).
- External: logging, sqlite3, typing (stdlib).
- Downstream: sqlite.prepare, sqlite.write, sqlite.queries.

Requirements
------------
- Python 3.10+

Notes
-----
- All helpers operate on an existing cursor; transaction control belongs to the
  caller so a failed write can roll back cleanly.

Author: Alfonso Droguett
Repository: https://github.com/adroguetth/youtube-music-charts-intelligence
Email: adroguett.consultor@gmail.com
"""

from __future__ import annotations

import logging
import sqlite3
from typing import Set

log = logging.getLogger("youtube_charts")


# ============================================================================
# SCHEMA
# ============================================================================
METADATA_COLUMNS = ["download_date", "download_time", "week_id", "timestamp", "is_synthetic"]

_INDEX_COLUMNS = (
    ("date", "download_date"),
    ("week", "week_id"),
    ("rank", "Rank"),
    ("artist", "Artist Names"),
)

LEGACY_TABLE = "chart_data"
GLOBAL_TABLE = "chart_data_global"


# ============================================================================
# IDENTIFIER AND SCHEMA HELPERS
# ============================================================================
def _quote(identifier: str) -> str:
    """Quote a SQLite identifier, which is required for spaced column names."""
    return '"' + str(identifier).replace('"', '""') + '"'


def _schema_sql(table: str) -> str:
    """Return the canonical schema statement for a country table."""
    return f"""
CREATE TABLE IF NOT EXISTS {_quote(table)} (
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
)
"""


def _table_exists(cursor: sqlite3.Cursor, table: str) -> bool:
    cursor.execute(
        "SELECT 1 FROM sqlite_master WHERE type = 'table' AND name = ?",
        (table,),
    )
    return cursor.fetchone() is not None


def _table_columns(cursor: sqlite3.Cursor, table: str) -> Set[str]:
    cursor.execute(f"PRAGMA table_info({_quote(table)})")
    return {str(row[1]) for row in cursor.fetchall()}


def _migrate_legacy_global_table(cursor: sqlite3.Cursor) -> None:
    """Rename the pre-multi-country ``chart_data`` table to its new name.

    The current output table was ``chart_data``. It is the worldwide chart, so
    the first run against an old weekly database renames it in place. Nothing is
    dropped: the data is preserved until the global table is refreshed.
    """
    if _table_exists(cursor, LEGACY_TABLE) and not _table_exists(cursor, GLOBAL_TABLE):
        cursor.execute(
            f'ALTER TABLE {_quote(LEGACY_TABLE)} RENAME TO {_quote(GLOBAL_TABLE)}'
        )
        log.info("Renamed legacy table %s -> %s", LEGACY_TABLE, GLOBAL_TABLE)


def _ensure_synthetic_column(cursor: sqlite3.Cursor, table: str) -> None:
    """Add ``is_synthetic`` to tables created before the flag existed."""
    if "is_synthetic" in _table_columns(cursor, table):
        return
    try:
        cursor.execute(
            f"ALTER TABLE {_quote(table)} "
            "ADD COLUMN is_synthetic INTEGER DEFAULT 0"
        )
    except sqlite3.OperationalError:
        pass


def _ensure_indexes(cursor: sqlite3.Cursor, table: str) -> None:
    """Create the per-table indexes, namespaced to avoid cross-table clashes."""
    for suffix, column in _INDEX_COLUMNS:
        name = f"idx_{table}_{suffix}"
        try:
            cursor.execute(
                f"CREATE INDEX IF NOT EXISTS {_quote(name)} "
                f"ON {_quote(table)} ({_quote(column)})"
            )
        except sqlite3.OperationalError as exc:
            log.warning("Could not create index %s on %s: %s", name, table, exc)


def _ensure_table(cursor: sqlite3.Cursor, table: str) -> None:
    cursor.execute(_schema_sql(table))
    _ensure_synthetic_column(cursor, table)
    _ensure_indexes(cursor, table)
