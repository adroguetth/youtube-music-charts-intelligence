"""
Mbube
============================================================================
South African mbube and its choral vocal tradition.

Metadata
--------
MACRO       : "Mbube"
LEVEL       : "regional"
REGION      : "Africa"
COUNTRY     : "South Africa"
DIASPORA    : ["Nigeria", "Ghana", "South Africa", "Kenya", "Tanzania", "Angola"]
LANGUAGE    : ["Zulu"]
ERA         : "1930s–present"

Features
--------
- Maps aliases and spelling variants of "Mbube" to the canonical (`Mbube`, canonical genre, original variant) tuple.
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
# MBUBE — CANONICAL MAPPING TABLE
# =============================================================================
# Keys are normalized source labels; values are the canonical
# (macro_genre, canonical_genre, original_variant) tuples consumed by `detect_genre()`.

GENRE_MAPPINGS: Dict[str, Tuple[str, str, str]] = {
    ###############################################################################
    # MBUBE (South Africa)
    ###############################################################################

    ## Mbube General (English / Zulu)
    'mbube': ('Mbube', 'Mbube General (English / Zulu)', 'mbube'),
    'south african mbube': ('Mbube', 'Mbube General (English / Zulu)', 'south african mbube'),
    'zulu mbube': ('Mbube', 'Mbube General (English / Zulu)', 'zulu mbube'),
    'mbube music': ('Mbube', 'Mbube General (English / Zulu)', 'mbube music'),
    'mbube choral': ('Mbube', 'Mbube General (English / Zulu)', 'mbube choral'),

    ## Subgenres
    'mbube classic': ('Mbube', 'Mbube Classic', 'mbube classic'),
    'mbube modern': ('Mbube', 'Mbube Modern', 'mbube modern'),
    'mbube pop': ('Mbube', 'Mbube Pop', 'mbube pop'),
    'mbube gospel': ('Mbube', 'Mbube Gospel', 'mbube gospel'),

    ## By region
    'johannesburg mbube': ('Mbube', 'Johannesburg Mbube', 'johannesburg mbube'),
    'durban mbube': ('Mbube', 'Durban Mbube', 'durban mbube'),
    'kzn mbube': ('Mbube', 'Kzn Mbube', 'kzn mbube'),

    ## In Zulu
    'ingoma yombube': ('Mbube', 'Ingoma Yombube', 'ingoma yombube'),
    'umculo wesiZulu': ('Mbube', 'umculo wesiZulu', 'umculo wesiZulu'),
}
