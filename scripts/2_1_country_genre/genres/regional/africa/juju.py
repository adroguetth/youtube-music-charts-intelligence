"""
Jùjú
============================================================================
Nigerian Jùjú and its Yoruba guitar/percussion tradition.

Metadata
--------
MACRO       : "Jùjú"
LEVEL       : "regional"
REGION      : "Africa"
COUNTRY     : "Nigeria"
DIASPORA    : ["Nigeria", "Ghana", "South Africa", "Kenya", "Tanzania", "Angola"]
LANGUAGE    : ["Yoruba"]
ERA         : "1900s–present"

Features
--------
- Maps aliases and spelling variants of "Jùjú" to the canonical (`Jùjú`, canonical genre, original variant) tuple.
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
# JÙJÚ — CANONICAL MAPPING TABLE
# =============================================================================
# Keys are normalized source labels; values are the canonical
# (macro_genre, canonical_genre, original_variant) tuples consumed by `detect_genre()`.

GENRE_MAPPINGS: Dict[str, Tuple[str, str, str]] = {
    ###############################################################################
    # JÙJÚ (Nigeria)
    ###############################################################################

    ## Jùjú General (English / Yoruba)
    'jùjú': ('Jùjú', 'Jùjú General (English / Yoruba)', 'jùjú'),
    'juju': ('Jùjú', 'Jùjú General (English / Yoruba)', 'juju'),
    'nigerian jùjú': ('Jùjú', 'Jùjú General (English / Yoruba)', 'nigerian jùjú'),
    'yoruba jùjú': ('Jùjú', 'Jùjú General (English / Yoruba)', 'yoruba jùjú'),
    'music jùjú': ('Jùjú', 'Jùjú General (English / Yoruba)', 'music jùjú'),

    ## Subgenres
    'jùjú classic': ('Jùjú', 'Jùjú Classic', 'jùjú classic'),
    'jùjú modern': ('Jùjú', 'Jùjú Modern', 'jùjú modern'),
    'jùjú pop': ('Jùjú', 'Jùjú Pop', 'jùjú pop'),
    'jùjú dance': ('Jùjú', 'Jùjú Dance', 'jùjú dance'),
    'jùjú gospel': ('Jùjú', 'Jùjú Gospel', 'jùjú gospel'),

    ## Fusion
    'jùjú fusion': ('Jùjú', 'Jùjú Fusion', 'jùjú fusion'),
    'jùjú afrobeat': ('Jùjú', 'Jùjú Afrobeat', 'jùjú afrobeat'),
    'jùjú highlife': ('Jùjú', 'Jùjú Highlife', 'jùjú highlife'),

    ## By region
    'lagos jùjú': ('Jùjú', 'Lagos Jùjú', 'lagos jùjú'),
    'ibadan jùjú': ('Jùjú', 'Ibadan Jùjú', 'ibadan jùjú'),
    'abeokuta jùjú': ('Jùjú', 'Abeokuta Jùjú', 'abeokuta jùjú'),

    ## In Yoruba
    'orin jùjú': ('Jùjú', 'Orin Jùjú', 'orin jùjú'),
    'àdúrà jùjú': ('Jùjú', 'Àdúrà Jùjú', 'àdúrà jùjú'),
}
