"""
Storage Models
============================================================================
Data types shared by the storage layer.

Features
--------
- Defines `ArtistMetadata`, the in-memory record loaded from Script 2.1.
- Keeps field names aligned with the catalog and resolver contracts.

Dependencies
------------
- Internal: none.
- External: typing (stdlib).
- Downstream: `storage.artist_lookup`, `resolver.artist_info`,
  `utils.db_utils`.

Requirements
------------
- None.

Notes
-----
- `ArtistMetadata` is a `NamedTuple` so records stay immutable and cheap to
  unpack in the resolver.
- `country`, `genre`, `macro_genre` and `source` are optional because older
  artist databases may omit some of those columns.

Author: Alfonso Droguett
Repository: https://github.com/adroguetth/youtube-music-charts-intelligence
Email: adroguett.consultor@gmail.com
"""

from typing import NamedTuple, Optional


# ============================================================================
# ARTIST METADATA
# ============================================================================
class ArtistMetadata(NamedTuple):
    """Genre metadata loaded from Script 2.1 for one artist identity."""

    country: Optional[str]
    genre: Optional[str]
    macro_genre: Optional[str]
    source: Optional[str]
