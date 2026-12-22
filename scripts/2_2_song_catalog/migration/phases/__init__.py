"""
Migration Phases
============================================================================
Phase implementations for repair, extraction, insertion and reporting.

Features
--------
- Exposes the four phase entry points used by the orchestrator.
- Keeps each phase responsible for its own SQL and row-level error handling.

Dependencies
------------
- Internal: `.repair`, `.extract`, `.insert`, `.reporting`.
- External: sqlite3, typing (stdlib).
- Downstream: `migration.orchestrator`.

Requirements
------------
- Python 3.7+.

Notes
-----
- Phases return status codes instead of closing connections; the
  orchestrator handles cleanup centrally.

Author: Alfonso Droguett
Repository: https://github.com/adroguetth/youtube-music-charts-intelligence
Email: adroguett.consultor@gmail.com
"""

from .extract import extract_artist_track_pairs
from .insert import insert_new_songs
from .repair import repair_incomplete_records
from .reporting import (
    print_completion_summary,
    report_catalog_statistics,
)


# ============================================================================
# PUBLIC API
# ============================================================================
__all__ = [
    "repair_incomplete_records",
    "extract_artist_track_pairs",
    "insert_new_songs",
    "report_catalog_statistics",
    "print_completion_summary",
]
