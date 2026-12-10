"""
Chart Database Discovery
============================================================================
Locate the newest weekly chart database and enumerate its chart tables.

Discovery supports both chart schemas produced by the downloader: the legacy
single `chart_data` table and the multi-country `chart_data_<country>`
family. No hardcoded country list is assumed; tables are read from
`sqlite_master`.

Features
--------
- Deterministic `(year, week)` sorting of `youtube_charts_YYYY-WW.db` files.
- Prefix-based chart-table detection (`chart_data` / `chart_data_*`).
- Stable processing order: global first, legacy second, countries next.
- Safe SQLite identifier quoting for table and column names.

Dependencies
------------
- Internal: `...config` (CHARTS_DB_DIR, logger).
- External: re, sqlite3, pathlib, typing (stdlib).

Author: Alfonso Droguett
Repository: https://github.com/adroguetth/youtube-music-charts-intelligence
Email: adroguett.consultor@gmail.com
"""

import re
import sqlite3
from pathlib import Path
from typing import List, Optional, Tuple

from ... import config
from ...config import logger

_CHART_DB_GLOB = "youtube_charts_*.db"
_CHART_DB_FILENAME_PATTERN = re.compile(
    r"youtube_charts_(\d{4})-W(\d{1,2})\.db"
)

# Legacy single-table name and the prefix used by the multi-country phase.
_LEGACY_CHART_TABLE_NAME = "chart_data"
_CHART_TABLE_PREFIX = "chart_data_"


def _quote_identifier(identifier: str) -> str:
    """
    Quote a SQLite identifier for safe interpolation into SQL.

    Parameters
    ----------
    identifier : str
        Table or column name read from `sqlite_master` or `PRAGMA`.

    Returns
    -------
    str
        The identifier wrapped in double quotes, with embedded double quotes
        escaped by doubling, as required by SQLite.

    Notes
    -----
    Identifiers are trusted (they come from SQLite metadata), but quoting is
    applied unconditionally to support names with spaces and reserved words
    without branching at every call site.
    """
    return '"' + identifier.replace('"', '""') + '"'


def _is_chart_table(table_name: str) -> bool:
    """
    Return True when a table name belongs to the chart-data family.

    Parameters
    ----------
    table_name : str
        Physical table name read from `sqlite_master`.

    Returns
    -------
    bool
        True for the legacy `chart_data` table and for any
        `chart_data_<country>` table; False otherwise.

    Notes
    -----
    The prefix check is exact (`chart_data_`), so tables like
    `chart_data_backup` are treated as chart tables too. That is intentional:
    backup tables produced by the scraper carry the same schema and their
    artists are safe to enrich.
    """
    return (
        table_name == _LEGACY_CHART_TABLE_NAME
        or table_name.startswith(_CHART_TABLE_PREFIX)
    )


def _chart_table_sort_key(table_name: str) -> Tuple[int, str]:
    """
    Build a deterministic processing order for chart tables.

    Parameters
    ----------
    table_name : str
        Chart table name.

    Returns
    -------
    tuple
        `(rank, table_name)` where `chart_data_global` sorts first, the
        legacy `chart_data` table second, and every country table afterwards
        in alphabetical order.

    Notes
    -----
    Global charts are processed first because they carry the broadest artist
    base; resolving them early maximizes in-run deduplication for the
    country-specific tables.
    """
    if table_name == "chart_data_global":
        return (0, table_name)
    if table_name == _LEGACY_CHART_TABLE_NAME:
        return (1, table_name)
    return (2, table_name)


def get_latest_chart_database() -> Optional[Path]:
    """
    Find the most recent YouTube chart database in the charts directory.

    Databases are expected to follow the naming pattern
    `youtube_charts_YYYY-WW.db`, where `YYYY` is the ISO year and `WW` the
    ISO week number.

    Returns
    -------
    Path or None
        Path to the latest database (by parsed year/week), or None if the
        directory is missing, empty, or an error occurs.

    Notes
    -----
    - Sorting key is `(year, week)` parsed from the filename. Files whose
      name does not match the expected pattern fall back to `(0, mtime)`,
      which sorts **before** any valid file — malformed names never
      shadow valid ones.
    - The directory is checked via `CHARTS_DB_DIR.exists()` before globbing
      to produce a clear error message when the pipeline has not run yet.
    """
    if not config.CHARTS_DB_DIR.exists():
        logger.error(f"❌ Directory not found: {config.CHARTS_DB_DIR}")
        return None

    db_files = list(config.CHARTS_DB_DIR.glob(_CHART_DB_GLOB))
    if not db_files:
        logger.error("❌ No chart databases found")
        return None

    def week_key(file_path: Path) -> tuple:
        """
        Build a sort key `(year, week)` from the chart database filename.

        Parameters
        ----------
        file_path : Path
            Path to a chart database file.

        Returns
        -------
        tuple
            `(year, week)` when the filename matches the expected pattern;
            `(0, mtime)` otherwise, so malformed names sort before valid
            ones.
        """
        match = _CHART_DB_FILENAME_PATTERN.search(file_path.name)
        if match:
            year = int(match.group(1))
            week = int(match.group(2))
            return (year, week)
        return (0, file_path.stat().st_mtime)

    latest = max(db_files, key=week_key)
    logger.info(f"📁 Using database: {latest.name}")
    return latest


def get_chart_tables(db_path: Path) -> List[str]:
    """
    List every chart table present in a weekly chart database.

    Parameters
    ----------
    db_path : Path
        Path to the chart SQLite database.

    Returns
    -------
    list of str
        Chart table names ordered by `_chart_table_sort_key()` (global
        first, legacy second, country tables alphabetically). Empty list on
        any error or when no chart table is found.

    Notes
    -----
    - Supports both schemas: the legacy single `chart_data` table and the
      multi-country `chart_data_<country>` family. No assumption is made
      about which country codes exist.
    - The query reads `sqlite_master` only; it never trusts a hardcoded
      table list, so adding charts in the downloader requires no changes
      here.
    """
    if not db_path.exists():
        logger.error(f"❌ File not found: {db_path}")
        return []

    try:
        conn = sqlite3.connect(str(db_path))
        try:
            cursor = conn.cursor()
            cursor.execute(
                "SELECT name FROM sqlite_master WHERE type='table'"
            )
            table_names = [row[0] for row in cursor.fetchall()]
        finally:
            conn.close()
    except Exception as e:
        logger.error(f"❌ Error listing chart tables: {e}")
        return []

    tables = sorted(
        (name for name in table_names if _is_chart_table(name)),
        key=_chart_table_sort_key,
    )

    if not tables:
        logger.error(
            "❌ No chart tables found "
            "(expected 'chart_data' or 'chart_data_<country>')"
        )

    return tables
