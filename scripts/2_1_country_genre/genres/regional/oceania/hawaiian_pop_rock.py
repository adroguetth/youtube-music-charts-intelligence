"""
Hawaiian Pop/Rock
============================================================================
Hawaiian pop/rock and Jawaiian/reggae-adjacent island styles.

Metadata
--------
MACRO       : "Hawaiian Pop/Rock"
LEVEL       : "regional"
REGION      : "Oceania"
COUNTRY     : "United States"
DIASPORA    : ["United States", "Australia", "New Zealand", "Papua New Guinea",
                "Fiji", "Samoa"]
LANGUAGE    : ["Hawaiian", "English"]
ERA         : "1970s–present"

Features
--------
- Maps aliases and spelling variants of "Hawaiian Pop/Rock" to the canonical (`Hawaiian Pop/Rock`, canonical genre, original variant) tuple.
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
- **Classification**: regional (Oceania) because the scene's influence crosses national borders and diaspora communities.
- **Taxonomy**: the macro string must match `MACRO_GENRES` exactly; spacing, hyphens, and diacritics are significant.
- **Merge**: mappings are merged into `genres.GENRE_MAPPINGS` at package import time and consumed by `genre_detector.detect_genre()`.

Author: Alfonso Droguett
Repository: https://github.com/adroguetth/youtube-music-charts-intelligence
Email: adroguett.consultor@gmail.com
"""

from typing import Dict, Tuple


# =============================================================================
# HAWAIIAN POP/ROCK — CANONICAL MAPPING TABLE
# =============================================================================
# Keys are normalized source labels; values are the canonical
# (macro_genre, canonical_genre, original_variant) tuples consumed by `detect_genre()`.

GENRE_MAPPINGS: Dict[str, Tuple[str, str, str]] = {
    ###############################################################################
    # Hawaiian Pop/Rock
    ###############################################################################

    ## Hawaiian Pop General (English / Hawaiian)
    'hawaiian pop': ('Hawaiian Pop/Rock', 'Hawaiian Pop General (English / Hawaiian)', 'hawaiian pop'),
    'pop hawaiiano': ('Hawaiian Pop/Rock', 'Hawaiian Pop General (English / Hawaiian)', 'pop hawaiiano'),
    'hawaii pop': ('Hawaiian Pop/Rock', 'Hawaiian Pop General (English / Hawaiian)', 'hawaii pop'),
    'mele pop': ('Hawaiian Pop/Rock', 'Hawaiian Pop General (English / Hawaiian)', 'mele pop'),
    'hapa haole': ('Hawaiian Pop/Rock', 'Hawaiian Pop General (English / Hawaiian)', 'hapa haole'),

    ## Jawaiian (Hawaiian reggae)
    'jawaiian': ('Hawaiian Pop/Rock', 'Jawaiian (Hawaiian Reggae)', 'jawaiian'),
    'hawaiian reggae': ('Hawaiian Pop/Rock', 'Jawaiian (Hawaiian Reggae)', 'hawaiian reggae'),
    'island reggae hawaii': ('Hawaiian Pop/Rock', 'Jawaiian (Hawaiian Reggae)', 'island reggae hawaii'),

    ## Hawaiian Rock
    'hawaiian rock': ('Hawaiian Pop/Rock', 'Hawaiian Rock', 'hawaiian rock'),
    'rock hawaiiano': ('Hawaiian Pop/Rock', 'Hawaiian Rock', 'rock hawaiiano'),
    'hawaii rock': ('Hawaiian Pop/Rock', 'Hawaiian Rock', 'hawaii rock'),

    ### Hawaiian rock subgenres
    'hawaiian alternative rock': ('Hawaiian Pop/Rock', 'Hawaiian Rock', 'hawaiian alternative rock'),
    'hawaiian indie rock': ('Hawaiian Pop/Rock', 'Hawaiian Rock', 'hawaiian indie rock'),
    'hawaiian metal': ('Hawaiian Pop/Rock', 'Hawaiian Rock', 'hawaiian metal'),

    ## Hawaiian Hip Hop / Rap
    'hawaiian hip hop': ('Hawaiian Pop/Rock', 'Hawaiian Hip Hop / Rap', 'hawaiian hip hop'),
    'hawaiian rap': ('Hawaiian Pop/Rock', 'Hawaiian Hip Hop / Rap', 'hawaiian rap'),
    'rap hawaiiano': ('Hawaiian Pop/Rock', 'Hawaiian Hip Hop / Rap', 'rap hawaiiano'),
    'hawaii hip hop': ('Hawaiian Pop/Rock', 'Hawaiian Hip Hop / Rap', 'hawaii hip hop'),

    ## Hawaiian R&B / Soul
    'hawaiian r&b': ('Hawaiian Pop/Rock', 'Hawaiian R&B / Soul', 'hawaiian r&b'),
    'hawaiian soul': ('Hawaiian Pop/Rock', 'Hawaiian R&B / Soul', 'hawaiian soul'),

    ## Slack key guitar / Ki ho'alu
    'slack key guitar': ('Hawaiian Pop/Rock', "Slack Key Guitar / Ki Ho'alu", 'slack key guitar'),
    'ki hoalu': ('Hawaiian Pop/Rock', "Slack Key Guitar / Ki Ho'alu", 'ki hoalu'),
    'slack key fusion': ('Hawaiian Pop/Rock', "Slack Key Guitar / Ki Ho'alu", 'slack key fusion'),

    ## Hula / Mele trad
    'hula fusion': ('Hawaiian Pop/Rock', 'Hula / Mele Trad', 'hula fusion'),
    'mele hula': ('Hawaiian Pop/Rock', 'Hula / Mele Trad', 'mele hula'),
    'oli fusion': ('Hawaiian Pop/Rock', 'Hula / Mele Trad', 'oli fusion'),

    ## Contemporary fusion
    'hawaiian fusion': ('Hawaiian Pop/Rock', 'Contemporary Fusion', 'hawaiian fusion'),
    'pacific fusion hawaii': ('Hawaiian Pop/Rock', 'Contemporary Fusion', 'pacific fusion hawaii'),

    ## By region
    'honolulu pop': ('Hawaiian Pop/Rock', 'Honolulu Pop', 'honolulu pop'),
    'hilo pop': ('Hawaiian Pop/Rock', 'Hilo Pop', 'hilo pop'),
    'maui pop': ('Hawaiian Pop/Rock', 'Maui Pop', 'maui pop'),
    'kauai pop': ('Hawaiian Pop/Rock', 'Kauai Pop', 'kauai pop'),
    'kona pop': ('Hawaiian Pop/Rock', 'Kona Pop', 'kona pop'),

    ## In Hawaiian
    'mele Hawaiʻi': ('Hawaiian Pop/Rock', 'mele Hawaiʻi', 'mele Hawaiʻi'),
    'leo Hawaiʻi': ('Hawaiian Pop/Rock', 'leo Hawaiʻi', 'leo Hawaiʻi'),
    'pila kī': ('Hawaiian Pop/Rock', 'In Hawaiian', 'pila kī'),
}
