"""
C-Pop/C-Rock
============================================================================
Mandarin pop/rock from mainland China and the Greater China industry.

Metadata
--------
MACRO       : "C-Pop/C-Rock"  # also hosts "TW-Pop/TW-Rock"
LEVEL       : "regional"
REGION      : "Oriental Asia"
COUNTRY     : "China"
DIASPORA    : ["South Korea", "Japan", "China", "Taiwan", "Hong Kong"]
LANGUAGE    : ["Mandarin"]
ERA         : "1980s–present"

Features
--------
- Maps aliases and spelling variants of "C-Pop/C-Rock" to the canonical (`C-Pop/C-Rock`, canonical genre, original variant) tuple.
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
- **Classification**: regional (Oriental Asia) because the scene's influence crosses national borders and diaspora communities.
- **Taxonomy**: the macro string must match `MACRO_GENRES` exactly; spacing, hyphens, and diacritics are significant.
- **Merge**: mappings are merged into `genres.GENRE_MAPPINGS` at package import time and consumed by `genre_detector.detect_genre()`.

Author: Alfonso Droguett
Repository: https://github.com/adroguetth/youtube-music-charts-intelligence
Email: adroguett.consultor@gmail.com
"""

from typing import Dict, Tuple


# =============================================================================
# C-POP/C-ROCK / TW-POP/TW-ROCK — CANONICAL MAPPING TABLE
# =============================================================================
# Keys are normalized source labels; values are the canonical
# (macro_genre, canonical_genre, original_variant) tuples consumed by `detect_genre()`.

GENRE_MAPPINGS: Dict[str, Tuple[str, str, str]] = {
    ###############################################################################
    # C-Pop/C-Rock (China)
    ###############################################################################

    ## General C-Pop
    'cpop': ('C-Pop/C-Rock', 'General C-Pop', 'cpop'),
    'c-pop': ('C-Pop/C-Rock', 'General C-Pop', 'c-pop'),
    'c pop': ('C-Pop/C-Rock', 'General C-Pop', 'c pop'),
    'chinese pop': ('C-Pop/C-Rock', 'General C-Pop', 'chinese pop'),
    'pop chino continental': ('C-Pop/C-Rock', 'General C-Pop', 'pop chino continental'),
    'música china continental': ('C-Pop/C-Rock', 'General C-Pop', 'música china continental'),

    ## Mandopop (Mandarin Chinese)
    'mandopop': ('C-Pop/C-Rock', 'Mandopop (Mandarin Chinese)', 'mandopop'),
    'mando-pop': ('C-Pop/C-Rock', 'Mandopop (Mandarin Chinese)', 'mando-pop'),
    'mandarin pop': ('C-Pop/C-Rock', 'Mandopop (Mandarin Chinese)', 'mandarin pop'),
    'pop mandarín continental': ('C-Pop/C-Rock', 'Mandopop (Mandarin Chinese)', 'pop mandarín continental'),

    ## Chinese rock
    'chinese rock': ('C-Pop/C-Rock', 'Chinese Rock', 'chinese rock'),
    'c-rock': ('C-Pop/C-Rock', 'Chinese Rock', 'c-rock'),
    'rock chino continental': ('C-Pop/C-Rock', 'Chinese Rock', 'rock chino continental'),
    'china rock': ('C-Pop/C-Rock', 'Chinese Rock', 'china rock'),
    'mandarin rock': ('C-Pop/C-Rock', 'Chinese Rock', 'mandarin rock'),
    'beijing rock': ('C-Pop/C-Rock', 'Chinese Rock', 'beijing rock'),

    ## Chinese folk
    'chinese folk': ('C-Pop/C-Rock', 'Chinese Folk', 'chinese folk'),
    'folk chino': ('C-Pop/C-Rock', 'Chinese Folk', 'folk chino'),
    'minyao': ('C-Pop/C-Rock', 'Chinese Folk', 'minyao'),

    ## Chinese R&B
    'chinese r&b': ('C-Pop/C-Rock', 'Chinese R&B', 'chinese r&b'),
    'c-rnb': ('C-Pop/C-Rock', 'Chinese R&B', 'c-rnb'),

    ## C-rap
    'c-rap': ('C-Pop/C-Rock', 'C-Rap', 'c-rap'),
    'chinese rap': ('C-Pop/C-Rock', 'C-Rap', 'chinese rap'),
    'chinese hip hop': ('C-Pop/C-Rock', 'C-Rap', 'chinese hip hop'),

    ## Chinese traditional pop
    'chinese traditional pop': ('C-Pop/C-Rock', 'Chinese Traditional Pop', 'chinese traditional pop'),
    'shidaiqu': ('C-Pop/C-Rock', 'Chinese Traditional Pop', 'shidaiqu'),

    ## Chinese indie
    'chinese indie': ('C-Pop/C-Rock', 'Chinese Indie', 'chinese indie'),
    'c-indie': ('C-Pop/C-Rock', 'Chinese Indie', 'c-indie'),

    ## Chinese OST
    'chinese ost': ('C-Pop/C-Rock', 'Chinese OST', 'chinese ost'),
    'c-ost': ('C-Pop/C-Rock', 'Chinese OST', 'c-ost'),
    'cdrama ost': ('C-Pop/C-Rock', 'Chinese OST', 'cdrama ost'),

    ###############################################################################
    # TW-Pop/TW-Rock (Taiwán)
    ###############################################################################

    ## TW-Pop General
    'taiwanese pop': ('TW-Pop/TW-Rock', 'TW-Pop General', 'taiwanese pop'),
    't-pop': ('TW-Pop/TW-Rock', 'TW-Pop General', 't-pop'),
    'tpop': ('TW-Pop/TW-Rock', 'TW-Pop General', 'tpop'),
    'pop taiwanés': ('TW-Pop/TW-Rock', 'TW-Pop General', 'pop taiwanés'),
    'taiwan pop': ('TW-Pop/TW-Rock', 'TW-Pop General', 'taiwan pop'),

    ## Mandopop (Taiwán)
    'taiwanese mandopop': ('TW-Pop/TW-Rock', 'Mandopop (Taiwán)', 'taiwanese mandopop'),
    'taiwan mandopop': ('TW-Pop/TW-Rock', 'Mandopop (Taiwán)', 'taiwan mandopop'),
    'mandopop taiwanés': ('TW-Pop/TW-Rock', 'Mandopop (Taiwán)', 'mandopop taiwanés'),
    'taiwan guoyu pop': ('TW-Pop/TW-Rock', 'Mandopop (Taiwán)', 'taiwan guoyu pop'),

    ## Taiwanese rock
    'taiwanese rock': ('TW-Pop/TW-Rock', 'Taiwanese Rock', 'taiwanese rock'),
    't-rock': ('TW-Pop/TW-Rock', 'Taiwanese Rock', 't-rock'),
    'trock': ('TW-Pop/TW-Rock', 'Taiwanese Rock', 'trock'),
    'rock taiwanés': ('TW-Pop/TW-Rock', 'Taiwanese Rock', 'rock taiwanés'),

    ### Taiwanese rock subgenres
    'taiwanese alternative rock': ('TW-Pop/TW-Rock', 'Taiwanese Rock', 'taiwanese alternative rock'),
    'taiwanese indie rock': ('TW-Pop/TW-Rock', 'Taiwanese Rock', 'taiwanese indie rock'),
    'taiwanese punk': ('TW-Pop/TW-Rock', 'Taiwanese Rock', 'taiwanese punk'),
    'taiwanese metal': ('TW-Pop/TW-Rock', 'Taiwanese Rock', 'taiwanese metal'),
    'taipei rock': ('TW-Pop/TW-Rock', 'Taiwanese Rock', 'taipei rock'),

    ## Taiwanese hip hop / Rap
    'taiwanese hip hop': ('TW-Pop/TW-Rock', 'Taiwanese Hip Hop / Rap', 'taiwanese hip hop'),
    'taiwanese rap': ('TW-Pop/TW-Rock', 'Taiwanese Hip Hop / Rap', 'taiwanese rap'),
    't-rap': ('TW-Pop/TW-Rock', 'Taiwanese Hip Hop / Rap', 't-rap'),
    'taipei rap': ('TW-Pop/TW-Rock', 'Taiwanese Hip Hop / Rap', 'taipei rap'),

    ## Taiwanese R&B
    'taiwanese r&b': ('TW-Pop/TW-Rock', 'Taiwanese R&B', 'taiwanese r&b'),
    't-rnb': ('TW-Pop/TW-Rock', 'Taiwanese R&B', 't-rnb'),

    ## Taiwanese folk / Hoklo
    'taiwanese folk': ('TW-Pop/TW-Rock', 'Taiwanese Folk / Hoklo', 'taiwanese folk'),
    'taiwanese folk music': ('TW-Pop/TW-Rock', 'Taiwanese Folk / Hoklo', 'taiwanese folk music'),
    'taiwan hoklo pop': ('TW-Pop/TW-Rock', 'Taiwanese Folk / Hoklo', 'taiwan hoklo pop'),
    'taiwanese minnan': ('TW-Pop/TW-Rock', 'Taiwanese Folk / Hoklo', 'taiwanese minnan'),
    'taiyu pop': ('TW-Pop/TW-Rock', 'Taiwanese Folk / Hoklo', 'taiyu pop'),

    ## Taiwanese indie
    'taiwanese indie': ('TW-Pop/TW-Rock', 'Taiwanese Indie', 'taiwanese indie'),
    't-indie': ('TW-Pop/TW-Rock', 'Taiwanese Indie', 't-indie'),
    'indie taiwanés': ('TW-Pop/TW-Rock', 'Taiwanese Indie', 'indie taiwanés'),

    ## Taiwanese OST
    'taiwanese ost': ('TW-Pop/TW-Rock', 'Taiwanese OST', 'taiwanese ost'),
    't-ost': ('TW-Pop/TW-Rock', 'Taiwanese OST', 't-ost'),
    'taiwanese drama ost': ('TW-Pop/TW-Rock', 'Taiwanese OST', 'taiwanese drama ost'),
    'taiwanese movie soundtrack': ('TW-Pop/TW-Rock', 'Taiwanese OST', 'taiwanese movie soundtrack'),

    ## Taiwanese by era
    'taiwanese pop 80s': ('TW-Pop/TW-Rock', 'Taiwanese By Era', 'taiwanese pop 80s'),
    'taiwanese pop 90s': ('TW-Pop/TW-Rock', 'Taiwanese By Era', 'taiwanese pop 90s'),
    'taiwanese pop 2000s': ('TW-Pop/TW-Rock', 'Taiwanese By Era', 'taiwanese pop 2000s'),
    'taiwanese pop 2010s': ('TW-Pop/TW-Rock', 'Taiwanese By Era', 'taiwanese pop 2010s'),
    'taiwanese pop 2020s': ('TW-Pop/TW-Rock', 'Taiwanese By Era', 'taiwanese pop 2020s'),
    'classic taiwanese pop': ('TW-Pop/TW-Rock', 'Taiwanese By Era', 'classic taiwanese pop'),

    ## Taiwanese pop by region
    'taipei pop': ('TW-Pop/TW-Rock', 'Taiwanese Pop By Region', 'taipei pop'),
    'kaohsiung pop': ('TW-Pop/TW-Rock', 'Taiwanese Pop By Region', 'kaohsiung pop'),
    'taichung pop': ('TW-Pop/TW-Rock', 'Taiwanese Pop By Region', 'taichung pop'),
    'tainan pop': ('TW-Pop/TW-Rock', 'Taiwanese Pop By Region', 'tainan pop'),

    ## Taiwanese fusion
    'taiwanese fusion': ('TW-Pop/TW-Rock', 'Taiwanese Fusion', 'taiwanese fusion'),
    'taiwanese world music': ('TW-Pop/TW-Rock', 'Taiwanese Fusion', 'taiwanese world music'),
}
