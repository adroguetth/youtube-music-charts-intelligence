"""
Torres Strait Islander Pop/Rock
============================================================================
Torres Strait Islander pop/rock and the Australian Indigenous scene.

Metadata
--------
MACRO       : "Torres Strait Islander Pop/Rock"
LEVEL       : "regional"
REGION      : "Oceania"
COUNTRY     : "Australia"
DIASPORA    : ["Australia", "New Zealand", "Papua New Guinea", "Fiji", "Samoa"]
LANGUAGE    : ["English", "Torres Strait Creole"]
ERA         : "1990s–present"

Features
--------
- Maps aliases and spelling variants of "Torres Strait Islander Pop/Rock" to the canonical (`Torres Strait Islander Pop/Rock`, canonical genre, original variant) tuple.
- Covers scene-specific subgenres, regional spellings, and diaspora usage where applicable.
- Normalizes English, Spanish, and source-language labels when present.

Dependencies
------------
- Internal: none (leaf data module).
- External: none (pure Python).
- Downstream: `genres/__init__.py` (merge), `genre_detector` (via
  `GENRE_MAPPINGS`).

Requirements
------------
- None.

Notes
-----
- **Classification**: regional (Oceania) because the scene's influence crosses national borders and diaspora communities.
- **Taxonomy**: the macro string must match `MACRO_GENRES` exactly; spacing, hyphens, and diacritics are significant.
- **Merge**: mappings are merged into `genres.GENRE_MAPPINGS` at package import time and consumed by `genre_detector.detect_genre()`.

Author: Alfonso Droguett
Repository: https://github.com/adroguetth/youtube-music-charts-intelligence
Email: adroguett.consultor@gmail.com
"""

from typing import Dict, Tuple


# =============================================================================
# TORRES STRAIT ISLANDER POP/ROCK — CANONICAL MAPPING TABLE
# =============================================================================
# Keys are normalized source labels; values are the canonical
# (macro_genre, canonical_genre, original_variant) tuples consumed by `detect_genre()`.

GENRE_MAPPINGS: Dict[str, Tuple[str, str, str]] = {
    ###############################################################################
    # Torres Strait Islander Pop/Rock
    ###############################################################################

    ## Torres Strait Islander General
    'torres strait pop': ('Torres Strait Islander Pop/Rock', 'Torres Strait Islander General', 'torres strait pop'),
    'tsi pop': ('Torres Strait Islander Pop/Rock', 'Torres Strait Islander General', 'tsi pop'),
    'islander pop': ('Torres Strait Islander Pop/Rock', 'Torres Strait Islander General', 'islander pop'),
    'pop del estrecho de torres': ('Torres Strait Islander Pop/Rock', 'Torres Strait Islander General', 'pop del estrecho de torres'),

    ## Torres Strait Rock
    'torres strait rock': ('Torres Strait Islander Pop/Rock', 'Torres Strait Rock', 'torres strait rock'),
    'tsi rock': ('Torres Strait Islander Pop/Rock', 'Torres Strait Rock', 'tsi rock'),

    ## Torres Strait Hip Hop / Rap
    'torres strait hip hop': ('Torres Strait Islander Pop/Rock', 'Torres Strait Hip Hop / Rap', 'torres strait hip hop'),
    'tsi rap': ('Torres Strait Islander Pop/Rock', 'Torres Strait Hip Hop / Rap', 'tsi rap'),

    ## Fusion with traditional dance
    'warup fusion': ('Torres Strait Islander Pop/Rock', 'Fusion with Traditional Dance', 'warup fusion'),
    'kaber fusion': ('Torres Strait Islander Pop/Rock', 'Fusion with Traditional Dance', 'kaber fusion'),

    ## In Torres Strait language
    'ailan pop': ('Torres Strait Islander Pop/Rock', 'In Torres Strait Language', 'ailan pop'),
    'yumi musik': ('Torres Strait Islander Pop/Rock', 'In Torres Strait Language', 'yumi musik'),
}
