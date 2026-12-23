"""
Genres
============================================================================
Exposes the shared taxonomy and the Script 2.2 genre lookups.

Features
--------
- Re-exports `GENRE_MAPPINGS` and `GENRE_TO_MACRO` from `scripts.genres`.
- Re-exports the macro, region and stopword data used by the resolver.

Dependencies
------------
- Internal: `scripts.genres` (`GENRE_MAPPINGS`, `GENRE_TO_MACRO`),
  `.macro_genres`, `.macro_levels`, `.stopwords`.
- External: none directly (re-export only).
- Downstream: `resolution` and the Script 2.2 resolver.

Requirements
------------
- The repository root must be importable so `scripts.genres` resolves.

Notes
-----
- The shared leaf mappings live in `scripts/genres/global/` and
  `scripts/genres/regional/`; both Script 2.1 and Script 2.2 read them from
  there.
- `GENRE_MAPPINGS` is not validated at import time; `validate_taxonomy()`
  checks the derived tables.
- A canonical genre maps to exactly one macro-genre, which keeps
  `GENRE_TO_MACRO` unambiguous.
- `regional_macros.py` and `country_generic_remap.py` belong to Script 2.1
  and are not part of this layer.

Author: Alfonso Droguett
Repository: https://github.com/adroguetth/youtube-music-charts-intelligence
Email: adroguett.consultor@gmail.com
"""

from scripts.genres import GENRE_MAPPINGS, GENRE_TO_MACRO

from .macro_genres import MACRO_GENRES
from .macro_levels import GLOBAL_MACROS, MACRO_REGIONS
from .stopwords import GENRE_STOPWORDS

# ============================================================================
# PUBLIC API
# ============================================================================
__all__ = [
    "GENRE_MAPPINGS",
    "GENRE_TO_MACRO",
    "MACRO_GENRES",
    "GLOBAL_MACROS",
    "MACRO_REGIONS",
    "GENRE_STOPWORDS",
]
