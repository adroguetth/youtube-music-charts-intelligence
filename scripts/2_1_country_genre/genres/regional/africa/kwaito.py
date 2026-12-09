"""
Kwaito
============================================================================
South African kwaito and the post-apartheid urban scene.

Metadata
--------
MACRO       : "Kwaito"
LEVEL       : "regional"
REGION      : "Africa"
COUNTRY     : "South Africa"
DIASPORA    : ["Nigeria", "Ghana", "South Africa", "Kenya", "Tanzania", "Angola"]
LANGUAGE    : ["Zulu", "English", "Afrikaans"]
ERA         : "1990s–present"

Features
--------
- Maps aliases and spelling variants of "Kwaito" to the canonical (`Kwaito`, canonical genre, original variant) tuple.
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
# KWAITO — CANONICAL MAPPING TABLE
# =============================================================================
# Keys are normalized source labels; values are the canonical
# (macro_genre, canonical_genre, original_variant) tuples consumed by `detect_genre()`.

GENRE_MAPPINGS: Dict[str, Tuple[str, str, str]] = {
    ###############################################################################
    # KWAITO (South Africa)
    ###############################################################################

    ## Kwaito General (English / Zulu / Sotho)
    'kwaito': ('Kwaito', 'Kwaito General (English / Zulu / Sotho)', 'kwaito'),
    'south african kwaito': ('Kwaito', 'Kwaito General (English / Zulu / Sotho)', 'south african kwaito'),
    'kwaito music': ('Kwaito', 'Kwaito General (English / Zulu / Sotho)', 'kwaito music'),
    'umculo wekwaito': ('Kwaito', 'Kwaito General (English / Zulu / Sotho)', 'umculo wekwaito'),

    ## Subgenres
    'kwaito classic': ('Kwaito', 'Kwaito Classic', 'kwaito classic'),
    'kwaito modern': ('Kwaito', 'Kwaito Modern', 'kwaito modern'),
    'kwaito house': ('Kwaito', 'Kwaito House', 'kwaito house'),
    'kwaito pop': ('Kwaito', 'Kwaito Pop', 'kwaito pop'),
    'kwaito dance': ('Kwaito', 'Kwaito Dance', 'kwaito dance'),
    'kwaito gospel': ('Kwaito', 'Kwaito Gospel', 'kwaito gospel'),

    ## Fusion
    'kwaito fusion': ('Kwaito', 'Kwaito Fusion', 'kwaito fusion'),
    'kwaito hip hop': ('Kwaito', 'Kwaito Hip Hop', 'kwaito hip hop'),
    'kwaito amapiano': ('Kwaito', 'Kwaito Amapiano', 'kwaito amapiano'),

    ## By region
    'soweto kwaito': ('Kwaito', 'Soweto Kwaito', 'soweto kwaito'),
    'johannesburg kwaito': ('Kwaito', 'Johannesburg Kwaito', 'johannesburg kwaito'),
    'pretoria kwaito': ('Kwaito', 'Pretoria Kwaito', 'pretoria kwaito'),
    'durban kwaito': ('Kwaito', 'Durban Kwaito', 'durban kwaito'),
    'cape town kwaito': ('Kwaito', 'Cape Town Kwaito', 'cape town kwaito'),

    ## In Zulu / Sotho / Tsotsitaal
    'kwaito tsotsitaal': ('Kwaito', 'In Zulu / Sotho / Tsotsitaal', 'kwaito tsotsitaal'),
    'kwaito kasi': ('Kwaito', 'In Zulu / Sotho / Tsotsitaal', 'kwaito kasi'),
    'mmino wa kwaito': ('Kwaito', 'In Zulu / Sotho / Tsotsitaal', 'mmino wa kwaito'),
}
