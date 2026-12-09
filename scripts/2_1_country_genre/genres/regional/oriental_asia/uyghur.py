"""
Uyghur Pop/Rock
============================================================================
Uyghur pop/rock from Xinjiang and the diaspora.

Metadata
--------
MACRO       : "Uyghur Pop/Rock"
LEVEL       : "regional"
REGION      : "Oriental Asia"
COUNTRY     : "Xinjiang"
DIASPORA    : ["Xinjiang", "South Korea", "Japan", "China", "Taiwan", "Hong Kong"]
LANGUAGE    : ["Uyghur"]
ERA         : "1990s–present"

Features
--------
- Maps aliases and spelling variants of "Uyghur Pop/Rock" to the canonical (`Uyghur Pop/Rock`, canonical genre, original variant) tuple.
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
# UYGHUR POP/ROCK — CANONICAL MAPPING TABLE
# =============================================================================
# Keys are normalized source labels; values are the canonical
# (macro_genre, canonical_genre, original_variant) tuples consumed by `detect_genre()`.

GENRE_MAPPINGS: Dict[str, Tuple[str, str, str]] = {
    ###############################################################################
    # Uyghur Pop/Rock (Xinjiang / Diaspora)
    ###############################################################################

    ## Uyghur Pop General (English / Uyghur)
    'uyghur pop': ('Uyghur Pop/Rock', 'Uyghur Pop General (English / Uyghur)', 'uyghur pop'),
    'uighur pop': ('Uyghur Pop/Rock', 'Uyghur Pop General (English / Uyghur)', 'uighur pop'),
    'pop uigur': ('Uyghur Pop/Rock', 'Uyghur Pop General (English / Uyghur)', 'pop uigur'),
    'uyghur music': ('Uyghur Pop/Rock', 'Uyghur Pop General (English / Uyghur)', 'uyghur music'),
    'uyghur nahxa': ('Uyghur Pop/Rock', 'Uyghur Pop General (English / Uyghur)', 'uyghur nahxa'),

    ## Modern Uyghur pop / Diaspora
    'uyghur diaspora pop': ('Uyghur Pop/Rock', 'Modern Uyghur Pop / Diaspora', 'uyghur diaspora pop'),
    'modern uyghur pop': ('Uyghur Pop/Rock', 'Modern Uyghur Pop / Diaspora', 'modern uyghur pop'),
    'contemporary uyghur music': ('Uyghur Pop/Rock', 'Modern Uyghur Pop / Diaspora', 'contemporary uyghur music'),

    ## Uyghur rock
    'uyghur rock': ('Uyghur Pop/Rock', 'Uyghur Rock', 'uyghur rock'),
    'uighur rock': ('Uyghur Pop/Rock', 'Uyghur Rock', 'uighur rock'),
    'rock uigur': ('Uyghur Pop/Rock', 'Uyghur Rock', 'rock uigur'),
    'kashgar rock': ('Uyghur Pop/Rock', 'Uyghur Rock', 'kashgar rock'),

    ### Uyghur rock subgenres
    'uyghur alternative rock': ('Uyghur Pop/Rock', 'Uyghur Rock', 'uyghur alternative rock'),
    'uyghur indie rock': ('Uyghur Pop/Rock', 'Uyghur Rock', 'uyghur indie rock'),
    'uyghur metal': ('Uyghur Pop/Rock', 'Uyghur Rock', 'uyghur metal'),
    'uyghur punk': ('Uyghur Pop/Rock', 'Uyghur Rock', 'uyghur punk'),
    'uyghur psychedelic rock': ('Uyghur Pop/Rock', 'Uyghur Rock', 'uyghur psychedelic rock'),

    ## Uyghur hip hop / Rap
    'uyghur hip hop': ('Uyghur Pop/Rock', 'Uyghur Hip Hop / Rap', 'uyghur hip hop'),
    'uyghur rap': ('Uyghur Pop/Rock', 'Uyghur Hip Hop / Rap', 'uyghur rap'),
    'uighur rap': ('Uyghur Pop/Rock', 'Uyghur Hip Hop / Rap', 'uighur rap'),
    'uyghur diaspora rap': ('Uyghur Pop/Rock', 'Uyghur Hip Hop / Rap', 'uyghur diaspora rap'),

    ## Uyghur R&B
    'uyghur r&b': ('Uyghur Pop/Rock', 'Uyghur R&B', 'uyghur r&b'),
    'uyghur rnb': ('Uyghur Pop/Rock', 'Uyghur R&B', 'uyghur rnb'),

    ## Muqam fusion (Uyghur classical)
    'muqam': ('Uyghur Pop/Rock', 'Muqam Fusion (Uyghur Classical)', 'muqam'),
    'on ikki muqam': ('Uyghur Pop/Rock', 'Muqam Fusion (Uyghur Classical)', 'on ikki muqam'),
    'muqam fusion': ('Uyghur Pop/Rock', 'Muqam Fusion (Uyghur Classical)', 'muqam fusion'),
    'twelve muqam': ('Uyghur Pop/Rock', 'Muqam Fusion (Uyghur Classical)', 'twelve muqam'),

    ## Uyghur folk / Traditional
    'uyghur folk': ('Uyghur Pop/Rock', 'Uyghur Folk / Traditional', 'uyghur folk'),
    'uighur folk': ('Uyghur Pop/Rock', 'Uyghur Folk / Traditional', 'uighur folk'),
    'rawap fusion': ('Uyghur Pop/Rock', 'Uyghur Folk / Traditional', 'rawap fusion'),
    'dutar fusion': ('Uyghur Pop/Rock', 'Uyghur Folk / Traditional', 'dutar fusion'),
    'ghijek fusion': ('Uyghur Pop/Rock', 'Uyghur Folk / Traditional', 'ghijek fusion'),
    'satar fusion': ('Uyghur Pop/Rock', 'Uyghur Folk / Traditional', 'satar fusion'),
    'meshrep fusion': ('Uyghur Pop/Rock', 'Uyghur Folk / Traditional', 'meshrep fusion'),

    ## Uyghur fusion
    'uyghur fusion': ('Uyghur Pop/Rock', 'Uyghur Fusion', 'uyghur fusion'),
    'silk road fusion': ('Uyghur Pop/Rock', 'Uyghur Fusion', 'silk road fusion'),
    'uyghur world music': ('Uyghur Pop/Rock', 'Uyghur Fusion', 'uyghur world music'),

    ## Uyghur pop by region
    'kashgar pop': ('Uyghur Pop/Rock', 'Uyghur Pop By Region', 'kashgar pop'),
    'urumqi pop': ('Uyghur Pop/Rock', 'Uyghur Pop By Region', 'urumqi pop'),
    'turpan pop': ('Uyghur Pop/Rock', 'Uyghur Pop By Region', 'turpan pop'),
    'hunza pop': ('Uyghur Pop/Rock', 'Uyghur Pop By Region', 'hunza pop'),
    'istanbul uyghur pop': ('Uyghur Pop/Rock', 'Uyghur Pop By Region', 'istanbul uyghur pop'),

    ## Uyghur OST
    'uyghur ost': ('Uyghur Pop/Rock', 'Uyghur OST', 'uyghur ost'),
    'uyghur film music': ('Uyghur Pop/Rock', 'Uyghur OST', 'uyghur film music'),

    ## Uyghur pop by era
    'uyghur pop 80s': ('Uyghur Pop/Rock', 'Uyghur Pop By Era', 'uyghur pop 80s'),
    'uyghur pop 90s': ('Uyghur Pop/Rock', 'Uyghur Pop By Era', 'uyghur pop 90s'),
    'uyghur pop 2000s': ('Uyghur Pop/Rock', 'Uyghur Pop By Era', 'uyghur pop 2000s'),
    'uyghur pop 2010s': ('Uyghur Pop/Rock', 'Uyghur Pop By Era', 'uyghur pop 2010s'),
    'uyghur pop 2020s': ('Uyghur Pop/Rock', 'Uyghur Pop By Era', 'uyghur pop 2020s'),
    'classic uyghur pop': ('Uyghur Pop/Rock', 'Uyghur Pop By Era', 'classic uyghur pop'),
}
