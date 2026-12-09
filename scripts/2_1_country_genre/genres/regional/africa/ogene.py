"""
Ogene
============================================================================
Nigerian Ogene and its Igbo metal-gong tradition.

Metadata
--------
MACRO       : "Ogene"
LEVEL       : "regional"
REGION      : "Africa"
COUNTRY     : "Nigeria"
DIASPORA    : ["Nigeria", "Ghana", "South Africa", "Kenya", "Tanzania", "Angola"]
LANGUAGE    : ["Igbo"]
ERA         : "1900s–present"

Features
--------
- Maps aliases and spelling variants of "Ogene" to the canonical (`Ogene`, canonical genre, original variant) tuple.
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
# OGENE — CANONICAL MAPPING TABLE
# =============================================================================
# Keys are normalized source labels; values are the canonical
# (macro_genre, canonical_genre, original_variant) tuples consumed by `detect_genre()`.

GENRE_MAPPINGS: Dict[str, Tuple[str, str, str]] = {
    ###############################################################################
    # OGENE (Nigeria)
    ###############################################################################

    ## Ogene General (English / Igbo)
    'ogene': ('Ogene', 'Ogene General (English / Igbo)', 'ogene'),
    'igbo ogene': ('Ogene', 'Ogene General (English / Igbo)', 'igbo ogene'),
    'nigerian ogene': ('Ogene', 'Ogene General (English / Igbo)', 'nigerian ogene'),
    'ogene music': ('Ogene', 'Ogene General (English / Igbo)', 'ogene music'),

    ## Subgenres
    'ogene classic': ('Ogene', 'Ogene Classic', 'ogene classic'),
    'ogene modern': ('Ogene', 'Ogene Modern', 'ogene modern'),
    'ogene pop': ('Ogene', 'Ogene Pop', 'ogene pop'),
    'ogene fusion': ('Ogene', 'Ogene Fusion', 'ogene fusion'),

    ## By region
    'enugu ogene': ('Ogene', 'Enugu Ogene', 'enugu ogene'),
    'onitsha ogene': ('Ogene', 'Onitsha Ogene', 'onitsha ogene'),
    'aba ogene': ('Ogene', 'Aba Ogene', 'aba ogene'),

    ## In Igbo
    'ogene igbo': ('Ogene', 'In Igbo', 'ogene igbo'),
    'egwu ogene': ('Ogene', 'In Igbo', 'egwu ogene'),
}
