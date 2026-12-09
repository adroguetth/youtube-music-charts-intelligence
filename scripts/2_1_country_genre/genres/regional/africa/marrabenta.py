"""
Marrabenta
============================================================================
Mozambican marrabenta and its dance-band tradition.

Metadata
--------
MACRO       : "Marrabenta"
LEVEL       : "regional"
REGION      : "Africa"
COUNTRY     : "Mozambique"
DIASPORA    : ["Mozambique", "Nigeria", "Ghana", "South Africa", "Kenya", "Tanzania",
                "Angola"]
LANGUAGE    : ["Portuguese", "Shangaan"]
ERA         : "1950s–present"

Features
--------
- Maps aliases and spelling variants of "Marrabenta" to the canonical (`Marrabenta`, canonical genre, original variant) tuple.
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
# MARRABENTA — CANONICAL MAPPING TABLE
# =============================================================================
# Keys are normalized source labels; values are the canonical
# (macro_genre, canonical_genre, original_variant) tuples consumed by `detect_genre()`.

GENRE_MAPPINGS: Dict[str, Tuple[str, str, str]] = {
    ###############################################################################
    # MARRABENTA (Mozambique)
    ###############################################################################

    ## Marrabenta General (English / Portuguese)
    'marrabenta': ('Marrabenta', 'Marrabenta General (English / Portuguese)', 'marrabenta'),
    'mozambican marrabenta': ('Marrabenta', 'Marrabenta General (English / Portuguese)', 'mozambican marrabenta'),
    'música marrabenta': ('Marrabenta', 'Marrabenta General (English / Portuguese)', 'música marrabenta'),

    ## Subgenres
    'marrabenta clássica': ('Marrabenta', 'Marrabenta Clássica', 'marrabenta clássica'),
    'marrabenta moderna': ('Marrabenta', 'Marrabenta Moderna', 'marrabenta moderna'),
    'marrabenta dance': ('Marrabenta', 'Marrabenta Dance', 'marrabenta dance'),
    'marrabenta pop': ('Marrabenta', 'Marrabenta Pop', 'marrabenta pop'),

    ## Fusion
    'marrabenta fusion': ('Marrabenta', 'Marrabenta Fusion', 'marrabenta fusion'),
    'marrabenta rock': ('Marrabenta', 'Marrabenta Rock', 'marrabenta rock'),
    'marrabenta hip hop': ('Marrabenta', 'Marrabenta Hip Hop', 'marrabenta hip hop'),

    ## By region
    'maputo marrabenta': ('Marrabenta', 'Maputo Marrabenta', 'maputo marrabenta'),
    'beira marrabenta': ('Marrabenta', 'Beira Marrabenta', 'beira marrabenta'),
    'nampula marrabenta': ('Marrabenta', 'Nampula Marrabenta', 'nampula marrabenta'),

    ## In Portuguese
    'ritmo marrabenta': ('Marrabenta', 'Ritmo Marrabenta', 'ritmo marrabenta'),
    'musica de moçambique': ('Marrabenta', 'Musica de Moçambique', 'musica de moçambique'),
}
