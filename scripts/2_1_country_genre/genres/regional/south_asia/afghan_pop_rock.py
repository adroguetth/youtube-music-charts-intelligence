"""
Afghan Pop/Rock
============================================================================
Afghan pop/rock from Afghanistan and the diaspora.

Metadata
--------
MACRO       : "Afghan Pop/Rock"
LEVEL       : "regional"
REGION      : "South Asia"
COUNTRY     : "Afghanistan"
DIASPORA    : ["Afghanistan", "India", "Pakistan", "Bangladesh", "Nepal", "Sri Lanka"]
LANGUAGE    : ["Dari", "Pashto"]
ERA         : "1970s–present"

Features
--------
- Maps aliases and spelling variants of "Afghan Pop/Rock" to the canonical (`Afghan Pop/Rock`, canonical genre, original variant) tuple.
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
# AFGHAN POP/ROCK — CANONICAL MAPPING TABLE
# =============================================================================
# Keys are normalized source labels; values are the canonical
# (macro_genre, canonical_genre, original_variant) tuples consumed by `detect_genre()`.

GENRE_MAPPINGS: Dict[str, Tuple[str, str, str]] = {
    ###############################################################################
    # Afghan Pop/Rock
    ###############################################################################

    ## Afghan Pop General (English / Dari/Pashto)
    'afghan pop': ('Afghan Pop/Rock', 'Afghan Pop General (English / Dari/Pashto)', 'afghan pop'),
    'afghani pop': ('Afghan Pop/Rock', 'Afghan Pop General (English / Dari/Pashto)', 'afghani pop'),
    'pop afgano': ('Afghan Pop/Rock', 'Afghan Pop General (English / Dari/Pashto)', 'pop afgano'),
    'musica afgana': ('Afghan Pop/Rock', 'Afghan Pop General (English / Dari/Pashto)', 'musica afgana'),

    ## Modern Afghan pop / Diaspora
    'afghan diaspora pop': ('Afghan Pop/Rock', 'Modern Afghan Pop / Diaspora', 'afghan diaspora pop'),
    'modern afghan pop': ('Afghan Pop/Rock', 'Modern Afghan Pop / Diaspora', 'modern afghan pop'),
    'contemporary afghan music': ('Afghan Pop/Rock', 'Modern Afghan Pop / Diaspora', 'contemporary afghan music'),

    ## Afghan rock
    'afghan rock': ('Afghan Pop/Rock', 'Afghan Rock', 'afghan rock'),
    'kabul rock': ('Afghan Pop/Rock', 'Afghan Rock', 'kabul rock'),
    'rock afgano': ('Afghan Pop/Rock', 'Afghan Rock', 'rock afgano'),

    ### Afghan rock subgenres
    'afghan alternative rock': ('Afghan Pop/Rock', 'Afghan Rock', 'afghan alternative rock'),
    'afghan indie rock': ('Afghan Pop/Rock', 'Afghan Rock', 'afghan indie rock'),
    'afghan metal': ('Afghan Pop/Rock', 'Afghan Rock', 'afghan metal'),

    ## Afghan hip hop / Rap
    'afghan hip hop': ('Afghan Pop/Rock', 'Afghan Hip Hop / Rap', 'afghan hip hop'),
    'afghan rap': ('Afghan Pop/Rock', 'Afghan Hip Hop / Rap', 'afghan rap'),
    'kabul rap': ('Afghan Pop/Rock', 'Afghan Hip Hop / Rap', 'kabul rap'),
    'afghan diaspora rap': ('Afghan Pop/Rock', 'Afghan Hip Hop / Rap', 'afghan diaspora rap'),

    ## Afghan folk / Classical
    'afghan folk': ('Afghan Pop/Rock', 'Afghan Folk / Classical', 'afghan folk'),
    'folk afgano': ('Afghan Pop/Rock', 'Afghan Folk / Classical', 'folk afgano'),
    'rubab fusion': ('Afghan Pop/Rock', 'Afghan Folk / Classical', 'rubab fusion'),

    ## Afghan ghazal
    'afghan ghazal': ('Afghan Pop/Rock', 'Afghan Ghazal', 'afghan ghazal'),
    'dari ghazal': ('Afghan Pop/Rock', 'Afghan Ghazal', 'dari ghazal'),
    'pashto ghazal': ('Afghan Pop/Rock', 'Afghan Ghazal', 'pashto ghazal'),

    ## Afghan fusion
    'afghan fusion': ('Afghan Pop/Rock', 'Afghan Fusion', 'afghan fusion'),
    'kabul fusion': ('Afghan Pop/Rock', 'Afghan Fusion', 'kabul fusion'),

    ## Afghan pop by region / ethnicity
    'kabul pop': ('Afghan Pop/Rock', 'Afghan Pop By Region / Ethnicity', 'kabul pop'),
    'herat pop': ('Afghan Pop/Rock', 'Afghan Pop By Region / Ethnicity', 'herat pop'),
    'mazar pop': ('Afghan Pop/Rock', 'Afghan Pop By Region / Ethnicity', 'mazar pop'),
    'pashto pop': ('Afghan Pop/Rock', 'Afghan Pop By Region / Ethnicity', 'pashto pop'),
    'dari pop': ('Afghan Pop/Rock', 'Afghan Pop By Region / Ethnicity', 'dari pop'),
    'hazara pop': ('Afghan Pop/Rock', 'Afghan Pop By Region / Ethnicity', 'hazara pop'),
    'uzbek afghan pop': ('Afghan Pop/Rock', 'Afghan Pop By Region / Ethnicity', 'uzbek afghan pop'),

    ## Post-Taliban Afghan pop
    'post taliban music': ('Afghan Pop/Rock', 'Post-Taliban Afghan Pop', 'post taliban music'),
    'afghan revival': ('Afghan Pop/Rock', 'Post-Taliban Afghan Pop', 'afghan revival'),
}
