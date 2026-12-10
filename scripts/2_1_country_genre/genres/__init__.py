"""
Genres - Canonical Genre Normalization Package
============================================================================
Canonical mapping of raw genre strings from external sources to standardized
`(macro_genre, canonical_genre, original_variant)` tuples. This package is the
authoritative normalization surface for the genre detection pipeline: any raw
genre label resolved by MusicBrainz, Wikidata, Wikipedia, GPT-OSS, OpenAI,
DeepSeek, or Muse Spark must pass through `GENRE_MAPPINGS` to reach a
canonical genre and its derived macro-genre.

The package aggregates the global macro tables (`genres.global`) and the
regional macro tables (`genres.regional`) into a single dictionary, and
re-exports the taxonomy bookkeeping used by `genre_detector`:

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
- Deterministic merge order: global modules first, then regional modules.
- Pure data package: no I/O, no network calls, and no side effects beyond
  building the merged dictionary once at import time.
- The package name `genres` deliberately avoids importing the `global`
  subpackage with a normal `import` statement (reserved keyword); the
  subpackage is loaded through `importlib` instead.

Dependencies
------------
- Internal: `.global`, `.regional`, `.macro_genres`, `.macro_levels`,
  `.regional_macros`, `.stopwords`.
- External: importlib, typing (stdlib).
- Downstream: `genre_detector`, `country_detector`, and the 2.2 song
  catalog resolver.

Requirements
------------
- None.

Notes
-----
- **Duplicate policy**: source labels are unique across the leaf modules.
  The merge order is global → regional; if a duplicate ever appears, the
  regional entry wins.
- **Taxonomy invariant**: every macro-genre used as a mapping value must be
  a member of `MACRO_GENRES`. `GENRE_MAPPINGS` is not validated at import
  time for performance, but the integrity check is part of the test suite.
- **Canonical-genre invariant**: a canonical genre may map to exactly one
  macro-genre, which is what makes `GENRE_TO_MACRO` unambiguous. The test
  suite verifies there are no cross-macro collisions.
- **Dynamic import of `global`**: `global` is a Python keyword, so the
  package cannot be referenced as `.global` in an import statement. The
  `importlib.import_module(".global", __name__)` call is intentional.

Author: Alfonso Droguett
Repository: https://github.com/adroguetth/youtube-music-charts-intelligence
Email: adroguett.consultor@gmail.com
"""

import importlib
import re
from typing import Dict, Tuple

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
# MERGED GENRE MAPPINGS
# =============================================================================
# Global package is loaded dynamically because `global` is a reserved
# keyword and cannot appear in a normal `from .global import ...` statement.
_GLOBAL_PACKAGE = importlib.import_module(".global", __name__)

GENRE_MAPPINGS: Dict[str, Tuple[str, str, str]] = {}
GENRE_MAPPINGS.update(_GLOBAL_PACKAGE.GENRE_MAPPINGS)

from .regional import GENRE_MAPPINGS as _REGIONAL_MAPPINGS

GENRE_MAPPINGS.update(_REGIONAL_MAPPINGS)


def _clean_canonical_label(canonical: str) -> str:
    """
    Return the user-facing canonical label for a catch-all genre entry.

    Removes a trailing parenthetical descriptor and the generic `General`
    prefix/suffix, so the stored `genre` reads `Indian Pop` instead of
    `General Indian Pop` and `Afrobeats` instead of
    `Afrobeats General (English / Yoruba / Pidgin)`.
    """
    label = re.sub(r"\s*\([^)]*\)\s*$", "", canonical).strip()
    label = re.sub(r"^General\s+", "", label)
    label = re.sub(r"\s+General$", "", label)
    return label.strip() or canonical


def _normalize_canonical_labels(
    mappings: Dict[str, Tuple[str, str, str]]
) -> Dict[str, Tuple[str, str, str]]:
    """
    Rewrite canonical labels to their clean display form when unambiguous.

    A cleaned label is applied only when every canonical that maps to it
    shares one macro-genre; otherwise the original label is kept. This keeps
    `GENRE_TO_MACRO` unambiguous while removing the awkward `General ...`
    and parenthetical forms from the `genre` column.
    """
    macros_by_cleaned: Dict[str, set] = {}
    for macro, canonical, _variant in mappings.values():
        macros_by_cleaned.setdefault(
            _clean_canonical_label(canonical), set()
        ).add(macro)

    cleaned_by_canonical: Dict[str, str] = {}
    for _macro, canonical, _variant in mappings.values():
        cleaned = _clean_canonical_label(canonical)
        if len(macros_by_cleaned[cleaned]) == 1:
            cleaned_by_canonical[canonical] = cleaned
        else:
            cleaned_by_canonical[canonical] = canonical

    return {
        variant: (macro, cleaned_by_canonical[canonical], original_variant)
        for variant, (macro, canonical, original_variant) in mappings.items()
    }


GENRE_MAPPINGS = _normalize_canonical_labels(GENRE_MAPPINGS)

# Derived lookup: canonical genre -> macro-genre. Consumers resolve a raw
# source label to a canonical genre first and then read the macro here.
GENRE_TO_MACRO: Dict[str, str] = {
    canonical: macro
    for macro, canonical, _original_variant in GENRE_MAPPINGS.values()
}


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
