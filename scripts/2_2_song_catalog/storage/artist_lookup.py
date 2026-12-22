"""
Artist Lookup
============================================================================
Loads Script 2.1 artist metadata into an in-memory lookup table.

Features
--------
- Reads `name`, `name_key`, `country`, `genre`, `macro_genre` and `source`
  from the Script 2.1 database.
- Derives keys with `artist_key()` when `name_key` is absent or empty.
- Normalizes country whitespace and maps blank or `Unknown` values to
  `None`.
- Resolves `name_key` collisions deterministically by keeping the most
  complete row and the first row on ties.

Dependencies
------------
- Internal: `..config` (`ARTIST_DB_PATH`, logger), `..utils.artist_key`
  (`artist_key`), `.models` (`ArtistMetadata`).
- External: sqlite3, sys, typing (stdlib).
- Downstream: `migration.orchestrator`, `storage.__init__`,
  `utils.db_utils`.

Requirements
------------
- Python 3.7+.
- Artist database at `ARTIST_DB_PATH`.

Notes
-----
- A missing database exits the process with status 1, since resolution
  cannot proceed without artist metadata.
- Rows are scanned in `rowid` order so tie-breaking is stable.
- Older databases may lack `genre`, `source` or `name_key`; missing columns
  are selected as `NULL`.

Author: Alfonso Droguett
Repository: https://github.com/adroguetth/youtube-music-charts-intelligence
Email: adroguett.consultor@gmail.com
"""

import sqlite3
import sys
from typing import Dict, Optional, Tuple

from .. import config
from ..config import logger
from ..utils.artist_key import artist_key
from .models import ArtistMetadata


# ============================================================================
# METADATA HELPERS
# ============================================================================
def _normalize_country(value: Optional[str]) -> Optional[str]:
    """Collapse whitespace and turn blanks or the Unknown placeholder to None."""
    if value is None:
        return None
    text = " ".join(str(value).split())
    if not text or text.lower() == "unknown":
        return None
    return text


def _is_usable_metadata(value: Optional[str]) -> int:
    """Return 1 when a metadata value carries real information, else 0."""
    if value is None:
        return 0
    text = str(value).strip()
    if not text or text.lower() == "unknown":
        return 0
    return 1


def _metadata_score(
    country: Optional[str],
    genre: Optional[str],
    macro_genre: Optional[str],
) -> int:
    """Score a lookup record by how complete its resolution is (0 to 3)."""
    return (
        _is_usable_metadata(country)
        + _is_usable_metadata(genre)
        + _is_usable_metadata(macro_genre)
    )


# ============================================================================
# LOOKUP LOADING
# ============================================================================
def load_artist_lookup() -> Dict[str, ArtistMetadata]:
    """
    Load all artist records from the Script 2.1 database into memory.

    Returns
    -------
    dict
        Mapping of `{identity_key: ArtistMetadata(country, genre,
        macro_genre, source)}`.

    Raises
    ------
    SystemExit
        If the artist database file does not exist or cannot be read.
    """
    artist_db_path = config.ARTIST_DB_PATH
    if not artist_db_path.exists():
        logger.error(f"   ❌ Artist database not found at: {artist_db_path}")
        logger.error("      Please ensure Script 2.1 has run successfully.")
        sys.exit(1)

    logger.info("   🌍 Loading artist metadata database from local path...")

    try:
        conn = sqlite3.connect(artist_db_path)
        cursor = conn.cursor()
        cursor.execute("PRAGMA table_info(artist)")
        columns = {row[1] for row in cursor.fetchall()}
        select_parts = [
            "name",
            "country",
            "macro_genre",
            "genre" if "genre" in columns else "NULL",
            "source" if "source" in columns else "NULL",
            "name_key" if "name_key" in columns else "NULL",
        ]
        cursor.execute(
            f"SELECT {', '.join(select_parts)} FROM artist ORDER BY rowid"
        )
        rows = cursor.fetchall()
        conn.close()
    except sqlite3.Error as e:
        logger.error(f"   ❌ Error reading artist database: {e}")
        sys.exit(1)

    artist_lookup: Dict[str, ArtistMetadata] = {}
    collisions = 0
    replaced = 0
    for row in rows:
        raw_name, country, macro_genre, genre, source, stored_key = row
        country = _normalize_country(country)
        key = artist_key(stored_key) if stored_key else artist_key(raw_name)
        record = ArtistMetadata(country, genre, macro_genre, source)
        existing = artist_lookup.get(key)
        if existing is not None:
            collisions += 1
            if _metadata_score(
                country, genre, macro_genre
            ) <= _metadata_score(
                existing.country, existing.genre, existing.macro_genre
            ):
                continue
            replaced += 1
        artist_lookup[key] = record

    logger.info(f"   ✅ Loaded {len(artist_lookup):,} artists from local DB.")
    if collisions:
        logger.warning(
            f"   ⚠️  {collisions:,} identity-key collision(s) in Script 2.1 "
            f"`name_key`; kept the most complete row ({replaced:,} replaced)."
        )
    return artist_lookup
