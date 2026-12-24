"""
Phase 4 - Load Chart Songs
============================================================================
Reads every chart table from the latest database, grouped by source table.

Features
--------
- Uses `ChartInputRepository` as a context manager for safe connection cleanup.
- Preserves per-table grouping for independent enrichment.
- Logs total song and table counts for traceability.

Dependencies
------------
- Internal: `config`, `storage.input_repository`.
- External: `pathlib`, `typing` (stdlib).
- Downstream: `pipeline.orchestrator`.

Requirements
------------
- Python 3.10+

Notes
-----
- Deduplication occurs inside the repository, per source table by Rank.

Author: Alfonso Droguett
Repository: https://github.com/adroguetth/youtube-music-charts-intelligence
Email: adroguett.consultor@gmail.com
"""

from pathlib import Path
from typing import Dict, List

from ...config import logger
from ...storage.input_repository import ChartInputRepository


# ============================================================================
# CHART LOADING
# ============================================================================
def load_chart_songs(chart_db_path: Path) -> Dict[str, List[dict]]:
    """
    Load chart songs from the database, grouped by source table.

    Returns
    -------
    Dict[str, List[dict]]
        Mapping of chart table name to raw song dictionaries.
    """
    logger.info(f"\n4. 📖 READING CHART DATA FROM {chart_db_path.name}...")

    with ChartInputRepository(chart_db_path) as repo:
        songs_by_table = repo.load_all()

    total_songs = sum(len(s) for s in songs_by_table.values())
    logger.info(f"   ✅ {total_songs} songs loaded across {len(songs_by_table)} table(s)")

    return songs_by_table
