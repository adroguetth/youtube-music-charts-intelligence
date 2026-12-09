"""
Benga
============================================================================
Kenyan benga and its guitar-driven regional variants.

Metadata
--------
MACRO       : "Benga"
LEVEL       : "regional"
REGION      : "Africa"
COUNTRY     : "Kenya"
DIASPORA    : ["Nigeria", "Ghana", "South Africa", "Kenya", "Tanzania", "Angola"]
LANGUAGE    : ["Luo", "Swahili"]
ERA         : "1960s–present"

Features
--------
- Maps aliases and spelling variants of "Benga" to the canonical (`Benga`, canonical genre, original variant) tuple.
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
# BENGA — CANONICAL MAPPING TABLE
# =============================================================================
# Keys are normalized source labels; values are the canonical
# (macro_genre, canonical_genre, original_variant) tuples consumed by `detect_genre()`.

GENRE_MAPPINGS: Dict[str, Tuple[str, str, str]] = {
    ###############################################################################
    # BENGA (Kenya)
    ###############################################################################

    ## Benga General (English / Swahili / Luo)
    'benga': ('Benga', 'Benga General (English / Swahili / Luo)', 'benga'),
    'kenyan benga': ('Benga', 'Benga General (English / Swahili / Luo)', 'kenyan benga'),
    'benga music': ('Benga', 'Benga General (English / Swahili / Luo)', 'benga music'),
    'muziki wa benga': ('Benga', 'Benga General (English / Swahili / Luo)', 'muziki wa benga'),

    ## Subgenres
    'benga classic': ('Benga', 'Benga Classic', 'benga classic'),
    'benga modern': ('Benga', 'Benga Modern', 'benga modern'),
    'benga pop': ('Benga', 'Benga Pop', 'benga pop'),
    'benga dance': ('Benga', 'Benga Dance', 'benga dance'),

    ## Fusion
    'benga fusion': ('Benga', 'Benga Fusion', 'benga fusion'),
    'benga rock': ('Benga', 'Benga Rock', 'benga rock'),
    'benga r&b': ('Benga', 'Benga R&B', 'benga r&b'),

    ## By region
    'kisumu benga': ('Benga', 'Kisumu Benga', 'kisumu benga'),
    'nairobi benga': ('Benga', 'Nairobi Benga', 'nairobi benga'),
    'western kenya benga': ('Benga', 'Western Kenya Benga', 'western kenya benga'),

    ## In Luo / Swahili
    'ohangla benga': ('Benga', 'In Luo / Swahili', 'ohangla benga'),  # Related style
    'benga luo': ('Benga', 'In Luo / Swahili', 'benga luo'),
}
