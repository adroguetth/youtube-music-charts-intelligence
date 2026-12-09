"""
Hmong Pop/Rock
============================================================================
Hmong pop/rock from the Hmong diaspora.

Metadata
--------
MACRO       : "Hmong Pop/Rock"
LEVEL       : "regional"
REGION      : "Southeast Asia"
COUNTRY     : None
DIASPORA    : ["Thailand", "Vietnam", "Philippines", "Indonesia", "Malaysia",
                "Singapore"]
LANGUAGE    : ["Hmong", "English", "Thai"]
ERA         : "1990s–present"

Features
--------
- Maps aliases and spelling variants of "Hmong Pop/Rock" to the canonical (`Hmong Pop/Rock`, canonical genre, original variant) tuple.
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
# HMONG POP/ROCK — CANONICAL MAPPING TABLE
# =============================================================================
# Keys are normalized source labels; values are the canonical
# (macro_genre, canonical_genre, original_variant) tuples consumed by `detect_genre()`.

GENRE_MAPPINGS: Dict[str, Tuple[str, str, str]] = {
    ###############################################################################
    # Hmong Pop/Rock (Hmong / Diaspora)
    ###############################################################################

    ## Hmong Pop General (English / Hmong)
    'hmong pop': ('Hmong Pop/Rock', 'Hmong Pop General (English / Hmong)', 'hmong pop'),
    'hmong music': ('Hmong Pop/Rock', 'Hmong Pop General (English / Hmong)', 'hmong music'),
    'pop hmong': ('Hmong Pop/Rock', 'Hmong Pop General (English / Hmong)', 'pop hmong'),
    'hmong nkauj': ('Hmong Pop/Rock', 'Hmong Pop General (English / Hmong)', 'hmong nkauj'),

    ## Modern Hmong pop / Diaspora
    'hmong diaspora pop': ('Hmong Pop/Rock', 'Modern Hmong Pop / Diaspora', 'hmong diaspora pop'),
    'modern hmong pop': ('Hmong Pop/Rock', 'Modern Hmong Pop / Diaspora', 'modern hmong pop'),
    'contemporary hmong music': ('Hmong Pop/Rock', 'Modern Hmong Pop / Diaspora', 'contemporary hmong music'),
    'hmong american pop': ('Hmong Pop/Rock', 'Modern Hmong Pop / Diaspora', 'hmong american pop'),
    'hmong laos pop': ('Hmong Pop/Rock', 'Modern Hmong Pop / Diaspora', 'hmong laos pop'),
    'hmong vietnam pop': ('Hmong Pop/Rock', 'Modern Hmong Pop / Diaspora', 'hmong vietnam pop'),
    'hmong thailand pop': ('Hmong Pop/Rock', 'Modern Hmong Pop / Diaspora', 'hmong thailand pop'),
    'hmong china pop': ('Hmong Pop/Rock', 'Modern Hmong Pop / Diaspora', 'hmong china pop'),

    ## Hmong rock
    'hmong rock': ('Hmong Pop/Rock', 'Hmong Rock', 'hmong rock'),
    'hmong rock band': ('Hmong Pop/Rock', 'Hmong Rock', 'hmong rock band'),

    ### Hmong rock subgenres
    'hmong alternative rock': ('Hmong Pop/Rock', 'Hmong Rock', 'hmong alternative rock'),
    'hmong indie rock': ('Hmong Pop/Rock', 'Hmong Rock', 'hmong indie rock'),
    'hmong metal': ('Hmong Pop/Rock', 'Hmong Rock', 'hmong metal'),
    'hmong punk': ('Hmong Pop/Rock', 'Hmong Rock', 'hmong punk'),

    ## Hmong hip hop / Rap
    'hmong hip hop': ('Hmong Pop/Rock', 'Hmong Hip Hop / Rap', 'hmong hip hop'),
    'hmong rap': ('Hmong Pop/Rock', 'Hmong Hip Hop / Rap', 'hmong rap'),
    'hmong american rap': ('Hmong Pop/Rock', 'Hmong Hip Hop / Rap', 'hmong american rap'),

    ## Hmong R&B
    'hmong r&b': ('Hmong Pop/Rock', 'Hmong R&B', 'hmong r&b'),
    'hmong rnb': ('Hmong Pop/Rock', 'Hmong R&B', 'hmong rnb'),

    ## Hmong gospel
    'hmong gospel': ('Hmong Pop/Rock', 'Hmong Gospel', 'hmong gospel'),
    'hmong christian music': ('Hmong Pop/Rock', 'Hmong Gospel', 'hmong christian music'),

    ## Traditional fusion music
    'hmong folk': ('Hmong Pop/Rock', 'Hmong Folk', 'hmong folk'),
    'hmong traditional': ('Hmong Pop/Rock', 'Hmong Traditional', 'hmong traditional'),
    'kwv txhiaj': ('Hmong Pop/Rock', 'Kwv Txhiaj', 'kwv txhiaj'),
    'qeej fusion': ('Hmong Pop/Rock', 'Qeej Fusion', 'qeej fusion'),
    'ncas fusion': ('Hmong Pop/Rock', 'Ncas Fusion', 'ncas fusion'),

    ## Hmong fusion
    'hmong fusion': ('Hmong Pop/Rock', 'Hmong Fusion', 'hmong fusion'),

    ## Hmong pop by region (diaspora)
    'minnesota hmong pop': ('Hmong Pop/Rock', 'Hmong Pop By Region (Diaspora)', 'minnesota hmong pop'),
    'california hmong pop': ('Hmong Pop/Rock', 'Hmong Pop By Region (Diaspora)', 'california hmong pop'),
    'wisconsin hmong pop': ('Hmong Pop/Rock', 'Hmong Pop By Region (Diaspora)', 'wisconsin hmong pop'),
    'fresno hmong pop': ('Hmong Pop/Rock', 'Hmong Pop By Region (Diaspora)', 'fresno hmong pop'),

    ## Hmong pop by era
    'hmong pop 80s': ('Hmong Pop/Rock', 'Hmong Pop By Era', 'hmong pop 80s'),
    'hmong pop 90s': ('Hmong Pop/Rock', 'Hmong Pop By Era', 'hmong pop 90s'),
    'hmong pop 2000s': ('Hmong Pop/Rock', 'Hmong Pop By Era', 'hmong pop 2000s'),
    'hmong pop 2010s': ('Hmong Pop/Rock', 'Hmong Pop By Era', 'hmong pop 2010s'),
    'hmong pop 2020s': ('Hmong Pop/Rock', 'Hmong Pop By Era', 'hmong pop 2020s'),
}
