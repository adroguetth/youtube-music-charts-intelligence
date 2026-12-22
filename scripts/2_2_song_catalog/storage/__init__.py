"""
Storage
============================================================================
SQLite persistence and Script 2.1 metadata loading for the catalog.

Features
--------
- Exposes the schema initializer, catalog statistics and artist lookup.
- Exposes the `ArtistMetadata` record shared with the resolver.

Dependencies
------------
- Internal: `.models`, `.schema`, `.catalog`, `.artist_lookup`,
  `..config`, `..utils.artist_key`.
- External: sqlite3, sys, typing (stdlib).
- Downstream: `migration`, `resolver`, `catalog_summary`, `utils.db_utils`.

Requirements
------------
- Python 3.7+.

Notes
-----
- This package owns every SQL operation on the catalog database.
- Business rules stay in `resolver` and submission phases stay in
  `migration`.

Author: Alfonso Droguett
Repository: https://github.com/adroguetth/youtube-music-charts-intelligence
Email: adroguett.consultor@gmail.com
"""

from .artist_lookup import load_artist_lookup
from .catalog import get_catalog_statistics
from .models import ArtistMetadata
from .schema import initialize_target_schema


# ============================================================================
# PUBLIC API
# ============================================================================
__all__ = [
    "ArtistMetadata",
    "initialize_target_schema",
    "get_catalog_statistics",
    "load_artist_lookup",
]
