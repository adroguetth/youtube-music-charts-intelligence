"""
Schlager
============================================================================
Central and Northern European schlager, including Finnish iskelmä.

Metadata
--------
MACRO       : "Schlager"  # also hosts "Iskelmä"
LEVEL       : "regional"
REGION      : "Europe"
COUNTRY     : "Germany"
DIASPORA    : ["United Kingdom", "Germany", "France", "Spain", "Italy"]
LANGUAGE    : ["German", "Finnish", "Swedish", "English"]
ERA         : "1950s–present"

Features
--------
- Maps aliases and spelling variants of "Schlager" to the canonical (`Schlager`, canonical genre, original variant) tuple.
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
- **Classification**: regional (Europe) because the scene's influence crosses national borders and diaspora communities.
- **Taxonomy**: the macro string must match `MACRO_GENRES` exactly; spacing, hyphens, and diacritics are significant.
- **Merge**: mappings are merged into `genres.GENRE_MAPPINGS` at package import time and consumed by `genre_detector.detect_genre()`.

Author: Alfonso Droguett
Repository: https://github.com/adroguetth/youtube-music-charts-intelligence
Email: adroguett.consultor@gmail.com
"""

from typing import Dict, Tuple


# =============================================================================
# SCHLAGER / ISKELMÄ — CANONICAL MAPPING TABLE
# =============================================================================
# Keys are normalized source labels; values are the canonical
# (macro_genre, canonical_genre, original_variant) tuples consumed by `detect_genre()`.

GENRE_MAPPINGS: Dict[str, Tuple[str, str, str]] = {
    ###############################################################################
    # Central Europe and Alps
    ###############################################################################

    ## Schlager (Germany / Austria / Switzerland / Benelux)
    'schlager': ('Schlager', 'Schlager', 'schlager'),
    'volksmusik': ('Schlager', 'Volksmusik', 'volksmusik'),
    'deutsche schlager': ('Schlager', 'Deutsche Schlager', 'deutsche schlager'),
    'schlager pop': ('Schlager', 'Schlager Pop', 'schlager pop'),
    'schlager rock': ('Schlager', 'Schlager Rock', 'schlager rock'),
    'party schlager': ('Schlager', 'Party Schlager', 'party schlager'),
    'österreichischer schlager': ('Schlager', 'Österreichischer Schlager', 'österreichischer schlager'),
    'schweizer schlager': ('Schlager', 'Schweizer Schlager', 'schweizer schlager'),
    'nederlandstalige muziek': ('Schlager', 'Nederlandstalige Muziek', 'nederlandstalige muziek'),

    ###############################################################################
    # Scandinavia and Nordic
    ###############################################################################

    ## Iskelmä / Kuunku (Finland)
    'iskelmä': ('Iskelmä', 'Iskelmä / Kuunku (Finland)', 'iskelmä'),
    'suomalainen iskelmä': ('Iskelmä', 'Iskelmä / Kuunku (Finland)', 'suomalainen iskelmä'),
    'kuunku': ('Iskelmä', 'Iskelmä / Kuunku (Finland)', 'kuunku'),
    'humppa': ('Iskelmä', 'Iskelmä / Kuunku (Finland)', 'humppa'),
    'finntango': ('Iskelmä', 'Iskelmä / Kuunku (Finland)', 'finntango'),
    'iskelmä rock': ('Iskelmä', 'Iskelmä / Kuunku (Finland)', 'iskelmä rock'),
    'iskelmä pop': ('Iskelmä', 'Iskelmä / Kuunku (Finland)', 'iskelmä pop'),
}
