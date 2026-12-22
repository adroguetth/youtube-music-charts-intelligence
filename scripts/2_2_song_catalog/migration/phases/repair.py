"""
Migration Repair Phase
============================================================================
Phase 5: repairs historical rows with incomplete or outdated resolution data.

Features
--------
- Selects rows with missing/`Unknown` country, genre, macro-genre or scene,
  or with a `resolution_version` different from the current version.
- Excludes rows whose natural key (`artist_names`, `track_name`) is `NULL`.
- Re-resolves each row from the artist lookup and updates all four fields,
  the version and `artists_found`.
- Counts a row as repaired only when the `UPDATE` changes it (`rowcount > 0`).
- Isolates per-row errors so one bad row does not abort the phase.
- Rolls back and reports a failed commit.

Dependencies
------------
- Internal: `...config` (logger), `...genres.resolution`
  (`RESOLUTION_VERSION`), `...resolver` (`_known_country`,
  `get_artist_info`, `resolve_country_and_genre`).
- External: sqlite3, typing (stdlib).
- Downstream: `migration.orchestrator`.

Requirements
------------
- Python 3.7+.

Notes
-----
- Returns `(status, repaired_count)`: `status` is `1` when a fatal query or
  commit error requires the orchestrator to close connections and exit, and
  `0` otherwise.
- Rows with a `NULL` natural key are not selected for repair. Rows that
  disappear or no longer match between the `SELECT` and `UPDATE` are counted
  as skipped, not repaired.
- Progress is logged every 25% of the batch.

Author: Alfonso Droguett
Repository: https://github.com/adroguetth/youtube-music-charts-intelligence
Email: adroguett.consultor@gmail.com
"""

import sqlite3
from typing import Dict, Tuple

from ...config import logger
from ...genres.resolution import RESOLUTION_VERSION
from ...resolver import (
    _known_country,
    get_artist_info,
    resolve_country_and_genre,
)
from ...storage.models import ArtistMetadata


# ============================================================================
# PHASE 5: REPAIR HISTORICAL RECORDS
# ============================================================================
def repair_incomplete_records(
    target_conn: sqlite3.Connection,
    artist_lookup: Dict[str, ArtistMetadata],
) -> Tuple[int, int]:
    """Repair incomplete catalog rows and return `(status, repaired_count)`."""
    target_cursor = target_conn.cursor()

    incomplete_query = """
        SELECT artist_names, track_name
        FROM artist_track
        WHERE (
               artist_country IS NULL
            OR artist_country = ''
            OR artist_country = 'Unknown'
            OR genre IS NULL
            OR genre = ''
            OR genre = 'Unknown'
            OR macro_genre IS NULL
            OR macro_genre = ''
            OR macro_genre = 'Unknown'
            OR genre_scene IS NULL
            OR genre_scene = ''
            OR genre_scene = 'Unknown'
            OR resolution_version IS NULL
            OR resolution_version != ?
        )
          AND artist_names IS NOT NULL
          AND track_name IS NOT NULL
    """
    try:
        target_cursor.execute(incomplete_query, (RESOLUTION_VERSION,))
        incomplete_rows = target_cursor.fetchall()
    except sqlite3.Error as e:
        logger.error(f"   ❌ Could not query incomplete records: {e}")
        return 1, 0
    total_incomplete = len(incomplete_rows)
    logger.info(f"   📋 Found {total_incomplete:,} records with incomplete data.")

    update_stmt = """
        UPDATE artist_track
        SET artist_country = ?, genre = ?, macro_genre = ?, genre_scene = ?,
            resolution_version = ?, artists_found = ?
        WHERE artist_names = ? AND track_name = ?
    """
    repaired_count = 0
    skipped_count = 0
    error_repair_count = 0

    if total_incomplete > 0:
        progress_interval = max(1, total_incomplete // 4)
        for idx, (artist_names, track_name) in enumerate(incomplete_rows, 1):
            try:
                artists_info = get_artist_info(artist_names, artist_lookup)
                resolution = resolve_country_and_genre(artists_info)
                matched = sum(
                    1
                    for a in artists_info
                    if _known_country(a.get("country"))
                )
                total_arts = len(artists_info) if artists_info else 1
                artists_found_str = f"{matched}/{total_arts}"

                target_cursor.execute(
                    update_stmt,
                    (
                        resolution.country,
                        resolution.genre,
                        resolution.macro_genre,
                        resolution.genre_scene,
                        RESOLUTION_VERSION,
                        artists_found_str,
                        artist_names,
                        track_name,
                    ),
                )
                if target_cursor.rowcount > 0:
                    repaired_count += 1
                else:
                    skipped_count += 1
            except Exception as e:
                error_repair_count += 1
                if error_repair_count <= 5:
                    logger.warning(
                        f"   ⚠️  Error repairing: {artist_names[:30]}... - "
                        f"{track_name[:30]}... : {e}"
                    )

            if idx % progress_interval == 0 or idx == total_incomplete:
                pct = (idx / total_incomplete) * 100
                logger.info(
                    f"   📈 Repair progress: {idx:,}/{total_incomplete:,} "
                    f"({pct:.1f}%) - Repaired: {repaired_count:,}"
                    f", Skipped: {skipped_count:,}"
                )

        try:
            target_conn.commit()
        except sqlite3.Error as e:
            logger.error(f"   ❌ Commit failed after repair phase: {e}")
            try:
                target_conn.rollback()
            except sqlite3.Error:
                pass
            return 1, repaired_count
        logger.info("\n   ✅ Phase 5 completed:")
        logger.info(f"      🔧 Records repaired: {repaired_count:,}")
        if skipped_count > 0:
            logger.warning(
                f"      ⚠️  Rows skipped (missing or changed): "
                f"{skipped_count:,}"
            )
        if error_repair_count > 0:
            logger.warning(f"      ⚠️  Repair errors: {error_repair_count}")
    else:
        logger.info("   ✅ No incomplete records found. Skipping repair phase.")

    return 0, repaired_count
