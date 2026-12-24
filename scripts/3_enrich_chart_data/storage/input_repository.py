"""
Input Repository - Chart Database Reader
============================================================================
Reads every chart table from a weekly chart SQLite database.

Features
--------
- Discovers source chart tables via `storage.naming`.
- Validates required chart columns before reading.
- Deduplicates rows within each table by `Rank` (keeps first rowid).
- Closes cursors and connections even when reads or validation fail.
- Returns rows sorted by numeric rank per source table.

Dependencies
------------
- Internal: `config`, `storage.schema`, `storage.naming`, `storage.utils`.
- External: `contextlib`, `sqlite3`, `pathlib`, `typing` (stdlib).
- Downstream: `pipeline.phases.load_charts`.

Requirements
------------
- Python 3.10+

Notes
-----
- Deduplication is intentionally intra-table only; the same song may appear
  in multiple charts and each chart is enriched independently.
- Required columns come from `CHART_REQUIRED_COLUMNS`; extra columns are
  preserved in the returned raw row dicts.

Author: Alfonso Droguett
Repository: https://github.com/adroguetth/youtube-music-charts-intelligence
Email: adroguett.consultor@gmail.com
"""

import sqlite3
from contextlib import closing
from pathlib import Path
from typing import Dict, List

from ..config import logger
from .schema import CHART_REQUIRED_COLUMNS
from .naming import get_chart_tables, chart_table_to_enriched_table
from .utils import quote_identifier, rank_sort_key


# ============================================================================
# INTERNAL HELPERS
# ============================================================================
def _table_columns(cursor: sqlite3.Cursor, table_name: str) -> set:
    """Return the set of column names for a SQLite table."""
    cursor.execute(f"PRAGMA table_info({quote_identifier(table_name)})")
    return {row[1] for row in cursor.fetchall()}


# ============================================================================
# REPOSITORY
# ============================================================================
class ChartInputRepository:
    """
    Repository for reading chart songs from the weekly database.

    Groups songs by source table (`chart_data_global`, `chart_data_us`, etc.)
    and deduplicates within each table by `Rank`. Cross-table deduplication is
    handled downstream by the metadata cache keyed by video ID.
    """

    # ========================================================================
    # LIFECYCLE
    # ========================================================================
    def __init__(self, db_path: Path):
        self.db_path = db_path
        self._conn = None

    def __enter__(self):
        conn = sqlite3.connect(self.db_path)
        try:
            conn.row_factory = sqlite3.Row
        except Exception:
            conn.close()
            raise
        self._conn = conn
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        conn, self._conn = self._conn, None
        if conn:
            conn.close()

    # ========================================================================
    # READ OPERATIONS
    # ========================================================================
    def load_all(self) -> Dict[str, List[dict]]:
        """
        Load all chart songs grouped by source table.

        Returns
        -------
        Dict[str, List[dict]]
            Mapping of chart table name to raw song dictionaries sorted by
            rank ascending.
        """
        if not self._conn:
            raise RuntimeError("Repository not opened. Use 'with' statement.")

        with closing(self._conn.cursor()) as cursor:
            table_names = get_chart_tables(cursor)

            if not table_names:
                raise Exception(f"No chart_data tables found in {self.db_path}")

            logger.info(
                f"   📊 Found {len(table_names)} chart table(s): {', '.join(table_names)}"
            )

            songs_by_table = {}

            for table_name in table_names:
                missing = CHART_REQUIRED_COLUMNS - _table_columns(cursor, table_name)
                if missing:
                    raise Exception(f"Missing columns in {table_name}: {missing}")

                quoted = quote_identifier(table_name)

                # Keep the first rowid for each Rank to enforce one row per rank.
                cursor.execute(f"""
                    SELECT * FROM {quoted}
                    WHERE rowid IN (
                        SELECT MIN(rowid) FROM {quoted} GROUP BY "Rank"
                    )
                    ORDER BY "Rank"
                """)

                rows = [dict(row) for row in cursor.fetchall()]
                rows.sort(key=rank_sort_key)

                songs_by_table[table_name] = rows
                logger.info(f"      📋 {table_name}: {len(rows)} songs")

        total = sum(len(s) for s in songs_by_table.values())
        logger.info(f"   ✅ Loaded {total} songs from {len(table_names)} table(s)")

        return songs_by_table

    # ========================================================================
    # TABLE MAPPING
    # ========================================================================
    def get_output_table_names(self, chart_tables: List[str]) -> Dict[str, str]:
        """
        Map source chart tables to enriched output table names.

        Returns
        -------
        Dict[str, str]
            Mapping of `chart_table_name` to `enriched_songs_<suffix>`.
        """
        return {
            chart: chart_table_to_enriched_table(chart)
            for chart in chart_tables
        }
