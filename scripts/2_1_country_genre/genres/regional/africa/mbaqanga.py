"""
Mbaqanga
============================================================================
South African mbaqanga and its township-jazz lineage.

Metadata
--------
MACRO       : "Mbaqanga"
LEVEL       : "regional"
REGION      : "Africa"
COUNTRY     : "South Africa"
DIASPORA    : ["Nigeria", "Ghana", "South Africa", "Kenya", "Tanzania", "Angola"]
LANGUAGE    : ["Zulu", "English"]
ERA         : "1960s–present"

Features
--------
- Maps aliases and spelling variants of "Mbaqanga" to the canonical (`Mbaqanga`, canonical genre, original variant) tuple.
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
# MBAQANGA — CANONICAL MAPPING TABLE
# =============================================================================
# Keys are normalized source labels; values are the canonical
# (macro_genre, canonical_genre, original_variant) tuples consumed by `detect_genre()`.

GENRE_MAPPINGS: Dict[str, Tuple[str, str, str]] = {
    ###############################################################################
    # MBAQANGA (South Africa)
    ###############################################################################

    ## Mbaqanga General (English / Zulu)
    'mbaqanga': ('Mbaqanga', 'Mbaqanga General (English / Zulu)', 'mbaqanga'),
    'south african mbaqanga': ('Mbaqanga', 'Mbaqanga General (English / Zulu)', 'south african mbaqanga'),
    'zulu mbaqanga': ('Mbaqanga', 'Mbaqanga General (English / Zulu)', 'zulu mbaqanga'),
    'mbaqanga music': ('Mbaqanga', 'Mbaqanga General (English / Zulu)', 'mbaqanga music'),

    ## Subgenres
    'mbaqanga classic': ('Mbaqanga', 'Mbaqanga Classic', 'mbaqanga classic'),
    'mbaqanga modern': ('Mbaqanga', 'Mbaqanga Modern', 'mbaqanga modern'),
    'mbaqanga pop': ('Mbaqanga', 'Mbaqanga Pop', 'mbaqanga pop'),
    'mbaqanga dance': ('Mbaqanga', 'Mbaqanga Dance', 'mbaqanga dance'),
    'mbaqanga soul': ('Mbaqanga', 'Mbaqanga Soul', 'mbaqanga soul'),

    ## Fusion
    'mbaqanga fusion': ('Mbaqanga', 'Mbaqanga Fusion', 'mbaqanga fusion'),
    'mbaqanga jazz': ('Mbaqanga', 'Mbaqanga Jazz', 'mbaqanga jazz'),
    'mbaqanga mbaqanga': ('Mbaqanga', 'Mbaqanga Mbaqanga', 'mbaqanga mbaqanga'),

    ## By region
    'soweto mbaqanga': ('Mbaqanga', 'Soweto Mbaqanga', 'soweto mbaqanga'),
    'johannesburg mbaqanga': ('Mbaqanga', 'Johannesburg Mbaqanga', 'johannesburg mbaqanga'),
    'durban mbaqanga': ('Mbaqanga', 'Durban Mbaqanga', 'durban mbaqanga'),

    ## In Zulu
    'umculo womqangala': ('Mbaqanga', 'Umculo Womqangala', 'umculo womqangala'),
    'isicathulo': ('Mbaqanga', 'Isicathulo', 'isicathulo'),
}
