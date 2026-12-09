"""
Fuji
============================================================================
Nigerian Fuji and its Yoruba vocal/percussion tradition.

Metadata
--------
MACRO       : "Fuji"
LEVEL       : "regional"
REGION      : "Africa"
COUNTRY     : "Nigeria"
DIASPORA    : ["Nigeria", "Ghana", "South Africa", "Kenya", "Tanzania", "Angola"]
LANGUAGE    : ["Yoruba"]
ERA         : "1960s–present"

Features
--------
- Maps aliases and spelling variants of "Fuji" to the canonical (`Fuji`, canonical genre, original variant) tuple.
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
# FUJI — CANONICAL MAPPING TABLE
# =============================================================================
# Keys are normalized source labels; values are the canonical
# (macro_genre, canonical_genre, original_variant) tuples consumed by `detect_genre()`.

GENRE_MAPPINGS: Dict[str, Tuple[str, str, str]] = {
    ###############################################################################
    # FUJI (Nigeria)
    ###############################################################################

    ## Fuji General (English / Yoruba)
    'fuji': ('Fuji', 'Fuji General (English / Yoruba)', 'fuji'),
    'nigerian fuji': ('Fuji', 'Fuji General (English / Yoruba)', 'nigerian fuji'),
    'yoruba fuji': ('Fuji', 'Fuji General (English / Yoruba)', 'yoruba fuji'),
    'fuji music': ('Fuji', 'Fuji General (English / Yoruba)', 'fuji music'),

    ## Subgenres
    'fuji classic': ('Fuji', 'Fuji Classic', 'fuji classic'),
    'fuji modern': ('Fuji', 'Fuji Modern', 'fuji modern'),
    'fuji pop': ('Fuji', 'Fuji Pop', 'fuji pop'),
    'fuji dance': ('Fuji', 'Fuji Dance', 'fuji dance'),
    'fuji gospel': ('Fuji', 'Fuji Gospel', 'fuji gospel'),
    'bọn fuji': ('Fuji', 'Bọn Fuji', 'bọn fuji'),

    ## Fusion
    'fuji fusion': ('Fuji', 'Fuji Fusion', 'fuji fusion'),
    'fuji afrobeat': ('Fuji', 'Fuji Afrobeat', 'fuji afrobeat'),
    'fuji hip hop': ('Fuji', 'Fuji Hip Hop', 'fuji hip hop'),

    ## By region
    'lagos fuji': ('Fuji', 'Lagos Fuji', 'lagos fuji'),
    'ibadan fuji': ('Fuji', 'Ibadan Fuji', 'ibadan fuji'),
    'oyo fuji': ('Fuji', 'Oyo Fuji', 'oyo fuji'),

    ## In Yoruba
    'orin fuji': ('Fuji', 'Orin Fuji', 'orin fuji'),
    'àpàlà fuji': ('Fuji', 'Àpàlà Fuji', 'àpàlà fuji'),  # Relationship with apala
}
