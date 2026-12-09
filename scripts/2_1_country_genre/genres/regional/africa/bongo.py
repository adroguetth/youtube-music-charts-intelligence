"""
Bongo
============================================================================
Tanzanian bongo and the precursor scene of Bongo Flava.

Metadata
--------
MACRO       : "Bongo"
LEVEL       : "regional"
REGION      : "Africa"
COUNTRY     : "Tanzania"
DIASPORA    : ["Nigeria", "Ghana", "South Africa", "Kenya", "Tanzania", "Angola"]
LANGUAGE    : ["Swahili"]
ERA         : "1970s–present"

Features
--------
- Maps aliases and spelling variants of "Bongo" to the canonical (`Bongo`, canonical genre, original variant) tuple.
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
- **Classification**: regional (Africa) because the scene's influence crosses national borders and diaspora communities.
- **Taxonomy**: the macro string must match `MACRO_GENRES` exactly; spacing, hyphens, and diacritics are significant.
- **Merge**: mappings are merged into `genres.GENRE_MAPPINGS` at package import time and consumed by `genre_detector.detect_genre()`.

Author: Alfonso Droguett
Repository: https://github.com/adroguetth/youtube-music-charts-intelligence
Email: adroguett.consultor@gmail.com
"""

from typing import Dict, Tuple


# =============================================================================
# BONGO — CANONICAL MAPPING TABLE
# =============================================================================
# Keys are normalized source labels; values are the canonical
# (macro_genre, canonical_genre, original_variant) tuples consumed by `detect_genre()`.

GENRE_MAPPINGS: Dict[str, Tuple[str, str, str]] = {
    ###############################################################################
    # BONGO (Tanzania) [Precursor of Bongo Flava]
    ###############################################################################

    ## Bongo General (English / Swahili)
    'bongo': ('Bongo', 'Bongo General (English / Swahili)', 'bongo'),
    'tanzanian bongo': ('Bongo', 'Bongo General (English / Swahili)', 'tanzanian bongo'),
    'bongo music': ('Bongo', 'Bongo General (English / Swahili)', 'bongo music'),

    ## Subgenres
    'bongo classic': ('Bongo', 'Bongo Classic', 'bongo classic'),
    'bongo modern': ('Bongo', 'Bongo Modern', 'bongo modern'),
    'bongo pop': ('Bongo', 'Bongo Pop', 'bongo pop'),
    'bongo dance': ('Bongo', 'Bongo Dance', 'bongo dance'),
    'bongo r&b': ('Bongo', 'Bongo R&B', 'bongo r&b'),
    'bongo hip hop': ('Bongo', 'Bongo Hip Hop', 'bongo hip hop'),

    ## By region
    'dar es salaam bongo': ('Bongo', 'Dar Es Salaam Bongo', 'dar es salaam bongo'),
    'arusha bongo': ('Bongo', 'Arusha Bongo', 'arusha bongo'),
    'mwanza bongo': ('Bongo', 'Mwanza Bongo', 'mwanza bongo'),
    'zanzibar bongo': ('Bongo', 'Zanzibar Bongo', 'zanzibar bongo'),

    ## In Swahili
    'bongo flava ya zamani': ('Bongo', 'Bongo Flava Ya Zamani', 'bongo flava ya zamani'),
    'muziki wa bongo': ('Bongo', 'Muziki Wa Bongo', 'muziki wa bongo'),
    'bongo beats': ('Bongo', 'Bongo Beats', 'bongo beats'),
}
