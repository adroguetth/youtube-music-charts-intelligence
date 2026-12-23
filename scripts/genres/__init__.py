"""
Shared Genres - Canonical Genre Taxonomy
============================================================================
Single source of truth for the raw genre mappings shared by Script 2.1
(artist metadata enrichment) and Script 2.2 (song catalog resolution).

The package merges the global macro tables (`scripts.genres.global`) and the
regional macro tables (`scripts.genres.regional`) into one dictionary and
derives the canonical-genre to macro-genre lookup.

Features
--------
- Merges every global and regional leaf mapping module once at import time.
- Cleans catch-all canonical labels (`General ...`, trailing parentheticals)
  when the cleanup does not create a cross-macro collision.
- Derives `GENRE_TO_MACRO` from the merged mapping table, so the genre is
  primary and the macro-genre is never maintained separately.
- Deterministic merge order: global modules first, then regional modules.
- Pure data package: no I/O, no network calls, and no side effects beyond
  building the merged dictionary once at import time.

Dependencies
--------
- Internal: `.global`, `.regional`.
- External: importlib, re, typing (stdlib).
- Downstream: `scripts.2_1_country_genre.genres`,
  `scripts.2_2_song_catalog.genres`.

Requirements
------------
- The repository root must be importable so `scripts.genres` resolves.

Notes
-----
- **Duplicate policy**: source labels are unique across the leaf modules.
  The merge order is global -> regional; if a duplicate ever appears, the
  regional entry wins.
- **Dynamic import of `global`**: `global` is a Python keyword, so the
  subpackage is loaded through `importlib.import_module(".global", __name__)`.
- Script-specific taxonomy bookkeeping (`macro_genres.py`, `macro_levels.py`,
  `regional_macros.py`, `stopwords.py`, `country_generic_remap.py`) stays in
  each script's own `genres` package.

Author: Alfonso Droguett
Repository: https://github.com/adroguetth/youtube-music-charts-intelligence
Email: adroguett.consultor@gmail.com
"""

import importlib
import re
from typing import Dict, Tuple

# ============================================================================
# MERGED GENRE MAPPINGS
# ============================================================================
# `global` is a reserved keyword and cannot appear in a normal import
# statement, so both subpackages are loaded dynamically.
_GLOBAL_PACKAGE = importlib.import_module(".global", __name__)
_REGIONAL_PACKAGE = importlib.import_module(".regional", __name__)

GENRE_MAPPINGS: Dict[str, Tuple[str, str, str]] = {}
GENRE_MAPPINGS.update(_GLOBAL_PACKAGE.GENRE_MAPPINGS)
GENRE_MAPPINGS.update(_REGIONAL_PACKAGE.GENRE_MAPPINGS)


# ============================================================================
# CANONICAL LABEL CLEANUP
# ============================================================================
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


# ============================================================================
# PUBLIC API
# ============================================================================
__all__ = [
    "GENRE_MAPPINGS",
    "GENRE_TO_MACRO",
]
