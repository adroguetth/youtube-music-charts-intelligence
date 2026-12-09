"""
Dansband
============================================================================
Swedish and Nordic dansband dance-orchestra music.

Metadata
--------
MACRO       : "Dansband"
LEVEL       : "regional"
REGION      : "Europe"
COUNTRY     : "Sweden"
DIASPORA    : ["Sweden", "United Kingdom", "Germany", "France", "Spain", "Italy"]
LANGUAGE    : ["Swedish", "Norwegian", "Danish"]
ERA         : "1960s–present"

Features
--------
- Maps aliases and spelling variants of "Dansband" to the canonical (`Dansband`, canonical genre, original variant) tuple.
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
# DANSBAND — CANONICAL MAPPING TABLE
# =============================================================================
# Keys are normalized source labels; values are the canonical
# (macro_genre, canonical_genre, original_variant) tuples consumed by `detect_genre()`.

GENRE_MAPPINGS: Dict[str, Tuple[str, str, str]] = {
    ###############################################################################
    # Scandinavia and Nordic
    ###############################################################################

    ## Dansband (Sweden / Norway / Denmark)
    'dansband': ('Dansband', 'Dansband (Sweden / Norway / Denmark)', 'dansband'),
    'dansbandsmusik': ('Dansband', 'Dansband (Sweden / Norway / Denmark)', 'dansbandsmusik'),
    'modern dansband': ('Dansband', 'Dansband (Sweden / Norway / Denmark)', 'modern dansband'),
    'dansband pop': ('Dansband', 'Dansband (Sweden / Norway / Denmark)', 'dansband pop'),
    'dansband rock': ('Dansband', 'Dansband (Sweden / Norway / Denmark)', 'dansband rock'),
    'svensk dansband': ('Dansband', 'Dansband (Sweden / Norway / Denmark)', 'svensk dansband'),
    'norsk dansband': ('Dansband', 'Dansband (Sweden / Norway / Denmark)', 'norsk dansband'),
    'dansk dansband': ('Dansband', 'Dansband (Sweden / Norway / Denmark)', 'dansk dansband'),
}
