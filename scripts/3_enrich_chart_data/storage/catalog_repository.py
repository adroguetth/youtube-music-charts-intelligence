"""
Catalog Repository - Song Catalog Lookup
============================================================================
Loads the Script 2.2 `artist_track` catalog into an in-memory lookup dict.

Features
--------
- Missing-catalog tolerance with warning logs and empty lookup.
- Catalog table existence verification.
- O(1) resolution by `(artist_names, track_name)` key.
- Resolves country, genre, macro-genre, scene, and artists-found metadata.
- Coerces NULL/non-string catalog values instead of raising type errors.
- Guaranteed connection and cursor cleanup on success or error.
- Default-values fallback for songs absent from the catalog.

Dependencies
------------
- Internal: `config`, `storage.schema`.
- External: `contextlib`, `sqlite3`, `pathlib`, `typing` (stdlib).
- Downstream: `pipeline.phases.load_catalog`, `pipeline.phases.enrich`.

Requirements
------------
- Python 3.10+

Notes
-----
- The catalog is read-only during enrichment; no writes are performed here.
- Resolution defaults to
  `(None, "Unknown", "Unknown", "Pop", "Unknown", "0/0")` when a song is not
  found so enrichment can continue with explicit missing-data markers.
- Rows with NULL `artist_names` or `track_name` are skipped; NULL IDs and
  missing country/genre/macro/scene/found values are normalized to defaults.
- Legacy catalogs without `genre` or `genre_scene` columns are still readable
  and receive safe defaults for the missing fields.

Author: Alfonso Droguett
Repository: https://github.com/adroguetth/youtube-music-charts-intelligence
Email: adroguett.consultor@gmail.com
"""

import sqlite3
from contextlib import closing
from pathlib import Path
from typing import Dict, Tuple, Optional

from ..config import SONG_CATALOG_DB_PATH, logger
from .schema import CATALOG_TABLE


# Type alias: key -> (id, country, genre, macro_genre, genre_scene, artists_found).
CatalogLookup = Dict[
    Tuple[str, str],
    Tuple[Optional[int], str, str, str, str, str],
]


# ============================================================================
# VALUE COERCION
# ============================================================================
def _as_text(value, default: str = "") -> str:
    """Coerce a possibly NULL or non-string SQLite value to text."""
    if value is None:
        return default
    text = value if isinstance(value, str) else str(value)
    return text if text != "" else default


def _as_int_or_none(value) -> Optional[int]:
    """Coerce a SQLite ID to int, returning None for NULL or invalid values."""
    if value is None or isinstance(value, bool):
        return None
    if isinstance(value, int):
        return value
    try:
        return int(value)
    except (TypeError, ValueError):
        return None


# ============================================================================
# REPOSITORY
# ============================================================================
class CatalogRepository:
    """
    Loads and resolves rows from the song catalog database.

    The catalog maps `(artist_names, track_name)` to
    `(id, artist_country, genre, macro_genre, genre_scene, artists_found)`.
    If the catalog file is missing or unreadable, loading returns an empty
    lookup and the pipeline continues with defaults.
    """

    def __init__(self, catalog_path: Path = SONG_CATALOG_DB_PATH):
        self.catalog_path = catalog_path

    # ========================================================================
    # LOAD OPERATIONS
    # ========================================================================
    def load(self) -> CatalogLookup:
        """
        Load the entire `artist_track` table into memory.

        Returns
        -------
        CatalogLookup
            Mapping of `(artist_names, track_name)` to
            `(id, artist_country, macro_genre, artists_found)`.
        """
        lookup: CatalogLookup = {}

        if not self.catalog_path.exists():
            logger.warning(f"⚠️  Song catalog not found at {self.catalog_path}.")
            logger.warning("   Please run 2_2.build_song_catalog first to create the catalog.")
            logger.warning("   Continuing with id = NULL and empty country/genre for all records.")
            return lookup

        logger.info(f"📀 Loading song catalog for ID mapping from: {self.catalog_path}")

        try:
            with closing(sqlite3.connect(self.catalog_path)) as conn:
                with closing(conn.cursor()) as cursor:
                    cursor.execute(
                        "SELECT name FROM sqlite_master WHERE type='table' AND name=?",
                        (CATALOG_TABLE,),
                    )
                    if not cursor.fetchone():
                        logger.error(f"   ❌ Table '{CATALOG_TABLE}' not found in catalog database.")
                        logger.error("      Please ensure 2_2.build_song_catalog has been run successfully.")
                        return lookup

                    cursor.execute("PRAGMA table_info(artist_track)")
                    available = {row[1] for row in cursor.fetchall()}
                    genre_expr = "genre" if "genre" in available else "NULL"
                    scene_expr = (
                        "genre_scene" if "genre_scene" in available else "NULL"
                    )
                    cursor.execute(f"""
                        SELECT artist_names, track_name, id, artist_country,
                               {genre_expr}, macro_genre, {scene_expr}, artists_found
                        FROM artist_track
                    """)
                    rows = cursor.fetchall()

            skipped = 0
            for (
                artist_names,
                track_name,
                song_id,
                country,
                genre,
                macro_genre,
                genre_scene,
                found,
            ) in rows:
                if artist_names is None or track_name is None:
                    skipped += 1
                    continue
                key = (_as_text(artist_names), _as_text(track_name))
                lookup[key] = (
                    _as_int_or_none(song_id),
                    _as_text(country, "Unknown"),
                    _as_text(genre, "Unknown"),
                    _as_text(macro_genre, "Pop"),
                    _as_text(genre_scene, "Unknown"),
                    _as_text(found, "0/0"),
                )

            logger.info(f"   ✅ Loaded {len(lookup)} songs from catalog.")
            if skipped:
                logger.warning(
                    f"   ⚠️ Skipped {skipped} row(s) with NULL artist/track key."
                )

            if rows:
                logger.info("   📋 Sample entries from catalog (first 5):")
                for i, row in enumerate(rows[:5], 1):
                    art, trk, sid, country, genre, macro, scene, found = row
                    art_text = _as_text(art)
                    trk_text = _as_text(trk)
                    art_short = art_text[:30] + "..." if len(art_text) > 30 else art_text
                    trk_short = trk_text[:30] + "..." if len(trk_text) > 30 else trk_text
                    sid_value = _as_int_or_none(sid)
                    sid_text = f"{sid_value:4d}" if sid_value is not None else "  --"
                    logger.info(f"      {i}. ID {sid_text} | {art_short} - {trk_short}")
                    country_text = _as_text(country, "Unknown")
                    genre_text = _as_text(genre, "Unknown")
                    macro_text = _as_text(macro, "Pop")
                    scene_text = _as_text(scene, "Unknown")
                    found_text = _as_text(found, "0/0")
                    logger.info(
                        f"         🌍 {country_text} | 🎵 {genre_text} / "
                        f"{macro_text} / {scene_text} | 👥 {found_text}"
                    )

            return lookup

        except (sqlite3.Error, TypeError, ValueError) as e:
            logger.error(f"   ❌ Error reading song catalog: {e}")
            return lookup

    # ========================================================================
    # RESOLUTION
    # ========================================================================
    def resolve(
        self,
        lookup: CatalogLookup,
        artist_names: str,
        track_name: str,
    ) -> Tuple[Optional[int], str, str, str]:
        """
        Resolve a catalog entry for a chart song.

        Returns
        -------
        Tuple[Optional[int], str, str, str, str, str]
            `(song_id, artist_country, genre, macro_genre, genre_scene,
            artists_found)` or
            `(None, "Unknown", "Unknown", "Pop", "Unknown", "0/0")` when the
            song is not found.
        """
        entry = lookup.get((_as_text(artist_names), _as_text(track_name)))
        if entry:
            song_id, country, genre, macro_genre, genre_scene, found = entry
            return (
                _as_int_or_none(song_id),
                _as_text(country, "Unknown"),
                _as_text(genre, "Unknown"),
                _as_text(macro_genre, "Pop"),
                _as_text(genre_scene, "Unknown"),
                _as_text(found, "0/0"),
            )
        return (None, "Unknown", "Unknown", "Pop", "Unknown", "0/0")
