"""
Bruneian Pop/Rock
============================================================================
Bruneian pop/rock and the small domestic scene.

Metadata
--------
MACRO       : "Bruneian Pop/Rock"
LEVEL       : "regional"
REGION      : "Southeast Asia"
COUNTRY     : "Brunei"
DIASPORA    : ["Brunei", "Thailand", "Vietnam", "Philippines", "Indonesia",
                "Malaysia", "Singapore"]
LANGUAGE    : ["Malay", "English"]
ERA         : "1990s–present"

Features
--------
- Maps aliases and spelling variants of "Bruneian Pop/Rock" to the canonical (`Bruneian Pop/Rock`, canonical genre, original variant) tuple.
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
- **Classification**: regional (Southeast Asia) because the scene's influence crosses national borders and diaspora communities.
- **Taxonomy**: the macro string must match `MACRO_GENRES` exactly; spacing, hyphens, and diacritics are significant.
- **Merge**: mappings are merged into `genres.GENRE_MAPPINGS` at package import time and consumed by `genre_detector.detect_genre()`.

Author: Alfonso Droguett
Repository: https://github.com/adroguetth/youtube-music-charts-intelligence
Email: adroguett.consultor@gmail.com
"""

from typing import Dict, Tuple


# =============================================================================
# BRUNEIAN POP/ROCK — CANONICAL MAPPING TABLE
# =============================================================================
# Keys are normalized source labels; values are the canonical
# (macro_genre, canonical_genre, original_variant) tuples consumed by `detect_genre()`.

GENRE_MAPPINGS: Dict[str, Tuple[str, str, str]] = {
    ###############################################################################
    # Bruneian Pop/Rock
    ###############################################################################

    ## General Bruneian Pop (English / Malay)
    'bruneian pop': ('Bruneian Pop/Rock', 'General Bruneian Pop (English / Malay)', 'bruneian pop'),
    'brunei pop': ('Bruneian Pop/Rock', 'General Bruneian Pop (English / Malay)', 'brunei pop'),
    'pop bruneano': ('Bruneian Pop/Rock', 'General Bruneian Pop (English / Malay)', 'pop bruneano'),
    'musik brunei': ('Bruneian Pop/Rock', 'General Bruneian Pop (English / Malay)', 'musik brunei'),

    ## Bruneian rock
    'bruneian rock': ('Bruneian Pop/Rock', 'Bruneian Rock', 'bruneian rock'),
    'brunei rock': ('Bruneian Pop/Rock', 'Bruneian Rock', 'brunei rock'),
    'rock bruneano': ('Bruneian Pop/Rock', 'Bruneian Rock', 'rock bruneano'),

    ### Bruneian rock subgenres
    'bruneian alternative rock': ('Bruneian Pop/Rock', 'Bruneian Rock', 'bruneian alternative rock'),
    'bruneian indie rock': ('Bruneian Pop/Rock', 'Bruneian Rock', 'bruneian indie rock'),
    'bruneian metal': ('Bruneian Pop/Rock', 'Bruneian Rock', 'bruneian metal'),
    'bruneian punk': ('Bruneian Pop/Rock', 'Bruneian Rock', 'bruneian punk'),

    ## Bruneian hip hop / Rap
    'bruneian hip hop': ('Bruneian Pop/Rock', 'Bruneian Hip Hop / Rap', 'bruneian hip hop'),
    'bruneian rap': ('Bruneian Pop/Rock', 'Bruneian Hip Hop / Rap', 'bruneian rap'),
    'brunei rap': ('Bruneian Pop/Rock', 'Bruneian Hip Hop / Rap', 'brunei rap'),

    ## Bruneian R&B
    'bruneian r&b': ('Bruneian Pop/Rock', 'Bruneian R&B', 'bruneian r&b'),
    'bruneian rnb': ('Bruneian Pop/Rock', 'Bruneian R&B', 'bruneian rnb'),

    ## Bruneian folk / Traditional
    'bruneian folk': ('Bruneian Pop/Rock', 'Bruneian Folk / Traditional', 'bruneian folk'),
    'brunei traditional': ('Bruneian Pop/Rock', 'Bruneian Folk / Traditional', 'brunei traditional'),
    'jipin': ('Bruneian Pop/Rock', 'Bruneian Folk / Traditional', 'jipin'),
    'adai-adai': ('Bruneian Pop/Rock', 'Bruneian Folk / Traditional', 'adai-adai'),

    ## Bruneian fusion
    'bruneian fusion': ('Bruneian Pop/Rock', 'Bruneian Fusion', 'bruneian fusion'),
    'brunei fusion': ('Bruneian Pop/Rock', 'Bruneian Fusion', 'brunei fusion'),

    ## Bruneian pop by region
    'bandar seri begawan pop': ('Bruneian Pop/Rock', 'Bruneian Pop By Region', 'bandar seri begawan pop'),
    'kuala belait pop': ('Bruneian Pop/Rock', 'Bruneian Pop By Region', 'kuala belait pop'),
    'tutong pop': ('Bruneian Pop/Rock', 'Bruneian Pop By Region', 'tutong pop'),
}
