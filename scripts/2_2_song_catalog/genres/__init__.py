"""
Genres
============================================================================
Merges the shared taxonomy and exposes the derived genre lookups.

Features
--------
- Merges `scripts.genres.global` and `scripts.genres.regional` mappings.
- Cleans catch-all canonical labels once at import time.
- Derives `GENRE_TO_MACRO` from the merged mapping table.
- Re-exports the macro, region and stopword data.

Dependencies
------------
- Internal: `scripts.genres.global`, `scripts.genres.regional`,
  `.macro_genres`, `.macro_levels`, `.stopwords`.
- External: importlib, re, typing (stdlib).
- Downstream: `resolution` and the Script 2.2 resolver.

Requirements
------------
- The repository root must be importable so `scripts.genres` resolves.

Notes
-----
- Merge order is global, then regional; a duplicate regional key overrides
  the global one.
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

import importlib
import re
from typing import Dict, Tuple

from .macro_genres import MACRO_GENRES
from .macro_levels import GLOBAL_MACROS, MACRO_REGIONS
from .stopwords import GENRE_STOPWORDS

# ============================================================================
# SHARED TAXONOMY
# ============================================================================
# `global` is a reserved keyword, so the package is loaded with importlib.
_GLOBAL_PACKAGE = importlib.import_module("scripts.genres.global")
_REGIONAL_PACKAGE = importlib.import_module("scripts.genres.regional")

GENRE_MAPPINGS: Dict[str, Tuple[str, str, str]] = {}
GENRE_MAPPINGS.update(_GLOBAL_PACKAGE.GENRE_MAPPINGS)
GENRE_MAPPINGS.update(_REGIONAL_PACKAGE.GENRE_MAPPINGS)


# ============================================================================
# CANONICAL LABEL CLEANUP
# ============================================================================
def _clean_canonical_label(canonical: str) -> str:
    """Remove a trailing parenthetical descriptor and the `General` affix."""
    label = re.sub(r"\s*\([^)]*\)\s*$", "", canonical).strip()
    label = re.sub(r"^General\s+", "", label)
    label = re.sub(r"\s+General$", "", label)
    return label.strip() or canonical


def _normalize_canonical_labels(
    mappings: Dict[str, Tuple[str, str, str]]
) -> Dict[str, Tuple[str, str, str]]:
    """
    Apply the cleaned label only when every canonical that maps to it shares
    one macro-genre.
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

# ============================================================================
# DERIVED LOOKUPS
# ============================================================================
GENRE_TO_MACRO: Dict[str, str] = {
    canonical: macro
    for macro, canonical, _original_variant in GENRE_MAPPINGS.values()
}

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
