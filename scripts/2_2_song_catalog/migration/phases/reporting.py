"""
Migration Reporting Phase
============================================================================
Phase 8: verifies catalog integrity and reports final statistics.

Features
--------
- Compares the expected row count against the final catalog count.
- Logs growth percentage, latest id, database size and recent entries.
- Prints the completion banner with repaired and inserted counts.

Dependencies
------------
- Internal: `...config` (logger), `...storage.catalog`
  (`get_catalog_statistics`).
- External: pathlib, sqlite3 (stdlib).
- Downstream: `migration.orchestrator`.

Requirements
------------
- Python 3.7+.

Notes
-----
- Reporting is read-only; any remaining cleanup happens in the orchestrator.
- Recent entries are ordered by descending `id` and limited to five.

Author: Alfonso Droguett
Repository: https://github.com/adroguetth/youtube-music-charts-intelligence
Email: adroguett.consultor@gmail.com
"""

import sqlite3
from pathlib import Path

from ...config import logger
from ...storage.catalog import get_catalog_statistics


# ============================================================================
# PHASE 8: VERIFICATION AND STATISTICS
# ============================================================================
def report_catalog_statistics(
    target_conn: sqlite3.Connection,
    target_path: Path,
    initial_count: int,
    inserted_count: int,
) -> None:
    """Verify the final count and log catalog statistics and recent entries."""
    logger.info("\n8. 📊 VERIFICATION AND STATISTICS...")

    target_cursor = target_conn.cursor()
    final_count, final_max_id = get_catalog_statistics(target_conn)
    expected_final = initial_count + inserted_count

    if final_count == expected_final:
        logger.info(f"   ✅ Integrity check passed: {final_count:,} total records")
    else:
        logger.warning(
            f"   ⚠️  Count mismatch: Expected {expected_final:,}, "
            f"Found {final_count:,}"
        )

    if initial_count > 0:
        growth_pct = ((final_count - initial_count) / initial_count) * 100
        logger.info(f"   📈 Catalog growth: +{growth_pct:.2f}%")

    logger.info(f"   🔑 Latest ID: {final_max_id}")
    logger.info(f"   💾 Database location: {target_path}")
    logger.info(f"   📀 Database size: {target_path.stat().st_size / 1024:.1f} KB")

    logger.info("\n   📋 Sample of recent catalog entries:")
    target_cursor.execute(
        """
        SELECT id, artist_names, track_name, artist_country, genre,
               macro_genre, genre_scene, resolution_version, artists_found
        FROM artist_track
        ORDER BY id DESC
        LIMIT 5
        """
    )
    for entry in target_cursor.fetchall():
        (
            entry_id,
            artist,
            track,
            country,
            genre,
            macro_genre,
            genre_scene,
            version,
            found,
        ) = entry
        artist_display = artist[:30] + "..." if len(artist) > 30 else artist
        track_display = track[:30] + "..." if len(track) > 30 else track
        logger.info(f"      [{entry_id:4d}] {artist_display} — {track_display}")
        logger.info(
            f"            🌍 {country} | 🎵 {genre} → {macro_genre} | "
            f"🎬 {genre_scene} | 📌 {version} | 👥 {found}"
        )


def print_completion_summary(
    repaired_count: int, inserted_count: int
) -> None:
    """Print the final completion banner."""
    print("\n" + "=" * 70)
    print(
        f"✅ CATALOG UPDATE COMPLETE: "
        f"Repaired {repaired_count:,} records, "
        f"Inserted {inserted_count:,} new songs"
    )
    print("=" * 70)
