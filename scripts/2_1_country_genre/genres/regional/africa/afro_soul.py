"""
Afro-soul
============================================================================
South African Afro-soul and contemporary African soul/R&B.

Metadata
--------
MACRO       : "Afro-soul"
LEVEL       : "regional"
REGION      : "Africa"
COUNTRY     : "South Africa"
DIASPORA    : ["Nigeria", "Ghana", "South Africa", "Kenya", "Tanzania", "Angola"]
LANGUAGE    : ["English", "Zulu", "Xhosa"]
ERA         : "2000s–present"

Features
--------
- Maps aliases and spelling variants of "Afro-soul" to the canonical (`Afro-soul`, canonical genre, original variant) tuple.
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
# AFRO-SOUL — CANONICAL MAPPING TABLE
# =============================================================================
# Keys are normalized source labels; values are the canonical
# (macro_genre, canonical_genre, original_variant) tuples consumed by `detect_genre()`.

GENRE_MAPPINGS: Dict[str, Tuple[str, str, str]] = {
    ###############################################################################
    # AFRO-SOUL (South Africa)
    ###############################################################################

    ## Afro-soul General (English / Zulu / Xhosa)
    'afro soul': ('Afro-soul', 'Afro-Soul General (English / Zulu / Xhosa)', 'afro soul'),
    'afrosoul': ('Afro-soul', 'Afro-Soul General (English / Zulu / Xhosa)', 'afrosoul'),
    'south african afro soul': ('Afro-soul', 'Afro-Soul General (English / Zulu / Xhosa)', 'south african afro soul'),
    'afro soul music': ('Afro-soul', 'Afro-Soul General (English / Zulu / Xhosa)', 'afro soul music'),

    ## Subgenres
    'afro soul classic': ('Afro-soul', 'Afro Soul Classic', 'afro soul classic'),
    'afro soul modern': ('Afro-soul', 'Afro Soul Modern', 'afro soul modern'),
    'afro soul pop': ('Afro-soul', 'Afro Soul Pop', 'afro soul pop'),
    'afro soul r&b': ('Afro-soul', 'Afro Soul R&B', 'afro soul r&b'),

    ## Fusion
    'afro soul fusion': ('Afro-soul', 'Afro Soul Fusion', 'afro soul fusion'),
    'afro soul jazz': ('Afro-soul', 'Afro Soul Jazz', 'afro soul jazz'),
    'afro soul gospel': ('Afro-soul', 'Afro Soul Gospel', 'afro soul gospel'),

    ## By region
    'johannesburg afro soul': ('Afro-soul', 'Johannesburg Afro Soul', 'johannesburg afro soul'),
    'cape town afro soul': ('Afro-soul', 'Cape Town Afro Soul', 'cape town afro soul'),
    'durban afro soul': ('Afro-soul', 'Durban Afro Soul', 'durban afro soul'),

    ## In Zulu / Xhosa
    'umculo we afro soul': ('Afro-soul', 'In Zulu / Xhosa', 'umculo we afro soul'),
    'afro soul yaseMzantsi': ('Afro-soul', 'afro soul yaseMzantsi', 'afro soul yaseMzantsi'),
}
