"""
Timorese Pop/Rock
============================================================================
Timorese pop/rock from Timor-Leste.

Metadata
--------
MACRO       : "Timorese Pop/Rock"
LEVEL       : "regional"
REGION      : "Southeast Asia"
COUNTRY     : "Timor-Leste"
DIASPORA    : ["Timor-Leste", "Thailand", "Vietnam", "Philippines", "Indonesia",
                "Malaysia", "Singapore"]
LANGUAGE    : ["Tetum", "Portuguese"]
ERA         : "2000s–present"

Features
--------
- Maps aliases and spelling variants of "Timorese Pop/Rock" to the canonical (`Timorese Pop/Rock`, canonical genre, original variant) tuple.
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
# TIMORESE POP/ROCK — CANONICAL MAPPING TABLE
# =============================================================================
# Keys are normalized source labels; values are the canonical
# (macro_genre, canonical_genre, original_variant) tuples consumed by `detect_genre()`.

GENRE_MAPPINGS: Dict[str, Tuple[str, str, str]] = {
    ###############################################################################
    # Timorese Pop/Rock (Timor-Leste)
    ###############################################################################

    ## Timorese Pop General (English / Tetum / Portuguese)
    'timorese pop': ('Timorese Pop/Rock', 'Timorese Pop', 'timorese pop'),
    'timor pop': ('Timorese Pop/Rock', 'Timor Pop', 'timor pop'),
    'pop timorense': ('Timorese Pop/Rock', 'Pop Timorense', 'pop timorense'),
    'musica timorense': ('Timorese Pop/Rock', 'Musica Timorense', 'musica timorense'),
    'musik timor': ('Timorese Pop/Rock', 'Musik Timor', 'musik timor'),

    ## Timorese rock
    'timorese rock': ('Timorese Pop/Rock', 'Timorese Rock', 'timorese rock'),
    'timor rock': ('Timorese Pop/Rock', 'Timorese Rock', 'timor rock'),
    'rock timorense': ('Timorese Pop/Rock', 'Timorese Rock', 'rock timorense'),
    'dili rock': ('Timorese Pop/Rock', 'Timorese Rock', 'dili rock'),

    ### Timorese rock subgenres
    'timorese alternative rock': ('Timorese Pop/Rock', 'Timorese Rock', 'timorese alternative rock'),
    'timorese indie rock': ('Timorese Pop/Rock', 'Timorese Rock', 'timorese indie rock'),
    'timorese punk': ('Timorese Pop/Rock', 'Timorese Rock', 'timorese punk'),
    'timorese metal': ('Timorese Pop/Rock', 'Timorese Rock', 'timorese metal'),

    ## Timorese hip hop / Rap
    'timorese hip hop': ('Timorese Pop/Rock', 'Timorese Hip Hop / Rap', 'timorese hip hop'),
    'timorese rap': ('Timorese Pop/Rock', 'Timorese Hip Hop / Rap', 'timorese rap'),
    'dili rap': ('Timorese Pop/Rock', 'Timorese Hip Hop / Rap', 'dili rap'),
    'rap timorense': ('Timorese Pop/Rock', 'Timorese Hip Hop / Rap', 'rap timorense'),

    ## Timorese folk / Traditional
    'timorese folk': ('Timorese Pop/Rock', 'Timorese Folk / Traditional', 'timorese folk'),
    'folk timorense': ('Timorese Pop/Rock', 'Timorese Folk / Traditional', 'folk timorense'),
    'likurai': ('Timorese Pop/Rock', 'Timorese Folk / Traditional', 'likurai'),
    'tebe': ('Timorese Pop/Rock', 'Timorese Folk / Traditional', 'tebe'),

    ## Portuguese / Lusophone fusion
    'timorese portuguese fusion': ('Timorese Pop/Rock', 'Portuguese / Lusophone Fusion', 'timorese portuguese fusion'),
    'lusophone fusion': ('Timorese Pop/Rock', 'Portuguese / Lusophone Fusion', 'lusophone fusion'),
    'fado timorense': ('Timorese Pop/Rock', 'Portuguese / Lusophone Fusion', 'fado timorense'),

    ## Austronesian fusion
    'austronesian fusion': ('Timorese Pop/Rock', 'Austronesian Fusion', 'austronesian fusion'),
    'timorese island fusion': ('Timorese Pop/Rock', 'Austronesian Fusion', 'timorese island fusion'),

    ## Timorese pop by region
    'dili pop': ('Timorese Pop/Rock', 'Timorese Pop By Region', 'dili pop'),
    'baucau pop': ('Timorese Pop/Rock', 'Timorese Pop By Region', 'baucau pop'),
    'same pop': ('Timorese Pop/Rock', 'Timorese Pop By Region', 'same pop'),
    'ocussi pop': ('Timorese Pop/Rock', 'Timorese Pop By Region', 'ocussi pop'),

    ## Post-independence Timorese music
    'post independence timor music': ('Timorese Pop/Rock', 'Post-Independence Timorese Music', 'post independence timor music'),
    'timor leste contemporary': ('Timorese Pop/Rock', 'Post-Independence Timorese Music', 'timor leste contemporary'),

    ## Timorese resistance / protest
    'timorese protest music': ('Timorese Pop/Rock', 'Timorese Resistance / Protest', 'timorese protest music'),
    'resistencia music': ('Timorese Pop/Rock', 'Timorese Resistance / Protest', 'resistencia music'),
}
