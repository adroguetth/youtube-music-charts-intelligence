"""
Migrate Facade
============================================================================
Compatibility facade for the catalog ETL pipeline.

Features
--------
- Re-exports `migrate_data` from `scripts.2_2_song_catalog.migration`.
- Re-exports the source and chart-table helpers used by existing callers.
- Keeps the original `migrate.py` import path working.

Dependencies
------------
- Internal: `.migration` (`migrate_data`), `.migration.source`,
  `.migration.chart_tables`, `.config` (delegated attributes).
- External: none.
- Downstream: `__init__`, `__main__`, `tests`.

Requirements
------------
- None.

Notes
-----
- New code should import from `scripts.2_2_song_catalog.migration`.
- This module contains no orchestration or SQL logic.
- `SOURCE_DIR`, `TARGET_DIR`, `TARGET_DB_NAME` and `logger` are resolved
  from `config` on access, so `config` remains the single source of truth.

Author: Alfonso Droguett
Repository: https://github.com/adroguetth/youtube-music-charts-intelligence
Email: adroguett.consultor@gmail.com
"""

from . import config
from .migration import migrate_data
from .migration.chart_tables import (
    _discover_chart_tables,
    _extract_pairs_from_table,
)
from .migration.source import (
    _get_most_recent_database,
    _get_week_identifier_from_filename,
)


# ============================================================================
# PUBLIC API
# ============================================================================
__all__ = [
    "migrate_data",
    "SOURCE_DIR",
    "TARGET_DIR",
    "TARGET_DB_NAME",
]


# ============================================================================
# CONFIG DELEGATION
# ============================================================================
_DELEGATED = {"SOURCE_DIR", "TARGET_DIR", "TARGET_DB_NAME", "logger"}


def __getattr__(name: str):
    """Resolve delegated config attributes on access."""
    if name in _DELEGATED:
        return getattr(config, name)
    raise AttributeError(f"module {__name__!r} has no attribute {name!r}")
