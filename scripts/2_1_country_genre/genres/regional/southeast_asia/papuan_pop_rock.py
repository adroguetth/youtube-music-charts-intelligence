"""
Papuan Pop/Rock
============================================================================
Papuan pop/rock from Papua, Indonesia, and Papua New Guinea.

Metadata
--------
MACRO       : "Papuan Pop/Rock"
LEVEL       : "regional"
REGION      : "Southeast Asia"
COUNTRY     : "Papua New Guinea"
DIASPORA    : ["Papua New Guinea", "Thailand", "Vietnam", "Philippines", "Indonesia",
                "Malaysia", "Singapore"]
LANGUAGE    : ["Tok Pisin", "Indonesian", "English"]
ERA         : "1990s–present"

Features
--------
- Maps aliases and spelling variants of "Papuan Pop/Rock" to the canonical (`Papuan Pop/Rock`, canonical genre, original variant) tuple.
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
- **Classification**: regional (Southeast Asia) because the scene's influence crosses national borders and diaspora communities.
- **Taxonomy**: the macro string must match `MACRO_GENRES` exactly; spacing, hyphens, and diacritics are significant.
- **Merge**: mappings are merged into `genres.GENRE_MAPPINGS` at package import time and consumed by `genre_detector.detect_genre()`.

Author: Alfonso Droguett
Repository: https://github.com/adroguetth/youtube-music-charts-intelligence
Email: adroguett.consultor@gmail.com
"""

from typing import Dict, Tuple


# =============================================================================
# PAPUAN POP/ROCK — CANONICAL MAPPING TABLE
# =============================================================================
# Keys are normalized source labels; values are the canonical
# (macro_genre, canonical_genre, original_variant) tuples consumed by `detect_genre()`.

GENRE_MAPPINGS: Dict[str, Tuple[str, str, str]] = {
    ###############################################################################
    # Papuan Pop/Rock (Papua / Indonesia / PNG)
    ###############################################################################

    ## Papuan Pop General (English / Indonesian / Tok Pisin)
    'papuan pop': ('Papuan Pop/Rock', 'Papuan Pop', 'papuan pop'),
    'papua pop': ('Papuan Pop/Rock', 'Papua Pop', 'papua pop'),
    'pop papuano': ('Papuan Pop/Rock', 'Pop Papuano', 'pop papuano'),
    'musik papua': ('Papuan Pop/Rock', 'Musik Papua', 'musik papua'),
    'pasin musik': ('Papuan Pop/Rock', 'Pasin Musik', 'pasin musik'),

    ## Modern Papuan pop
    'modern papuan pop': ('Papuan Pop/Rock', 'Modern Papuan Pop', 'modern papuan pop'),
    'contemporary papuan music': ('Papuan Pop/Rock', 'Modern Papuan Pop', 'contemporary papuan music'),

    ## Papuan rock
    'papuan rock': ('Papuan Pop/Rock', 'Papuan Rock', 'papuan rock'),
    'rock papuano': ('Papuan Pop/Rock', 'Papuan Rock', 'rock papuano'),

    ### Papuan rock subgenres
    'papuan alternative rock': ('Papuan Pop/Rock', 'Papuan Rock', 'papuan alternative rock'),
    'papuan indie rock': ('Papuan Pop/Rock', 'Papuan Rock', 'papuan indie rock'),
    'papuan metal': ('Papuan Pop/Rock', 'Papuan Rock', 'papuan metal'),
    'papuan punk': ('Papuan Pop/Rock', 'Papuan Rock', 'papuan punk'),

    ## Papuan reggae (very important)
    'papuan reggae': ('Papuan Pop/Rock', 'Papuan Reggae (Very Important)', 'papuan reggae'),
    'reggae papua': ('Papuan Pop/Rock', 'Papuan Reggae (Very Important)', 'reggae papua'),
    'papuan roots reggae': ('Papuan Pop/Rock', 'Papuan Reggae (Very Important)', 'papuan roots reggae'),

    ## Papuan hip hop / Rap
    'papuan hip hop': ('Papuan Pop/Rock', 'Papuan Hip Hop / Rap', 'papuan hip hop'),
    'papuan rap': ('Papuan Pop/Rock', 'Papuan Hip Hop / Rap', 'papuan rap'),
    'jayapura rap': ('Papuan Pop/Rock', 'Papuan Hip Hop / Rap', 'jayapura rap'),
    'port moresby rap': ('Papuan Pop/Rock', 'Papuan Hip Hop / Rap', 'port moresby rap'),

    ## Papuan R&B
    'papuan r&b': ('Papuan Pop/Rock', 'Papuan R&B', 'papuan r&b'),
    'papuan rnb': ('Papuan Pop/Rock', 'Papuan R&B', 'papuan rnb'),

    ## Traditional fusion music
    'papuan folk': ('Papuan Pop/Rock', 'Papuan Folk', 'papuan folk'),
    'tifa fusion': ('Papuan Pop/Rock', 'Tifa Fusion', 'tifa fusion'),
    'pikon fusion': ('Papuan Pop/Rock', 'Pikon Fusion', 'pikon fusion'),
    'kundu fusion': ('Papuan Pop/Rock', 'Kundu Fusion', 'kundu fusion'),

    ## Papuan fusion
    'papuan fusion': ('Papuan Pop/Rock', 'Papuan Fusion', 'papuan fusion'),
    'melanesian fusion': ('Papuan Pop/Rock', 'Papuan Fusion', 'melanesian fusion'),

    ## Papuan pop by region
    'jayapura pop': ('Papuan Pop/Rock', 'Papuan Pop By Region', 'jayapura pop'),
    'wamena pop': ('Papuan Pop/Rock', 'Papuan Pop By Region', 'wamena pop'),
    'merauke pop': ('Papuan Pop/Rock', 'Papuan Pop By Region', 'merauke pop'),
    'biak pop': ('Papuan Pop/Rock', 'Papuan Pop By Region', 'biak pop'),

    ## Papuan OST
    'papuan ost': ('Papuan Pop/Rock', 'Papuan OST', 'papuan ost'),
    'papuan film music': ('Papuan Pop/Rock', 'Papuan OST', 'papuan film music'),

    ## Papuan pop by era
    'papuan pop 80s': ('Papuan Pop/Rock', 'Papuan Pop By Era', 'papuan pop 80s'),
    'papuan pop 90s': ('Papuan Pop/Rock', 'Papuan Pop By Era', 'papuan pop 90s'),
    'papuan pop 2000s': ('Papuan Pop/Rock', 'Papuan Pop By Era', 'papuan pop 2000s'),
    'papuan pop 2010s': ('Papuan Pop/Rock', 'Papuan Pop By Era', 'papuan pop 2010s'),
    'papuan pop 2020s': ('Papuan Pop/Rock', 'Papuan Pop By Era', 'papuan pop 2020s'),
    'classic papuan pop': ('Papuan Pop/Rock', 'Papuan Pop By Era', 'classic papuan pop'),
}
