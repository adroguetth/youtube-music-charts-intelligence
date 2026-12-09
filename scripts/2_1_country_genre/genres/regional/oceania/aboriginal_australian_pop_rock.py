"""
Aboriginal Australian Pop/Rock
============================================================================
Aboriginal Australian pop/rock and Indigenous Australian contemporary scenes.

Metadata
--------
MACRO       : "Aboriginal Australian Pop/Rock"
LEVEL       : "regional"
REGION      : "Oceania"
COUNTRY     : "Australia"
DIASPORA    : ["Australia", "New Zealand", "Papua New Guinea", "Fiji", "Samoa"]
LANGUAGE    : ["English", "Aboriginal languages"]
ERA         : "1980s–present"

Features
--------
- Maps aliases and spelling variants of "Aboriginal Australian Pop/Rock" to the canonical (`Aboriginal Australian Pop/Rock`, canonical genre, original variant) tuple.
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
# ABORIGINAL AUSTRALIAN POP/ROCK — CANONICAL MAPPING TABLE
# =============================================================================
# Keys are normalized source labels; values are the canonical
# (macro_genre, canonical_genre, original_variant) tuples consumed by `detect_genre()`.

GENRE_MAPPINGS: Dict[str, Tuple[str, str, str]] = {
    ###############################################################################
    # Aboriginal Australian Pop/Rock
    ###############################################################################

    ## Aboriginal Pop General (English / Indigenous Australian languages)
    'indigenous australian pop': ('Aboriginal Australian Pop/Rock', 'Indigenous Australian Pop', 'indigenous australian pop'),
    'aboriginal pop': ('Aboriginal Australian Pop/Rock', 'Aboriginal Pop', 'aboriginal pop'),
    'pop aborigen australiano': ('Aboriginal Australian Pop/Rock', 'Pop Aborigen Australiano', 'pop aborigen australiano'),
    'blak pop': ('Aboriginal Australian Pop/Rock', 'Blak Pop', 'blak pop'),

    ## Aboriginal Rock
    'indigenous australian rock': ('Aboriginal Australian Pop/Rock', 'Aboriginal Rock', 'indigenous australian rock'),
    'aboriginal rock': ('Aboriginal Australian Pop/Rock', 'Aboriginal Rock', 'aboriginal rock'),
    'rock aborigen australiano': ('Aboriginal Australian Pop/Rock', 'Aboriginal Rock', 'rock aborigen australiano'),
    'blak rock': ('Aboriginal Australian Pop/Rock', 'Aboriginal Rock', 'blak rock'),

    ### Aboriginal rock subgenres
    'indigenous alternative rock': ('Aboriginal Australian Pop/Rock', 'Aboriginal Rock', 'indigenous alternative rock'),
    'indigenous indie rock': ('Aboriginal Australian Pop/Rock', 'Aboriginal Rock', 'indigenous indie rock'),
    'indigenous metal': ('Aboriginal Australian Pop/Rock', 'Aboriginal Rock', 'indigenous metal'),

    ## Aboriginal Hip Hop / Rap
    'indigenous australian hip hop': ('Aboriginal Australian Pop/Rock', 'Aboriginal Hip Hop / Rap', 'indigenous australian hip hop'),
    'aboriginal hip hop': ('Aboriginal Australian Pop/Rock', 'Aboriginal Hip Hop / Rap', 'aboriginal hip hop'),
    'aboriginal rap': ('Aboriginal Australian Pop/Rock', 'Aboriginal Hip Hop / Rap', 'aboriginal rap'),
    'blak hip hop': ('Aboriginal Australian Pop/Rock', 'Aboriginal Hip Hop / Rap', 'blak hip hop'),
    'indigenous rap': ('Aboriginal Australian Pop/Rock', 'Aboriginal Hip Hop / Rap', 'indigenous rap'),

    ## Aboriginal R&B / Soul
    'indigenous r&b': ('Aboriginal Australian Pop/Rock', 'Aboriginal R&B / Soul', 'indigenous r&b'),
    'aboriginal r&b': ('Aboriginal Australian Pop/Rock', 'Aboriginal R&B / Soul', 'aboriginal r&b'),
    'blak soul': ('Aboriginal Australian Pop/Rock', 'Aboriginal R&B / Soul', 'blak soul'),

    ## Didgeridoo fusion
    'didgeridoo fusion': ('Aboriginal Australian Pop/Rock', 'Didgeridoo Fusion', 'didgeridoo fusion'),
    'yidaki fusion': ('Aboriginal Australian Pop/Rock', 'Didgeridoo Fusion', 'yidaki fusion'),
    'didgeridoo pop': ('Aboriginal Australian Pop/Rock', 'Didgeridoo Fusion', 'didgeridoo pop'),
    'didgeridoo rock': ('Aboriginal Australian Pop/Rock', 'Didgeridoo Fusion', 'didgeridoo rock'),

    ## Clapstick / Traditional fusion
    'clapstick fusion': ('Aboriginal Australian Pop/Rock', 'Clapstick / Traditional Fusion', 'clapstick fusion'),
    'bilma fusion': ('Aboriginal Australian Pop/Rock', 'Clapstick / Traditional Fusion', 'bilma fusion'),
    'bunggul fusion': ('Aboriginal Australian Pop/Rock', 'Clapstick / Traditional Fusion', 'bunggul fusion'),

    ## Aboriginal reggae
    'indigenous reggae': ('Aboriginal Australian Pop/Rock', 'Aboriginal Reggae', 'indigenous reggae'),
    'aboriginal reggae': ('Aboriginal Australian Pop/Rock', 'Aboriginal Reggae', 'aboriginal reggae'),

    ## By region / nation
    'yolngu pop': ('Aboriginal Australian Pop/Rock', 'By Region / Nation', 'yolngu pop'),
    'pitjantjatjara pop': ('Aboriginal Australian Pop/Rock', 'By Region / Nation', 'pitjantjatjara pop'),
    'arnhem land pop': ('Aboriginal Australian Pop/Rock', 'By Region / Nation', 'arnhem land pop'),
    'central desert pop': ('Aboriginal Australian Pop/Rock', 'By Region / Nation', 'central desert pop'),
    'koori pop': ('Aboriginal Australian Pop/Rock', 'By Region / Nation', 'koori pop'),
    'murri pop': ('Aboriginal Australian Pop/Rock', 'By Region / Nation', 'murri pop'),
    'noongar pop': ('Aboriginal Australian Pop/Rock', 'By Region / Nation', 'noongar pop'),
    'palawa pop': ('Aboriginal Australian Pop/Rock', 'By Region / Nation', 'palawa pop'),

    ## In Aboriginal languages
    'inma': ('Aboriginal Australian Pop/Rock', 'In Aboriginal Languages', 'inma'),
    'wangga': ('Aboriginal Australian Pop/Rock', 'In Aboriginal Languages', 'wangga'),
    'djunga': ('Aboriginal Australian Pop/Rock', 'In Aboriginal Languages', 'djunga'),
}
