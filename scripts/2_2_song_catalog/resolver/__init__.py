"""
Resolver
============================================================================
Public API for country and genre resolution of chart tracks.

Features
--------
- Resolves country, genre, macro-genre and scene for single artists and
  collaborations.
- Expands chart artist fields into per-artist metadata records.
- Exposes continent lookup and per-country genre fallback helpers.

Dependencies
------------
- Internal: `..config` (delegated `logger`), `.models`, `.countries`,
  `.artist_info`, `.resolution`.
- External: collections, typing (stdlib).
- Downstream: `migrate`, `migration`, `utils.db_utils`.

Requirements
------------
- Python 3.7+.

Notes
-----
- This package is pure: it reads static dictionaries and the in-memory
  artist lookup and has no filesystem or database side effects.
- Legacy imports from `scripts.2_2_song_catalog.resolver` remain valid
  through this module and the `resolver.py` facade.
- `logger` is resolved from `config` on access.

Author: Alfonso Droguett
Repository: https://github.com/adroguetth/youtube-music-charts-intelligence
Email: adroguett.consultor@gmail.com
"""

from .. import config
from .artist_info import get_artist_info
from .countries import (
    _default_genre,
    _known_country,
    get_continent,
    infer_genre_by_country,
)
from .models import TrackResolution
from .resolution import resolve_country_and_genre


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
