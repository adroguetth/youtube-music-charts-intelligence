"""
Chart First Artists
============================================================================
Select the first N unique artists from a weekly chart database.

This is the source used by the limited test scan. It always reads the latest
chart database (the same source as a normal run) and stops after `limit`
unique artists, so a fresh runner with no artist database still has artists
to insert. A fresh `artist` table is created by the schema layer and the
selected artists are added as they are resolved.

Features
--------
- Chart-order selection (`Rank`/`Position` when available, storage order
  otherwise).
- Unique-artist cap across every chart table in the file.
- Collaboration splitting, matching the normal extraction path.
- Fallback to row storage order when the table has no rank column.

Dependencies
------------
- Internal: `...config` (logger), `..artist_parser` (split_artists),
  `.artist_extraction` (_detect_artist_column), `.chart_discovery`
  (_quote_identifier, get_chart_tables).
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
from .artist_extraction import _detect_artist_column
from .chart_discovery import _quote_identifier, get_chart_tables

# Rank-like columns used to preserve the chart order when a limited test
# scan asks for "the first N artists".
_RANK_COLUMN_CANDIDATES = ["Rank", "rank", "Position", "position"]


def _detect_rank_column(
    cursor: sqlite3.Cursor, table_name: str
) -> Optional[str]:
    """
    Detect an ordering column so "first N" follows the chart position.

    Parameters
    ----------
    cursor : sqlite3.Cursor
        Open cursor on the chart database.
    table_name : str
        Physical table name.

    Returns
    -------
    str or None
        The first rank-like column present in the table, or None when the
        table has no ordering column (row insertion order is used instead).

    Notes
    -----
    - The fallback to `rowid` order is implicit: the SELECT simply omits
      `ORDER BY`, and SQLite returns rows in storage order for a plain scan.
    """
    cursor.execute(f"PRAGMA table_info({_quote_identifier(table_name)})")
    columns = [row[1] for row in cursor.fetchall()]

    for candidate in _RANK_COLUMN_CANDIDATES:
        if candidate in columns:
            return candidate

    return None


def get_first_chart_artists(
    db_path: Path, limit: int
) -> Dict[str, Set[str]]:
    """
    Return up to `limit` unique artists from a chart database, in chart order.

    Parameters
    ----------
    db_path : Path
        Path to the chart SQLite database (typically the latest one).
    limit : int
        Maximum number of unique artists to return. Values <= 0 return an
        empty mapping.

    Returns
    -------
    dict of str -> set of str
        Mapping `table_name -> unique artist names`, in chart order and
        capped at `limit` artists across all tables combined.

    Notes
    -----
    - Tables are visited in `get_chart_tables()` order (global, legacy,
      country charts); within a table, rows are ordered by `Rank`/`Position`
      when available, otherwise by storage order.
    - Collaborations are split with `split_artists()` and count as separate
      artists, matching the normal extraction path.
    - Duplicate names across tables are returned only once, so the cap is a
      true count of unique artists.
    """
    if limit <= 0:
        return {}

    if not db_path.exists():
        logger.error(f"❌ File not found: {db_path}")
        return {}

    tables = get_chart_tables(db_path)
    if not tables:
        return {}

    result: Dict[str, Set[str]] = {}
    seen: Set[str] = set()
    remaining = limit

    try:
        conn = sqlite3.connect(str(db_path))
    except Exception as e:
        logger.error(f"❌ Error opening database: {e}")
        return {}

    try:
        cursor = conn.cursor()

        for table_name in tables:
            if remaining <= 0:
                break
            try:
                artist_column = _detect_artist_column(cursor, table_name)
                if not artist_column:
                    logger.error(
                        f"❌ No artist column found in '{table_name}'"
                    )
                    continue

                rank_column = _detect_rank_column(cursor, table_name)
                order_clause = (
                    f" ORDER BY {_quote_identifier(rank_column)}"
                    if rank_column
                    else ""
                )
                safe_table = _quote_identifier(table_name)
                safe_column = _quote_identifier(artist_column)
                cursor.execute(
                    f"SELECT {safe_column} FROM {safe_table} "
                    f"WHERE {safe_column} IS NOT NULL{order_clause}"
                )

                chosen: Set[str] = set()
                for row in cursor.fetchall():
                    if remaining <= 0:
                        break
                    if not row[0]:
                        continue
                    for name in split_artists(str(row[0])):
                        if not name or name in seen:
                            continue
                        seen.add(name)
                        chosen.add(name)
                        remaining -= 1
                        if remaining <= 0:
                            break

                if chosen:
                    result[table_name] = chosen
                    logger.info(
                        f"📊 {table_name}: {len(chosen)} artist(s) "
                        f"selected for the test scan"
                    )

            except Exception as e:
                logger.error(
                    f"❌ Error reading table '{table_name}': {e}"
                )

    finally:
        conn.close()

    return result
