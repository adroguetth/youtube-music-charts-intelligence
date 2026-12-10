"""
Artist Resolution
============================================================================
Resolve the missing metadata of a single artist without spending network
calls on fields that are already known.

Only unresolved fields trigger a lookup. A stored canonical genre without a
macro-genre is completed locally through `GENRE_TO_MACRO`, and the genre
lookup receives the best country available at that point so the
country-specific voting rules stay accurate.

Dependencies
------------
- Internal: `..config` (logger), `..genres` (GENRE_TO_MACRO),
  `..country_detector` (search_country), `..genre_detector`
  (search_artist_genre).
- External: typing (stdlib).

Author: Alfonso Droguett
Repository: https://github.com/adroguetth/youtube-music-charts-intelligence
Email: adroguett.consultor@gmail.com
"""

from typing import Optional, Tuple

from ..country_detector import search_country
from ..genre_detector import search_artist_genre
from ..genres import GENRE_TO_MACRO
from ..genres.macro_genres import MACRO_GENRES

_UNRESOLVED_VALUES = {"", "Unknown", "N/A", "None"}


def _is_resolved(value: Optional[str]) -> bool:
    """
    Return True when a stored or resolved value is usable metadata.

    Parameters
    ----------
    value : str or None
        Country or macro-genre value.

    Returns
    -------
    bool
        False for `None`, empty strings, `"Unknown"`, `"N/A"` and `"None"`;
        True otherwise.

    Notes
    -----
    The artist database uses `"Unknown"` as its placeholder. AI clients can
    also return `"N/A"` or the string `"None"` as text, so all of them are
    treated as unresolved to avoid persisting junk.
    """
    return bool(value) and value not in _UNRESOLVED_VALUES


def _resolve_artist(
    artist: str,
    db_country: Optional[str],
    db_genre: Optional[str],
    db_macro_genre: Optional[str],
) -> Tuple[
    Optional[str],
    Optional[str],
    Optional[str],
    str,
    bool,
    bool,
]:
    """
    Resolve the missing metadata of a single artist.

    Parameters
    ----------
    artist : str
        Artist name.
    db_country : str or None
        Country already stored in the artist database.
    db_genre : str or None
        Canonical genre already stored in the artist database.
    db_macro_genre : str or None
        Macro-genre already stored in the artist database.

    Returns
    -------
    tuple
        `(country, genre, macro_genre, source, found_country, found_genre)`
        where the first three are the final usable values (or None),
        `source` is a combined human-readable attribution string, and the
        two booleans indicate whether this run found a value that was
        missing before.

    Notes
    -----
    - Structured/AI lookups are invoked **only** for the fields that are not
      already resolved.
    - Stored genre and macro values are validated against the taxonomy: an
      unknown genre or macro is treated as missing and resolved again. This
      repairs rows written by older versions that stored raw provider labels.
    - The canonical genre is the primary value. The macro-genre is always
      derived from it with `GENRE_TO_MACRO`; a stored macro that disagrees
      is replaced locally without another network call.
    - The genre lookup receives the best country available at that point
      (stored or newly resolved), which improves the country-specific genre
      voting rules.
    - A source label is only appended when it reports success; "Not found"
      and "Genre not found" are filtered out.
    """
    country = db_country if _is_resolved(db_country) else None
    genre = (
        db_genre
        if _is_resolved(db_genre) and db_genre in GENRE_TO_MACRO
        else None
    )
    macro_genre = (
        db_macro_genre
        if _is_resolved(db_macro_genre) and db_macro_genre in MACRO_GENRES
        else None
    )

    source_parts = []
    found_country = False
    found_genre = False

    if country is None:
        resolved_country, country_source = search_country(artist)
        if _is_resolved(resolved_country):
            country = resolved_country
            found_country = True
            if country_source and country_source != "Not found":
                source_parts.append(country_source)

    if genre is None:
        resolved_genre, _resolved_macro, genre_source = search_artist_genre(
            artist, country
        )
        if (
            _is_resolved(resolved_genre)
            and resolved_genre in GENRE_TO_MACRO
        ):
            genre = resolved_genre
            found_genre = True
            if genre_source and genre_source != "Genre not found":
                source_parts.append(genre_source)

    # The genre is the primary value; the macro-genre is always derived
    # from it. A stored macro that disagrees is replaced locally, so a row
    # never keeps an inherited `Pop` after its genre is known.
    derived_macro = GENRE_TO_MACRO.get(genre) if genre else None
    if derived_macro and macro_genre != derived_macro:
        macro_genre = derived_macro
        found_genre = True

    return (
        country,
        genre,
        macro_genre,
        " | ".join(source_parts),
        found_country,
        found_genre,
    )
