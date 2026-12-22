"""
Afrobeats
============================================================================
West African Afrobeats and the contemporary Nigerian/Ghanaian diaspora scene.

Metadata
--------
MACRO       : "Afrobeats"
LEVEL       : "regional"
REGION      : "Africa"
COUNTRY     : "Nigeria"
DIASPORA    : ["Nigeria", "Ghana", "South Africa", "Kenya", "Tanzania", "Angola"]
LANGUAGE    : ["English", "Yoruba", "Pidgin"]
ERA         : "2010s–present"

Features
--------
- Maps aliases and spelling variants of "Afrobeats" to the canonical (`Afrobeats`, canonical genre, original variant) tuple.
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
# AFROBEATS — CANONICAL MAPPING TABLE
# =============================================================================
# Keys are normalized source labels; values are the canonical
# (macro_genre, canonical_genre, original_variant) tuples consumed by `detect_genre()`.

GENRE_MAPPINGS: Dict[str, Tuple[str, str, str]] = {
    ###############################################################################
    # AFRICA
    ###############################################################################

    ###############################################################################
    # AFROBEATS (West Africa)
    ###############################################################################

    ## Afrobeats General (English / Yoruba / Pidgin)
    'afrobeats': ('Afrobeats', 'Afrobeats', 'afrobeats'),
    'afro beats': ('Afrobeats', 'Afrobeats', 'afro beats'),
    'afropop': ('Afrobeats', 'Afrobeats', 'afropop'),
    'afro pop': ('Afrobeats', 'Afrobeats', 'afro pop'),
    'afrofusion': ('Afrobeats', 'Afrobeats', 'afrofusion'),
    'afro fusion': ('Afrobeats', 'Afrobeats', 'afro fusion'),
    'afro r&b': ('Afrobeats', 'Afrobeats', 'afro r&b'),
    'afro rnb': ('Afrobeats', 'Afrobeats', 'afro rnb'),
    'afro trap': ('Afrobeats', 'Afrobeats', 'afro trap'),
    'afro trap latino': ('Afrobeats', 'Afrobeats', 'afro trap latino'), # Fusion with Latin

    ## National scenes
    'naija pop': ('Afrobeats', 'Naija Pop', 'naija pop'),
    'nigerian pop': ('Afrobeats', 'Nigerian Pop', 'nigerian pop'),
    'ghanaian pop': ('Afrobeats', 'Ghanaian Pop', 'ghanaian pop'),
    'ghana hiplife': ('Afrobeats', 'Hiplife', 'ghana hiplife'),
    'hiplife': ('Afrobeats', 'Hiplife', 'hiplife'),
    'banku music': ('Afrobeats', 'Banku Music', 'banku music'),
    'azonto': ('Afrobeats', 'Azonto', 'azonto'),

    ## Subgenres and styles
    'afrohouse': ('Afrobeats', 'Afrohouse', 'afrohouse'),
    'afro house': ('Afrobeats', 'Afro House', 'afro house'),
    'afro soulful': ('Afrobeats', 'Afro Soulful', 'afro soulful'),
    'afro dancehall': ('Afrobeats', 'Afro Dancehall', 'afro dancehall'),
    'afro pop dance': ('Afrobeats', 'Afro Pop Dance', 'afro pop dance'),

    ## Fusions
    'afrobeats pop': ('Afrobeats', 'Afrobeats Pop', 'afrobeats pop'),
    'afrobeats r&b': ('Afrobeats', 'Afrobeats R&B', 'afrobeats r&b'),
    'afrobeats hip hop': ('Afrobeats', 'Afrobeats Hip Hop', 'afrobeats hip hop'),
    'afrobeats reggae': ('Afrobeats', 'Afrobeats Reggae', 'afrobeats reggae'),

    ## By region
    'lagos pop': ('Afrobeats', 'Lagos Pop', 'lagos pop'),
    'accra pop': ('Afrobeats', 'Accra Pop', 'accra pop'),
    'west african pop': ('Afrobeats', 'West African Pop', 'west african pop'),

    ## In local languages
    'musiqa naija': ('Afrobeats', 'Musiqa Naija', 'musiqa naija'), # Pidgin
    'afrobeats yoruba': ('Afrobeats', 'Afrobeats Yoruba', 'afrobeats yoruba'),
    'afrobeats pidgin': ('Afrobeats', 'Afrobeats Pidgin', 'afrobeats pidgin'),
}
