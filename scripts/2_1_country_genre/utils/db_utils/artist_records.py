"""
Artist Records
============================================================================
Read, write and count rows in the persistent `artist` table.

The core contract is the selective upsert in `insert_artist`: an existing
non-placeholder country, genre or macro-genre is preserved, so re-runs never
lose previously resolved metadata to a later failure.

Features
--------
- Exact primary-key lookup returning `(exists, country, macro_genre, genre)`.
- Selective upsert that only fills missing or `"Unknown"` fields.
- Row count used for summary logging.
- Path read from `config` at call time for testability.

Dependencies
------------
- Internal: `...config` (ARTIST_DB_PATH, logger),
  `..text_utils` (artist_key), `.artist_lookup` (find_artist_row),
  `.artist_schema` (_ARTIST_TABLE_NAME, _utc_now).
- External: sqlite3, typing (stdlib).

Author: Alfonso Droguett
Repository: https://github.com/adroguetth/youtube-music-charts-intelligence
Email: adroguett.consultor@gmail.com
"""

import sqlite3
from typing import Optional, Tuple

from ... import config
from ...config import logger
from ..text_utils import artist_key
from .artist_lookup import find_artist_row
from .artist_schema import _ARTIST_TABLE_NAME, _utc_now

_PLACEHOLDER_UNKNOWN = "Unknown"


def artist_in_database(
    artist: str,
) -> Tuple[bool, Optional[str], Optional[str], Optional[str]]:
    """
    Check whether an artist exists in the database and return stored data.

    Parameters
    ----------
    artist : str
        Artist name (exact match first, then normalized identity).

    Returns
    -------
    tuple of (bool, str or None, str or None, str or None)
        A tuple `(exists, country, macro_genre, genre)` where:
        - `exists` is True if the artist row exists.
        - `country` is the stored country, or None.
        - `macro_genre` is the stored macro-genre, or None.
        - `genre` is the stored canonical genre, or None.
        On any DB error, returns `(False, None, None, None)`.

    Notes
    -----
    - Lookup uses `find_artist_row()`, which accepts punctuation, accent,
      spacing and conservative spelling variants of the same artist.
    - Errors are logged at `debug` and swallowed: a failed lookup is
      treated as "not found" so the caller will attempt resolution and
      then call `insert_artist()`.
    """
    try:
        conn = sqlite3.connect(str(config.ARTIST_DB_PATH))
        cursor = conn.cursor()
        row = find_artist_row(cursor, artist)
        conn.close()

        if row:
            return True, row[1], row[2], row[3]
        return False, None, None, None

    except Exception as e:
        logger.debug(f"Database query error: {e}")
        return False, None, None, None


def insert_artist(
    artist: str,
    country: str,
    genre: Optional[str] = None,
    macro_genre: Optional[str] = None,
    source: str = "",
) -> None:
    """
    Insert a new artist or fill missing fields for an existing one.

    Performs a selective upsert: if the artist already exists, only the
    fields that are missing or hold the placeholder `"Unknown"` are
    updated. Previously resolved non-placeholder values are preserved.

    Parameters
    ----------
    artist : str
        Artist name (primary key).
    country : str
        Country name, or `"Unknown"` if unresolved.
    genre : str, optional
        Specific canonical genre (for example `Grunge`), or None.
    macro_genre : str, optional
        Derived macro-genre (for example `Alternative`), or None.
    source : str, optional
        Human-readable description of the source that produced the data,
        stored in the row for auditing (e.g., `"MusicBrainz"`, `"Groq"`).

    Returns
    -------
    None

    Notes
    -----
    - **Partial-update semantics** (the core contract of this function):
      - `country` is written only if `country != "Unknown"` **and** the
        existing value is falsy or `"Unknown"`.
      - `genre` and `macro_genre` are written independently, only when the
        new value is truthy, not `"Unknown"`, and the existing value is
        falsy or `"Unknown"`. They are always stored as a consistent pair
        by the caller.
      - `source` and `updated_at` are refreshed whenever at least one
        metadata field changes.
      - If no field qualifies for update, the row is left untouched and no
        `COMMIT` occurs.
    - Successful inserts log with `➕`; successful updates log with `🔄`;
      non-placeholder inserts via the fallback path log with `✅`.
    - Errors are logged at `error` and swallowed: a single bad record does
      not abort the pipeline.
    """
    try:
        conn = sqlite3.connect(str(config.ARTIST_DB_PATH))
        cursor = conn.cursor()
        existing = find_artist_row(cursor, artist)
        name_key = artist_key(artist) or None

        if existing:
            # --- Existing row: selective update ---
            (
                stored_name,
                existing_country,
                existing_macro_genre,
                existing_genre,
                existing_source,
            ) = existing

            update_country = (
                country != _PLACEHOLDER_UNKNOWN
                and (
                    not existing_country
                    or existing_country == _PLACEHOLDER_UNKNOWN
                )
            )
            update_genre = (
                genre
                and genre != _PLACEHOLDER_UNKNOWN
                and (not existing_genre or existing_genre == _PLACEHOLDER_UNKNOWN)
            )
            update_macro_genre = (
                macro_genre
                and macro_genre != _PLACEHOLDER_UNKNOWN
                and (
                    not existing_macro_genre
                    or existing_macro_genre == _PLACEHOLDER_UNKNOWN
                )
            )

            if update_country or update_genre or update_macro_genre:
                set_clauses = []
                params = []

                if update_country:
                    set_clauses.append("country = ?")
                    params.append(country)
                if update_genre:
                    set_clauses.append("genre = ?")
                    params.append(genre)
                if update_macro_genre:
                    set_clauses.append("macro_genre = ?")
                    params.append(macro_genre)

                set_clauses.append("source = ?")
                params.append(source or existing_source)
                set_clauses.append("updated_at = ?")
                params.append(_utc_now())

                params.append(stored_name)
                cursor.execute(
                    f"UPDATE {_ARTIST_TABLE_NAME} "
                    f"SET {', '.join(set_clauses)} "
                    "WHERE name = ?",
                    params,
                )
                conn.commit()

                if source:
                    logger.info(
                        f"  🔄 {stored_name} → "
                        f"Country: "
                        f"{country if update_country else existing_country} | "
                        f"Genre: "
                        f"{genre if update_genre else existing_genre} | "
                        f"Macro: "
                        f"{macro_genre if update_macro_genre else existing_macro_genre} "
                        f"({source})"
                    )
        else:
            # --- New row: plain insert ---
            cursor.execute(
                f"INSERT INTO {_ARTIST_TABLE_NAME} "
                "(name, name_key, country, macro_genre, genre, source, "
                "updated_at) "
                "VALUES (?, ?, ?, ?, ?, ?, ?)",
                (
                    artist,
                    name_key,
                    country,
                    macro_genre,
                    genre,
                    source or None,
                    _utc_now(),
                ),
            )
            conn.commit()

            if source:
                logger.info(
                    f"  ➕ {artist} → Country: {country} | "
                    f"Genre: {genre or 'N/A'} | "
                    f"Macro: {macro_genre or 'N/A'} ({source})"
                )
            else:
                logger.info(
                    f"  ✅ {artist} → Country: {country} | "
                    f"Genre: {genre or 'N/A'} | "
                    f"Macro: {macro_genre or 'N/A'}"
                )

        conn.close()

    except Exception as e:
        logger.error(f"Error inserting {artist}: {e}")


def count_artists_in_database() -> int:
    """
    Return the total number of artists stored in the database.

    Returns
    -------
    int
        Row count of the `artist` table, or `0` on any DB error.

    Notes
    -----
    Errors are silently swallowed (returning `0`) because this function is
    used for logging and summary output, not for critical decisions.
    """
    try:
        conn = sqlite3.connect(str(config.ARTIST_DB_PATH))
        cursor = conn.cursor()
        cursor.execute(f"SELECT COUNT(*) FROM {_ARTIST_TABLE_NAME}")
        total = cursor.fetchone()[0]
        conn.close()
        return total
    except Exception:
        return 0
