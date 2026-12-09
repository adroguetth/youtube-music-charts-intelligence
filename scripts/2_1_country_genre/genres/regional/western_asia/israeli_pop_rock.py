"""
Israeli Pop/Rock
============================================================================
Israeli pop/rock, Mizrahi, and the local Hebrew-language industry.

Metadata
--------
MACRO       : "Israeli Pop/Rock"
LEVEL       : "regional"
REGION      : "Western Asia"
COUNTRY     : "Israel"
DIASPORA    : ["Turkey", "Lebanon", "Egypt", "Israel", "United Arab Emirates"]
LANGUAGE    : ["Hebrew", "Arabic", "English"]
ERA         : "1960s–present"

Features
--------
- Maps aliases and spelling variants of "Israeli Pop/Rock" to the canonical (`Israeli Pop/Rock`, canonical genre, original variant) tuple.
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
- **Classification**: regional (Western Asia) because the scene's influence crosses national borders and diaspora communities.
- **Taxonomy**: the macro string must match `MACRO_GENRES` exactly; spacing, hyphens, and diacritics are significant.
- **Merge**: mappings are merged into `genres.GENRE_MAPPINGS` at package import time and consumed by `genre_detector.detect_genre()`.

Author: Alfonso Droguett
Repository: https://github.com/adroguetth/youtube-music-charts-intelligence
Email: adroguett.consultor@gmail.com
"""

from typing import Dict, Tuple


# =============================================================================
# ISRAELI POP/ROCK — CANONICAL MAPPING TABLE
# =============================================================================
# Keys are normalized source labels; values are the canonical
# (macro_genre, canonical_genre, original_variant) tuples consumed by `detect_genre()`.

GENRE_MAPPINGS: Dict[str, Tuple[str, str, str]] = {
    ###############################################################################
    # Israeli Pop/Rock
    ###############################################################################

    ## General Israeli Pop
    'israeli pop': ('Israeli Pop/Rock', 'General Israeli Pop', 'israeli pop'),
    'israel pop': ('Israeli Pop/Rock', 'General Israeli Pop', 'israel pop'),
    'pop israelí': ('Israeli Pop/Rock', 'General Israeli Pop', 'pop israelí'),
    'pop ivri': ('Israeli Pop/Rock', 'General Israeli Pop', 'pop ivri'),

    ## Mizrahi pop (oriental)
    'mizrahi': ('Israeli Pop/Rock', 'Mizrahi Pop (Oriental)', 'mizrahi'),
    'mizrahi pop': ('Israeli Pop/Rock', 'Mizrahi Pop (Oriental)', 'mizrahi pop'),
    'musika mizrahit': ('Israeli Pop/Rock', 'Mizrahi Pop (Oriental)', 'musika mizrahit'),
    'oriental pop israelí': ('Israeli Pop/Rock', 'Mizrahi Pop (Oriental)', 'oriental pop israelí'),

    ## Israeli rock
    'israeli rock': ('Israeli Pop/Rock', 'Israeli Rock', 'israeli rock'),
    'israel rock': ('Israeli Pop/Rock', 'Israeli Rock', 'israel rock'),
    'rock israelí': ('Israeli Pop/Rock', 'Israeli Rock', 'rock israelí'),

    ### Israeli rock subgenres
    'israeli alternative rock': ('Israeli Pop/Rock', 'Israeli Rock', 'israeli alternative rock'),
    'israeli indie rock': ('Israeli Pop/Rock', 'Israeli Rock', 'israeli indie rock'),
    'israeli punk': ('Israeli Pop/Rock', 'Israeli Rock', 'israeli punk'),
    'israeli metal': ('Israeli Pop/Rock', 'Israeli Rock', 'israeli metal'),
    'tel aviv rock': ('Israeli Pop/Rock', 'Israeli Rock', 'tel aviv rock'),

    ## Israeli hip hop
    'israeli hip hop': ('Israeli Pop/Rock', 'Israeli Hip Hop', 'israeli hip hop'),
    'israeli rap': ('Israeli Pop/Rock', 'Israeli Hip Hop', 'israeli rap'),
    'rap israelí': ('Israeli Pop/Rock', 'Israeli Hip Hop', 'rap israelí'),

    ## Israeli folk
    'israeli folk': ('Israeli Pop/Rock', 'Israeli Folk', 'israeli folk'),
    'israeli folk pop': ('Israeli Pop/Rock', 'Israeli Folk', 'israeli folk pop'),

    ## Israeli Mediterranean
    'israeli mediterranean': ('Israeli Pop/Rock', 'Israeli Mediterranean', 'israeli mediterranean'),
    'yemenite pop': ('Israeli Pop/Rock', 'Israeli Mediterranean', 'yemenite pop'),

    ## Israeli pop by era
    'israeli pop 80s': ('Israeli Pop/Rock', 'Israeli Pop By Era', 'israeli pop 80s'),
    'israeli pop 90s': ('Israeli Pop/Rock', 'Israeli Pop By Era', 'israeli pop 90s'),
    'israeli pop 2000s': ('Israeli Pop/Rock', 'Israeli Pop By Era', 'israeli pop 2000s'),
    'israeli pop 2010s': ('Israeli Pop/Rock', 'Israeli Pop By Era', 'israeli pop 2010s'),
    'israeli pop 2020s': ('Israeli Pop/Rock', 'Israeli Pop By Era', 'israeli pop 2020s'),

    ## Israeli pop by region
    'tel aviv pop': ('Israeli Pop/Rock', 'Israeli Pop By Region', 'tel aviv pop'),
    'jerusalem pop': ('Israeli Pop/Rock', 'Israeli Pop By Region', 'jerusalem pop'),
    'haifa pop': ('Israeli Pop/Rock', 'Israeli Pop By Region', 'haifa pop'),
}
