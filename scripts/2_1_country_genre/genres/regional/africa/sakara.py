"""
Sakara
============================================================================
Nigerian Sakara and its Yoruba vocal/percussion tradition.

Metadata
--------
MACRO       : "Sakara"
LEVEL       : "regional"
REGION      : "Africa"
COUNTRY     : "Nigeria"
DIASPORA    : ["Nigeria", "Ghana", "South Africa", "Kenya", "Tanzania", "Angola"]
LANGUAGE    : ["Yoruba"]
ERA         : "1900s–present"

Features
--------
- Maps aliases and spelling variants of "Sakara" to the canonical (`Sakara`, canonical genre, original variant) tuple.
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
# SAKARA — CANONICAL MAPPING TABLE
# =============================================================================
# Keys are normalized source labels; values are the canonical
# (macro_genre, canonical_genre, original_variant) tuples consumed by `detect_genre()`.

GENRE_MAPPINGS: Dict[str, Tuple[str, str, str]] = {
    ###############################################################################
    # SAKARA (Nigeria)
    ###############################################################################

    ## Sakara General (English / Yoruba)
    'sakara': ('Sakara', 'Sakara General (English / Yoruba)', 'sakara'),
    'nigerian sakara': ('Sakara', 'Sakara General (English / Yoruba)', 'nigerian sakara'),
    'yoruba sakara': ('Sakara', 'Sakara General (English / Yoruba)', 'yoruba sakara'),
    'sakara music': ('Sakara', 'Sakara General (English / Yoruba)', 'sakara music'),

    ## Subgenres
    'sakara classic': ('Sakara', 'Sakara Classic', 'sakara classic'),
    'sakara modern': ('Sakara', 'Sakara Modern', 'sakara modern'),
    'sakara fusion': ('Sakara', 'Sakara Fusion', 'sakara fusion'),

    ## By region
    'lagos sakara': ('Sakara', 'Lagos Sakara', 'lagos sakara'),
    'ibadan sakara': ('Sakara', 'Ibadan Sakara', 'ibadan sakara'),

    ## In Yoruba
    'orin sakara': ('Sakara', 'Orin Sakara', 'orin sakara'),
}
