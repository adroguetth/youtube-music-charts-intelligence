"""
Karen Pop/Rock
============================================================================
Karen pop/rock from Myanmar, Thailand, and the diaspora.

Metadata
--------
MACRO       : "Karen Pop/Rock"
LEVEL       : "regional"
REGION      : "Southeast Asia"
COUNTRY     : None
DIASPORA    : ["Thailand", "Vietnam", "Philippines", "Indonesia", "Malaysia",
                "Singapore"]
LANGUAGE    : ["Karen", "Burmese", "Thai"]
ERA         : "1990s–present"

Features
--------
- Maps aliases and spelling variants of "Karen Pop/Rock" to the canonical (`Karen Pop/Rock`, canonical genre, original variant) tuple.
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
# KAREN POP/ROCK — CANONICAL MAPPING TABLE
# =============================================================================
# Keys are normalized source labels; values are the canonical
# (macro_genre, canonical_genre, original_variant) tuples consumed by `detect_genre()`.

GENRE_MAPPINGS: Dict[str, Tuple[str, str, str]] = {
    ###############################################################################
    # Karen Pop/Rock (Karen / Myanmar/Thailand / Diaspora)
    ###############################################################################

    ## Karen Pop General (English / Karen)
    'karen pop': ('Karen Pop/Rock', 'Karen Pop General (English / Karen)', 'karen pop'),
    'kayin pop': ('Karen Pop/Rock', 'Karen Pop General (English / Karen)', 'kayin pop'),
    'pop karen': ('Karen Pop/Rock', 'Karen Pop General (English / Karen)', 'pop karen'),
    'karen music': ('Karen Pop/Rock', 'Karen Pop General (English / Karen)', 'karen music'),
    'ကညီကျိာ်': ('Karen Pop/Rock', 'Karen Pop General (English / Karen)', 'ကညီကျိာ်'),

    ## Modern Karen pop / Diaspora
    'modern karen pop': ('Karen Pop/Rock', 'Modern Karen Pop / Diaspora', 'modern karen pop'),
    'contemporary karen music': ('Karen Pop/Rock', 'Modern Karen Pop / Diaspora', 'contemporary karen music'),

    ## Karen rock
    'karen rock': ('Karen Pop/Rock', 'Karen Rock', 'karen rock'),
    'kayin rock': ('Karen Pop/Rock', 'Karen Rock', 'kayin rock'),
    'rock karen': ('Karen Pop/Rock', 'Karen Rock', 'rock karen'),

    ### Karen rock subgenres
    'karen alternative rock': ('Karen Pop/Rock', 'Karen Rock', 'karen alternative rock'),
    'karen indie rock': ('Karen Pop/Rock', 'Karen Rock', 'karen indie rock'),
    'karen metal': ('Karen Pop/Rock', 'Karen Rock', 'karen metal'),

    ## Karen hip hop / Rap
    'karen hip hop': ('Karen Pop/Rock', 'Karen Hip Hop / Rap', 'karen hip hop'),
    'karen rap': ('Karen Pop/Rock', 'Karen Hip Hop / Rap', 'karen rap'),

    ## Karen R&B
    'karen r&b': ('Karen Pop/Rock', 'Karen R&B', 'karen r&b'),
    'karen rnb': ('Karen Pop/Rock', 'Karen R&B', 'karen rnb'),

    ## Traditional fusion music
    'karen folk': ('Karen Pop/Rock', 'Karen Folk', 'karen folk'),
    'hsa fusion': ('Karen Pop/Rock', 'Hsa Fusion', 'hsa fusion'),
    'pweh fusion': ('Karen Pop/Rock', 'Pweh Fusion', 'pweh fusion'),

    ## Karen fusion
    'karen fusion': ('Karen Pop/Rock', 'Karen Fusion', 'karen fusion'),

    ## Karen pop by region
    'karen state pop': ('Karen Pop/Rock', 'Karen Pop By Region', 'karen state pop'),
    'mae sot pop': ('Karen Pop/Rock', 'Karen Pop By Region', 'mae sot pop'),
    'karen diaspora pop': ('Karen Pop/Rock', 'Karen Pop By Region', 'karen diaspora pop'),

    ## Karen OST
    'karen ost': ('Karen Pop/Rock', 'Karen OST', 'karen ost'),
    'karen film music': ('Karen Pop/Rock', 'Karen OST', 'karen film music'),

    ## Karen pop by era
    'karen pop 80s': ('Karen Pop/Rock', 'Karen Pop By Era', 'karen pop 80s'),
    'karen pop 90s': ('Karen Pop/Rock', 'Karen Pop By Era', 'karen pop 90s'),
    'karen pop 2000s': ('Karen Pop/Rock', 'Karen Pop By Era', 'karen pop 2000s'),
    'karen pop 2010s': ('Karen Pop/Rock', 'Karen Pop By Era', 'karen pop 2010s'),
    'karen pop 2020s': ('Karen Pop/Rock', 'Karen Pop By Era', 'karen pop 2020s'),
    'classic karen pop': ('Karen Pop/Rock', 'Karen Pop By Era', 'classic karen pop'),
}
