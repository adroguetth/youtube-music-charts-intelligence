"""
Weekly Database Preparation
============================================================================
Creates the ISO-week database and one canonical table per requested country.

Features
--------
- One database per ISO week with a table per country.
- Idempotent table creation and schema upgrades.
- One backup before the first write of a run.
- Legacy worldwide table migration before country tables are created.

Dependencies
------------
- Internal: config, persistence.backup, sqlite.schema.
- External: logging, sqlite3, pathlib, typing (stdlib).
- Downstream: sqlite, pipeline.

Requirements
------------
- Python 3.10+
- Write access to the configured archive directory.

Notes
-----
- Creating tables does not write rows; an empty week is never created unless a
  caller explicitly prepares it.

Author: Alfonso Droguett
Repository: https://github.com/adroguetth/youtube-music-charts-intelligence
Email: adroguett.consultor@gmail.com
"""

from __future__ import annotations

import logging
import sqlite3
from pathlib import Path
from typing import List, Optional

from ...config import (
    DATABASE_DIR,
    TARGET_COUNTRIES,
    ensure_directories,
    get_table_name,
    normalize_country,
)
from ...persistence.backup import create_backup_before_update
from .schema import _ensure_table, _migrate_legacy_global_table

log = logging.getLogger("youtube_charts")


# ============================================================================
# DATABASE PREPARATION
# ============================================================================
def ensure_week_database(
    week_id: str,
    countries: Optional[List[str]] = None,
    backup: bool = True,
) -> Optional[Path]:
    """Create the week database with one table per requested country.

    Parameters
    ----------
    week_id : str
        ISO week identifier, e.g. ``2026-W48``.
    countries : list of str or None, optional
        Country codes; defaults to ``TARGET_COUNTRIES``.
    backup : bool, optional
        Copy an existing database aside before the first write, by default
        ``True``. The pipeline calls this once per run.

    Returns
    -------
    Path or None
        Path to the prepared database, or ``None`` on failure.

    Notes
    -----
    Preparing the database is idempotent. It also migrates the legacy
    ``chart_data`` table to ``chart_data_global`` before creating the country
    tables, so old weekly databases keep their worldwide history.
    """
    countries = [normalize_country(country) for country in (countries or TARGET_COUNTRIES)]
    db_path = DATABASE_DIR / f"youtube_charts_{week_id}.db"
    ensure_directories()

    if db_path.exists() and backup:
        log.info("Creating backup before update")
        create_backup_before_update(week_id)

    try:
        connection = sqlite3.connect(db_path)
        try:
            cursor = connection.cursor()
            _migrate_legacy_global_table(cursor)
            for country in countries:
                _ensure_table(cursor, get_table_name(country))
            connection.commit()
            log.info(
                "Database prepared: %s (%d country tables)",
                db_path,
                len(countries),
            )
            return db_path
        finally:
            connection.close()
    except Exception as exc:
        log.error("Could not prepare database %s: %s", db_path, exc, exc_info=True)
        return None
