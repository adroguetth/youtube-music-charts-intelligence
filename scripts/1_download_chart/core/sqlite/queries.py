"""
SQLite Queries and Inventory
============================================================================
Read-only helpers used by the idempotency guard and the run summary.

Features
--------
- Non-synthetic row counts per country and week.
- Per-database, per-country inventory with synthetic totals.
- Safe handling of missing tables and legacy table names.

Dependencies
------------
- Internal: config, sqlite.schema.
- External: logging, sqlite3, pathlib, typing (stdlib).
- Downstream: sqlite, idempotency, pipeline.

Requirements
------------
- Python 3.10+

Notes
-----
- The inventory only reads ``chart_data*`` tables and never modifies data.

Author: Alfonso Droguett
Repository: https://github.com/adroguetth/youtube-music-charts-intelligence
Email: adroguett.consultor@gmail.com
"""

from __future__ import annotations

import logging
import sqlite3
from pathlib import Path
from typing import Any, Dict, List

from ...config import DATABASE_DIR, get_table_name
from .schema import LEGACY_TABLE, _quote, _table_columns, _table_exists

log = logging.getLogger("youtube_charts")


# ============================================================================
# QUERIES AND INVENTORY
# ============================================================================
def count_real_rows(
    db_path: Path, week_id: str, country: str = "global"
) -> int:
    """Count non-synthetic rows for a country; used by the idempotency guard."""
    if not Path(db_path).exists():
        return 0

    table = get_table_name(country)
    connection = sqlite3.connect(db_path)
    try:
        cursor = connection.cursor()
        if not _table_exists(cursor, table):
            return 0
        if "is_synthetic" in _table_columns(cursor, table):
            cursor.execute(
                f"SELECT COUNT(*) FROM {_quote(table)} "
                "WHERE week_id = ? AND is_synthetic = 0",
                (week_id,),
            )
        else:
            cursor.execute(
                f"SELECT COUNT(*) FROM {_quote(table)} WHERE week_id = ?",
                (week_id,),
            )
        return int(cursor.fetchone()[0])
    finally:
        connection.close()


def _country_from_table(table: str) -> str:
    if table.startswith("chart_data_"):
        return table.replace("chart_data_", "", 1)
    if table == LEGACY_TABLE:
        return "legacy"
    return table


def list_available_databases() -> List[Dict[str, Any]]:
    """Log per-database, per-country statistics and return structured data."""
    databases = sorted(DATABASE_DIR.glob("youtube_charts_*.db"))
    if not databases:
        log.info("No databases available yet")
        return []

    log.info("Available databases (%d):", len(databases))
    total = 0
    inventory: List[Dict[str, Any]] = []

    for db_path in databases:
        week_id = db_path.stem.replace("youtube_charts_", "")
        try:
            connection = sqlite3.connect(db_path)
            try:
                cursor = connection.cursor()
                cursor.execute(
                    "SELECT name FROM sqlite_master "
                    "WHERE type = 'table' AND name LIKE 'chart_data%' "
                    "ORDER BY name"
                )
                tables = [str(row[0]) for row in cursor.fetchall()]
                if not tables:
                    log.warning("  %s: no chart_data tables", week_id)
                    continue

                db_total = 0
                db_synthetic = 0
                first_dates: List[str] = []
                last_dates: List[str] = []
                per_country: Dict[str, int] = {}

                for table in tables:
                    columns = _table_columns(cursor, table)
                    if "is_synthetic" in columns:
                        cursor.execute(
                            f"SELECT COUNT(*), "
                            "COALESCE(SUM(CASE WHEN is_synthetic = 1 THEN 1 ELSE 0 END), 0), "
                            f"MIN(download_date), MAX(download_date) FROM {_quote(table)}"
                        )
                    else:
                        cursor.execute(
                            f"SELECT COUNT(*), 0, MIN(download_date), MAX(download_date) "
                            f"FROM {_quote(table)}"
                        )
                    count, synthetic, first_date, last_date = cursor.fetchone()
                    country = _country_from_table(table)
                    per_country[country] = int(count)
                    db_total += int(count)
                    db_synthetic += int(synthetic or 0)
                    if first_date:
                        first_dates.append(str(first_date))
                    if last_date:
                        last_dates.append(str(last_date))
                    log.info(
                        "    %s: %d rows (%d synthetic)",
                        table,
                        count,
                        synthetic,
                    )

                size_kb = db_path.stat().st_size / 1024
                first = min(first_dates) if first_dates else None
                last = max(last_dates) if last_dates else None
                total += db_total
                log.info(
                    "  %s: %d rows (%d synthetic), %.1f KB, %s to %s",
                    week_id,
                    db_total,
                    db_synthetic,
                    size_kb,
                    first,
                    last,
                )
                inventory.append(
                    {
                        "week_id": week_id,
                        "count": db_total,
                        "synthetic": db_synthetic,
                        "size_kb": size_kb,
                        "countries": per_country,
                    }
                )
            finally:
                connection.close()
        except Exception as exc:
            log.warning("Could not read %s: %s", db_path.name, exc)

    log.info("TOTAL: %d rows across %d databases", total, len(databases))
    return inventory
