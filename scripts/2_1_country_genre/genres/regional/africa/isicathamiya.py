"""
Isicathamiya
============================================================================
South African isicathamiya and its a cappella choral tradition.

Metadata
--------
MACRO       : "Isicathamiya"
LEVEL       : "regional"
REGION      : "Africa"
COUNTRY     : "South Africa"
DIASPORA    : ["Nigeria", "Ghana", "South Africa", "Kenya", "Tanzania", "Angola"]
LANGUAGE    : ["Zulu"]
ERA         : "1900s–present"

Features
--------
- Maps aliases and spelling variants of "Isicathamiya" to the canonical (`Isicathamiya`, canonical genre, original variant) tuple.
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
# ISICATHAMIYA — CANONICAL MAPPING TABLE
# =============================================================================
# Keys are normalized source labels; values are the canonical
# (macro_genre, canonical_genre, original_variant) tuples consumed by `detect_genre()`.

GENRE_MAPPINGS: Dict[str, Tuple[str, str, str]] = {
    ###############################################################################
    # ISICATHAMIYA (South Africa)
    ###############################################################################

    ## Isicathamiya General (English / Zulu)
    'isicathamiya': ('Isicathamiya', 'Isicathamiya General (English / Zulu)', 'isicathamiya'),
    'south african isicathamiya': ('Isicathamiya', 'Isicathamiya General (English / Zulu)', 'south african isicathamiya'),
    'zulu isicathamiya': ('Isicathamiya', 'Isicathamiya General (English / Zulu)', 'zulu isicathamiya'),
    'isicathamiya music': ('Isicathamiya', 'Isicathamiya General (English / Zulu)', 'isicathamiya music'),
    'cothoza music': ('Isicathamiya', 'Isicathamiya General (English / Zulu)', 'cothoza music'),

    ## Subgenres
    'isicathamiya classic': ('Isicathamiya', 'Isicathamiya Classic', 'isicathamiya classic'),
    'isicathamiya modern': ('Isicathamiya', 'Isicathamiya Modern', 'isicathamiya modern'),
    'isicathamiya pop': ('Isicathamiya', 'Isicathamiya Pop', 'isicathamiya pop'),
    'isicathamiya gospel': ('Isicathamiya', 'Isicathamiya Gospel', 'isicathamiya gospel'),

    ## By region
    'durban isicathamiya': ('Isicathamiya', 'Durban Isicathamiya', 'durban isicathamiya'),
    'johannesburg isicathamiya': ('Isicathamiya', 'Johannesburg Isicathamiya', 'johannesburg isicathamiya'),
    'kzn isicathamiya': ('Isicathamiya', 'Kzn Isicathamiya', 'kzn isicathamiya'),

    ## In Zulu
    'ingoma yesicathamiya': ('Isicathamiya', 'Ingoma Yesicathamiya', 'ingoma yesicathamiya'),
    'umculo wesizulu': ('Isicathamiya', 'Umculo Wesizulu', 'umculo wesizulu'),
}
