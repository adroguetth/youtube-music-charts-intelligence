"""
Singaporean Pop
============================================================================
Singaporean pop, xinyao, and the local English/Mandarin scene.

Metadata
--------
MACRO       : "Singaporean Pop"
LEVEL       : "regional"
REGION      : "Southeast Asia"
COUNTRY     : "Singapore"
DIASPORA    : ["Thailand", "Vietnam", "Philippines", "Indonesia", "Malaysia",
                "Singapore"]
LANGUAGE    : ["English", "Mandarin", "Malay"]
ERA         : "1980s–present"

Features
--------
- Maps aliases and spelling variants of "Singaporean Pop" to the canonical (`Singaporean Pop`, canonical genre, original variant) tuple.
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
# SINGAPOREAN POP — CANONICAL MAPPING TABLE
# =============================================================================
# Keys are normalized source labels; values are the canonical
# (macro_genre, canonical_genre, original_variant) tuples consumed by `detect_genre()`.

GENRE_MAPPINGS: Dict[str, Tuple[str, str, str]] = {
    ###############################################################################
    # Singaporean Pop
    ###############################################################################

    ## General Singaporean Pop
    'singaporean pop': ('Singaporean Pop', 'General Singaporean Pop', 'singaporean pop'),
    'sg pop': ('Singaporean Pop', 'General Singaporean Pop', 'sg pop'),
    'singapore pop': ('Singaporean Pop', 'General Singaporean Pop', 'singapore pop'),
    'pop singapurense': ('Singaporean Pop', 'General Singaporean Pop', 'pop singapurense'),
    'musik singapura': ('Singaporean Pop', 'General Singaporean Pop', 'musik singapura'),

    ## Xinyao (Singapore)
    'xinyao': ('Singaporean Pop', 'Xinyao (Singapore)', 'xinyao'),
    'singapore xinyao': ('Singaporean Pop', 'Xinyao (Singapore)', 'singapore xinyao'),
    'xin yao': ('Singaporean Pop', 'Xinyao (Singapore)', 'xin yao'),
    'singapore folk pop': ('Singaporean Pop', 'Xinyao (Singapore)', 'singapore folk pop'),
    'singapore chinese folk': ('Singaporean Pop', 'Xinyao (Singapore)', 'singapore chinese folk'),

    ## Singaporean rock
    'singaporean rock': ('Singaporean Pop', 'Singaporean Rock', 'singaporean rock'),
    'sg rock': ('Singaporean Pop', 'Singaporean Rock', 'sg rock'),
    'rock singapurense': ('Singaporean Pop', 'Singaporean Rock', 'rock singapurense'),

    ### Singaporean rock subgenres
    'singapore alternative rock': ('Singaporean Pop', 'Singaporean Rock', 'singapore alternative rock'),
    'singapore indie rock': ('Singaporean Pop', 'Singaporean Rock', 'singapore indie rock'),
    'singapore punk': ('Singaporean Pop', 'Singaporean Rock', 'singapore punk'),
    'singapore metal': ('Singaporean Pop', 'Singaporean Rock', 'singapore metal'),

    ## Singaporean R&B
    'singaporean r&b': ('Singaporean Pop', 'Singaporean R&B', 'singaporean r&b'),
    'sg rnb': ('Singaporean Pop', 'Singaporean R&B', 'sg rnb'),

    ## Singaporean hip hop
    'singaporean hip hop': ('Singaporean Pop', 'Singaporean Hip Hop', 'singaporean hip hop'),
    'sg rap': ('Singaporean Pop', 'Singaporean Hip Hop', 'sg rap'),
    'singapore rap': ('Singaporean Pop', 'Singaporean Hip Hop', 'singapore rap'),

    ## Singaporean English pop
    'singapore english pop': ('Singaporean Pop', 'Singaporean English Pop', 'singapore english pop'),
    'sg english pop': ('Singaporean Pop', 'Singaporean English Pop', 'sg english pop'),

    ## Singaporean Chinese pop
    'singapore chinese pop': ('Singaporean Pop', 'Singaporean Chinese Pop', 'singapore chinese pop'),
    'singapore mandopop': ('Singaporean Pop', 'Singaporean Chinese Pop', 'singapore mandopop'),

    ## Singaporean Malay pop
    'singapore malay pop': ('Singaporean Pop', 'Singaporean Malay Pop', 'singapore malay pop'),
    'sg malay pop': ('Singaporean Pop', 'Singaporean Malay Pop', 'sg malay pop'),

    ## Singaporean Tamil pop
    'singapore tamil pop': ('Singaporean Pop', 'Singaporean Tamil Pop', 'singapore tamil pop'),
    'sg tamil pop': ('Singaporean Pop', 'Singaporean Tamil Pop', 'sg tamil pop'),

    ## Singaporean electronic
    'singaporean electronic': ('Singaporean Pop', 'Singaporean Electronic', 'singaporean electronic'),
    'sg edm': ('Singaporean Pop', 'Singaporean Electronic', 'sg edm'),

    ## Singaporean ballad
    'singaporean ballad': ('Singaporean Pop', 'Singaporean Ballad', 'singaporean ballad'),
    'balada singapurense': ('Singaporean Pop', 'Singaporean Ballad', 'balada singapurense'),

    ## Singaporean idol
    'singaporean idol': ('Singaporean Pop', 'Singaporean Idol', 'singaporean idol'),
    'sg idol': ('Singaporean Pop', 'Singaporean Idol', 'sg idol'),

    ## Singaporean OST
    'singaporean ost': ('Singaporean Pop', 'Singaporean OST', 'singaporean ost'),
    'singapore drama ost': ('Singaporean Pop', 'Singaporean OST', 'singapore drama ost'),
    'sg drama soundtrack': ('Singaporean Pop', 'Singaporean OST', 'sg drama soundtrack'),

    ## Singaporean indie
    'singaporean indie': ('Singaporean Pop', 'Singaporean Indie', 'singaporean indie'),
    'sg indie': ('Singaporean Pop', 'Singaporean Indie', 'sg indie'),

    ## Singaporean pop by era
    'sg pop 80s': ('Singaporean Pop', 'Singaporean Pop By Era', 'sg pop 80s'),
    'sg pop 90s': ('Singaporean Pop', 'Singaporean Pop By Era', 'sg pop 90s'),
    'sg pop 2000s': ('Singaporean Pop', 'Singaporean Pop By Era', 'sg pop 2000s'),
    'sg pop 2010s': ('Singaporean Pop', 'Singaporean Pop By Era', 'sg pop 2010s'),
    'sg pop 2020s': ('Singaporean Pop', 'Singaporean Pop By Era', 'sg pop 2020s'),
    'classic sg pop': ('Singaporean Pop', 'Singaporean Pop By Era', 'classic sg pop'),

    ## Singaporean fusion
    'singaporean fusion': ('Singaporean Pop', 'Singaporean Fusion', 'singaporean fusion'),
    'sg fusion': ('Singaporean Pop', 'Singaporean Fusion', 'sg fusion'),

    ## Singaporean acoustic
    'singaporean acoustic': ('Singaporean Pop', 'Singaporean Acoustic', 'singaporean acoustic'),
    'sg acoustic': ('Singaporean Pop', 'Singaporean Acoustic', 'sg acoustic'),
}
