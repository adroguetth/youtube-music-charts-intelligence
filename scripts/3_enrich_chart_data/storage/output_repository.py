"""
Output Repository - Enriched Database Writer
============================================================================
Creates per-source enriched tables and writes enriched song rows.

Features
--------
- Writes to a temporary database and promotes it atomically on close.
- Creates one `enriched_songs_<suffix>` table per source chart table.
- Idempotent table creation via DROP TABLE IF EXISTS followed by CREATE TABLE.
- Removes stale `enriched_songs_*` tables not present in the current run.
- Single-row and batch inserts using the shared insert column order.
- Summary statistics restricted to tables created by the current run.
- Cursors, connections, and temp files are cleaned up on failures.

Dependencies
------------
- Internal: `config`, `storage.schema`, `storage.naming`.
- External: `contextlib`, `sqlite3`, `os`, `tempfile`, `pathlib`, `typing` (stdlib).
- Downstream: `pipeline.phases.prepare_output`, `pipeline.phases.enrich`,
  `pipeline.phases.summarize`.

Requirements
------------
- Python 3.10+

Notes
-----
- Index creation runs immediately after each table is created.
- A failed run aborts the temporary database and preserves any previous
  `<chart_db_stem>_enriched.db` untouched.
- `close()` commits and atomically replaces the output database; `abort()`
  discards all pending writes.

Author: Alfonso Droguett
Repository: https://github.com/adroguetth/youtube-music-charts-intelligence
Email: adroguett.consultor@gmail.com
"""

import os
import sqlite3
import tempfile
from contextlib import closing
from pathlib import Path
from typing import Dict, List

from ..config import logger, OUTPUT_DIR
from .schema import (
    ENRICHED_INSERT_COLUMNS,
    build_create_table_sql,
    build_create_indexes_sql,
    build_drop_table_sql,
)
from .naming import (
    chart_table_to_enriched_table,
    is_enriched_table,
    quote_ident,
)
from .summary import fetch_summary_stats


# ============================================================================
# REPOSITORY
# ============================================================================
class OutputRepository:
    """
    Manages the enriched output database and its per-source tables.

    Creates one table per source chart table (`enriched_songs_<suffix>`) and
    provides insert and summary helpers.
    """

    def __init__(self, output_dir: Path = OUTPUT_DIR):
        self.output_dir = output_dir
        self.output_dir.mkdir(parents=True, exist_ok=True)
        self._conn: sqlite3.Connection | None = None
        self._output_path: Path | None = None
        self._temp_path: Path | None = None
        self._tables_created: Dict[str, str] = {}  # chart_table -> enriched_table

    # ========================================================================
    # LIFECYCLE
    # ========================================================================
    def open(self, chart_db_stem: str) -> Path:
        """Open a temporary output database for a given chart week."""
        self._output_path = self.output_dir / f"{chart_db_stem}_enriched.db"
        fd, temp_name = tempfile.mkstemp(
            prefix=f".{chart_db_stem}_enriched.",
            suffix=".tmp",
            dir=self.output_dir,
        )
        os.close(fd)
        self._temp_path = Path(temp_name)
        try:
            self._conn = sqlite3.connect(self._temp_path)
        except Exception:
            self._output_path = None
            self._discard_temp()
            raise
        logger.info(f"   ✅ Output database: {self._output_path}")
        return self._output_path

    def open_existing(self, chart_db_stem: str) -> Path:
        """Open an existing output database directly, without writing."""
        self._output_path = self.output_dir / f"{chart_db_stem}_enriched.db"
        self._temp_path = None
        self._conn = sqlite3.connect(self._output_path)
        logger.info(f"   ✅ Output database: {self._output_path}")
        return self._output_path

    def _discard_temp(self):
        """Remove any temporary database file left by this repository."""
        if self._temp_path is not None:
            try:
                self._temp_path.unlink()
            except FileNotFoundError:
                pass
            self._temp_path = None

    def close(self):
        """Commit pending writes, atomically publish, and close."""
        if not self._conn:
            return
        conn = self._conn
        try:
            conn.commit()
            conn.close()
        except Exception:
            try:
                conn.close()
            finally:
                self._conn = None
                self._discard_temp()
            raise
        self._conn = None
        if self._temp_path is not None and self._output_path is not None:
            try:
                os.replace(self._temp_path, self._output_path)
            except Exception:
                self._discard_temp()
                raise
            self._temp_path = None

    def abort(self):
        """Roll back pending writes, close, and discard the temporary file."""
        conn, self._conn = self._conn, None
        try:
            if conn:
                try:
                    conn.rollback()
                except Exception:
                    pass
                conn.close()
        finally:
            self._discard_temp()

    def __enter__(self):
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        if exc_type is None:
            self.close()
        else:
            self.abort()

    # ========================================================================
    # TABLE CREATION
    # ========================================================================
    def create_table(self, chart_table: str) -> str:
        """
        Create the enriched output table for a source chart table.

        Returns
        -------
        str
            Name of the created enriched table.
        """
        if not self._conn:
            raise RuntimeError("Repository not opened. Call open() first.")

        enriched_table = chart_table_to_enriched_table(chart_table)
        with closing(self._conn.cursor()) as cursor:
            # Idempotent: drop and recreate the enriched table.
            cursor.execute(build_drop_table_sql(enriched_table))
            cursor.execute(build_create_table_sql(enriched_table))

            for idx_sql in build_create_indexes_sql(enriched_table):
                cursor.execute(idx_sql)

        self._conn.commit()
        self._tables_created[chart_table] = enriched_table
        logger.info(f"   📋 Created table: {enriched_table}")

        return enriched_table

    def _drop_stale_enriched_tables(self, expected: set[str]):
        """Drop enriched tables that are not part of the current run."""
        with closing(self._conn.cursor()) as cursor:
            cursor.execute("SELECT name FROM sqlite_master WHERE type='table'")
            stale = [
                row[0] for row in cursor.fetchall()
                if is_enriched_table(row[0]) and row[0] not in expected
            ]
            for table in stale:
                cursor.execute(build_drop_table_sql(table))
                self._tables_created = {
                    chart: enriched
                    for chart, enriched in self._tables_created.items()
                    if enriched != table
                }
                logger.info(f"   🧹 Removed stale table: {table}")
        if stale:
            self._conn.commit()

    def create_all_tables(self, chart_tables: List[str]) -> Dict[str, str]:
        """Create enriched output tables and remove stale ones from prior runs."""
        expected = {chart_table_to_enriched_table(chart) for chart in chart_tables}
        self._drop_stale_enriched_tables(expected)
        for chart in chart_tables:
            self.create_table(chart)
        return self._tables_created.copy()

    def get_enriched_table(self, chart_table: str) -> str:
        """Return the enriched table name mapped to a source chart table."""
        return self._tables_created.get(chart_table) or chart_table_to_enriched_table(chart_table)

    # ========================================================================
    # ROW INSERTION
    # ========================================================================
    def insert_row(self, enriched_table: str, row: dict):
        """Insert one enriched row into the specified output table."""
        if not self._conn:
            raise RuntimeError("Repository not opened. Call open() first.")

        placeholders = ", ".join(["?"] * len(ENRICHED_INSERT_COLUMNS))
        cols_sql = ", ".join(quote_ident(col) for col in ENRICHED_INSERT_COLUMNS)
        with closing(self._conn.cursor()) as cursor:
            cursor.execute(
                f"INSERT INTO {quote_ident(enriched_table)} ({cols_sql}) VALUES ({placeholders})",
                tuple(row[col] for col in ENRICHED_INSERT_COLUMNS),
            )

    def insert_batch(self, enriched_table: str, rows: List[dict]):
        """Insert multiple rows in a single transaction and commit."""
        if not self._conn:
            raise RuntimeError("Repository not opened. Call open() first.")

        placeholders = ", ".join(["?"] * len(ENRICHED_INSERT_COLUMNS))
        cols_sql = ", ".join(quote_ident(col) for col in ENRICHED_INSERT_COLUMNS)

        data = [tuple(row[col] for col in ENRICHED_INSERT_COLUMNS) for row in rows]
        with closing(self._conn.cursor()) as cursor:
            cursor.executemany(
                f"INSERT INTO {quote_ident(enriched_table)} ({cols_sql}) VALUES ({placeholders})",
                data,
            )
        self._conn.commit()

    # ========================================================================
    # SUMMARY STATISTICS
    # ========================================================================
    def get_summary_stats(self, allowed_tables=None) -> dict:
        """Aggregate statistics across current-run enriched output tables."""
        if not self._conn:
            raise RuntimeError("Repository not opened. Call open() first.")
        if allowed_tables is not None:
            allowed = set(allowed_tables)
        else:
            allowed = set(self._tables_created.values()) or None
        return fetch_summary_stats(self._conn, allowed_tables=allowed)
