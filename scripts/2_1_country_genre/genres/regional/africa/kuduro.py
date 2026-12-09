"""
Kuduro
============================================================================
Angolan kuduro and its fast electronic dance style.

Metadata
--------
MACRO       : "Kuduro"
LEVEL       : "regional"
REGION      : "Africa"
COUNTRY     : "Angola"
DIASPORA    : ["Nigeria", "Ghana", "South Africa", "Kenya", "Tanzania", "Angola"]
LANGUAGE    : ["Portuguese"]
ERA         : "1990s–present"

Features
--------
- Maps aliases and spelling variants of "Kuduro" to the canonical (`Kuduro`, canonical genre, original variant) tuple.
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
# KUDURO — CANONICAL MAPPING TABLE
# =============================================================================
# Keys are normalized source labels; values are the canonical
# (macro_genre, canonical_genre, original_variant) tuples consumed by `detect_genre()`.

GENRE_MAPPINGS: Dict[str, Tuple[str, str, str]] = {
    ###############################################################################
    # KUDURO (Angola)
    ###############################################################################

    ## Kuduro General (English / Portuguese)
    'kuduro': ('Kuduro', 'Kuduro General (English / Portuguese)', 'kuduro'),
    'kuduru': ('Kuduro', 'Kuduro General (English / Portuguese)', 'kuduru'),
    'angolan kuduro': ('Kuduro', 'Kuduro General (English / Portuguese)', 'angolan kuduro'),
    'música kuduro': ('Kuduro', 'Kuduro General (English / Portuguese)', 'música kuduro'),

    ## Subgenres and styles
    'kuduro clássico': ('Kuduro', 'Kuduro Clássico', 'kuduro clássico'),
    'kuduro moderno': ('Kuduro', 'Kuduro Moderno', 'kuduro moderno'),
    'kuduro batidão': ('Kuduro', 'Kuduro Batidão', 'kuduro batidão'),
    'kuduro progressivo': ('Kuduro', 'Kuduro Progressivo', 'kuduro progressivo'),

    ## Fusions
    'kuduro pop': ('Kuduro', 'Kuduro Pop', 'kuduro pop'),
    'kuduro house': ('Kuduro', 'Kuduro House', 'kuduro house'),
    'kuduro eletrônico': ('Kuduro', 'Kuduro Eletrônico', 'kuduro eletrônico'),
    'kuduro hip hop': ('Kuduro', 'Kuduro Hip Hop', 'kuduro hip hop'),

    ## By region
    'luanda kuduro': ('Kuduro', 'Luanda Kuduro', 'luanda kuduro'),
    'benguela kuduro': ('Kuduro', 'Benguela Kuduro', 'benguela kuduro'),
    'huambo kuduro': ('Kuduro', 'Huambo Kuduro', 'huambo kuduro'),

    ## In Portuguese
    'batida angolana': ('Kuduro', 'Batida Angolana', 'batida angolana'),
    'musica de luanda': ('Kuduro', 'Musica de Luanda', 'musica de luanda'),
}
