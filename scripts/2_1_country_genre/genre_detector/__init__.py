"""
Genre Detector - Multi-Source Artist Genre Resolution and Voting
============================================================================
Package for resolving an artist's primary musical genre.

The former single-module implementation is split into four focused layers:

- `normalization`: raw genre -> canonical genre (and macro derivation).
- `voting`: candidate votes -> a single winning (genre, macro) pair.
- `validation`: provider label -> canonical genre, or rejection.
- `search`: structured sources plus the AI fallback cascade.

Public API
----------
- `detect_genre`: raw label -> canonical genre.
- `normalize_genre`: backward-compatible `(macro_genre, canonical_genre)`.
- `select_primary_genre`: candidates -> `(canonical_genre, macro_genre)`.
- `search_artist_genre`: end-to-end `(genre, macro_genre, source)`.

Notes
-----
- The macro-genre is always derived from the canonical genre through
  `GENRE_TO_MACRO`; it is never resolved independently.
- AI clients import `detect_genre` lazily inside their function bodies to
  avoid the circular import `apis.* -> genre_detector -> apis.*`.
- AI fallbacks run only when structured sources return no candidates.
- Provider functions live in `genre_detector.search`; tests that need to
  stub them should patch that module (`genre_detector.search.*`).

Author: Alfonso Droguett
Repository: https://github.com/adroguetth/youtube-music-charts-intelligence
Email: adroguett.consultor@gmail.com
"""

from .normalization import (
    _representative_genre,
    detect_genre,
    normalize_genre,
)
from .search import (
    _try_ai_fallback,
    search_artist_genre,
)
from .validation import _resolve_raw_genre
from .voting import select_primary_genre

__all__ = [
    "detect_genre",
    "normalize_genre",
    "search_artist_genre",
    "select_primary_genre",
]
