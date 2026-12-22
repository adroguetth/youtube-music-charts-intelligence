"""
Migration Insert Phase
============================================================================
Phase 7: resolves and inserts unseen artist-track pairs into the catalog.

Features
--------
- Skips pairs already present in `artist_track`.
- Resolves country, genre, macro-genre and scene for new pairs.
- Stores the current `resolution_version` and `artists_found`.
- Uses `ON CONFLICT(artist_names, track_name) DO NOTHING`, so concurrent
  runs cannot insert duplicate rows even if their existence checks race.
- Isolates per-row errors so one bad pair does not abort the phase.
- Rolls back and reports a failed commit.

Dependencies
------------
- Internal: `...config` (logger), `...genres.resolution`
  (`RESOLUTION_VERSION`), `...resolver` (`_known_country`,
  `get_artist_info`, `resolve_country_and_genre`), `...storage.models`
  (`ArtistMetadata`).
- External: sqlite3, typing (stdlib).
- Downstream: `migration.orchestrator`.

Requirements
------------
- Python 3.7+.

Notes
-----
- Returns `(status, inserted_count, skipped_count, error_insert_count)`.
- `status` is `1` when the commit fails after rollback; the orchestrator
  closes connections and exits with code `1` in that case.
- The initial `SELECT` remains as an optimization; the unique index plus
  `ON CONFLICT DO NOTHING` is the actual duplicate guarantee.
- Progress is logged every 25% of the batch.

Author: Alfonso Droguett
Repository: https://github.com/adroguetth/youtube-music-charts-intelligence
Email: adroguett.consultor@gmail.com
"""

import sqlite3
from typing import Dict, List, Tuple

from ...config import logger
from ...genres.resolution import RESOLUTION_VERSION
from ...resolver import (
    _known_country,
    get_artist_info,
    resolve_country_and_genre,
)
from ...storage.models import ArtistMetadata


# ============================================================================
# PHASE 7: INSERT NEW SONGS
# ============================================================================
def insert_new_songs(
    target_conn: sqlite3.Connection,
    all_rows: List[Tuple[str, str]],
    artist_lookup: Dict[str, ArtistMetadata],
) -> Tuple[int, int, int, int]:
    """Insert unseen pairs and return `(status, inserted, skipped, errors)`."""
    target_cursor = target_conn.cursor()

    insert_statement = """
        INSERT INTO artist_track (
            artist_names, track_name, artist_country, genre, macro_genre,
            genre_scene, resolution_version, artists_found
        ) VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        ON CONFLICT(artist_names, track_name) DO NOTHING
    """
    check_exist_query = """
        SELECT 1 FROM artist_track
        WHERE artist_names = ? AND track_name = ?
        LIMIT 1
    """

    inserted_count = 0
    skipped_count = 0
    error_insert_count = 0
    total_extracted = len(all_rows)
    progress_interval = max(1, total_extracted // 4)

    for idx, (artist_names, track_name) in enumerate(all_rows, 1):
        try:
            target_cursor.execute(check_exist_query, (artist_names, track_name))
            exists = target_cursor.fetchone() is not None

            if not exists:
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
                    insert_statement,
                    (
                        artist_names,
                        track_name,
                        resolution.country,
                        resolution.genre,
                        resolution.macro_genre,
                        resolution.genre_scene,
                        RESOLUTION_VERSION,
                        artists_found_str,
                    ),
                )
                if target_cursor.rowcount > 0:
                    inserted_count += 1
                else:
                    skipped_count += 1
            else:
                skipped_count += 1
        except Exception as e:
            error_insert_count += 1
            if error_insert_count <= 5:
                logger.warning(
                    f"   ⚠️  Error inserting: {artist_names[:30]}... - "
                    f"{track_name[:30]}... : {e}"
                )

        if idx % progress_interval == 0 or idx == total_extracted:
            pct = (idx / total_extracted) * 100
            logger.info(
                f"   📈 Chart progress: {idx:,}/{total_extracted:,} ({pct:.1f}%) "
                f"- Inserted: {inserted_count:,}, Skipped: {skipped_count:,}"
            )

    try:
        target_conn.commit()
    except sqlite3.Error as e:
        logger.error(f"   ❌ Commit failed after insert phase: {e}")
        try:
            target_conn.rollback()
        except sqlite3.Error:
            pass
        return 1, inserted_count, skipped_count, error_insert_count
    logger.info("\n   ✅ Phase 7 completed:")
    logger.info(f"      🆕 New songs inserted: {inserted_count:,}")
    logger.info(f"      ⏭️  Already in catalog: {skipped_count:,}")
    if error_insert_count > 0:
        logger.warning(f"      ⚠️  Insert errors: {error_insert_count}")

    return 0, inserted_count, skipped_count, error_insert_count
