"""
Migration Chart Tables
============================================================================
Discovers chart tables and extracts their artist-track pairs.

Features
--------
- Recognizes the legacy `chart_data`, the global `chart_data_global` and
  every `chart_data_<country>` table.
- Orders tables deterministically (global, legacy, countries alphabetically).
- Extracts distinct non-blank `(artist_names, track_name)` pairs.

Dependencies
------------
- Internal: none.
- External: sqlite3, typing (stdlib).
- Downstream: `migration.connections`, `migration.phases.extract`,
  `migration.orchestrator`, `migrate.py`.

Requirements
------------
- Python 3.7+.

Notes
-----
- Table discovery reads `sqlite_master`; adding a country chart in Script 1
  requires no change here.
- Identifiers are quoted so table names never need per-call-site branches.

Author: Alfonso Droguett
Repository: https://github.com/adroguetth/youtube-music-charts-intelligence
Email: adroguett.consultor@gmail.com
"""

import sqlite3
from typing import List, Tuple


# ============================================================================
# CHART TABLE DISCOVERY
# ============================================================================
_LEGACY_CHART_TABLE_NAME = "chart_data"
_GLOBAL_CHART_TABLE_NAME = "chart_data_global"
_CHART_TABLE_PREFIX = "chart_data_"


def _quote_identifier(identifier: str) -> str:
    """Quote a SQLite identifier for safe interpolation into SQL."""
    return '"' + identifier.replace('"', '""') + '"'


def _is_chart_table(table_name: str) -> bool:
    """Return True when a table belongs to the chart-data family."""
    return (
        table_name == _LEGACY_CHART_TABLE_NAME
        or table_name.startswith(_CHART_TABLE_PREFIX)
    )


def _chart_table_sort_key(table_name: str) -> Tuple[int, str]:
    """Return the processing rank: global first, legacy second, countries last."""
    if table_name == _GLOBAL_CHART_TABLE_NAME:
        return (0, table_name)
    if table_name == _LEGACY_CHART_TABLE_NAME:
        return (1, table_name)
    return (2, table_name)


def _discover_chart_tables(cursor: sqlite3.Cursor) -> List[str]:
    """List every chart table in the source database in processing order."""
    cursor.execute("SELECT name FROM sqlite_master WHERE type='table'")
    table_names = [row[0] for row in cursor.fetchall()]
    return sorted(
        (name for name in table_names if _is_chart_table(name)),
        key=_chart_table_sort_key,
    )


# ============================================================================
# PAIR EXTRACTION
# ============================================================================
def _extract_pairs_from_table(
    cursor: sqlite3.Cursor, table_name: str
) -> List[Tuple[str, str]]:
    """
    Extract the distinct (artist, track) pairs of a single chart table.

    Parameters
    ----------
    cursor : sqlite3.Cursor
        Cursor bound to the read-only source connection.
    table_name : str
        Chart table name as returned by `_discover_chart_tables()`.

    Returns
    -------
    list of tuple of (str, str)
        `(artist_names, track_name)` pairs with NULL/blank values excluded,
        ordered by artist and track.

    Raises
    ------
    sqlite3.Error
        If the table lacks the expected canonical columns.
    """
    query = f"""
        SELECT DISTINCT
            "Artist Names" AS artist_names,
            "Track Name"   AS track_name
        FROM {_quote_identifier(table_name)}
        WHERE "Artist Names" IS NOT NULL
          AND "Track Name" IS NOT NULL
          AND TRIM("Artist Names") != ''
          AND TRIM("Track Name") != ''
        ORDER BY "Artist Names", "Track Name"
    """
    cursor.execute(query)
    return [
        (row["artist_names"], row["track_name"]) for row in cursor.fetchall()
    ]
