"""
Maskandi
============================================================================
South African maskandi and its Zulu guitar tradition.

Metadata
--------
MACRO       : "Maskandi"
LEVEL       : "regional"
REGION      : "Africa"
COUNTRY     : "South Africa"
DIASPORA    : ["Nigeria", "Ghana", "South Africa", "Kenya", "Tanzania", "Angola"]
LANGUAGE    : ["Zulu"]
ERA         : "1900s–present"

Features
--------
- Maps aliases and spelling variants of "Maskandi" to the canonical (`Maskandi`, canonical genre, original variant) tuple.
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
# MASKANDI — CANONICAL MAPPING TABLE
# =============================================================================
# Keys are normalized source labels; values are the canonical
# (macro_genre, canonical_genre, original_variant) tuples consumed by `detect_genre()`.

GENRE_MAPPINGS: Dict[str, Tuple[str, str, str]] = {
    ###############################################################################
    # MASKANDI (South Africa)
    ###############################################################################

    ## Maskandi General (English / Zulu)
    'maskandi': ('Maskandi', 'Maskandi General (English / Zulu)', 'maskandi'),
    'south african maskandi': ('Maskandi', 'Maskandi General (English / Zulu)', 'south african maskandi'),
    'zulu maskandi': ('Maskandi', 'Maskandi General (English / Zulu)', 'zulu maskandi'),
    'maskandi music': ('Maskandi', 'Maskandi General (English / Zulu)', 'maskandi music'),
    'izihlabo': ('Maskandi', 'Maskandi General (English / Zulu)', 'izihlabo'),

    ## Subgenres
    'maskandi classic': ('Maskandi', 'Maskandi Classic', 'maskandi classic'),
    'maskandi modern': ('Maskandi', 'Maskandi Modern', 'maskandi modern'),
    'maskandi pop': ('Maskandi', 'Maskandi Pop', 'maskandi pop'),
    'maskandi dance': ('Maskandi', 'Maskandi Dance', 'maskandi dance'),
    'maskandi guitar': ('Maskandi', 'Maskandi Guitar', 'maskandi guitar'),

    ## Fusion
    'maskandi fusion': ('Maskandi', 'Maskandi Fusion', 'maskandi fusion'),
    'maskandi hip hop': ('Maskandi', 'Maskandi Hip Hop', 'maskandi hip hop'),
    'maskandi maskandi': ('Maskandi', 'Maskandi Maskandi', 'maskandi maskandi'),

    ## By region
    'durban maskandi': ('Maskandi', 'Durban Maskandi', 'durban maskandi'),
    'johannesburg maskandi': ('Maskandi', 'Johannesburg Maskandi', 'johannesburg maskandi'),
    'kzn maskandi': ('Maskandi', 'Kzn Maskandi', 'kzn maskandi'),

    ## In Zulu
    'umculo wamaskandi': ('Maskandi', 'Umculo Wamaskandi', 'umculo wamaskandi'),
    'isishameni': ('Maskandi', 'Isishameni', 'isishameni'),
}
