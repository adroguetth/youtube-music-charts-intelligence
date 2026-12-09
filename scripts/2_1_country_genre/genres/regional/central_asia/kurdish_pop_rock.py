"""
Kurdish Pop/Rock
============================================================================
Kurdish pop/rock from Kurdistan and the diaspora.

Metadata
--------
MACRO       : "Kurdish Pop/Rock"
LEVEL       : "regional"
REGION      : "Central Asia"
COUNTRY     : None
DIASPORA    : ["Kazakhstan", "Uzbekistan", "Kurdistan", "Balochistan"]
LANGUAGE    : ["Kurdish", "Turkish", "Arabic"]
ERA         : "1990s–present"

Features
--------
- Maps aliases and spelling variants of "Kurdish Pop/Rock" to the canonical (`Kurdish Pop/Rock`, canonical genre, original variant) tuple.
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
- **Classification**: regional (Central Asia) because the scene's influence crosses national borders and diaspora communities.
- **Taxonomy**: the macro string must match `MACRO_GENRES` exactly; spacing, hyphens, and diacritics are significant.
- **Merge**: mappings are merged into `genres.GENRE_MAPPINGS` at package import time and consumed by `genre_detector.detect_genre()`.

Author: Alfonso Droguett
Repository: https://github.com/adroguetth/youtube-music-charts-intelligence
Email: adroguett.consultor@gmail.com
"""

from typing import Dict, Tuple


# =============================================================================
# KURDISH POP/ROCK — CANONICAL MAPPING TABLE
# =============================================================================
# Keys are normalized source labels; values are the canonical
# (macro_genre, canonical_genre, original_variant) tuples consumed by `detect_genre()`.

GENRE_MAPPINGS: Dict[str, Tuple[str, str, str]] = {
    ###############################################################################
    # Kurdish Pop/Rock (Kurdistan / Diaspora)
    ###############################################################################

    ## Kurdish Pop General (English / Kurdish)
    'kurdish pop': ('Kurdish Pop/Rock', 'Kurdish Pop General (English / Kurdish)', 'kurdish pop'),
    'kurdî pop': ('Kurdish Pop/Rock', 'Kurdish Pop General (English / Kurdish)', 'kurdî pop'),
    'pop kurdo': ('Kurdish Pop/Rock', 'Kurdish Pop General (English / Kurdish)', 'pop kurdo'),
    'muzîka kurdî': ('Kurdish Pop/Rock', 'Kurdish Pop General (English / Kurdish)', 'muzîka kurdî'),
    'strana kurdî': ('Kurdish Pop/Rock', 'Kurdish Pop General (English / Kurdish)', 'strana kurdî'),

    ## Modern Kurdish pop / Diaspora
    'kurdish diaspora pop': ('Kurdish Pop/Rock', 'Modern Kurdish Pop / Diaspora', 'kurdish diaspora pop'),
    'modern kurdish pop': ('Kurdish Pop/Rock', 'Modern Kurdish Pop / Diaspora', 'modern kurdish pop'),
    'contemporary kurdish music': ('Kurdish Pop/Rock', 'Modern Kurdish Pop / Diaspora', 'contemporary kurdish music'),

    ## Kurdish rock
    'kurdish rock': ('Kurdish Pop/Rock', 'Kurdish Rock', 'kurdish rock'),
    'kurdî rock': ('Kurdish Pop/Rock', 'Kurdish Rock', 'kurdî rock'),
    'rock kurdo': ('Kurdish Pop/Rock', 'Kurdish Rock', 'rock kurdo'),

    ### Kurdish rock subgenres
    'kurdish alternative rock': ('Kurdish Pop/Rock', 'Kurdish Rock', 'kurdish alternative rock'),
    'kurdish indie rock': ('Kurdish Pop/Rock', 'Kurdish Rock', 'kurdish indie rock'),
    'kurdish metal': ('Kurdish Pop/Rock', 'Kurdish Rock', 'kurdish metal'),
    'kurdish punk': ('Kurdish Pop/Rock', 'Kurdish Rock', 'kurdish punk'),

    ## Kurdish hip hop / Rap
    'kurdish hip hop': ('Kurdish Pop/Rock', 'Kurdish Hip Hop / Rap', 'kurdish hip hop'),
    'kurdish rap': ('Kurdish Pop/Rock', 'Kurdish Hip Hop / Rap', 'kurdish rap'),
    'rap kurdî': ('Kurdish Pop/Rock', 'Kurdish Hip Hop / Rap', 'rap kurdî'),

    ## Kurdish R&B
    'kurdish r&b': ('Kurdish Pop/Rock', 'Kurdish R&B', 'kurdish r&b'),
    'kurdish rnb': ('Kurdish Pop/Rock', 'Kurdish R&B', 'kurdish rnb'),

    ## Traditional fusion music
    'kurdish folk': ('Kurdish Pop/Rock', 'Kurdish Folk', 'kurdish folk'),
    'folk kurdo': ('Kurdish Pop/Rock', 'Folk Kurdo', 'folk kurdo'),
    'dengbêj fusion': ('Kurdish Pop/Rock', 'Dengbêj Fusion', 'dengbêj fusion'),
    'saz fusion': ('Kurdish Pop/Rock', 'Saz Fusion', 'saz fusion'),
    'temir fusion': ('Kurdish Pop/Rock', 'Temir Fusion', 'temir fusion'),
    'def fusion': ('Kurdish Pop/Rock', 'Def Fusion', 'def fusion'),

    ## Kurdish fusion
    'kurdish fusion': ('Kurdish Pop/Rock', 'Kurdish Fusion', 'kurdish fusion'),

    ## Kurdish pop by region
    'bakur pop': ('Kurdish Pop/Rock', 'Kurdish Pop By Region', 'bakur pop'),          # North (Turkey)
    'bashur pop': ('Kurdish Pop/Rock', 'Kurdish Pop By Region', 'bashur pop'),        # South (Iraq)
    'rojhilat pop': ('Kurdish Pop/Rock', 'Kurdish Pop By Region', 'rojhilat pop'),    # East (Iran)
    'rojava pop': ('Kurdish Pop/Rock', 'Kurdish Pop By Region', 'rojava pop'),        # West (Syria)
    'diyarbakir pop': ('Kurdish Pop/Rock', 'Kurdish Pop By Region', 'diyarbakir pop'),
    'sulaymaniyah pop': ('Kurdish Pop/Rock', 'Kurdish Pop By Region', 'sulaymaniyah pop'),
    'erbil pop': ('Kurdish Pop/Rock', 'Kurdish Pop By Region', 'erbil pop'),
    'kermanshah pop': ('Kurdish Pop/Rock', 'Kurdish Pop By Region', 'kermanshah pop'),

    ## Kurdish OST
    'kurdish ost': ('Kurdish Pop/Rock', 'Kurdish OST', 'kurdish ost'),
    'kurdish film music': ('Kurdish Pop/Rock', 'Kurdish OST', 'kurdish film music'),

    ## Kurdish pop by era
    'kurdish pop 80s': ('Kurdish Pop/Rock', 'Kurdish Pop By Era', 'kurdish pop 80s'),
    'kurdish pop 90s': ('Kurdish Pop/Rock', 'Kurdish Pop By Era', 'kurdish pop 90s'),
    'kurdish pop 2000s': ('Kurdish Pop/Rock', 'Kurdish Pop By Era', 'kurdish pop 2000s'),
    'kurdish pop 2010s': ('Kurdish Pop/Rock', 'Kurdish Pop By Era', 'kurdish pop 2010s'),
    'kurdish pop 2020s': ('Kurdish Pop/Rock', 'Kurdish Pop By Era', 'kurdish pop 2020s'),
    'classic kurdish pop': ('Kurdish Pop/Rock', 'Kurdish Pop By Era', 'classic kurdish pop'),
}
