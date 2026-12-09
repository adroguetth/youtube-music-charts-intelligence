"""
Tallava
============================================================================
Kosovo/Albanian tallava and its diaspora dance scene.

Metadata
--------
MACRO       : "Tallava"
LEVEL       : "regional"
REGION      : "Balkans"
COUNTRY     : "Kosovo"
DIASPORA    : ["Kosovo", "Bulgaria", "Serbia", "Romania", "Greece", "North Macedonia",
                "Turkey"]
LANGUAGE    : ["Albanian"]
ERA         : "1990s–present"

Features
--------
- Maps aliases and spelling variants of "Tallava" to the canonical (`Tallava`, canonical genre, original variant) tuple.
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
# TALLAVA — CANONICAL MAPPING TABLE
# =============================================================================
# Keys are normalized source labels; values are the canonical
# (macro_genre, canonical_genre, original_variant) tuples consumed by `detect_genre()`.

GENRE_MAPPINGS: Dict[str, Tuple[str, str, str]] = {
    ###############################################################################
    # Balkans
    ###############################################################################

    ## Tallava (Kosovo / Albania)
    'tallava': ('Tallava', 'Tallava (Kosovo / Albania)', 'tallava'),
    'tallava music': ('Tallava', 'Tallava (Kosovo / Albania)', 'tallava music'),
    'muzikë tallava': ('Tallava', 'Tallava (Kosovo / Albania)', 'muzikë tallava'),
    'tallava kosovare': ('Tallava', 'Tallava (Kosovo / Albania)', 'tallava kosovare'),
    'tallava shqiptare': ('Tallava', 'Tallava (Kosovo / Albania)', 'tallava shqiptare'),
    'tallava moderne': ('Tallava', 'Tallava (Kosovo / Albania)', 'tallava moderne'),
    'tallava pop': ('Tallava', 'Tallava (Kosovo / Albania)', 'tallava pop'),
}
