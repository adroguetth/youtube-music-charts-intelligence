"""
Resolver Facade
============================================================================
Compatibility facade for the resolver package.

Features
--------
- Re-exports the public resolver API from `scripts.2_2_song_catalog.resolver`.
- Keeps the original `resolver.py` import path working for callers and
  documentation.

Dependencies
------------
- Internal: `.resolver` package (`TrackResolution`, `get_continent`,
  `infer_genre_by_country`, `resolve_country_and_genre`, `get_artist_info`,
  and private helpers `_known_country` and `_default_genre`).
- External: none.
- Downstream: `migration`, `tests`, external callers.

Requirements
------------
- None.

Notes
-----
- New code should import from `scripts.2_2_song_catalog.resolver`.
- This module contains no resolution logic.
- `logger` is resolved from `config` on access.

Author: Alfonso Droguett
Repository: https://github.com/adroguetth/youtube-music-charts-intelligence
Email: adroguett.consultor@gmail.com
"""

from . import config
from .resolver import (
    TrackResolution,
    _default_genre,
    _known_country,
    get_artist_info,
    get_continent,
    infer_genre_by_country,
    resolve_country_and_genre,
)


# ============================================================================
# PUBLIC API
# ============================================================================
__all__ = [
    "TrackResolution",
    "get_continent",
    "infer_genre_by_country",
    "resolve_country_and_genre",
    "get_artist_info",
]


# ============================================================================
# CONFIG DELEGATION
# ============================================================================
_DELEGATED = {"logger"}


def __getattr__(name: str):
    """Resolve delegated config attributes on access."""
    if name in _DELEGATED:
        return getattr(config, name)
    raise AttributeError(f"module {__name__!r} has no attribute {name!r}")
