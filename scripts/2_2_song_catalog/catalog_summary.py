"""
Catalog Summary
============================================================================
Generates and prints a read-only summary of the song catalog statistics.

Features
--------
- Displays total unique songs and highest ID.
- Displays database file size.
- Displays the top 5 artists by number of unique songs.
- Displays the 5 most recent additions with resolved fields.
- Handles missing catalogs or tables without raising.

Dependencies
------------
- Internal: `.config` (paths, logger), `.storage.catalog`
  (`get_catalog_statistics`).
- External: sqlite3 (stdlib).
- Downstream: `__main__.py`, package root.

Requirements
------------
- Python 3.7+.

Notes
-----
- Reporting is read-only and idempotent; callers can run it at any time.
- Errors are logged as warnings so reporting never masks a migration result.

Author: Alfonso Droguett
Repository: https://github.com/adroguetth/youtube-music-charts-intelligence
Email: adroguett.consultor@gmail.com
"""

import sqlite3

from . import config
from .config import logger
from .storage.catalog import get_catalog_statistics


# ============================================================================
# SUMMARY REPORT
# ============================================================================
def list_catalog_summary() -> None:
    """
    Display summary statistics of the song catalog.

    Shows total unique songs, top artists, recent additions and file size.
    """
    target_path = config.TARGET_DIR / config.TARGET_DB_NAME

    if not target_path.exists():
        logger.info("   ℹ️  Song catalog does not exist yet")
        logger.info("   💡 Run with migration first to create catalog")
        return

    try:
        conn = sqlite3.connect(target_path)
        cursor = conn.cursor()

        cursor.execute(
            "SELECT name FROM sqlite_master WHERE type='table' AND name='artist_track'"
        )
        if not cursor.fetchone():
            logger.info("   ℹ️  artist_track table not found in catalog")
            conn.close()
            return

        total_records, latest_id = get_catalog_statistics(conn)

        cursor.execute("""
            SELECT id, artist_names, track_name, artist_country, genre,
                   macro_genre, genre_scene, resolution_version
            FROM artist_track
            ORDER BY id DESC
            LIMIT 5
        """)
        recent = cursor.fetchall()

        cursor.execute("""
            SELECT artist_names, COUNT(*) as song_count
            FROM artist_track
            GROUP BY artist_names
            ORDER BY song_count DESC
            LIMIT 5
        """)
        top_artists = cursor.fetchall()

        conn.close()

        logger.info(f"\n📀 SONG CATALOG SUMMARY:")
        logger.info(f"   📊 Total unique songs: {total_records:,}")
        logger.info(f"   🔑 Highest ID: {latest_id}")
        logger.info(f"   💾 File size: {target_path.stat().st_size / 1024:.1f} KB")

        if top_artists:
            logger.info(f"\n   🏆 Top artists by unique songs:")
            for artist, count in top_artists:
                artist_display = artist[:50] + "..." if len(artist) > 50 else artist
                logger.info(f"      • {artist_display}: {count} songs")

        if recent:
            logger.info(f"\n   🆕 Most recent additions:")
            for (
                entry_id,
                artist,
                track,
                country,
                genre,
                macro_genre,
                genre_scene,
                version,
            ) in recent:
                artist_display = artist[:40] + "..." if len(artist) > 40 else artist
                track_display = track[:40] + "..." if len(track) > 40 else track
                logger.info(f"      [{entry_id:4d}] {artist_display} — {track_display}")
                logger.info(
                    f"            🌍 {country} | 🎵 {genre} → {macro_genre} | "
                    f"🎬 {genre_scene} | 📌 {version}"
                )

    except sqlite3.Error as e:
        logger.warning(f"   ⚠️  Error reading catalog: {e}")
