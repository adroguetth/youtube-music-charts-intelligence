"""
Funaná
============================================================================
Cape Verdean funaná and its accordion-driven dance tradition.

Metadata
--------
MACRO       : "Funaná"
LEVEL       : "regional"
REGION      : "Africa"
COUNTRY     : "Cape Verde"
DIASPORA    : ["Cape Verde", "Nigeria", "Ghana", "South Africa", "Kenya", "Tanzania",
                "Angola"]
LANGUAGE    : ["Cape Verdean Creole"]
ERA         : "1900s–present"

Features
--------
- Maps aliases and spelling variants of "Funaná" to the canonical (`Funaná`, canonical genre, original variant) tuple.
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
# FUNANÁ — CANONICAL MAPPING TABLE
# =============================================================================
# Keys are normalized source labels; values are the canonical
# (macro_genre, canonical_genre, original_variant) tuples consumed by `detect_genre()`.

GENRE_MAPPINGS: Dict[str, Tuple[str, str, str]] = {
    ###############################################################################
    # FUNANÁ (Cape Verde)
    ###############################################################################

    ## Funaná General (English / Creole)
    'funaná': ('Funaná', 'Funaná General (English / Creole)', 'funaná'),
    'funana': ('Funaná', 'Funaná General (English / Creole)', 'funana'),
    'cabo verde funaná': ('Funaná', 'Funaná General (English / Creole)', 'cabo verde funaná'),

    ## Subgenres
    'funaná tradicional': ('Funaná', 'Funaná Tradicional', 'funaná tradicional'),
    'funaná moderno': ('Funaná', 'Funaná Moderno', 'funaná moderno'),
    'funaná dance': ('Funaná', 'Funaná Dance', 'funaná dance'),
    'funaná fusion': ('Funaná', 'Funaná Fusion', 'funaná fusion'),

    ## Fusion
    'funaná pop': ('Funaná', 'Funaná Pop', 'funaná pop'),
    'funaná eletrônico': ('Funaná', 'Funaná Eletrônico', 'funaná eletrônico'),
    'funaná hip hop': ('Funaná', 'Funaná Hip Hop', 'funaná hip hop'),

    ## By region
    'santiago funaná': ('Funaná', 'Santiago Funaná', 'santiago funaná'),
    'são vicente funaná': ('Funaná', 'São Vicente Funaná', 'são vicente funaná'),

    ## In Creole
    'batuku funaná': ('Funaná', 'Batuku Funaná', 'batuku funaná'),
    'musika di funaná': ('Funaná', 'Musika Di Funaná', 'musika di funaná'),
}
