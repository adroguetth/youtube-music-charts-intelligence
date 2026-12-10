"""
Genre Label Validation
============================================================================
Turn labels returned by AI providers into canonical genres, or reject them.

Features
--------
- Exact and macro-name resolution through `detect_genre`.
- Candidate filtering: structured-source labels outside the taxonomy are
  dropped so they cannot block later fallbacks.
- Country-aware correction for labels that mean something different in a
  local market: for Indian artists, a generic film-score label is filmi /
  playback music, which the taxonomy classifies as Indian Pop.
- Diagnostic helper for labels copied from the artist name.

Dependencies
------------
- Internal: `..genres` (GENRE_TO_MACRO), `..genres.macro_genres`
  (MACRO_GENRES), `..genres.country_generic_remap`
  (country_generic_macro), `..utils.text_utils` (normalize_text),
  `.normalization` (detect_genre, _representative_genre).
- External: typing (stdlib).

Notes
-----
- A label that cannot be mapped is returned as `(None, None)`. Callers must
  treat that as a rejection and try the next source instead of persisting
  the raw value.
- The country correction is deliberately narrow: it only applies to the
  generic film-score labels listed in `_INDIA_FILM_SCORE_LABELS`.

Author: Alfonso Droguett
Repository: https://github.com/adroguetth/youtube-music-charts-intelligence
Email: adroguett.consultor@gmail.com
"""

from typing import List, Optional, Tuple

from ..genres import GENRE_TO_MACRO
from ..genres.country_generic_remap import (
    country_generic_genre,
    country_generic_macro,
)
from ..genres.macro_genres import MACRO_GENRES
from ..utils.text_utils import normalize_text
from .normalization import _representative_genre, detect_genre

# India classifies filmi / playback music as Indian Pop. A generic film-score
# label from an AI provider must therefore be corrected locally instead of
# being stored under the global Soundtrack macro.
_INDIA_FILM_SCORE_LABELS = frozenset({
    "film score",
    "film music",
    "cine score",
    "cinema score",
    "movie score",
    "soundtrack score",
    "filmmusik",
})
_INDIA_FILM_SCORE_GENRE = "Bollywood"
_INDIA_FILM_SCORE_MACRO = "Indian Pop"


def _resolve_raw_genre(
    raw_genre: str,
    country: Optional[str] = None,
) -> Tuple[Optional[str], Optional[str]]:
    """
    Resolve an AI-returned label to `(canonical_genre, macro_genre)`.

    The label may be a raw variant already present in `GENRE_MAPPINGS` or a
    macro name returned by an older client. Anything else is unusable and
    the cascade should move on to the next provider.

    `country` enables two narrow local-market corrections:

    - For Indian artists, a generic film-score label is resolved as Indian
      Pop instead of the global Soundtrack macro.
    - A generic macro that the country remaps locally (for example `Pop` in
      India, which is `Indian Pop`) is returned as the local genre/macro.
      The allow-list in `map_generic_from` keeps Indian `Rock` and
      `Hip-Hop/Rap` untouched.
    """
    if country == "India":
        normalized = normalize_text(raw_genre)
        if normalized in _INDIA_FILM_SCORE_LABELS:
            return _INDIA_FILM_SCORE_GENRE, _INDIA_FILM_SCORE_MACRO

    local_genre = country_generic_genre(raw_genre, country)
    if local_genre:
        return local_genre, GENRE_TO_MACRO.get(local_genre)

    canonical = detect_genre(raw_genre)
    if canonical:
        macro = GENRE_TO_MACRO.get(canonical)
        mapped = country_generic_macro(macro, country)
        if mapped:
            genre = _representative_genre(mapped)
            if genre:
                return genre, mapped
        return canonical, macro

    normalized = raw_genre.strip().lower()
    for known_macro in MACRO_GENRES:
        if normalized == known_macro.lower():
            mapped = country_generic_macro(known_macro, country)
            target = mapped or known_macro
            return _representative_genre(target), target

    return None, None


def _is_usable_label(raw_genre: str) -> bool:
    """Return True when the label maps to a canonical genre and a macro."""
    canonical, macro = _resolve_raw_genre(raw_genre)
    return bool(canonical and macro)


def _filter_usable_candidates(
    candidates: List[Tuple[str, int, str]],
) -> List[Tuple[str, int, str]]:
    """Drop candidates whose genre label is not part of the taxonomy."""
    return [
        candidate
        for candidate in candidates
        if _is_usable_label(candidate[0])
    ]


def _looks_like_artist_name_copy(artist: str, raw_genre: str) -> bool:
    """
    Return True when `raw_genre` is a contiguous token sequence of `artist`.

    Used only for diagnostics: a model that cannot identify a genre sometimes
    echoes a word from the artist name (for example, `Gana` for
    `KK Nagar Gana Jeeva`). Such labels are rejected by the dictionary lookup
    anyway; this helper makes the reason visible in the logs.
    """
    artist_norm = normalize_text(artist)
    genre_norm = normalize_text(raw_genre)
    if not artist_norm or not genre_norm:
        return False

    artist_tokens = artist_norm.split()
    genre_tokens = genre_norm.split()
    width = len(genre_tokens)
    return any(
        artist_tokens[index:index + width] == genre_tokens
        for index in range(len(artist_tokens) - width + 1)
    )
