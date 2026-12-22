"""
Utils
============================================================================
Reusable helpers for artist parsing and storage access.

Features
--------
- Re-exports the artist identity, normalization and splitting helpers.
- Exposes the historical database utility API lazily to avoid an import
  cycle between `utils` and `storage`.

Dependencies
------------
- Internal: `.artist_key`, `.artist_splitter`, `.artist_parser`,
  `.db_utils`.
- External: none.
- Downstream: `migration`, `resolver`, `catalog_summary`, external callers.

Requirements
------------
- Python 3.7+ (module-level `__getattr__`).

Notes
-----
- Database names are resolved on first access and then cached on the
  module, keeping `from scripts.2_2_song_catalog.utils import ...` working.

Author: Alfonso Droguett
Repository: https://github.com/adroguetth/youtube-music-charts-intelligence
Email: adroguett.consultor@gmail.com
"""

from .artist_key import artist_key, normalize_name
from .artist_splitter import parse_artist_list, parse_artist_roles


# ============================================================================
# PUBLIC API
# ============================================================================
_DB_EXPORTS = {
    "ArtistMetadata",
    "initialize_target_schema",
    "get_catalog_statistics",
    "load_artist_lookup",
}


def __getattr__(name: str):
    """Resolve historical database utility exports on first access."""
    if name in _DB_EXPORTS:
        from . import db_utils

        value = getattr(db_utils, name)
        globals()[name] = value
        return value
    raise AttributeError(f"module {__name__!r} has no attribute {name!r}")


__all__ = [
    # Artist parser
    "artist_key",
    "normalize_name",
    "parse_artist_list",
    "parse_artist_roles",
    # DB utils
    "ArtistMetadata",
    "initialize_target_schema",
    "get_catalog_statistics",
    "load_artist_lookup",
]
