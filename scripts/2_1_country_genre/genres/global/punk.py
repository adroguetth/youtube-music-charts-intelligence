"""
Punk
============================================================================
Punk rock and its hardcore, pop-punk, and adjacent DIY derivatives.

Metadata
--------
MACRO       : "Punk"
LEVEL       : "global"
REGION      : "Global"
COUNTRY     : None
DIASPORA    : ["Global"]
LANGUAGE    : ["English", "Spanish", "Portuguese", "French"]
ERA         : "1970s–present"

Features
--------
- Maps aliases and spelling variants of "Punk" to the canonical (`Punk`, canonical genre, original variant) tuple.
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
- **Classification**: global (supranational) because the category applies across regions and is not tied to a single country.
- **Taxonomy**: the macro string must match `MACRO_GENRES` exactly; spacing, hyphens, and diacritics are significant.
- **Merge**: mappings are merged into `genres.GENRE_MAPPINGS` at package import time and consumed by `genre_detector.detect_genre()`.

Author: Alfonso Droguett
Repository: https://github.com/adroguetth/youtube-music-charts-intelligence
Email: adroguett.consultor@gmail.com
"""

from typing import Dict, Tuple


# =============================================================================
# PUNK — CANONICAL MAPPING TABLE
# =============================================================================
# Keys are normalized source labels; values are the canonical
# (macro_genre, canonical_genre, original_variant) tuples consumed by `detect_genre()`.

GENRE_MAPPINGS: Dict[str, Tuple[str, str, str]] = {
    ###############################################################################
    # Punk
    ###############################################################################

    ## General punk
    'punk': ('Punk', 'Punk', 'punk'),
    'punk rock': ('Punk', 'Punk', 'punk rock'),
    'punk-rock': ('Punk', 'Punk', 'punk-rock'),

    ## Hardcore punk
    'hardcore punk': ('Punk', 'Hardcore Punk', 'hardcore punk'),
    'hardcore-punk': ('Punk', 'Hardcore Punk', 'hardcore-punk'),
    'hardcore': ('Punk', 'Hardcore Punk', 'hardcore'),
    'hard-core': ('Punk', 'Hardcore Punk', 'hard-core'),

    ## Pop punk / Happy Punk
    'pop punk': ('Punk', 'Pop Punk', 'pop punk'),
    'pop-punk': ('Punk', 'Pop Punk', 'pop-punk'),
    'punk pop': ('Punk', 'Pop Punk', 'punk pop'),
    'punk-pop': ('Punk', 'Pop Punk', 'punk-pop'),
    'happy punk': ('Punk', 'Pop Punk', 'happy punk'),
    'happy-punk': ('Punk', 'Pop Punk', 'happy-punk'),

    ## Ska punk
    'ska punk': ('Punk', 'Ska Punk', 'ska punk'),
    'ska-punk': ('Punk', 'Ska Punk', 'ska-punk'),

    ## Folk punk / Celtic punk
    'celtic punk': ('Punk', 'Folk Punk / Celtic Punk', 'celtic punk'),
    'folk punk': ('Punk', 'Folk Punk / Celtic Punk', 'folk punk'),

    ## Anarcho-punk
    'anarcho-punk': ('Punk', 'Anarcho-Punk', 'anarcho-punk'),
    'anarchopunk': ('Punk', 'Anarcho-Punk', 'anarchopunk'),

    ## Crust punk / D-beat
    'crust punk': ('Punk', 'Crust Punk / D-Beat', 'crust punk'),
    'crust': ('Punk', 'Crust Punk / D-Beat', 'crust'),
    'd-beat': ('Punk', 'Crust Punk / D-Beat', 'd-beat'),
    'dbeat': ('Punk', 'Crust Punk / D-Beat', 'dbeat'),

    ## Street punk
    'street punk': ('Punk', 'Street Punk', 'street punk'),
    'streetpunk': ('Punk', 'Street Punk', 'streetpunk'),

    ## Horror punk
    'horror punk': ('Punk', 'Horror Punk', 'horror punk'),

    ## Garage punk
    'garage punk': ('Punk', 'Garage Punk', 'garage punk'),
    'garage-punk': ('Punk', 'Garage Punk', 'garage-punk'),

    ## Cowpunk
    'cowpunk': ('Punk', 'Cowpunk', 'cowpunk'),
    'cow punk': ('Punk', 'Cowpunk', 'cow punk'),

    ## Deathrock
    'deathrock': ('Punk', 'Deathrock', 'deathrock'),
    'death rock': ('Punk', 'Deathrock', 'death rock'),

    ## Psychobilly
    'psychobilly': ('Punk', 'Psychobilly', 'psychobilly'),

    ## Punk blues
    'punk blues': ('Punk', 'Punk Blues', 'punk blues'),

    ## Queercore / Riot grrrl
    'riot grrrl': ('Punk', 'Queercore / Riot Grrrl', 'riot grrrl'),
    'queercore': ('Punk', 'Queercore / Riot Grrrl', 'queercore'),
    'taqwacore': ('Punk', 'Queercore / Riot Grrrl', 'taqwacore'),
}
