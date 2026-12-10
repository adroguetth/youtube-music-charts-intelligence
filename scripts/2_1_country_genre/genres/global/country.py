"""
Country
============================================================================
Country music and its mainstream, outlaw, and Americana derivatives.

Metadata
--------
MACRO       : "Country"
LEVEL       : "global"
REGION      : "Global"
COUNTRY     : None
DIASPORA    : ["Global"]
LANGUAGE    : ["English", "Spanish", "Portuguese", "French"]
ERA         : "1920s–present"

Features
--------
- Maps aliases and spelling variants of "Country" to the canonical (`Country`, canonical genre, original variant) tuple.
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
- **Classification**: global (supranational) because the category applies across regions and is not tied to a single country.
- **Taxonomy**: the macro string must match `MACRO_GENRES` exactly; spacing, hyphens, and diacritics are significant.
- **Merge**: mappings are merged into `genres.GENRE_MAPPINGS` at package import time and consumed by `genre_detector.detect_genre()`.

Author: Alfonso Droguett
Repository: https://github.com/adroguetth/youtube-music-charts-intelligence
Email: adroguett.consultor@gmail.com
"""

from typing import Dict, Tuple


# =============================================================================
# COUNTRY — CANONICAL MAPPING TABLE
# =============================================================================
# Keys are normalized source labels; values are the canonical
# (macro_genre, canonical_genre, original_variant) tuples consumed by `detect_genre()`.

GENRE_MAPPINGS: Dict[str, Tuple[str, str, str]] = {
    ###############################################################################
    # Country
    ###############################################################################

    ## General Country
    'country': ('Country', 'General Country', 'country'),
    'country music': ('Country', 'General Country', 'country music'),
    'música country': ('Country', 'General Country', 'música country'),

    ## Classic country / Honky tonk
    'classic country': ('Country', 'Classic Country / Honky Tonk', 'classic country'),
    'country clásico': ('Country', 'Classic Country / Honky Tonk', 'country clásico'),
    'honky tonk': ('Country', 'Classic Country / Honky Tonk', 'honky tonk'),

    ## Country pop
    'country pop': ('Country', 'Country Pop', 'country pop'),
    'country-pop': ('Country', 'Country Pop', 'country-pop'),

    ## Country rock
    'country rock': ('Country', 'Country Rock', 'country rock'),
    'country-rock': ('Country', 'Country Rock', 'country-rock'),

    ## Outlaw country
    'outlaw country': ('Country', 'Outlaw Country', 'outlaw country'),

    ## Bluegrass
    'bluegrass': ('Country', 'Bluegrass', 'bluegrass'),
    'bluegrass music': ('Country', 'Bluegrass', 'bluegrass music'),

    ## Americana
    'americana': ('Country', 'Americana', 'americana'),

    ## Western
    'western': ('Country', 'Western', 'western'),
    'western music': ('Country', 'Western', 'western music'),
    'cowboy': ('Country', 'Western', 'cowboy'),

    ## Nashville sound
    'nashville sound': ('Country', 'Nashville Sound', 'nashville sound'),
    'nashville country': ('Country', 'Nashville Sound', 'nashville country'),

    ## Alternative country / Alt-country
    'alternative country': ('Country', 'Alternative Country / Alt-Country', 'alternative country'),
    'alt-country': ('Country', 'Alternative Country / Alt-Country', 'alt-country'),
    'country alternativo': ('Country', 'Alternative Country / Alt-Country', 'country alternativo'),
    'insurgent country': ('Country', 'Alternative Country / Alt-Country', 'insurgent country'),

    ## Texas country
    'texas country': ('Country', 'Texas Country', 'texas country'),

    ## Red Dirt
    'red dirt': ('Country', 'Red Dirt', 'red dirt'),

    ## Bakersfield sound
    'bakersfield sound': ('Country', 'Bakersfield Sound', 'bakersfield sound'),

    ## Progressive bluegrass
    'progressive bluegrass': ('Country', 'Progressive Bluegrass', 'progressive bluegrass'),
    'newgrass': ('Country', 'Progressive Bluegrass', 'newgrass'),

    ## Country gospel
    'country gospel': ('Country', 'Country Gospel', 'country gospel'),
}
