"""
Artist Parser
============================================================================
Compatibility facade for artist name normalization and list splitting.

Features
--------
- Re-exports the public API of `artist_key` and `artist_splitter`.
- Keeps the original import path `scripts.2_2_song_catalog.utils.artist_parser`
  available for callers and documentation.
- Exposes the legacy normalization helpers alongside the identity key.

Dependencies
------------
- Internal: `.artist_key` (`normalize_name`, `artist_key`, `_name_tokens`),
  `.artist_splitter` (`MAIN_ARTIST_ROLE`, `COLLABORATOR_ROLE`,
  `_SEPARATORS`, `_SEPARATOR_PATTERN`, `_PLACEHOLDERS`, `parse_artist_list`,
  `parse_artist_roles`).
- External: none.
- Downstream: `utils.__init__` and external callers.

Requirements
------------
- None.

Notes
-----
- New code should import from `artist_key` or `artist_splitter` directly.
- This module contains no logic so both sides stay small and testable.

Author: Alfonso Droguett
Repository: https://github.com/adroguetth/youtube-music-charts-intelligence
Email: adroguett.consultor@gmail.com
"""

from .artist_key import _name_tokens, artist_key, normalize_name
from .artist_splitter import (
    COLLABORATOR_ROLE,
    MAIN_ARTIST_ROLE,
    _PLACEHOLDERS,
    _SEPARATOR_PATTERN,
    _SEPARATORS,
    parse_artist_list,
    parse_artist_roles,
)


# ============================================================================
# PUBLIC API
# ============================================================================
__all__ = [
    "normalize_name",
    "artist_key",
    "parse_artist_list",
    "parse_artist_roles",
    "MAIN_ARTIST_ROLE",
    "COLLABORATOR_ROLE",
]
