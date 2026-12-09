"""
Kizomba/Zouk
============================================================================
Angolan/Cape Verdean kizomba and zouk and their diaspora dance scenes.

Metadata
--------
MACRO       : "Kizomba/Zouk"
LEVEL       : "regional"
REGION      : "Africa"
COUNTRY     : "Angola"
DIASPORA    : ["Nigeria", "Ghana", "South Africa", "Kenya", "Tanzania", "Angola"]
LANGUAGE    : ["Portuguese", "Cape Verdean Creole"]
ERA         : "1980s–present"

Features
--------
- Maps aliases and spelling variants of "Kizomba/Zouk" to the canonical (`Kizomba/Zouk`, canonical genre, original variant) tuple.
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
- **Classification**: regional (Africa) because the scene's influence crosses national borders and diaspora communities.
- **Taxonomy**: the macro string must match `MACRO_GENRES` exactly; spacing, hyphens, and diacritics are significant.
- **Merge**: mappings are merged into `genres.GENRE_MAPPINGS` at package import time and consumed by `genre_detector.detect_genre()`.

Author: Alfonso Droguett
Repository: https://github.com/adroguetth/youtube-music-charts-intelligence
Email: adroguett.consultor@gmail.com
"""

from typing import Dict, Tuple


# =============================================================================
# KIZOMBA/ZOUK — CANONICAL MAPPING TABLE
# =============================================================================
# Keys are normalized source labels; values are the canonical
# (macro_genre, canonical_genre, original_variant) tuples consumed by `detect_genre()`.

GENRE_MAPPINGS: Dict[str, Tuple[str, str, str]] = {
    ###############################################################################
    # KIZOMBA / ZOUK (Angola / Cape Verde)
    ###############################################################################

    ## Kizomba General
    'kizomba': ('Kizomba/Zouk', 'Kizomba General', 'kizomba'),
    'kizomba music': ('Kizomba/Zouk', 'Kizomba General', 'kizomba music'),
    'música kizomba': ('Kizomba/Zouk', 'Kizomba General', 'música kizomba'),
    'kizomba angolana': ('Kizomba/Zouk', 'Kizomba General', 'kizomba angolana'),

    ## Zouk General
    'zouk': ('Kizomba/Zouk', 'Zouk General', 'zouk'),
    'zouk love': ('Kizomba/Zouk', 'Zouk General', 'zouk love'),
    'zouk antilhês': ('Kizomba/Zouk', 'Zouk General', 'zouk antilhês'),  # Antillean zouk
    'zouk brasileiro': ('Kizomba/Zouk', 'Zouk General', 'zouk brasileiro'),

    ## Kizomba subgenres
    'kizomba clássica': ('Kizomba/Zouk', 'Kizomba Subgenres', 'kizomba clássica'),
    'kizomba moderna': ('Kizomba/Zouk', 'Kizomba Subgenres', 'kizomba moderna'),
    'kizomba romântica': ('Kizomba/Zouk', 'Kizomba Subgenres', 'kizomba romântica'),
    'kizomba sensual': ('Kizomba/Zouk', 'Kizomba Subgenres', 'kizomba sensual'),
    'kizomba fusion': ('Kizomba/Zouk', 'Kizomba Subgenres', 'kizomba fusion'),
    'ghetto kizomba': ('Kizomba/Zouk', 'Kizomba Subgenres', 'ghetto kizomba'),  # Urban variant

    ## Cape Verde
    'colá': ('Kizomba/Zouk', 'Cape Verde', 'colá'),
    'cabo love': ('Kizomba/Zouk', 'Cape Verde', 'cabo love'),

    ## Fusions
    'kizomba pop': ('Kizomba/Zouk', 'Kizomba Pop', 'kizomba pop'),
    'kizomba house': ('Kizomba/Zouk', 'Kizomba House', 'kizomba house'),
    'kizomba r&b': ('Kizomba/Zouk', 'Kizomba R&B', 'kizomba r&b'),
    'zouk r&b': ('Kizomba/Zouk', 'Zouk R&B', 'zouk r&b'),
    'zouk pop': ('Kizomba/Zouk', 'Zouk Pop', 'zouk pop'),

    ## By region
    'luanda kizomba': ('Kizomba/Zouk', 'Luanda Kizomba', 'luanda kizomba'),
    'praia kizomba': ('Kizomba/Zouk', 'Praia Kizomba', 'praia kizomba'),
    'lisboa kizomba': ('Kizomba/Zouk', 'Lisboa Kizomba', 'lisboa kizomba'),  # Important in diaspora
    'paris kizomba': ('Kizomba/Zouk', 'Paris Kizomba', 'paris kizomba'),

    ## In Portuguese / Creole
    'morna': ('Kizomba/Zouk', 'In Portuguese / Creole', 'morna'),  # Cape Verde, related but more traditional
    'coladera': ('Kizomba/Zouk', 'In Portuguese / Creole', 'coladera'),
    'batuku': ('Kizomba/Zouk', 'In Portuguese / Creole', 'batuku'),
}
