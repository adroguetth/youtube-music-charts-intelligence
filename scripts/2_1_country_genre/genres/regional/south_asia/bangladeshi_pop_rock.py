"""
Bangladeshi Pop/Rock
============================================================================
Bangladeshi pop/rock and Bengali-language contemporary scenes.

Metadata
--------
MACRO       : "Bangladeshi Pop/Rock"
LEVEL       : "regional"
REGION      : "South Asia"
COUNTRY     : "Bangladesh"
DIASPORA    : ["India", "Pakistan", "Bangladesh", "Nepal", "Sri Lanka"]
LANGUAGE    : ["Bengali"]
ERA         : "1980s–present"

Features
--------
- Maps aliases and spelling variants of "Bangladeshi Pop/Rock" to the canonical (`Bangladeshi Pop/Rock`, canonical genre, original variant) tuple.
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
- **Classification**: regional (South Asia) because the scene's influence crosses national borders and diaspora communities.
- **Taxonomy**: the macro string must match `MACRO_GENRES` exactly; spacing, hyphens, and diacritics are significant.
- **Merge**: mappings are merged into `genres.GENRE_MAPPINGS` at package import time and consumed by `genre_detector.detect_genre()`.

Author: Alfonso Droguett
Repository: https://github.com/adroguetth/youtube-music-charts-intelligence
Email: adroguett.consultor@gmail.com
"""

from typing import Dict, Tuple


# =============================================================================
# BANGLADESHI POP/ROCK — CANONICAL MAPPING TABLE
# =============================================================================
# Keys are normalized source labels; values are the canonical
# (macro_genre, canonical_genre, original_variant) tuples consumed by `detect_genre()`.

GENRE_MAPPINGS: Dict[str, Tuple[str, str, str]] = {
    ###############################################################################
    # Bangladeshi Pop/Rock
    ###############################################################################

    ## General Bangladeshi Pop (English / Bengali)
    'bangladeshi pop': ('Bangladeshi Pop/Rock', 'General Bangladeshi Pop (English / Bengali)', 'bangladeshi pop'),
    'bd pop': ('Bangladeshi Pop/Rock', 'General Bangladeshi Pop (English / Bengali)', 'bd pop'),
    'bangla pop': ('Bangladeshi Pop/Rock', 'General Bangladeshi Pop (English / Bengali)', 'bangla pop'),
    'pop bangladesí': ('Bangladeshi Pop/Rock', 'General Bangladeshi Pop (English / Bengali)', 'pop bangladesí'),
    'bangladesh music': ('Bangladeshi Pop/Rock', 'General Bangladeshi Pop (English / Bengali)', 'bangladesh music'),
            'বাংলাদেশী পপ': ('Bangladeshi Pop/Rock', 'General Bangladeshi Pop (English / Bengali)', 'বাংলাদেশী পপ'),

    ## Modern Bangladeshi pop
    'modern bangladeshi pop': ('Bangladeshi Pop/Rock', 'Modern Bangladeshi Pop', 'modern bangladeshi pop'),
    'contemporary bangla pop': ('Bangladeshi Pop/Rock', 'Modern Bangladeshi Pop', 'contemporary bangla pop'),

    ## Dhallywood (Bangladeshi cinema)
    'dhallywood': ('Bangladeshi Pop/Rock', 'Dhallywood (Bangladeshi Cinema)', 'dhallywood'),
    'dhallywood music': ('Bangladeshi Pop/Rock', 'Dhallywood (Bangladeshi Cinema)', 'dhallywood music'),
    'bangladeshi film music': ('Bangladeshi Pop/Rock', 'Dhallywood (Bangladeshi Cinema)', 'bangladeshi film music'),

    ## Bangladeshi rock
    'bangladeshi rock': ('Bangladeshi Pop/Rock', 'Bangladeshi Rock', 'bangladeshi rock'),
    'bd rock': ('Bangladeshi Pop/Rock', 'Bangladeshi Rock', 'bd rock'),
    'rock bangladesí': ('Bangladeshi Pop/Rock', 'Bangladeshi Rock', 'rock bangladesí'),
    'bangla rock': ('Bangladeshi Pop/Rock', 'Bangladeshi Rock', 'bangla rock'),

    ### Bangladeshi rock subgenres
    'bangladeshi alternative rock': ('Bangladeshi Pop/Rock', 'Bangladeshi Rock', 'bangladeshi alternative rock'),
    'bangladeshi indie rock': ('Bangladeshi Pop/Rock', 'Bangladeshi Rock', 'bangladeshi indie rock'),
    'bangladeshi metal': ('Bangladeshi Pop/Rock', 'Bangladeshi Rock', 'bangladeshi metal'),
    'bangladeshi punk': ('Bangladeshi Pop/Rock', 'Bangladeshi Rock', 'bangladeshi punk'),
    'chittagong rock': ('Bangladeshi Pop/Rock', 'Bangladeshi Rock', 'chittagong rock'),

    ## Bangladeshi hip hop / Rap
    'bangladeshi hip hop': ('Bangladeshi Pop/Rock', 'Bangladeshi Hip Hop / Rap', 'bangladeshi hip hop'),
    'bd rap': ('Bangladeshi Pop/Rock', 'Bangladeshi Hip Hop / Rap', 'bd rap'),
    'bangladeshi rap': ('Bangladeshi Pop/Rock', 'Bangladeshi Hip Hop / Rap', 'bangladeshi rap'),
    'dhaka rap': ('Bangladeshi Pop/Rock', 'Bangladeshi Hip Hop / Rap', 'dhaka rap'),

    ## Bangladeshi R&B
    'bangladeshi r&b': ('Bangladeshi Pop/Rock', 'Bangladeshi R&B', 'bangladeshi r&b'),
    'bangladeshi rnb': ('Bangladeshi Pop/Rock', 'Bangladeshi R&B', 'bangladeshi rnb'),

    ## Traditional fusion music
    'bangladeshi folk': ('Bangladeshi Pop/Rock', 'Bangladeshi Folk', 'bangladeshi folk'),
    'folk bangladesí': ('Bangladeshi Pop/Rock', 'Folk Bangladesí', 'folk bangladesí'),
    'baul': ('Bangladeshi Pop/Rock', 'Baul', 'baul'),
    'baul music': ('Bangladeshi Pop/Rock', 'Baul Music', 'baul music'),
    'bhatiali': ('Bangladeshi Pop/Rock', 'Bhatiali', 'bhatiali'),
    'bhawaiya': ('Bangladeshi Pop/Rock', 'Bhawaiya', 'bhawaiya'),
    'jari gan': ('Bangladeshi Pop/Rock', 'Jari Gan', 'jari gan'),
    'sari gan': ('Bangladeshi Pop/Rock', 'Sari Gan', 'sari gan'),

    ## Rabindra Sangeet
    'rabindra sangeet': ('Bangladeshi Pop/Rock', 'Rabindra Sangeet', 'rabindra sangeet'),
    'tagore songs': ('Bangladeshi Pop/Rock', 'Rabindra Sangeet', 'tagore songs'),

    ## Nazrul geeti
    'nazrul geeti': ('Bangladeshi Pop/Rock', 'Nazrul Geeti', 'nazrul geeti'),
    'nazrul songs': ('Bangladeshi Pop/Rock', 'Nazrul Geeti', 'nazrul songs'),

    ## Bangladeshi fusion
    'bangladeshi fusion': ('Bangladeshi Pop/Rock', 'Bangladeshi Fusion', 'bangladeshi fusion'),
    'bd fusion': ('Bangladeshi Pop/Rock', 'Bangladeshi Fusion', 'bd fusion'),

    ## Bangladeshi indie
    'bangladeshi indie': ('Bangladeshi Pop/Rock', 'Bangladeshi Indie', 'bangladeshi indie'),
    'bd indie': ('Bangladeshi Pop/Rock', 'Bangladeshi Indie', 'bd indie'),

    ## Bangladeshi pop by region
    'dhaka pop': ('Bangladeshi Pop/Rock', 'Bangladeshi Pop By Region', 'dhaka pop'),
    'chittagong pop': ('Bangladeshi Pop/Rock', 'Bangladeshi Pop By Region', 'chittagong pop'),
    'khulna pop': ('Bangladeshi Pop/Rock', 'Bangladeshi Pop By Region', 'khulna pop'),
    'rajshahi pop': ('Bangladeshi Pop/Rock', 'Bangladeshi Pop By Region', 'rajshahi pop'),
    'sylhet pop': ('Bangladeshi Pop/Rock', 'Bangladeshi Pop By Region', 'sylhet pop'),

    ## Bangladeshi OST
    'bangladeshi ost': ('Bangladeshi Pop/Rock', 'Bangladeshi OST', 'bangladeshi ost'),
    'dhallywood songs': ('Bangladeshi Pop/Rock', 'Bangladeshi OST', 'dhallywood songs'),

    ## Bangladeshi pop by era
    'bd pop 80s': ('Bangladeshi Pop/Rock', 'Bangladeshi Pop By Era', 'bd pop 80s'),
    'bd pop 90s': ('Bangladeshi Pop/Rock', 'Bangladeshi Pop By Era', 'bd pop 90s'),
    'bd pop 2000s': ('Bangladeshi Pop/Rock', 'Bangladeshi Pop By Era', 'bd pop 2000s'),
    'bd pop 2010s': ('Bangladeshi Pop/Rock', 'Bangladeshi Pop By Era', 'bd pop 2010s'),
    'bd pop 2020s': ('Bangladeshi Pop/Rock', 'Bangladeshi Pop By Era', 'bd pop 2020s'),
    'classic bangladeshi pop': ('Bangladeshi Pop/Rock', 'Bangladeshi Pop By Era', 'classic bangladeshi pop'),
}
