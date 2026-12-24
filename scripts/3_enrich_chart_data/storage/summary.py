"""
Storage Summary - Enriched Output Aggregations
============================================================================
Computes aggregate statistics across enriched output tables.

Features
--------
- Discovers `enriched_songs_*` tables from an open SQLite connection.
- Optionally restricts aggregation to the tables created by the current run.
- Counts totals, metadata errors, catalog matches, countries, and genres.
- Closes its cursor on success or query failure.
- Returns per-table row counts for the final summary report.

Dependencies
------------
- Internal: `storage.naming`.
- External: `contextlib`, `sqlite3`, `typing` (stdlib).
- Downstream: `storage.output_repository`.

Requirements
------------
- Python 3.10+

Notes
-----
- Callers must pass a sanitized set of table names when available so stale
  tables left from earlier runs cannot contaminate totals.
- Only table names matching `is_enriched_table()` are queried.

Author: Alfonso Droguett
Repository: https://github.com/adroguetth/youtube-music-charts-intelligence
Email: adroguett.consultor@gmail.com
"""

import sqlite3
from contextlib import closing
from typing import Optional, Set

from .naming import is_enriched_table, quote_ident


# ============================================================================
# SUMMARY AGGREGATION
# ============================================================================
def fetch_summary_stats(
    conn: sqlite3.Connection,
    allowed_tables: Optional[Set[str]] = None,
) -> dict:
    """Aggregate statistics across the selected enriched output tables."""
    with closing(conn.cursor()) as cursor:
        cursor.execute(
            "SELECT name FROM sqlite_master WHERE type='table' AND name LIKE 'enriched_songs_%'"
        )
        enriched_tables = [
            row[0]
            for row in cursor.fetchall()
            if is_enriched_table(row[0])
            and (allowed_tables is None or row[0] in allowed_tables)
        ]

        total = 0
        multi_country = 0
        unknown_count = 0
        error_count = 0
        songs_with_id = 0
        all_countries = set()
        all_genres = set()
        per_table = {}

        for table in enriched_tables:
            quoted_table = quote_ident(table)
            cursor.execute(f"SELECT COUNT(*) FROM {quoted_table}")
            cnt = cursor.fetchone()[0]
            per_table[table] = cnt
            total += cnt

            cursor.execute(
                f"SELECT COUNT(*) FROM {quoted_table} WHERE artist_country = 'Multi-country'"
            )
            multi_country += cursor.fetchone()[0]

            cursor.execute(
                f"SELECT COUNT(*) FROM {quoted_table} WHERE artist_country = 'Unknown'"
            )
            unknown_count += cursor.fetchone()[0]

            cursor.execute(f"SELECT COUNT(*) FROM {quoted_table} WHERE error != ''")
            error_count += cursor.fetchone()[0]

            cursor.execute(f"SELECT COUNT(*) FROM {quoted_table} WHERE id IS NOT NULL")
            songs_with_id += cursor.fetchone()[0]

            cursor.execute(
                f"SELECT DISTINCT artist_country FROM {quoted_table} "
                "WHERE artist_country NOT IN ('Unknown', 'Multi-country')"
            )
            all_countries.update(row[0] for row in cursor.fetchall())

            cursor.execute(
                f"SELECT DISTINCT macro_genre FROM {quoted_table} "
                "WHERE macro_genre != 'Multi-genre' AND macro_genre IS NOT NULL"
            )
            all_genres.update(row[0] for row in cursor.fetchall())

    return {
        "total": total,
        "multi_country": multi_country,
        "unknown_count": unknown_count,
        "error_count": error_count,
        "songs_with_id": songs_with_id,
        "unique_countries": len(all_countries),
        "unique_genres": len(all_genres),
        "per_table": per_table,
    }

__all__ = ["fetch_summary_stats"]
