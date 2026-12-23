"""
Genres - Canonical Genre Normalization Package
============================================================================
Canonical mapping of raw genre strings from external sources to standardized
`(macro_genre, canonical_genre, original_variant)` tuples. This package is the
authoritative normalization surface for the genre detection pipeline: any raw
genre label resolved by MusicBrainz, Wikidata, Wikipedia, GPT-OSS, OpenAI, Qwen,
DeepSeek, or Gemma 4 must pass through `GENRE_MAPPINGS` to reach a
canonical genre and its derived macro-genre.

The shared global and regional mapping tables live in `scripts/genres/` and
are consumed by both Script 2.1 and Script 2.2. This package re-exports the
merged dictionary and adds the Script 2.1 taxonomy bookkeeping:

- `GENRE_TO_MACRO`, the canonical-genre to macro-genre lookup derived from
  `GENRE_MAPPINGS`.
- `MACRO_GENRES` and `GENERIC_MACROS` from `genres.macro_genres`.
- `GLOBAL_MACROS`, `MACRO_LEVELS`, `MACRO_REGIONS`, and `MACRO_COUNTRIES`
  from `genres.macro_levels`.
- `COUNTRY_GENRE_PRIORITY`, `COUNTRY_SPECIFIC_RULES`,
  `DEFAULT_GENRE_PRIORITY`, `REGIONAL_MACROS`, and `SUBGENRE_ALIASES` from
  `genres.regional_macros`.
- `GENRE_STOPWORDS` from `genres.stopwords`.

Features
--------
- Single import surface for every genre dictionary and taxonomy table.
- `GENRE_TO_MACRO` is derived from the single mapping table, so the genre is
  the primary key and the macro-genre is never maintained separately.
- Shared raw mappings come from `scripts.genres` (global first, then
  regional).
- Pure data package: no I/O, no network calls, and no side effects beyond
  building the merged dictionary once at import time.

Dependencies
------------
- Internal: `scripts.genres` (`GENRE_MAPPINGS`, `GENRE_TO_MACRO`),
  `.macro_genres`, `.macro_levels`, `.regional_macros`, `.stopwords`.
- External: none directly (re-export only).
- Downstream: `genre_detector`, `country_detector`, and the 2.2 song
  catalog resolver.

Requirements
------------
- The repository root must be importable so `scripts.genres` resolves.

Notes
-----
- **Shared taxonomy**: `scripts/genres/global/` and `scripts/genres/regional/`
  are the only copies of the leaf mapping modules. Do not recreate local
  `global/` or `regional/` folders under this package.
- **Duplicate policy**: source labels are unique across the leaf modules.
  The merge order is global -> regional; if a duplicate ever appears, the
  regional entry wins.
- **Taxonomy invariant**: every macro-genre used as a mapping value must be
  a member of `MACRO_GENRES`. `GENRE_MAPPINGS` is not validated at import
  time for performance, but the integrity check is part of the test suite.
- **Canonical-genre invariant**: a canonical genre may map to exactly one
  macro-genre, which is what makes `GENRE_TO_MACRO` unambiguous. The test
  suite verifies there are no cross-macro collisions.

Author: Alfonso Droguett
Repository: https://github.com/adroguetth/youtube-music-charts-intelligence
Email: adroguett.consultor@gmail.com
"""

from scripts.genres import (
    GENRE_MAPPINGS,
    GENRE_TO_MACRO,
    _clean_canonical_label,
)

from .macro_genres import GENERIC_MACROS, MACRO_GENRES
from .macro_levels import (
    GLOBAL_MACROS,
    MACRO_COUNTRIES,
    MACRO_LEVELS,
    MACRO_REGIONS,
    REGIONAL_LEVEL_MACROS,
)
from .regional_macros import (
    COUNTRY_GENRE_PRIORITY,
    COUNTRY_SPECIFIC_RULES,
    DEFAULT_GENRE_PRIORITY,
    REGIONAL_MACROS,
    SUBGENRE_ALIASES,
)
from .stopwords import GENRE_STOPWORDS


# =============================================================================
# PUBLIC API
# =============================================================================
__all__ = [
    "GENRE_MAPPINGS",
    "GENRE_TO_MACRO",
    "MACRO_GENRES",
    "GENERIC_MACROS",
    "GLOBAL_MACROS",
    "REGIONAL_LEVEL_MACROS",
    "MACRO_LEVELS",
    "MACRO_REGIONS",
    "MACRO_COUNTRIES",
    "COUNTRY_GENRE_PRIORITY",
    "COUNTRY_SPECIFIC_RULES",
    "DEFAULT_GENRE_PRIORITY",
    "REGIONAL_MACROS",
    "SUBGENRE_ALIASES",
    "GENRE_STOPWORDS",
]
