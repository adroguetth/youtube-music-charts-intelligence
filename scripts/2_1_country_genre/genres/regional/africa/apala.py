"""
Apala
============================================================================
Nigerian Apala and its Yoruba percussion/vocal tradition.

Metadata
--------
MACRO       : "Apala"
LEVEL       : "regional"
REGION      : "Africa"
COUNTRY     : "Nigeria"
DIASPORA    : ["Nigeria", "Ghana", "South Africa", "Kenya", "Tanzania", "Angola"]
LANGUAGE    : ["Yoruba"]
ERA         : "1930s–present"

Features
--------
- Maps aliases and spelling variants of "Apala" to the canonical (`Apala`, canonical genre, original variant) tuple.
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
# APALA — CANONICAL MAPPING TABLE
# =============================================================================
# Keys are normalized source labels; values are the canonical
# (macro_genre, canonical_genre, original_variant) tuples consumed by `detect_genre()`.

GENRE_MAPPINGS: Dict[str, Tuple[str, str, str]] = {
    ###############################################################################
    # APALA (Nigeria)
    ###############################################################################

    ## Apala General (English / Yoruba)
    'apala': ('Apala', 'Apala General (English / Yoruba)', 'apala'),
    'àpàlà': ('Apala', 'Apala General (English / Yoruba)', 'àpàlà'),
    'nigerian apala': ('Apala', 'Apala General (English / Yoruba)', 'nigerian apala'),
    'yoruba apala': ('Apala', 'Apala General (English / Yoruba)', 'yoruba apala'),
    'apala music': ('Apala', 'Apala General (English / Yoruba)', 'apala music'),

    ## Subgenres
    'apala classic': ('Apala', 'Apala Classic', 'apala classic'),
    'apala modern': ('Apala', 'Apala Modern', 'apala modern'),
    'apala fusion': ('Apala', 'Apala Fusion', 'apala fusion'),

    ## By region
    'lagos apala': ('Apala', 'Lagos Apala', 'lagos apala'),
    'abeokuta apala': ('Apala', 'Abeokuta Apala', 'abeokuta apala'),

    ## In Yoruba
    'orin àpàlà': ('Apala', 'Orin Àpàlà', 'orin àpàlà'),
}
