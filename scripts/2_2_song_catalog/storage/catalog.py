"""
Catalog Statistics
============================================================================
Read-only summary queries for the `artist_track` catalog.

Features
--------
- Returns the total number of catalog rows and the highest auto-incremented
  `id`.
- Works with an empty catalog, returning `(0, 0)`.

Dependencies
------------
- Internal: none.
- External: sqlite3, typing (stdlib).
- Downstream: `catalog_summary`, `migration.orchestrator`,
  `migration.phases.reporting`, `storage.__init__`, `utils.db_utils`.

Requirements
------------
- Python 3.7+.

Notes
-----
- The caller owns the connection and its transaction; this module only reads.
- `COALESCE(MAX(id), 0)` keeps the result stable before the first insert.

Author: Alfonso Droguett
Repository: https://github.com/adroguetth/youtube-music-charts-intelligence
Email: adroguett.consultor@gmail.com
"""

import sqlite3
from typing import Tuple


# ============================================================================
# STATISTICS
# ============================================================================
def get_catalog_statistics(
    connection: sqlite3.Connection,
) -> Tuple[int, int]:
    """
    Retrieve current catalog statistics.

    Parameters
    ----------
    connection : sqlite3.Connection
        Active connection to the target database.

    Returns
    -------
    tuple of (int, int)
        `(total_records, latest_id)` where `total_records` is the number of
        catalog rows and `latest_id` is the highest id (0 when empty).
    """
    cursor = connection.cursor()
    cursor.execute(
        "SELECT COUNT(*), COALESCE(MAX(id), 0) FROM artist_track"
    )
    total_records, latest_id = cursor.fetchone()
    return total_records, latest_id
