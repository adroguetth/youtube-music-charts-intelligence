"""
Manele
============================================================================
Romanian manele and its Balkan-urban fusion scene.

Metadata
--------
MACRO       : "Manele"
LEVEL       : "regional"
REGION      : "Balkans"
COUNTRY     : "Romania"
DIASPORA    : ["Bulgaria", "Serbia", "Romania", "Greece", "North Macedonia", "Turkey"]
LANGUAGE    : ["Romanian", "Romani"]
ERA         : "1990s–present"

Features
--------
- Maps aliases and spelling variants of "Manele" to the canonical (`Manele`, canonical genre, original variant) tuple.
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
- **Classification**: regional (Balkans) because the scene's influence crosses national borders and diaspora communities.
- **Taxonomy**: the macro string must match `MACRO_GENRES` exactly; spacing, hyphens, and diacritics are significant.
- **Merge**: mappings are merged into `genres.GENRE_MAPPINGS` at package import time and consumed by `genre_detector.detect_genre()`.

Author: Alfonso Droguett
Repository: https://github.com/adroguetth/youtube-music-charts-intelligence
Email: adroguett.consultor@gmail.com
"""

from typing import Dict, Tuple


# =============================================================================
# MANELE — CANONICAL MAPPING TABLE
# =============================================================================
# Keys are normalized source labels; values are the canonical
# (macro_genre, canonical_genre, original_variant) tuples consumed by `detect_genre()`.

GENRE_MAPPINGS: Dict[str, Tuple[str, str, str]] = {
    ###############################################################################
    # EUROPE - Regional scenes (non-global)
    ###############################################################################
    # NOTE: Global genres like pop, rock, hip-hop, etc. are already covered
    # in previous sections. Here we only add those with strong regional identity
    # that don't fit into standard categories.

    ###############################################################################
    # Balkans
    ###############################################################################

    ## Manele (Romania)
    'manele': ('Manele', 'Manele (Romania)', 'manele'),
    'muzică manele': ('Manele', 'Manele (Romania)', 'muzică manele'),
    'muzica de petrecere': ('Manele', 'Manele (Romania)', 'muzica de petrecere'),
    'manele vechi': ('Manele', 'Manele (Romania)', 'manele vechi'),
    'manele noi': ('Manele', 'Manele (Romania)', 'manele noi'),
    'manele românești': ('Manele', 'Manele (Romania)', 'manele românești'),
    'manele aromâne': ('Manele', 'Manele (Romania)', 'manele aromâne'),
    'manele pop': ('Manele', 'Manele (Romania)', 'manele pop'),
    'manele house': ('Manele', 'Manele (Romania)', 'manele house'),
}
