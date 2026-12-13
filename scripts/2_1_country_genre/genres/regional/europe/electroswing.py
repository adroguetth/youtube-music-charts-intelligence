"""
Electroswing
============================================================================
Transnational electro-swing revival blending swing samples with electronic production.

Metadata
--------
MACRO       : "Electroswing"
LEVEL       : "regional"
REGION      : "Europe"
COUNTRY     : None
DIASPORA    : ["United Kingdom", "Germany", "France", "Spain", "Italy"]
LANGUAGE    : ["English", "French", "German"]
ERA         : "2000s–present"

Features
--------
- Maps aliases and spelling variants of "Electroswing" to the canonical (`Electroswing`, canonical genre, original variant) tuple.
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
# ELECTROSWING — CANONICAL MAPPING TABLE
# =============================================================================
# Keys are normalized source labels; values are the canonical
# (macro_genre, canonical_genre, original_variant) tuples consumed by `detect_genre()`.

GENRE_MAPPINGS: Dict[str, Tuple[str, str, str]] = {
    ###############################################################################
    # United Kingdom and Ireland
    ###############################################################################

    ## Electroswing / Swing Revival (UK / Europe)
    'electro swing': ('Electroswing', 'Electroswing', 'electro swing'),
    'electroswing': ('Electroswing', 'Electroswing ', 'electroswing'),
    'swing house': ('Electroswing', 'Electroswing House', 'swing house'),
    'gypsy swing electronic': ('Electroswing', 'Electroswing', 'gypsy swing electronic'),
    'jazz house': ('Electroswing', 'Electroswing Jazz', 'jazz house'),
    'swing revival': ('Electroswing', 'Swing Revival', 'swing revival'),
    'neo swing': ('Electroswing', 'Swing Revival', 'neo swing'),
}
