"""
Phase 5 - Prepare Output Database
============================================================================
Creates the output database and one enriched table per source chart table.

Features
--------
- Opens `<chart_db_stem>_enriched.db` under the configured output directory.
- Creates all `enriched_songs_<suffix>` tables and indexes.
- Returns the opened repository, output path, and table mapping.

Dependencies
------------
- Internal: `config`, `storage.output_repository`.
- External: `pathlib`, `typing` (stdlib).
- Downstream: `pipeline.orchestrator`.

Requirements
------------
- Python 3.10+

Notes
-----
- The caller owns the returned repository and must close it after enrichment.

Author: Alfonso Droguett
Repository: https://github.com/adroguetth/youtube-music-charts-intelligence
Email: adroguett.consultor@gmail.com
"""

from pathlib import Path
from typing import Dict, List

from ...config import OUTPUT_DIR, logger
from ...storage.output_repository import OutputRepository


# ============================================================================
# OUTPUT DATABASE SETUP
# ============================================================================
def prepare_output_database(
    chart_db_path: Path,
    chart_tables: List[str],
) -> tuple[OutputRepository, Path, Dict[str, str]]:
    """
    Create the output database and one enriched table per chart table.

    Parameters
    ----------
    chart_db_path : Path
        Source chart database path; its stem names the output database.
    chart_tables : List[str]
        Source chart table names to mirror.

    Returns
    -------
    tuple[OutputRepository, Path, Dict[str, str]]
        Opened repository, output database path, and mapping of
        `chart_table -> enriched_table_name`.
    """
    logger.info("\n5. 🗃️  PREPARING OUTPUT DATABASE...")

    output_repo = OutputRepository(OUTPUT_DIR)
    output_db_path = output_repo.open(chart_db_path.stem)
    try:
        table_mapping = output_repo.create_all_tables(chart_tables)
    except Exception:
        output_repo.abort()
        raise

    logger.info(f"   ✅ Output path: {output_db_path}")

    return output_repo, output_db_path, table_mapping
