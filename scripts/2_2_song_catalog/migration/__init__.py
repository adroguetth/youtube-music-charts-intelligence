"""
Migration
============================================================================
ETL package that maintains the canonical song catalog.

Features
--------
- Exposes `migrate_data()` as the package entry point.
- Splits source selection, chart discovery, connections and phases into
  separate modules.

Dependencies
------------
- Internal: `.orchestrator`, `.source`, `.chart_tables`, `.connections`,
  `.phases`.
- External: sqlite3, datetime, pathlib, typing (stdlib).
- Downstream: `migrate.py`, `__init__.py`, `__main__.py`.

Requirements
------------
- Python 3.7+.

Notes
-----
- `migrate.py` re-exports `migrate_data` for compatibility.
- Phase modules return status codes; the orchestrator owns connection
  cleanup and final exit codes.

Author: Alfonso Droguett
Repository: https://github.com/adroguetth/youtube-music-charts-intelligence
Email: adroguett.consultor@gmail.com
"""

from .orchestrator import migrate_data


# ============================================================================
# PUBLIC API
# ============================================================================
__all__ = ["migrate_data"]
