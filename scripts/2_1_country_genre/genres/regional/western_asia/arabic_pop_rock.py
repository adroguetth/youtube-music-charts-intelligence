"""
Arabic Pop/Rock
============================================================================
Arabic-language pop/rock across the Arab world and its diaspora.

Metadata
--------
MACRO       : "Arabic Pop/Rock"
LEVEL       : "regional"
REGION      : "Western Asia"
COUNTRY     : None
DIASPORA    : ["Turkey", "Lebanon", "Egypt", "Israel", "United Arab Emirates"]
LANGUAGE    : ["Arabic", "French", "English"]
ERA         : "1950s–present"

Features
--------
- Maps aliases and spelling variants of "Arabic Pop/Rock" to the canonical (`Arabic Pop/Rock`, canonical genre, original variant) tuple.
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
- **Classification**: regional (Western Asia) because the scene's influence crosses national borders and diaspora communities.
- **Taxonomy**: the macro string must match `MACRO_GENRES` exactly; spacing, hyphens, and diacritics are significant.
- **Merge**: mappings are merged into `genres.GENRE_MAPPINGS` at package import time and consumed by `genre_detector.detect_genre()`.

Author: Alfonso Droguett
Repository: https://github.com/adroguetth/youtube-music-charts-intelligence
Email: adroguett.consultor@gmail.com
"""

from typing import Dict, Tuple


# =============================================================================
# ARABIC POP/ROCK — CANONICAL MAPPING TABLE
# =============================================================================
# Keys are normalized source labels; values are the canonical
# (macro_genre, canonical_genre, original_variant) tuples consumed by `detect_genre()`.

GENRE_MAPPINGS: Dict[str, Tuple[str, str, str]] = {
    ###############################################################################
    # Arabic Pop/Rock (Arab World)
    ###############################################################################

    ## General Arabic Pop
    'arabic pop': ('Arabic Pop/Rock', 'General Arabic Pop', 'arabic pop'),
    'arab pop': ('Arabic Pop/Rock', 'General Arabic Pop', 'arab pop'),
    'pop árabe': ('Arabic Pop/Rock', 'General Arabic Pop', 'pop árabe'),
    'al-musiqa al-arabiya': ('Arabic Pop/Rock', 'General Arabic Pop', 'al-musiqa al-arabiya'),

    ## Egyptian pop
    'egyptian pop': ('Arabic Pop/Rock', 'Egyptian Pop', 'egyptian pop'),
    'pop egipcio': ('Arabic Pop/Rock', 'Egyptian Pop', 'pop egipcio'),

    ## Lebanese pop
    'lebanese pop': ('Arabic Pop/Rock', 'Lebanese Pop', 'lebanese pop'),
    'pop libanés': ('Arabic Pop/Rock', 'Lebanese Pop', 'pop libanés'),

    ## Khaliji (Gulf pop)
    'khaliji': ('Arabic Pop/Rock', 'Khaliji (Gulf Pop)', 'khaliji'),
    'gulf pop': ('Arabic Pop/Rock', 'Khaliji (Gulf Pop)', 'gulf pop'),
    'khaleeji': ('Arabic Pop/Rock', 'Khaliji (Gulf Pop)', 'khaleeji'),

    ## Maghreb pop (North Africa)
    'maghreb pop': ('Arabic Pop/Rock', 'Maghreb Pop (North Africa)', 'maghreb pop'),
    'north african pop': ('Arabic Pop/Rock', 'Maghreb Pop (North Africa)', 'north african pop'),

    ## Arabic rock
    'arabic rock': ('Arabic Pop/Rock', 'Arabic Rock', 'arabic rock'),
    'arab rock': ('Arabic Pop/Rock', 'Arabic Rock', 'arab rock'),
    'rock árabe': ('Arabic Pop/Rock', 'Arabic Rock', 'rock árabe'),

    ### Arabic rock subgenres
    'arab alternative rock': ('Arabic Pop/Rock', 'Arabic Rock', 'arab alternative rock'),
    'arab indie rock': ('Arabic Pop/Rock', 'Arabic Rock', 'arab indie rock'),
    'arab metal': ('Arabic Pop/Rock', 'Arabic Rock', 'arab metal'),
    'oriental metal': ('Arabic Pop/Rock', 'Arabic Rock', 'oriental metal'),

    ## Arabic hip hop
    'arabic hip hop': ('Arabic Pop/Rock', 'Arabic Hip Hop', 'arabic hip hop'),
    'arab rap': ('Arabic Pop/Rock', 'Arabic Hip Hop', 'arab rap'),
    'rap árabe': ('Arabic Pop/Rock', 'Arabic Hip Hop', 'rap árabe'),

    ## Raï (Algeria)
    'raï': ('Arabic Pop/Rock', 'Raï (Algeria)', 'raï'),
    'rai': ('Arabic Pop/Rock', 'Raï (Algeria)', 'rai'),
    'algerian rai': ('Arabic Pop/Rock', 'Raï (Algeria)', 'algerian rai'),
    'rai pop': ('Arabic Pop/Rock', 'Raï (Algeria)', 'rai pop'),

    ## Shaabi (Egypt)
    'shaabi': ('Arabic Pop/Rock', 'Shaabi (Egypt)', 'shaabi'),
    'egyptian shaabi': ('Arabic Pop/Rock', 'Shaabi (Egypt)', 'egyptian shaabi'),
    'shaabi pop': ('Arabic Pop/Rock', 'Shaabi (Egypt)', 'shaabi pop'),
    'mahraganat': ('Arabic Pop/Rock', 'Shaabi (Egypt)', 'mahraganat'),
    'electro shaabi': ('Arabic Pop/Rock', 'Shaabi (Egypt)', 'electro shaabi'),

    ## Arabic pop by era
    'arabic pop 80s': ('Arabic Pop/Rock', 'Arabic Pop By Era', 'arabic pop 80s'),
    'arabic pop 90s': ('Arabic Pop/Rock', 'Arabic Pop By Era', 'arabic pop 90s'),
    'arabic pop 2000s': ('Arabic Pop/Rock', 'Arabic Pop By Era', 'arabic pop 2000s'),
    'arabic pop 2010s': ('Arabic Pop/Rock', 'Arabic Pop By Era', 'arabic pop 2010s'),
    'arabic pop 2020s': ('Arabic Pop/Rock', 'Arabic Pop By Era', 'arabic pop 2020s'),

    ## Arabic pop by region
    'cairo pop': ('Arabic Pop/Rock', 'Arabic Pop By Region', 'cairo pop'),
    'beirut pop': ('Arabic Pop/Rock', 'Arabic Pop By Region', 'beirut pop'),
    'dubai pop': ('Arabic Pop/Rock', 'Arabic Pop By Region', 'dubai pop'),
    'casablanca pop': ('Arabic Pop/Rock', 'Arabic Pop By Region', 'casablanca pop'),
    'tunis pop': ('Arabic Pop/Rock', 'Arabic Pop By Region', 'tunis pop'),
    'baghdad pop': ('Arabic Pop/Rock', 'Arabic Pop By Region', 'baghdad pop'),
    'amman pop': ('Arabic Pop/Rock', 'Arabic Pop By Region', 'amman pop'),
    'damascus pop': ('Arabic Pop/Rock', 'Arabic Pop By Region', 'damascus pop'),
}
