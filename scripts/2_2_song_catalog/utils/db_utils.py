"""
DB Utils Facade
============================================================================
Compatibility facade for the storage package.

Features
--------
- Re-exports schema initialization, catalog statistics, artist lookup and
  `ArtistMetadata` from `scripts.2_2_song_catalog.storage`.
- Re-exports the metadata helper functions used by existing callers.
- Keeps the original `utils.db_utils` import path working.

Dependencies
------------
- Internal: `..config` (delegated attributes), `..storage` (`ArtistMetadata`,
  `get_catalog_statistics`, `initialize_target_schema`,
  `load_artist_lookup`), `..storage.artist_lookup` (private helpers).
- External: none.
- Downstream: `utils.__init__`, `catalog_summary`, external callers.

Requirements
------------
- None.

Notes
-----
- New code should import from `scripts.2_2_song_catalog.storage`.
- This module contains no SQL or lookup logic.
- `ARTIST_DB_PATH` and `logger` are resolved from `config` on access, so
  `config` remains the single source of truth.

Author: Alfonso Droguett
Repository: https://github.com/adroguetth/youtube-music-charts-intelligence
Email: adroguett.consultor@gmail.com
"""

from .. import config
from ..storage import (
    ArtistMetadata,
    get_catalog_statistics,
    initialize_target_schema,
    load_artist_lookup,
)
from ..storage.artist_lookup import (
    _is_usable_metadata,
    _metadata_score,
    _normalize_country,
)


# ============================================================================
# PUBLIC API
# ============================================================================
__all__ = [
    "ARTIST_DB_PATH",
    "ArtistMetadata",
    "initialize_target_schema",
    "get_catalog_statistics",
    "load_artist_lookup",
]


# ============================================================================
# CONFIG DELEGATION
# ============================================================================
_DELEGATED = {"ARTIST_DB_PATH", "logger"}


def __getattr__(name: str):
    """Resolve delegated config attributes on access."""
    if name in _DELEGATED:
        return getattr(config, name)
    raise AttributeError(f"module {__name__!r} has no attribute {name!r}")
