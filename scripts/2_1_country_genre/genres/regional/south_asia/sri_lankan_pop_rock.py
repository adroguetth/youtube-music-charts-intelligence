"""
Sri Lankan Pop/Rock
============================================================================
Sri Lankan pop/rock, baila, and the local Sinhala/Tamil scenes.

Metadata
--------
MACRO       : "Sri Lankan Pop/Rock"
LEVEL       : "regional"
REGION      : "South Asia"
COUNTRY     : "Sri Lanka"
DIASPORA    : ["India", "Pakistan", "Bangladesh", "Nepal", "Sri Lanka"]
LANGUAGE    : ["Sinhala", "Tamil", "English"]
ERA         : "1970s–present"

Features
--------
- Maps aliases and spelling variants of "Sri Lankan Pop/Rock" to the canonical (`Sri Lankan Pop/Rock`, canonical genre, original variant) tuple.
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
- **Classification**: regional (South Asia) because the scene's influence crosses national borders and diaspora communities.
- **Taxonomy**: the macro string must match `MACRO_GENRES` exactly; spacing, hyphens, and diacritics are significant.
- **Merge**: mappings are merged into `genres.GENRE_MAPPINGS` at package import time and consumed by `genre_detector.detect_genre()`.

Author: Alfonso Droguett
Repository: https://github.com/adroguetth/youtube-music-charts-intelligence
Email: adroguett.consultor@gmail.com
"""

from typing import Dict, Tuple


# =============================================================================
# SRI LANKAN POP/ROCK — CANONICAL MAPPING TABLE
# =============================================================================
# Keys are normalized source labels; values are the canonical
# (macro_genre, canonical_genre, original_variant) tuples consumed by `detect_genre()`.

GENRE_MAPPINGS: Dict[str, Tuple[str, str, str]] = {
    ###############################################################################
    # Sri Lankan Pop/Rock
    ###############################################################################

    ## Sri Lankan Pop General (English / Sinhala / Tamil)
    'sri lankan pop': ('Sri Lankan Pop/Rock', 'Sri Lankan Pop', 'sri lankan pop'),
    'srilankan pop': ('Sri Lankan Pop/Rock', 'Srilankan Pop', 'srilankan pop'),
    'lanka pop': ('Sri Lankan Pop/Rock', 'Lanka Pop', 'lanka pop'),
    'pop ceilán': ('Sri Lankan Pop/Rock', 'Pop Ceilán', 'pop ceilán'),
    'sinhala pop': ('Sri Lankan Pop/Rock', 'Sinhala Pop', 'sinhala pop'),
    'tamil pop sri lanka': ('Sri Lankan Pop/Rock', 'Tamil Pop Sri Lanka', 'tamil pop sri lanka'),
    'sri lanka baila': ('Sri Lankan Pop/Rock', 'Sri Lanka Baila', 'sri lanka baila'),

    ## Baila (core genre)
    'baila': ('Sri Lankan Pop/Rock', 'Baila (Core Genre)', 'baila'),
    'sri lankan baila': ('Sri Lankan Pop/Rock', 'Baila (Core Genre)', 'sri lankan baila'),
    'baila music': ('Sri Lankan Pop/Rock', 'Baila (Core Genre)', 'baila music'),
    'kaffirinha': ('Sri Lankan Pop/Rock', 'Baila (Core Genre)', 'kaffirinha'),

    ## Sri Lankan rock
    'sri lankan rock': ('Sri Lankan Pop/Rock', 'Sri Lankan Rock', 'sri lankan rock'),
    'lanka rock': ('Sri Lankan Pop/Rock', 'Sri Lankan Rock', 'lanka rock'),
    'colombo rock': ('Sri Lankan Pop/Rock', 'Sri Lankan Rock', 'colombo rock'),
    'sinhala rock': ('Sri Lankan Pop/Rock', 'Sri Lankan Rock', 'sinhala rock'),

    ### Rock subgenres
    'sri lankan alternative rock': ('Sri Lankan Pop/Rock', 'Sri Lankan Rock', 'sri lankan alternative rock'),
    'sri lankan indie rock': ('Sri Lankan Pop/Rock', 'Sri Lankan Rock', 'sri lankan indie rock'),
    'sri lankan metal': ('Sri Lankan Pop/Rock', 'Sri Lankan Rock', 'sri lankan metal'),
    'sri lankan punk': ('Sri Lankan Pop/Rock', 'Sri Lankan Rock', 'sri lankan punk'),

    ## Sri Lankan hip hop / Rap
    'sri lankan hip hop': ('Sri Lankan Pop/Rock', 'Sri Lankan Hip Hop / Rap', 'sri lankan hip hop'),
    'sri lankan rap': ('Sri Lankan Pop/Rock', 'Sri Lankan Hip Hop / Rap', 'sri lankan rap'),
    'colombo rap': ('Sri Lankan Pop/Rock', 'Sri Lankan Hip Hop / Rap', 'colombo rap'),
    'sinhala rap': ('Sri Lankan Pop/Rock', 'Sri Lankan Hip Hop / Rap', 'sinhala rap'),
    'tamil rap sri lanka': ('Sri Lankan Pop/Rock', 'Sri Lankan Hip Hop / Rap', 'tamil rap sri lanka'),

    ## Sri Lankan R&B
    'sri lankan r&b': ('Sri Lankan Pop/Rock', 'Sri Lankan R&B', 'sri lankan r&b'),
    'sri lankan rnb': ('Sri Lankan Pop/Rock', 'Sri Lankan R&B', 'sri lankan rnb'),

    ## Traditional fused music
    'sri lankan folk': ('Sri Lankan Pop/Rock', 'Sri Lankan Folk', 'sri lankan folk'),
    'sinhala folk': ('Sri Lankan Pop/Rock', 'Sinhala Folk', 'sinhala folk'),
    'vannam': ('Sri Lankan Pop/Rock', 'Vannam', 'vannam'),
    'virindu': ('Sri Lankan Pop/Rock', 'Virindu', 'virindu'),
    'nurthi': ('Sri Lankan Pop/Rock', 'Nurthi', 'nurthi'),

    ## Sri Lankan fusion
    'sri lankan fusion': ('Sri Lankan Pop/Rock', 'Sri Lankan Fusion', 'sri lankan fusion'),
    'lanka fusion': ('Sri Lankan Pop/Rock', 'Sri Lankan Fusion', 'lanka fusion'),

    ## Sri Lankan pop by region
    'colombo pop': ('Sri Lankan Pop/Rock', 'Sri Lankan Pop By Region', 'colombo pop'),
    'kandy pop': ('Sri Lankan Pop/Rock', 'Sri Lankan Pop By Region', 'kandy pop'),
    'galle pop': ('Sri Lankan Pop/Rock', 'Sri Lankan Pop By Region', 'galle pop'),
    'jaffna pop': ('Sri Lankan Pop/Rock', 'Sri Lankan Pop By Region', 'jaffna pop'),

    ## Sri Lankan OST
    'sri lankan ost': ('Sri Lankan Pop/Rock', 'Sri Lankan OST', 'sri lankan ost'),
    'sri lankan cinema songs': ('Sri Lankan Pop/Rock', 'Sri Lankan OST', 'sri lankan cinema songs'),

    ## Sri Lankan pop by era
    'sri lankan pop 80s': ('Sri Lankan Pop/Rock', 'Sri Lankan Pop By Era', 'sri lankan pop 80s'),
    'sri lankan pop 90s': ('Sri Lankan Pop/Rock', 'Sri Lankan Pop By Era', 'sri lankan pop 90s'),
    'sri lankan pop 2000s': ('Sri Lankan Pop/Rock', 'Sri Lankan Pop By Era', 'sri lankan pop 2000s'),
    'sri lankan pop 2010s': ('Sri Lankan Pop/Rock', 'Sri Lankan Pop By Era', 'sri lankan pop 2010s'),
    'classic sri lankan pop': ('Sri Lankan Pop/Rock', 'Sri Lankan Pop By Era', 'classic sri lankan pop'),
}
