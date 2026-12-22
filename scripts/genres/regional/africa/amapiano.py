"""
Amapiano
============================================================================
South African amapiano and its deep-house/log-drum ecosystem.

Metadata
--------
MACRO       : "Amapiano"
LEVEL       : "regional"
REGION      : "Africa"
COUNTRY     : "South Africa"
DIASPORA    : ["Nigeria", "Ghana", "South Africa", "Kenya", "Tanzania", "Angola"]
LANGUAGE    : ["Zulu", "English", "Tsonga"]
ERA         : "2010s–present"

Features
--------
- Maps aliases and spelling variants of "Amapiano" to the canonical (`Amapiano`, canonical genre, original variant) tuple.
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
# AMAPIANO — CANONICAL MAPPING TABLE
# =============================================================================
# Keys are normalized source labels; values are the canonical
# (macro_genre, canonical_genre, original_variant) tuples consumed by `detect_genre()`.

GENRE_MAPPINGS: Dict[str, Tuple[str, str, str]] = {
    ###############################################################################
    # AMAPIANO (South Africa)
    ###############################################################################

    ## Amapiano General (English / Zulu / Xhosa / Sotho)
    'amapiano': ('Amapiano', 'Amapiano', 'amapiano'),
    'ama piano': ('Amapiano', 'Ama Piano', 'ama piano'),
    'south african house': ('Amapiano', 'South African House', 'south african house'),
    'sa house': ('Amapiano', 'Sa House', 'sa house'),
    'piano music sa': ('Amapiano', 'Piano Music Sa', 'piano music sa'),

    ## Main subgenres
    'amapiano clásico': ('Amapiano', 'Amapiano Classic', 'amapiano clásico'),
    'amapiano classic': ('Amapiano', 'Amapiano Classic', 'amapiano classic'),
    'amapiano log drum': ('Amapiano', 'Amapiano Log Drum', 'amapiano log drum'),
    'amapiano logdrum': ('Amapiano', 'Amapiano Log Drum', 'amapiano logdrum'),
    'amapiano piano': ('Amapiano', 'Amapiano Piano', 'amapiano piano'),
    'private school amapiano': ('Amapiano', 'Private School Amapiano', 'private school amapiano'),
    'soulful amapiano': ('Amapiano', 'Soulful Amapiano', 'soulful amapiano'),
    'amapiano soul': ('Amapiano', 'Amapiano Soul', 'amapiano soul'),
    'amapiano deep': ('Amapiano', 'Amapiano Deep', 'amapiano deep'),

    ## Related styles
    'gqom': ('Amapiano', 'Gqom', 'gqom'),  # Harder variant, but sometimes separate
    'gqom music': ('Amapiano', 'Gqom Music', 'gqom music'),
    'durban sound': ('Amapiano', 'Durban Sound', 'durban sound'),
    'durban house': ('Amapiano', 'Durban House', 'durban house'),
    'bacardi house': ('Amapiano', 'Bacardi House', 'bacardi house'),

    ## Fusions
    'amapiano rap': ('Amapiano', 'Amapiano Rap', 'amapiano rap'),
    'amapiano hip hop': ('Amapiano', 'Amapiano Hip Hop', 'amapiano hip hop'),
    'amapiano pop': ('Amapiano', 'Amapiano Pop', 'amapiano pop'),
    'amapiano afrobeat': ('Amapiano', 'Amapiano Afrobeat', 'amapiano afrobeat'),
    'amapiano r&b': ('Amapiano', 'Amapiano R&B', 'amapiano r&b'),

    ## By region
    'johannesburg amapiano': ('Amapiano', 'Johannesburg Amapiano', 'johannesburg amapiano'),
    'pretoria amapiano': ('Amapiano', 'Pretoria Amapiano', 'pretoria amapiano'),
    'durban amapiano': ('Amapiano', 'Durban Amapiano', 'durban amapiano'),
    'cape town amapiano': ('Amapiano', 'Cape Town Amapiano', 'cape town amapiano'),
    'soweto amapiano': ('Amapiano', 'Soweto Amapiano', 'soweto amapiano'),

    ## In local languages
    'umculo we amapiano': ('Amapiano', 'Umculo We Amapiano', 'umculo we amapiano'), # Zulu
    'amapiano yase gauteng': ('Amapiano', 'Amapiano Yase Gauteng', 'amapiano yase gauteng'),
    'amapiano kasi': ('Amapiano', 'Amapiano Kasi', 'amapiano kasi'), # Township
}
