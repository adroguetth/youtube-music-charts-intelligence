"""
Siberian Indigenous Pop/Rock
============================================================================
Siberian Indigenous pop/rock from Yakutia, Tuva, Buryatia, Khakassia, and neighbouring regions.

Metadata
--------
MACRO       : "Siberian Indigenous Pop/Rock"
LEVEL       : "regional"
REGION      : "North Asia"
COUNTRY     : "Russia"
DIASPORA    : ["Russia", "Mongolia"]
LANGUAGE    : ["Sakha", "Tuvan", "Buryat", "Russian"]
ERA         : "1990s–present"

Features
--------
- Maps aliases and spelling variants of "Siberian Indigenous Pop/Rock" to the canonical (`Siberian Indigenous Pop/Rock`, canonical genre, original variant) tuple.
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
- **Classification**: regional (North Asia) because the scene's influence crosses national borders and diaspora communities.
- **Taxonomy**: the macro string must match `MACRO_GENRES` exactly; spacing, hyphens, and diacritics are significant.
- **Merge**: mappings are merged into `genres.GENRE_MAPPINGS` at package import time and consumed by `genre_detector.detect_genre()`.

Author: Alfonso Droguett
Repository: https://github.com/adroguetth/youtube-music-charts-intelligence
Email: adroguett.consultor@gmail.com
"""

from typing import Dict, Tuple


# =============================================================================
# SIBERIAN INDIGENOUS POP/ROCK — CANONICAL MAPPING TABLE
# =============================================================================
# Keys are normalized source labels; values are the canonical
# (macro_genre, canonical_genre, original_variant) tuples consumed by `detect_genre()`.

GENRE_MAPPINGS: Dict[str, Tuple[str, str, str]] = {
    ###############################################################################
    # Siberian Indigenous Pop/Rock (Yakutia, Tuva, Buryatia, Khakassia)
    ###############################################################################

    ## Siberian Indigenous Pop General (English / Indigenous languages)
    'siberian indigenous pop': ('Siberian Indigenous Pop/Rock', 'Siberian Indigenous Pop', 'siberian indigenous pop'),
    'siberian native music': ('Siberian Indigenous Pop/Rock', 'Siberian Native Music', 'siberian native music'),
    'pop indígena siberiano': ('Siberian Indigenous Pop/Rock', 'Pop Indígena Siberiano', 'pop indígena siberiano'),

    ## Yakut (Sakha) Pop / Rock
    'yakut pop': ('Siberian Indigenous Pop/Rock', 'Yakut (Sakha) Pop / Rock', 'yakut pop'),
    'sakha pop': ('Siberian Indigenous Pop/Rock', 'Yakut (Sakha) Pop / Rock', 'sakha pop'),
    'yakut rock': ('Siberian Indigenous Pop/Rock', 'Yakut (Sakha) Pop / Rock', 'yakut rock'),
    'sakha rock': ('Siberian Indigenous Pop/Rock', 'Yakut (Sakha) Pop / Rock', 'sakha rock'),
    'khomus fusion': ('Siberian Indigenous Pop/Rock', 'Yakut (Sakha) Pop / Rock', 'khomus fusion'),
    'yakut metal': ('Siberian Indigenous Pop/Rock', 'Yakut (Sakha) Pop / Rock', 'yakut metal'),
    'sakha hip hop': ('Siberian Indigenous Pop/Rock', 'Yakut (Sakha) Pop / Rock', 'sakha hip hop'),

    ## Tuvan Pop / Rock
    'tuvan pop': ('Siberian Indigenous Pop/Rock', 'Tuvan Pop / Rock', 'tuvan pop'),
    'tyva pop': ('Siberian Indigenous Pop/Rock', 'Tuvan Pop / Rock', 'tyva pop'),
    'tuvan rock': ('Siberian Indigenous Pop/Rock', 'Tuvan Pop / Rock', 'tuvan rock'),
    'tyva rock': ('Siberian Indigenous Pop/Rock', 'Tuvan Pop / Rock', 'tyva rock'),
    'khoomei rock': ('Siberian Indigenous Pop/Rock', 'Tuvan Pop / Rock', 'khoomei rock'),
    'tuvan throat singing fusion': ('Siberian Indigenous Pop/Rock', 'Tuvan Pop / Rock', 'tuvan throat singing fusion'),
    'tuvan metal': ('Siberian Indigenous Pop/Rock', 'Tuvan Pop / Rock', 'tuvan metal'),

    ## Buryat Pop / Rock
    'buryat pop': ('Siberian Indigenous Pop/Rock', 'Buryat Pop / Rock', 'buryat pop'),
    'buryat rock': ('Siberian Indigenous Pop/Rock', 'Buryat Pop / Rock', 'buryat rock'),
    'buryat fusion': ('Siberian Indigenous Pop/Rock', 'Buryat Pop / Rock', 'buryat fusion'),
    'buryat folk': ('Siberian Indigenous Pop/Rock', 'Buryat Pop / Rock', 'buryat folk'),

    ## Khakass Pop / Rock
    'khakass pop': ('Siberian Indigenous Pop/Rock', 'Khakass Pop / Rock', 'khakass pop'),
    'khakass rock': ('Siberian Indigenous Pop/Rock', 'Khakass Pop / Rock', 'khakass rock'),
    'khakass fusion': ('Siberian Indigenous Pop/Rock', 'Khakass Pop / Rock', 'khakass fusion'),

    ## Other indigenous groups (Evenki, Chukchi, etc.)
    'evenki pop': ('Siberian Indigenous Pop/Rock', 'Evenki Pop', 'evenki pop'),
    'chukchi pop': ('Siberian Indigenous Pop/Rock', 'Chukchi Pop', 'chukchi pop'),
    'nanai pop': ('Siberian Indigenous Pop/Rock', 'Nanai Pop', 'nanai pop'),
    'udyge pop': ('Siberian Indigenous Pop/Rock', 'Udyge Pop', 'udyge pop'),

    ## Siberian Indigenous hip hop / Rap
    'siberian indigenous hip hop': ('Siberian Indigenous Pop/Rock', 'Siberian Indigenous Hip Hop / Rap', 'siberian indigenous hip hop'),
    'siberian indigenous rap': ('Siberian Indigenous Pop/Rock', 'Siberian Indigenous Hip Hop / Rap', 'siberian indigenous rap'),
    'yakut rap': ('Siberian Indigenous Pop/Rock', 'Siberian Indigenous Hip Hop / Rap', 'yakut rap'),
    'tuvan rap': ('Siberian Indigenous Pop/Rock', 'Siberian Indigenous Hip Hop / Rap', 'tuvan rap'),
    'buryat rap': ('Siberian Indigenous Pop/Rock', 'Siberian Indigenous Hip Hop / Rap', 'buryat rap'),

    ## Siberian Indigenous fusion
    'siberian indigenous fusion': ('Siberian Indigenous Pop/Rock', 'Siberian Indigenous Fusion', 'siberian indigenous fusion'),
    'arctic fusion': ('Siberian Indigenous Pop/Rock', 'Siberian Indigenous Fusion', 'arctic fusion'),
    'taiga fusion': ('Siberian Indigenous Pop/Rock', 'Siberian Indigenous Fusion', 'taiga fusion'),

    ## Siberian Indigenous pop by region
    'yakutsk pop': ('Siberian Indigenous Pop/Rock', 'Siberian Indigenous Pop By Region', 'yakutsk pop'),
    'kyzyl pop': ('Siberian Indigenous Pop/Rock', 'Siberian Indigenous Pop By Region', 'kyzyl pop'),
    'ulan-ude pop': ('Siberian Indigenous Pop/Rock', 'Siberian Indigenous Pop By Region', 'ulan-ude pop'),
    'abakan pop': ('Siberian Indigenous Pop/Rock', 'Siberian Indigenous Pop By Region', 'abakan pop'),

    ## Siberian Indigenous OST
    'siberian indigenous ost': ('Siberian Indigenous Pop/Rock', 'Siberian Indigenous OST', 'siberian indigenous ost'),
    'siberian indigenous film music': ('Siberian Indigenous Pop/Rock', 'Siberian Indigenous OST', 'siberian indigenous film music'),

    ## Siberian Indigenous pop by era
    'siberian indigenous pop 80s': ('Siberian Indigenous Pop/Rock', 'Siberian Indigenous Pop By Era', 'siberian indigenous pop 80s'),
    'siberian indigenous pop 90s': ('Siberian Indigenous Pop/Rock', 'Siberian Indigenous Pop By Era', 'siberian indigenous pop 90s'),
    'siberian indigenous pop 2000s': ('Siberian Indigenous Pop/Rock', 'Siberian Indigenous Pop By Era', 'siberian indigenous pop 2000s'),
    'siberian indigenous pop 2010s': ('Siberian Indigenous Pop/Rock', 'Siberian Indigenous Pop By Era', 'siberian indigenous pop 2010s'),
    'siberian indigenous pop 2020s': ('Siberian Indigenous Pop/Rock', 'Siberian Indigenous Pop By Era', 'siberian indigenous pop 2020s'),
    'classic siberian indigenous pop': ('Siberian Indigenous Pop/Rock', 'Siberian Indigenous Pop By Era', 'classic siberian indigenous pop'),
}
