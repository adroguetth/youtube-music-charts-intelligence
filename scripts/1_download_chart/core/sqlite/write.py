"""
Per-Country SQLite Writes
============================================================================
Replaces one country's rows for a week with a validated CSV in a single
transaction.

Features
--------
- Delete-and-insert scoped to a single country table.
- Canonical column mapping and metadata stamping.
- Synthetic flag preserved from the CSV or from the caller.
- Optional pre-write backup for standalone callers.

Dependencies
------------
- Internal: config, persistence.backup, persistence.csv_handler,
  sqlite.schema.
- External: logging, sqlite3, datetime, pathlib, typing (stdlib).
- Downstream: sqlite, pipeline.

Requirements
------------
- Python 3.10+
- A prepared weekly database.

Notes
-----
- A failure rolls back the transaction, so the previous country data remains
  intact.
- The pipeline prepares the database once and passes ``backup=False``.

Author: Alfonso Droguett
Repository: https://github.com/adroguetth/youtube-music-charts-intelligence
Email: adroguett.consultor@gmail.com
"""

from __future__ import annotations

import logging
import sqlite3
from datetime import datetime
from pathlib import Path
from typing import Optional

from ...config import (
    CANONICAL_COLUMNS,
    DATABASE_DIR,
    ensure_directories,
    get_table_name,
)
from ...persistence.backup import create_backup_before_update
from ...persistence.csv_handler import read_csv_normalized
from .schema import (
    METADATA_COLUMNS,
    _ensure_table,
    _migrate_legacy_global_table,
    _quote,
)

log = logging.getLogger("youtube_charts")


# ============================================================================
# WRITES
# ============================================================================
def update_sqlite_database(
    csv_path: Path,
    week_id: str,
    is_synthetic: bool = False,
    country: str = "global",
    backup: bool = True,
) -> Optional[Path]:
    """Replace the target week's rows for one country with ``csv_path``.

    Parameters
    ----------
    csv_path : Path
        CSV produced by the extractor or by the official download button.
    week_id : str
        ISO week identifier, e.g. ``2026-W48``.
    is_synthetic : bool, optional
        Mark every row as synthetic, by default ``False``.
    country : str, optional
        Country code used to select the table, by default ``"global"``.
    backup : bool, optional
        Copy an existing database aside before writing, by default ``True``.
        The multi-country pipeline prepares the database once and passes
        ``False`` here.

    Returns
    -------
    Path or None
        Path to the updated database, or ``None`` on failure.

    Notes
    -----
    The delete-and-insert transaction only touches the table of ``country``, so
    a failure or an empty scrape for one country cannot damage another country.
    """
    log.info("Loading chart data for %s from %s", country, csv_path)
    chart = read_csv_normalized(Path(csv_path))
    if not chart.entries:
        log.error("CSV is empty or has no valid rows: %s", csv_path)
        return None
    if not chart.has_synthetic_flag:
        for entry in chart.entries:
            entry.is_synthetic = 1 if is_synthetic else 0

    log.info("Songs loaded for %s: %d", country, len(chart.entries))
    for index, entry in enumerate(chart.entries[:5], start=1):
        log.info("  %d. %s - %s", index, entry.track_name[:40], entry.artist_names[:40])

    table = get_table_name(country)
    db_path = DATABASE_DIR / f"youtube_charts_{week_id}.db"
    ensure_directories()
    if backup and db_path.exists():
        log.info("Creating backup before update")
        create_backup_before_update(week_id)

    now = datetime.now()
    metadata = [
        now.strftime("%Y-%m-%d"),
        now.strftime("%H:%M:%S"),
        week_id,
        now.strftime("%Y%m%d_%H%M%S"),
    ]
    all_columns = CANONICAL_COLUMNS + METADATA_COLUMNS

    try:
        connection = sqlite3.connect(db_path)
        try:
            cursor = connection.cursor()
            _migrate_legacy_global_table(cursor)
            _ensure_table(cursor, table)

            cursor.execute(f"DELETE FROM {_quote(table)} WHERE week_id = ?", (week_id,))
            deleted = cursor.rowcount
            if deleted:
                log.info("Deleted %d stale rows from %s for %s", deleted, table, week_id)

            placeholders = ", ".join(["?"] * len(all_columns))
            quoted = ", ".join(_quote(column) for column in all_columns)
            statement = (
                f"INSERT INTO {_quote(table)} ({quoted}) VALUES ({placeholders})"
            )
            payload = [
                tuple(
                    entry.to_db_values()
                    + metadata
                    + [int(entry.is_synthetic)]
                )
                for entry in chart.entries
            ]
            cursor.executemany(statement, payload)

            connection.commit()

            cursor.execute(f"SELECT COUNT(*) FROM {_quote(table)}")
            total = cursor.fetchone()[0]
            cursor.execute(
                f"SELECT COUNT(DISTINCT download_date) FROM {_quote(table)}"
            )
            distinct_dates = cursor.fetchone()[0]
            log.info(
                "Database updated: table=%s total=%d distinct_dates=%d path=%s",
                table,
                total,
                distinct_dates,
                db_path,
            )
            return db_path
        finally:
            connection.close()
    except Exception as exc:
        log.error("SQLite update failed for %s: %s", table, exc, exc_info=True)
        return None
