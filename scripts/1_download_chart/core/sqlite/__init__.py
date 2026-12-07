"""
SQLite Package
============================================================================
Weekly database schema, preparation, per-country writes and inventory queries.

Features
--------
- One database per ISO week with one table per country.
- Legacy ``chart_data`` migration to ``chart_data_global``.
- Per-country delete-and-insert transactions.
- Inventory and idempotency queries.

Dependencies
------------
- Internal: sqlite.schema, sqlite.prepare, sqlite.write, sqlite.queries.
- External: sqlite3, logging, datetime (stdlib).
- Downstream: pipeline, idempotency, compatibility ``persistence.sqlite_handler``.

Requirements
------------
- Python 3.10+
- Write access to the archive directory.

Notes
-----
- Country writes remain scoped to a single table.

Author: Alfonso Droguett
Repository: https://github.com/adroguetth/youtube-music-charts-intelligence
Email: adroguett.consultor@gmail.com
"""

from __future__ import annotations

from .prepare import ensure_week_database
from .queries import count_real_rows, list_available_databases
from .schema import GLOBAL_TABLE, LEGACY_TABLE, METADATA_COLUMNS
from .write import update_sqlite_database

__all__ = [
    "GLOBAL_TABLE",
    "LEGACY_TABLE",
    "METADATA_COLUMNS",
    "count_real_rows",
    "ensure_week_database",
    "list_available_databases",
    "update_sqlite_database",
]
