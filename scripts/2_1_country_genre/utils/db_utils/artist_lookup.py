"""
Artist Lookup
============================================================================
Find the database row that represents a chart artist, allowing for the
spelling variants described in `text_utils.artist_identity`.

Lookup order
------------
1. Exact `name` match.
2. Exact normalized `name_key` match.
3. Conservative fuzzy match on `name_key` (one changed token).

The row is returned with its stored display name so callers can update the
existing record instead of inserting a variant.

Dependencies
------------
- Internal: `..text_utils` (artist_key, keys_are_similar),
  `.artist_schema` (_ARTIST_TABLE_NAME).
- External: sqlite3, typing (stdlib).

Author: Alfonso Droguett
Repository: https://github.com/adroguetth/youtube-music-charts-intelligence
Email: adroguett.consultor@gmail.com
"""

import sqlite3
from typing import List, Optional, Tuple

from ... import config
from ...config import logger
from ..text_utils import artist_key, keys_are_similar
from .artist_schema import _ARTIST_TABLE_NAME

ArtistRow = Tuple[
    str,
    Optional[str],
    Optional[str],
    Optional[str],
    Optional[str],
]

_SELECT_COLUMNS = "name, country, macro_genre, genre, source"


def find_artist_row(
    cursor: sqlite3.Cursor,
    artist: str,
) -> Optional[ArtistRow]:
    """
    Return `(name, country, macro_genre, genre, source)` for an artist.

    Returns None when no exact, normalized or conservative fuzzy match is
    found. The first element is the **stored** display name, which may
    differ from `artist`.
    """
    cursor.execute(
        f"SELECT {_SELECT_COLUMNS} FROM {_ARTIST_TABLE_NAME} "
        "WHERE name = ?",
        (artist,),
    )
    row = cursor.fetchone()
    if row:
        return row

    key = artist_key(artist)
    if not key:
        return None

    try:
        cursor.execute(
            f"SELECT {_SELECT_COLUMNS} FROM {_ARTIST_TABLE_NAME} "
            "WHERE name_key = ? ORDER BY rowid LIMIT 1",
            (key,),
        )
        row = cursor.fetchone()
        if row:
            return row
    except sqlite3.OperationalError:
        # Older database without the `name_key` column.
        pass

    try:
        cursor.execute(
            f"SELECT {_SELECT_COLUMNS}, name_key "
            f"FROM {_ARTIST_TABLE_NAME} ORDER BY rowid"
        )
        candidates = cursor.fetchall()
    except sqlite3.OperationalError:
        # Older database without the `name_key` column.
        cursor.execute(
            f"SELECT {_SELECT_COLUMNS} "
            f"FROM {_ARTIST_TABLE_NAME} ORDER BY rowid"
        )
        candidates = [row + (None,) for row in cursor.fetchall()]

    for candidate in candidates:
        stored_key = candidate[5] or artist_key(candidate[0])
        if keys_are_similar(key, stored_key):
            return candidate[:5]

    return None


def get_artists_by_macro_genre(macro_genre: str) -> List[str]:
    """
    Return the stored artist names matching a macro-genre exactly.

    Parameters
    ----------
    macro_genre : str
        Macro-genre to filter by (case-insensitive, surrounding whitespace
        ignored).

    Returns
    -------
    list of str
        Artist names ordered alphabetically, or an empty list when no row
        matches or the database cannot be read.

    Notes
    -----
    - The comparison is an equality match, not a substring match, so
      `"Pop"` does not include `"K-Pop/K-Rock"` or `"Indian Pop"`.
    - Kept for optional filtered scans; the current test mode uses
      `get_first_artists()` instead.
    """
    if not macro_genre:
        return []

    try:
        conn = sqlite3.connect(str(config.ARTIST_DB_PATH))
        cursor = conn.cursor()
        cursor.execute(
            f"SELECT name FROM {_ARTIST_TABLE_NAME} "
            "WHERE macro_genre IS NOT NULL "
            "AND lower(trim(macro_genre)) = lower(trim(?)) "
            "ORDER BY name",
            (macro_genre,),
        )
        names = [row[0] for row in cursor.fetchall()]
        conn.close()
        return names
    except Exception as exc:
        logger.debug(f"Database query error: {exc}")
        return []


def get_first_artists(limit: int) -> List[str]:
    """
    Return the first `limit` artist names in insertion order.

    Parameters
    ----------
    limit : int
        Maximum number of rows to return. A value <= 0 returns an empty
        list.

    Returns
    -------
    list of str
        Artist names ordered by `rowid` (the order in which they were
        inserted), or an empty list when the database cannot be read.

    Notes
    -----
    Used by the temporary test scan controlled by
    `config.TEST_ONLY_FIRST_N_ARTISTS`.
    """
    if limit <= 0:
        return []

    try:
        conn = sqlite3.connect(str(config.ARTIST_DB_PATH))
        cursor = conn.cursor()
        cursor.execute(
            f"SELECT name FROM {_ARTIST_TABLE_NAME} "
            "ORDER BY rowid LIMIT ?",
            (limit,),
        )
        names = [row[0] for row in cursor.fetchall()]
        conn.close()
        return names
    except Exception as exc:
        logger.debug(f"Database query error: {exc}")
        return []
