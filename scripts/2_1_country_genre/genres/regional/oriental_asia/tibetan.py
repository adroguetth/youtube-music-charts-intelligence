"""
Tibetan Pop/Rock
============================================================================
Tibetan pop/rock from Tibet and the diaspora.

Metadata
--------
MACRO       : "Tibetan Pop/Rock"
LEVEL       : "regional"
REGION      : "Oriental Asia"
COUNTRY     : "Tibet"
DIASPORA    : ["Tibet", "South Korea", "Japan", "China", "Taiwan", "Hong Kong"]
LANGUAGE    : ["Tibetan"]
ERA         : "1980s–present"

Features
--------
- Maps aliases and spelling variants of "Tibetan Pop/Rock" to the canonical (`Tibetan Pop/Rock`, canonical genre, original variant) tuple.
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
# TIBETAN POP/ROCK — CANONICAL MAPPING TABLE
# =============================================================================
# Keys are normalized source labels; values are the canonical
# (macro_genre, canonical_genre, original_variant) tuples consumed by `detect_genre()`.

GENRE_MAPPINGS: Dict[str, Tuple[str, str, str]] = {
    ###############################################################################
    # Tibetan Pop/Rock (Tibet / Diaspora)
    ###############################################################################

    ## Tibetan Pop General (English / Tibetan)
    'tibetan pop': ('Tibetan Pop/Rock', 'Tibetan Pop General (English / Tibetan)', 'tibetan pop'),
    'bod pop': ('Tibetan Pop/Rock', 'Tibetan Pop General (English / Tibetan)', 'bod pop'),
    'pop tibetano': ('Tibetan Pop/Rock', 'Tibetan Pop General (English / Tibetan)', 'pop tibetano'),
    'tibetan music': ('Tibetan Pop/Rock', 'Tibetan Pop General (English / Tibetan)', 'tibetan music'),

    ## Modern Tibetan pop / Diaspora
    'tibetan diaspora pop': ('Tibetan Pop/Rock', 'Modern Tibetan Pop / Diaspora', 'tibetan diaspora pop'),
    'modern tibetan pop': ('Tibetan Pop/Rock', 'Modern Tibetan Pop / Diaspora', 'modern tibetan pop'),
    'contemporary tibetan music': ('Tibetan Pop/Rock', 'Modern Tibetan Pop / Diaspora', 'contemporary tibetan music'),

    ## Tibetan rock
    'tibetan rock': ('Tibetan Pop/Rock', 'Tibetan Rock', 'tibetan rock'),
    'lhasa rock': ('Tibetan Pop/Rock', 'Tibetan Rock', 'lhasa rock'),
    'rock tibetano': ('Tibetan Pop/Rock', 'Tibetan Rock', 'rock tibetano'),
    'tibetan indie rock': ('Tibetan Pop/Rock', 'Tibetan Rock', 'tibetan indie rock'),

    ### Tibetan rock subgenres
    'tibetan alternative rock': ('Tibetan Pop/Rock', 'Tibetan Rock', 'tibetan alternative rock'),
    'tibetan metal': ('Tibetan Pop/Rock', 'Tibetan Rock', 'tibetan metal'),
    'tibetan punk': ('Tibetan Pop/Rock', 'Tibetan Rock', 'tibetan punk'),

    ## Tibetan hip hop / Rap
    'tibetan hip hop': ('Tibetan Pop/Rock', 'Tibetan Hip Hop / Rap', 'tibetan hip hop'),
    'tibetan rap': ('Tibetan Pop/Rock', 'Tibetan Hip Hop / Rap', 'tibetan rap'),
    'tibetan diaspora rap': ('Tibetan Pop/Rock', 'Tibetan Hip Hop / Rap', 'tibetan diaspora rap'),
    'tibetan resistance rap': ('Tibetan Pop/Rock', 'Tibetan Hip Hop / Rap', 'tibetan resistance rap'),

    ## Tibetan Buddhist fusion
    'buddhist fusion': ('Tibetan Pop/Rock', 'Tibetan Buddhist Fusion', 'buddhist fusion'),
    'tibetan chant fusion': ('Tibetan Pop/Rock', 'Tibetan Buddhist Fusion', 'tibetan chant fusion'),
    'mantra pop': ('Tibetan Pop/Rock', 'Tibetan Buddhist Fusion', 'mantra pop'),
    'buddhist electronic': ('Tibetan Pop/Rock', 'Tibetan Buddhist Fusion', 'buddhist electronic'),

    ## Tibetan folk / Traditional
    'tibetan folk': ('Tibetan Pop/Rock', 'Tibetan Folk / Traditional', 'tibetan folk'),
    'bod folk': ('Tibetan Pop/Rock', 'Tibetan Folk / Traditional', 'bod folk'),
    'tibetan traditional': ('Tibetan Pop/Rock', 'Tibetan Folk / Traditional', 'tibetan traditional'),
    'nangma': ('Tibetan Pop/Rock', 'Tibetan Folk / Traditional', 'nangma'),
    'toeshey': ('Tibetan Pop/Rock', 'Tibetan Folk / Traditional', 'toeshey'),
    'lu': ('Tibetan Pop/Rock', 'Tibetan Folk / Traditional', 'lu'),
    'dungchen fusion': ('Tibetan Pop/Rock', 'Tibetan Folk / Traditional', 'dungchen fusion'),
    'gyaling fusion': ('Tibetan Pop/Rock', 'Tibetan Folk / Traditional', 'gyaling fusion'),

    ## Tibetan fusion
    'tibetan fusion': ('Tibetan Pop/Rock', 'Tibetan Fusion', 'tibetan fusion'),
    'himalayan fusion': ('Tibetan Pop/Rock', 'Tibetan Fusion', 'himalayan fusion'),

    ## Tibetan pop by region
    'lhasa pop': ('Tibetan Pop/Rock', 'Tibetan Pop By Region', 'lhasa pop'),
    'dharamshala pop': ('Tibetan Pop/Rock', 'Tibetan Pop By Region', 'dharamshala pop'),
    'kathmandu tibetan pop': ('Tibetan Pop/Rock', 'Tibetan Pop By Region', 'kathmandu tibetan pop'),
    'boudha pop': ('Tibetan Pop/Rock', 'Tibetan Pop By Region', 'boudha pop'),

    ## Tibetan OST
    'tibetan ost': ('Tibetan Pop/Rock', 'Tibetan OST', 'tibetan ost'),
    'tibetan movie songs': ('Tibetan Pop/Rock', 'Tibetan OST', 'tibetan movie songs'),

    ## Tibetan pop by era
    'tibetan pop 80s': ('Tibetan Pop/Rock', 'Tibetan Pop By Era', 'tibetan pop 80s'),
    'tibetan pop 90s': ('Tibetan Pop/Rock', 'Tibetan Pop By Era', 'tibetan pop 90s'),
    'tibetan pop 2000s': ('Tibetan Pop/Rock', 'Tibetan Pop By Era', 'tibetan pop 2000s'),
    'tibetan pop 2010s': ('Tibetan Pop/Rock', 'Tibetan Pop By Era', 'tibetan pop 2010s'),
    'tibetan pop 2020s': ('Tibetan Pop/Rock', 'Tibetan Pop By Era', 'tibetan pop 2020s'),
    'classic tibetan pop': ('Tibetan Pop/Rock', 'Tibetan Pop By Era', 'classic tibetan pop'),
}
