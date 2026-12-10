"""
Uzbek Pop/Rock
============================================================================
Uzbek pop, rock, and the contemporary Uzbek scene.

Metadata
--------
MACRO       : "Uzbek Pop/Rock"
LEVEL       : "regional"
REGION      : "Central Asia"
COUNTRY     : "Uzbekistan"
DIASPORA    : ["Uzbekistan", "Kazakhstan", "Kyrgyzstan", "Tajikistan"]
LANGUAGE    : ["Uzbek", "Russian"]
ERA         : "1990s–present"

Features
--------
- Maps aliases and spelling variants of "Uzbek Pop/Rock" to the canonical
  (`Uzbek Pop/Rock`, canonical genre, original variant) tuple.
- Covers scene-specific subgenres, regional spellings, and source-language
  labels (English, Spanish, Russian, and Uzbek Cyrillic).
- Keeps the local macro separate from Anglo `Pop`/`Rock`, so generic
  `Pop` from an AI provider is localized for Uzbekistan instead of being
  stored as Western pop.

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
- **Classification**: regional (Central Asia) because the scene shares
  language and industry links with Kazakhstan, Kyrgyzstan, and Tajikistan.
- **Taxonomy**: the macro string must match `MACRO_GENRES` exactly;
  spacing, hyphens, and diacritics are significant.
- **Merge**: mappings are merged into `genres.GENRE_MAPPINGS` at package
  import time and consumed by `genre_detector.detect_genre()`.

Author: Alfonso Droguett
Repository: https://github.com/adroguetth/youtube-music-charts-intelligence
Email: adroguett.consultor@gmail.com
"""

from typing import Dict, Tuple


# =============================================================================
# UZBEK POP/ROCK — CANONICAL MAPPING TABLE
# =============================================================================
# Keys are normalized source labels; values are the canonical
# (macro_genre, canonical_genre, original_variant) tuples consumed by
# `detect_genre()`.

GENRE_MAPPINGS: Dict[str, Tuple[str, str, str]] = {
    ###############################################################################
    # Uzbek Pop/Rock — general terms
    ###############################################################################
    'uzbek pop': ('Uzbek Pop/Rock', 'Pop Uzbeko', 'uzbek pop'),
    'uzbek pop music': ('Uzbek Pop/Rock', 'Pop Uzbeko', 'uzbek pop music'),
    'pop uzbeko': ('Uzbek Pop/Rock', 'Pop Uzbeko', 'pop uzbeko'),
    'uzbekistan pop': ('Uzbek Pop/Rock', 'Pop Uzbeko', 'uzbekistan pop'),

    'uzbek rock': ('Uzbek Pop/Rock', 'Rock Uzbeko', 'uzbek rock'),
    'uzbek rock music': ('Uzbek Pop/Rock', 'Rock Uzbeko', 'uzbek rock music'),
    'rock uzbeko': ('Uzbek Pop/Rock', 'Rock Uzbeko', 'rock uzbeko'),
    'uzbekistan rock': ('Uzbek Pop/Rock', 'Rock Uzbeko', 'uzbekistan rock'),

    'uzbek indie': ('Uzbek Pop/Rock', 'Indie Rock Uzbeko', 'uzbek indie'),
    'indie uzbeko': ('Uzbek Pop/Rock', 'Indie Rock Uzbeko', 'indie uzbeko'),

    'uzbek rap': ('Uzbek Pop/Rock', 'Rap Uzbeko', 'uzbek rap'),
    'rap uzbeko': ('Uzbek Pop/Rock', 'Rap Uzbeko', 'rap uzbeko'),
    'uzbek hip hop': ('Uzbek Pop/Rock', 'Rap Uzbeko', 'uzbek hip hop'),

    'uzbek electronic': ('Uzbek Pop/Rock', 'Electrónica Uzbeka', 'uzbek electronic'),
    'electronica uzbeka': ('Uzbek Pop/Rock', 'Electrónica Uzbeka', 'electronica uzbeka'),
    'uzbek dance': ('Uzbek Pop/Rock', 'Electrónica Uzbeka', 'uzbek dance'),

    'uzbek metal': ('Uzbek Pop/Rock', 'Metal Uzbeko', 'uzbek metal'),
    'metal uzbeko': ('Uzbek Pop/Rock', 'Metal Uzbeko', 'metal uzbeko'),

    'uzbek r&b': ('Uzbek Pop/Rock', 'R&B Uzbeko', 'uzbek r&b'),
    'uzbek rnb': ('Uzbek Pop/Rock', 'R&B Uzbeko', 'uzbek rnb'),

    'uzbek folk pop': ('Uzbek Pop/Rock', 'Pop Uzbeko', 'uzbek folk pop'),
    'uzbek estrada': ('Uzbek Pop/Rock', 'Pop Uzbeko', 'uzbek estrada'),

    ###############################################################################
    # Russian variants (common in the Uzbek scene)
    ###############################################################################
    'узбекский поп': ('Uzbek Pop/Rock', 'Pop Uzbeko', 'узбекский поп'),
    'узбекский рок': ('Uzbek Pop/Rock', 'Rock Uzbeko', 'узбекский рок'),
    'узбекский рэп': ('Uzbek Pop/Rock', 'Rap Uzbeko', 'узбекский рэп'),

    ###############################################################################
    # Uzbek Latin / Cyrillic variants
    ###############################################################################
    "o'zbek pop": ('Uzbek Pop/Rock', 'Pop Uzbeko', "o'zbek pop"),
    'ozbek pop': ('Uzbek Pop/Rock', 'Pop Uzbeko', 'ozbek pop'),
    'ўзбек поп': ('Uzbek Pop/Rock', 'Pop Uzbeko', 'ўзбек поп'),
    'ўзбек рок': ('Uzbek Pop/Rock', 'Rock Uzbeko', 'ўзбек рок'),
}
