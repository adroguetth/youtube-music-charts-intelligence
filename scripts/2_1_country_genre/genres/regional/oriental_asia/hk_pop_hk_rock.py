"""
HK-Pop/HK-Rock
============================================================================
Hong Kong Cantopop, Cantorock, and the local entertainment industry.

Metadata
--------
MACRO       : "HK-Pop/HK-Rock"
LEVEL       : "regional"
REGION      : "Oriental Asia"
COUNTRY     : "Hong Kong"
DIASPORA    : ["South Korea", "Japan", "China", "Taiwan", "Hong Kong"]
LANGUAGE    : ["Cantonese", "Mandarin", "English"]
ERA         : "1970s–present"

Features
--------
- Maps aliases and spelling variants of "HK-Pop/HK-Rock" to the canonical (`HK-Pop/HK-Rock`, canonical genre, original variant) tuple.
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
- **Classification**: regional (Oriental Asia) because the scene's influence crosses national borders and diaspora communities.
- **Taxonomy**: the macro string must match `MACRO_GENRES` exactly; spacing, hyphens, and diacritics are significant.
- **Merge**: mappings are merged into `genres.GENRE_MAPPINGS` at package import time and consumed by `genre_detector.detect_genre()`.

Author: Alfonso Droguett
Repository: https://github.com/adroguetth/youtube-music-charts-intelligence
Email: adroguett.consultor@gmail.com
"""

from typing import Dict, Tuple


# =============================================================================
# HK-POP/HK-ROCK — CANONICAL MAPPING TABLE
# =============================================================================
# Keys are normalized source labels; values are the canonical
# (macro_genre, canonical_genre, original_variant) tuples consumed by `detect_genre()`.

GENRE_MAPPINGS: Dict[str, Tuple[str, str, str]] = {
    ###############################################################################
    # HK-Pop/HK-Rock (Hong Kong)
    ###############################################################################

    ## General HK-Pop
    'hkpop': ('HK-Pop/HK-Rock', 'General HK-Pop', 'hkpop'),
    'hk-pop': ('HK-Pop/HK-Rock', 'General HK-Pop', 'hk-pop'),
    'hong kong pop': ('HK-Pop/HK-Rock', 'General HK-Pop', 'hong kong pop'),
    'pop hongkongues': ('HK-Pop/HK-Rock', 'General HK-Pop', 'pop hongkongues'),

    ## Cantopop (Cantonese - Hong Kong)
    'cantopop': ('HK-Pop/HK-Rock', 'Cantopop (Cantonese - Hong Kong)', 'cantopop'),
    'canto-pop': ('HK-Pop/HK-Rock', 'Cantopop (Cantonese - Hong Kong)', 'canto-pop'),
    'cantonese pop': ('HK-Pop/HK-Rock', 'Cantopop (Cantonese - Hong Kong)', 'cantonese pop'),
    'pop cantonés hk': ('HK-Pop/HK-Rock', 'Cantopop (Cantonese - Hong Kong)', 'pop cantonés hk'),

    ## HK-Rock
    'hkrock': ('HK-Pop/HK-Rock', 'HK-Rock', 'hkrock'),
    'hk-rock': ('HK-Pop/HK-Rock', 'HK-Rock', 'hk-rock'),
    'hong kong rock': ('HK-Pop/HK-Rock', 'HK-Rock', 'hong kong rock'),
    'rock hongkongues': ('HK-Pop/HK-Rock', 'HK-Rock', 'rock hongkongues'),

    ## HK-Indie
    'hkindie': ('HK-Pop/HK-Rock', 'HK-Indie', 'hkindie'),
    'hk-indie': ('HK-Pop/HK-Rock', 'HK-Indie', 'hk-indie'),
    'hong kong indie': ('HK-Pop/HK-Rock', 'HK-Indie', 'hong kong indie'),

    ## HK-Rap
    'hkrap': ('HK-Pop/HK-Rock', 'HK-Rap', 'hkrap'),
    'hk-rap': ('HK-Pop/HK-Rock', 'HK-Rap', 'hk-rap'),
    'hong kong rap': ('HK-Pop/HK-Rock', 'HK-Rap', 'hong kong rap'),
    'cantonese rap': ('HK-Pop/HK-Rock', 'HK-Rap', 'cantonese rap'),

    ## HK-R&B
    'hkrnb': ('HK-Pop/HK-Rock', 'HK-R&B', 'hkrnb'),
    'hk-rnb': ('HK-Pop/HK-Rock', 'HK-R&B', 'hk-rnb'),
    'hong kong r&b': ('HK-Pop/HK-Rock', 'HK-R&B', 'hong kong r&b'),

    ## HK OST
    'hk ost': ('HK-Pop/HK-Rock', 'HK OST', 'hk ost'),
    'hong kong drama ost': ('HK-Pop/HK-Rock', 'HK OST', 'hong kong drama ost'),
    'hong kong movie soundtrack': ('HK-Pop/HK-Rock', 'HK OST', 'hong kong movie soundtrack'),
}
