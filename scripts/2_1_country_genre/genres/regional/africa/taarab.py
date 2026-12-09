"""
Taarab
============================================================================
Tanzanian/Zanzibari taarab and its Swahili orchestral tradition.

Metadata
--------
MACRO       : "Taarab"
LEVEL       : "regional"
REGION      : "Africa"
COUNTRY     : "Tanzania"
DIASPORA    : ["Nigeria", "Ghana", "South Africa", "Kenya", "Tanzania", "Angola"]
LANGUAGE    : ["Swahili", "Arabic"]
ERA         : "1900s–present"

Features
--------
- Maps aliases and spelling variants of "Taarab" to the canonical (`Taarab`, canonical genre, original variant) tuple.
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
# TAARAB — CANONICAL MAPPING TABLE
# =============================================================================
# Keys are normalized source labels; values are the canonical
# (macro_genre, canonical_genre, original_variant) tuples consumed by `detect_genre()`.

GENRE_MAPPINGS: Dict[str, Tuple[str, str, str]] = {
    ###############################################################################
    # TAARAB (Tanzania / Zanzibar / Kenya)
    ###############################################################################

    ## Taarab General (English / Swahili / Arabic)
    'taarab': ('Taarab', 'Taarab General (English / Swahili / Arabic)', 'taarab'),
    'tarab': ('Taarab', 'Taarab General (English / Swahili / Arabic)', 'tarab'),
    'taarab music': ('Taarab', 'Taarab General (English / Swahili / Arabic)', 'taarab music'),
    'muziki wa taarab': ('Taarab', 'Taarab General (English / Swahili / Arabic)', 'muziki wa taarab'),

    ## Subgenres
    'taarab classique': ('Taarab', 'Taarab Classique', 'taarab classique'),
    'taarab moderne': ('Taarab', 'Taarab Moderne', 'taarab moderne'),
    'taarab ya kisasa': ('Taarab', 'Taarab Ya Kisasa', 'taarab ya kisasa'),
    'taarab fusion': ('Taarab', 'Taarab Fusion', 'taarab fusion'),
    'taarab pop': ('Taarab', 'Taarab Pop', 'taarab pop'),

    ## By region
    'zanzibar taarab': ('Taarab', 'Zanzibar Taarab', 'zanzibar taarab'),
    'dar es salaam taarab': ('Taarab', 'Dar Es Salaam Taarab', 'dar es salaam taarab'),
    'mombasa taarab': ('Taarab', 'Mombasa Taarab', 'mombasa taarab'),
    'lamu taarab': ('Taarab', 'Lamu Taarab', 'lamu taarab'),
    'kenyan taarab': ('Taarab', 'Kenyan Taarab', 'kenyan taarab'),
    'tanzanian taarab': ('Taarab', 'Tanzanian Taarab', 'tanzanian taarab'),

    ## In Swahili / Arabic
    'kidumbak': ('Taarab', 'In Swahili / Arabic', 'kidumbak'),  # Related style
    'taarab ya zamani': ('Taarab', 'In Swahili / Arabic', 'taarab ya zamani'),
    'ngoma ya taarab': ('Taarab', 'In Swahili / Arabic', 'ngoma ya taarab'),
}
