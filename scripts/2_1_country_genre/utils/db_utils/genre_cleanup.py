"""
Artist Genre Cleanup
============================================================================
Repair artist rows whose stored genre or macro-genre is not part of the
current taxonomy.

Why this exists
---------------
Earlier versions of the AI clients persisted raw provider labels (for
example `Gana` copied from an artist name, or `A Cappella`), and the
selective upsert never overwrites an existing value. Without a cleanup
pass those rows would stay invalid forever, even after the detector starts
rejecting the same labels.

Rules
-----
- A stored genre is kept only when it is a canonical genre.
- A valid genre always wins: the macro is re-derived from it.
- An invalid genre is cleared; a valid macro may be kept as a hint.
- An invalid macro is cleared.
- For Indian artists, the canonical `Film Score` label is corrected to
  Indian Pop, mirroring the context rule in `genre_detector.validation`.
- Legacy non-genre labels (`Languages As Genres`, `Regional Film
  Industries`) are corrected for Indian artists and cleared elsewhere.
- Generic labels with a country override (`Pop`/`Rock` for Pakistan and
  Uzbekistan, `Qawwali`/`Ghazal` for Pakistan) are rewritten to the local
  canonical genre.

Dependencies
------------
- Internal: `...config` (ARTIST_DB_PATH, logger), `...genres`
  (GENRE_MAPPINGS, GENRE_TO_MACRO), `...genres.macro_genres`
  (MACRO_GENRES), `..text_utils` (normalize_text), `.artist_schema`
  (_ARTIST_TABLE_NAME).
- External: sqlite3 (stdlib).

Notes
-----
- The function is idempotent: a second call finds nothing to change.
- It only updates rows that actually change, so it is cheap on large
  databases and safe to run at the start of every pipeline execution.
- Errors are logged and swallowed; a cleanup failure must not abort the
  enrichment run.

Author: Alfonso Droguett
Repository: https://github.com/adroguetth/youtube-music-charts-intelligence
Email: adroguett.consultor@gmail.com
"""

import sqlite3

from ... import config
from ...config import logger
from ...genres import (
    GENRE_MAPPINGS,
    GENRE_TO_MACRO,
    _clean_canonical_label,
)
from ...genres.country_generic_remap import country_generic_genre
from ...genres.macro_genres import MACRO_GENRES
from ..text_utils import normalize_text
from .artist_schema import _ARTIST_TABLE_NAME

# Mirrors `genre_detector.validation`. Kept local to avoid importing the
# detector package from the database layer (that would create a cycle).
_INDIA_FILM_SCORE_GENRE = "Bollywood"
_INDIA_FILM_SCORE_MACRO = "Indian Pop"

# Labels written by older versions that are not real genres. They are
# corrected locally for Indian artists; for other countries the genre is
# cleared so the next scan can resolve it again.
_LEGACY_GENRE_FOR_INDIA = {
    "Languages As Genres": "Indian Pop",
    "Regional Film Industries": "Indian Pop",
}


def clean_invalid_artist_genres() -> int:
    """
    Clear or correct stored genre/macro values that are not in the taxonomy.

    Returns
    -------
    int
        Number of artist rows updated. `0` when everything is valid or when
        the database cannot be read.

    Notes
    -----
    - A valid canonical genre is authoritative; its macro is re-derived.
    - A stored `Film Score` for an Indian artist becomes `Bollywood` /
      `Indian Pop`.
    - An invalid genre is set to NULL so the pipeline resolves it again.
    - A valid macro without a valid genre is preserved as a hint.
    """
    try:
        conn = sqlite3.connect(str(config.ARTIST_DB_PATH))
        cursor = conn.cursor()
        cursor.execute(
            f"SELECT name, country, genre, macro_genre "
            f"FROM {_ARTIST_TABLE_NAME}"
        )
        rows = cursor.fetchall()

        updates = []
        for name, country, genre, macro_genre in rows:
            # A stored value may be a canonical display form or a raw
            # variant. Resolve both to a canonical genre before validating.
            # Labels written by older versions (`General Indian Pop`,
            # `Afrobeats General (...)`) are reduced to their clean form so
            # they match the current taxonomy instead of being cleared.
            mapping = GENRE_MAPPINGS.get(normalize_text(genre))
            if mapping:
                canonical = mapping[1]
            else:
                cleaned = _clean_canonical_label(genre) if genre else None
                if cleaned in GENRE_TO_MACRO:
                    canonical = cleaned
                elif genre in GENRE_TO_MACRO:
                    canonical = genre
                else:
                    canonical = None

            legacy_label = (
                _clean_canonical_label(genre) if genre else None
            )
            country_genre = country_generic_genre(genre, country) if genre else None
            if country_genre:
                new_genre = country_genre
                new_macro = GENRE_TO_MACRO[country_genre]
            elif country == "India" and legacy_label in _LEGACY_GENRE_FOR_INDIA:
                new_genre = _LEGACY_GENRE_FOR_INDIA[legacy_label]
                new_macro = GENRE_TO_MACRO[new_genre]
            elif country == "India" and canonical == "Film Score":
                new_genre = _INDIA_FILM_SCORE_GENRE
                new_macro = _INDIA_FILM_SCORE_MACRO
            elif canonical:
                new_genre = canonical
                new_macro = GENRE_TO_MACRO[canonical]
            else:
                new_genre = None
                new_macro = (
                    macro_genre if macro_genre in MACRO_GENRES else None
                )

            if new_genre != genre or new_macro != macro_genre:
                updates.append((new_genre, new_macro, name))

        if updates:
            cursor.executemany(
                f"UPDATE {_ARTIST_TABLE_NAME} "
                "SET genre = ?, macro_genre = ? WHERE name = ?",
                updates,
            )
            conn.commit()
            logger.info(
                f"🧹 Cleaned {len(updates)} artist row(s) with invalid "
                f"genre/macro values"
            )

        conn.close()
        return len(updates)
    except Exception as exc:
        logger.error(f"Error cleaning invalid artist genres: {exc}")
        return 0
