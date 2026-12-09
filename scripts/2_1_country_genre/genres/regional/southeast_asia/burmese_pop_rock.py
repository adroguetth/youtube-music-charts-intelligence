"""
Burmese Pop/Rock
============================================================================
Burmese pop/rock from Myanmar.

Metadata
--------
MACRO       : "Burmese Pop/Rock"
LEVEL       : "regional"
REGION      : "Southeast Asia"
COUNTRY     : "Myanmar"
DIASPORA    : ["Myanmar", "Thailand", "Vietnam", "Philippines", "Indonesia",
                "Malaysia", "Singapore"]
LANGUAGE    : ["Burmese"]
ERA         : "1980s–present"

Features
--------
- Maps aliases and spelling variants of "Burmese Pop/Rock" to the canonical (`Burmese Pop/Rock`, canonical genre, original variant) tuple.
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
# BURMESE POP/ROCK — CANONICAL MAPPING TABLE
# =============================================================================
# Keys are normalized source labels; values are the canonical
# (macro_genre, canonical_genre, original_variant) tuples consumed by `detect_genre()`.

GENRE_MAPPINGS: Dict[str, Tuple[str, str, str]] = {
    ###############################################################################
    # Burmese Pop/Rock (Myanmar)
    ###############################################################################

    ## Burmese Pop General (English / Burmese)
    'burmese pop': ('Burmese Pop/Rock', 'Burmese Pop General (English / Burmese)', 'burmese pop'),
    'myanmar pop': ('Burmese Pop/Rock', 'Burmese Pop General (English / Burmese)', 'myanmar pop'),
    'pop birmano': ('Burmese Pop/Rock', 'Burmese Pop General (English / Burmese)', 'pop birmano'),
    'myanma thachin': ('Burmese Pop/Rock', 'Burmese Pop General (English / Burmese)', 'myanma thachin'),

    ## Modern Burmese pop
    'modern burmese pop': ('Burmese Pop/Rock', 'Modern Burmese Pop', 'modern burmese pop'),
    'contemporary myanmar pop': ('Burmese Pop/Rock', 'Modern Burmese Pop', 'contemporary myanmar pop'),
    'myanmar pop post coup': ('Burmese Pop/Rock', 'Modern Burmese Pop', 'myanmar pop post coup'),

    ## Burmese rock
    'burmese rock': ('Burmese Pop/Rock', 'Burmese Rock', 'burmese rock'),
    'myanmar rock': ('Burmese Pop/Rock', 'Burmese Rock', 'myanmar rock'),
    'yangon rock': ('Burmese Pop/Rock', 'Burmese Rock', 'yangon rock'),

    ### Burmese rock subgenres
    'burmese alternative rock': ('Burmese Pop/Rock', 'Burmese Rock', 'burmese alternative rock'),
    'burmese indie rock': ('Burmese Pop/Rock', 'Burmese Rock', 'burmese indie rock'),
    'burmese metal': ('Burmese Pop/Rock', 'Burmese Rock', 'burmese metal'),
    'burmese punk': ('Burmese Pop/Rock', 'Burmese Rock', 'burmese punk'),

    ## Burmese hip hop / Rap
    'burmese hip hop': ('Burmese Pop/Rock', 'Burmese Hip Hop / Rap', 'burmese hip hop'),
    'burmese rap': ('Burmese Pop/Rock', 'Burmese Hip Hop / Rap', 'burmese rap'),
    'yangon rap': ('Burmese Pop/Rock', 'Burmese Hip Hop / Rap', 'yangon rap'),
    'myanmar rap': ('Burmese Pop/Rock', 'Burmese Hip Hop / Rap', 'myanmar rap'),

    ## Burmese R&B
    'burmese r&b': ('Burmese Pop/Rock', 'Burmese R&B', 'burmese r&b'),
    'burmese rnb': ('Burmese Pop/Rock', 'Burmese R&B', 'burmese rnb'),

    ## Traditional fused music
    'burmese folk': ('Burmese Pop/Rock', 'Burmese Folk', 'burmese folk'),
    'myanmar traditional': ('Burmese Pop/Rock', 'Myanmar Traditional', 'myanmar traditional'),
    'mahagita': ('Burmese Pop/Rock', 'Mahagita', 'mahagita'),
    'yodaya': ('Burmese Pop/Rock', 'Yodaya', 'yodaya'),
    'mandat': ('Burmese Pop/Rock', 'Mandat', 'mandat'),

    ## Burmese fusion
    'burmese fusion': ('Burmese Pop/Rock', 'Burmese Fusion', 'burmese fusion'),
    'myanmar fusion': ('Burmese Pop/Rock', 'Burmese Fusion', 'myanmar fusion'),

    ## Burmese pop by region
    'yangon pop': ('Burmese Pop/Rock', 'Burmese Pop By Region', 'yangon pop'),
    'mandalay pop': ('Burmese Pop/Rock', 'Burmese Pop By Region', 'mandalay pop'),
    'naypyidaw pop': ('Burmese Pop/Rock', 'Burmese Pop By Region', 'naypyidaw pop'),

    ## Burmese OST
    'burmese ost': ('Burmese Pop/Rock', 'Burmese OST', 'burmese ost'),
    'myanmar movie songs': ('Burmese Pop/Rock', 'Burmese OST', 'myanmar movie songs'),

    ## Burmese pop by era
    'burmese pop 80s': ('Burmese Pop/Rock', 'Burmese Pop By Era', 'burmese pop 80s'),
    'burmese pop 90s': ('Burmese Pop/Rock', 'Burmese Pop By Era', 'burmese pop 90s'),
    'burmese pop 2000s': ('Burmese Pop/Rock', 'Burmese Pop By Era', 'burmese pop 2000s'),
    'burmese pop 2010s': ('Burmese Pop/Rock', 'Burmese Pop By Era', 'burmese pop 2010s'),
    'classic burmese pop': ('Burmese Pop/Rock', 'Burmese Pop By Era', 'classic burmese pop'),
}
