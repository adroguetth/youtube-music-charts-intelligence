"""
Chart Artist Extraction
============================================================================
Extract unique artist names from every chart table in a weekly database.

Chart tables may carry the artist column under different names depending on
the scraper version (`"Artist Names"`, `"Artist"`, `"Artists"`, `"artist"`,
`"Artista"`). Column detection probes all of them before giving up on a
table, and each value is passed through `split_artists()` so collaborations
(`"A feat. B"`) contribute both artists.

Features
--------
- Tolerant artist-column detection across scraper versions.
- Per-table extraction that preserves table boundaries.
- Flat union extraction for backward-compatible callers.
- Per-table error isolation: a malformed table is skipped, the rest run.

Dependencies
------------
- Internal: `...config` (logger), `..artist_parser` (split_artists),
  `.chart_discovery` (get_chart_tables, _quote_identifier).
- External: sqlite3, pathlib, typing (stdlib).

Author: Alfonso Droguett
Repository: https://github.com/adroguetth/youtube-music-charts-intelligence
Email: adroguett.consultor@gmail.com
"""

import sqlite3
from pathlib import Path
from typing import Dict, Optional, Set

from ...config import logger
from ..artist_parser import split_artists
from .chart_discovery import _quote_identifier, get_chart_tables

_ARTIST_COLUMN_CANDIDATES = [
    "Artist Names",
    "Artist",
    "Artists",
    "artist",
    "Artista",
]


def _detect_artist_column(
    cursor: sqlite3.Cursor, table_name: str
) -> Optional[str]:
    """
    Detect the artist column of a chart table.

    Parameters
    ----------
    cursor : sqlite3.Cursor
        Open cursor on the chart database.
    table_name : str
        Physical table name.

    Returns
    -------
    str or None
        The first artist-column candidate present in the table, or None when
        none of the known names match.

    Notes
    -----
    - The candidate order reflects the scraper's historical column names,
      with the current `"Artist Names"` first.
    - `PRAGMA table_info` returns the physical names; no normalization is
      applied because the query needs the exact identifier.
    """
    cursor.execute(f"PRAGMA table_info({_quote_identifier(table_name)})")
    columns = [row[1] for row in cursor.fetchall()]

    for candidate in _ARTIST_COLUMN_CANDIDATES:
        if candidate in columns:
            return candidate

    return None


def get_artists_by_chart_table(db_path: Path) -> Dict[str, Set[str]]:
    """
    Extract unique artist names from every chart table in a database.

    Parameters
    ----------
    db_path : Path
        Path to the chart SQLite database (typically obtained from
        `get_latest_chart_database()`).

    Returns
    -------
    dict of str -> set of str
        Mapping `table_name -> unique artist names`. Tables without a
        recognizable artist column are logged and omitted. Returns an empty
        dict on any fatal error.

    Notes
    -----
    - A single connection is shared across all tables in the file; each
      table is queried independently.
    - Each row value is passed through `split_artists()` so collaborations
      (`"A feat. B"`) contribute both artists.
    - Per-table failures are isolated: a malformed table is skipped and the
      remaining tables are still processed.
    - The returned dict preserves the deterministic order produced by
      `get_chart_tables()`, which `__main__` relies on for logging and
      processing precedence.
    """
    if not db_path.exists():
        logger.error(f"❌ File not found: {db_path}")
        return {}

    tables = get_chart_tables(db_path)
    if not tables:
        return {}

    artists_by_table: Dict[str, Set[str]] = {}

    try:
        conn = sqlite3.connect(str(db_path))
    except Exception as e:
        logger.error(f"❌ Error opening database: {e}")
        return {}

    try:
        cursor = conn.cursor()

        for table_name in tables:
            try:
                artist_column = _detect_artist_column(cursor, table_name)
                if not artist_column:
                    logger.error(
                        f"❌ No artist column found in '{table_name}'"
                    )
                    continue

                safe_table = _quote_identifier(table_name)
                safe_column = _quote_identifier(artist_column)

                cursor.execute(
                    f"SELECT {safe_column} FROM {safe_table} "
                    f"WHERE {safe_column} IS NOT NULL"
                )
                rows = cursor.fetchall()

                table_artists: Set[str] = set()
                for row in rows:
                    if row[0]:
                        table_artists.update(split_artists(str(row[0])))

                artists_by_table[table_name] = table_artists
                logger.info(
                    f"📊 {table_name}: {len(table_artists)} unique artists"
                )

            except Exception as e:
                logger.error(
                    f"❌ Error reading table '{table_name}': {e}"
                )

    finally:
        conn.close()

    return artists_by_table


def get_artists_from_chart_db(db_path: Path) -> Set[str]:
    """
    Extract all unique artist names from a YouTube chart database.

    Backward-compatible union of `get_artists_by_chart_table()` across every
    chart table in the file.

    Parameters
    ----------
    db_path : Path
        Path to the chart SQLite database.

    Returns
    -------
    set of str
        Unique artist names found in any chart table. Empty set on any
        error or when no artist column can be identified.

    Notes
    -----
    - Prefer `get_artists_by_chart_table()` in the orchestrator: it preserves
      per-table boundaries, which the new multi-country phase needs for
      progress reporting and in-run deduplication.
    - This function exists so external callers and older scripts that only
      need the flat set keep working without changes.
    """
    artists_by_table = get_artists_by_chart_table(db_path)

    artists: Set[str] = set()
    for table_artists in artists_by_table.values():
        artists.update(table_artists)

    logger.info(
        f"📊 {len(artists)} unique artists across "
        f"{len(artists_by_table)} chart table(s)"
    )
    return artists
