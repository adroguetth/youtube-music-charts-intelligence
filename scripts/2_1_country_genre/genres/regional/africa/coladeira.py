"""
Coladeira
============================================================================
Cape Verdean coladeira and its morna-adjacent variants.

Metadata
--------
MACRO       : "Coladeira"
LEVEL       : "regional"
REGION      : "Africa"
COUNTRY     : "Cape Verde"
DIASPORA    : ["Cape Verde", "Nigeria", "Ghana", "South Africa", "Kenya", "Tanzania",
                "Angola"]
LANGUAGE    : ["Cape Verdean Creole"]
ERA         : "1900s–present"

Features
--------
- Maps aliases and spelling variants of "Coladeira" to the canonical (`Coladeira`, canonical genre, original variant) tuple.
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
# COLADEIRA — CANONICAL MAPPING TABLE
# =============================================================================
# Keys are normalized source labels; values are the canonical
# (macro_genre, canonical_genre, original_variant) tuples consumed by `detect_genre()`.

GENRE_MAPPINGS: Dict[str, Tuple[str, str, str]] = {
    ###############################################################################
    # COLADEIRA (Cape Verde)
    ###############################################################################

    ## Coladeira General (English / Creole)
    'coladeira': ('Coladeira', 'Coladeira General (English / Creole)', 'coladeira'),
    'koladera': ('Coladeira', 'Coladeira General (English / Creole)', 'koladera'),
    'cabo verde coladeira': ('Coladeira', 'Coladeira General (English / Creole)', 'cabo verde coladeira'),

    ## Subgenres
    'coladeira clássica': ('Coladeira', 'Coladeira Clássica', 'coladeira clássica'),
    'coladeira moderna': ('Coladeira', 'Coladeira Moderna', 'coladeira moderna'),
    'coladeira dance': ('Coladeira', 'Coladeira Dance', 'coladeira dance'),

    ## Fusion
    'coladeira pop': ('Coladeira', 'Coladeira Pop', 'coladeira pop'),
    'coladeira zouk': ('Coladeira', 'Coladeira Zouk', 'coladeira zouk'),
    'coladeira funaná': ('Coladeira', 'Coladeira Funaná', 'coladeira funaná'),

    ## By region
    'praia coladeira': ('Coladeira', 'Praia Coladeira', 'praia coladeira'),
    'mindelo coladeira': ('Coladeira', 'Mindelo Coladeira', 'mindelo coladeira'),

    ## In Creole
    'morna coladeira': ('Coladeira', 'Morna Coladeira', 'morna coladeira'),
    'musika di koladera': ('Coladeira', 'Musika Di Koladera', 'musika di koladera'),
}
