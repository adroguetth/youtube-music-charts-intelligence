"""
Migration Extract Phase
============================================================================
Phase 6: extracts distinct artist-track pairs from every chart table.

Features
--------
- Reads each chart table through the source connection.
- Deduplicates pairs across tables while preserving first-seen order.
- Logs per-table and total extraction counts.

Dependencies
------------
- Internal: `...config` (logger), `..chart_tables`
  (`_extract_pairs_from_table`).
- External: sqlite3, typing (stdlib).
- Downstream: `migration.orchestrator`.

Requirements
------------
- Python 3.7+.

Notes
-----
- Returns `(status, pairs)`: `status` is `1` when source extraction fails
  with `sqlite3.Error`, and `0` otherwise.
- Global charts are processed first (see `chart_tables`), so a song
  charting in several countries enters the catalog once.

Author: Alfonso Droguett
Repository: https://github.com/adroguetth/youtube-music-charts-intelligence
Email: adroguett.consultor@gmail.com
"""

import sqlite3
from typing import List, Set, Tuple

from ...config import logger
from ..chart_tables import _extract_pairs_from_table


# ============================================================================
# PHASE 6: EXTRACT PAIRS FROM CHART TABLES
# ============================================================================
def extract_artist_track_pairs(
    source_conn: sqlite3.Connection, chart_tables: List[str]
) -> Tuple[int, List[Tuple[str, str]]]:
    """Extract and deduplicate pairs from every chart table."""
    try:
        source_cursor = source_conn.cursor()
        seen_pairs: Set[Tuple[str, str]] = set()
        all_rows: List[Tuple[str, str]] = []
        for table_name in chart_tables:
            table_pairs = _extract_pairs_from_table(source_cursor, table_name)
            new_pairs = 0
            for pair in table_pairs:
                if pair not in seen_pairs:
                    seen_pairs.add(pair)
                    all_rows.append(pair)
                    new_pairs += 1
            logger.info(
                f"      📋 {table_name}: {len(table_pairs):,} pairs "
                f"({new_pairs:,} new)"
            )

        total_extracted = len(all_rows)
        logger.info(
            f"   ✅ Extracted {total_extracted:,} distinct artist-track pairs "
            f"from {len(chart_tables)} chart table(s)."
        )
        if total_extracted == 0:
            logger.warning("   ⚠️  No valid records found in source database.")
    except sqlite3.Error as e:
        logger.error(f"   ❌ Data extraction error: {e}")
        return 1, []

    return 0, all_rows
