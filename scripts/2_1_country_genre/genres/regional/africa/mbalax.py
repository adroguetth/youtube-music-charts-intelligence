"""
Mbalax
============================================================================
Senegalese mbalax and its sabar/funk/pop fusion.

Metadata
--------
MACRO       : "Mbalax"
LEVEL       : "regional"
REGION      : "Africa"
COUNTRY     : "Senegal"
DIASPORA    : ["Senegal", "Nigeria", "Ghana", "South Africa", "Kenya", "Tanzania",
                "Angola"]
LANGUAGE    : ["Wolof", "French"]
ERA         : "1970s–present"

Features
--------
- Maps aliases and spelling variants of "Mbalax" to the canonical (`Mbalax`, canonical genre, original variant) tuple.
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
# MBALAX — CANONICAL MAPPING TABLE
# =============================================================================
# Keys are normalized source labels; values are the canonical
# (macro_genre, canonical_genre, original_variant) tuples consumed by `detect_genre()`.

GENRE_MAPPINGS: Dict[str, Tuple[str, str, str]] = {
    ###############################################################################
    # MBALAX (Senegal)
    ###############################################################################

    ## Mbalax General (English / Wolof / French)
    'mbalax': ('Mbalax', 'Mbalax General (English / Wolof / French)', 'mbalax'),
    'mbalakh': ('Mbalax', 'Mbalax General (English / Wolof / French)', 'mbalakh'),
    'senegalese pop': ('Mbalax', 'Mbalax General (English / Wolof / French)', 'senegalese pop'),
    'mbalax senegal': ('Mbalax', 'Mbalax General (English / Wolof / French)', 'mbalax senegal'),

    ## Subgenres
    'mbalax classique': ('Mbalax', 'Mbalax Classique', 'mbalax classique'),
    'mbalax moderne': ('Mbalax', 'Mbalax Moderne', 'mbalax moderne'),
    'mbalax dance': ('Mbalax', 'Mbalax Dance', 'mbalax dance'),
    'mbalax sabar': ('Mbalax', 'Mbalax Sabar', 'mbalax sabar'),  # Based on sabar rhythm

    ## Fusions
    'mbalax pop': ('Mbalax', 'Mbalax Pop', 'mbalax pop'),
    'mbalax hip hop': ('Mbalax', 'Mbalax Hip Hop', 'mbalax hip hop'),
    'mbalax r&b': ('Mbalax', 'Mbalax R&B', 'mbalax r&b'),
    'mbalax reggae': ('Mbalax', 'Mbalax Reggae', 'mbalax reggae'),

    ## By region
    'dakar mbalax': ('Mbalax', 'Dakar Mbalax', 'dakar mbalax'),
    'thiès mbalax': ('Mbalax', 'Thiès Mbalax', 'thiès mbalax'),
    'saint louis mbalax': ('Mbalax', 'Saint Louis Mbalax', 'saint louis mbalax'),

    ## In Wolof / French
    'mbalax wolof': ('Mbalax', 'In Wolof / French', 'mbalax wolof'),
    'musique sénégalaise': ('Mbalax', 'In Wolof / French', 'musique sénégalaise'),
    'tassou': ('Mbalax', 'In Wolof / French', 'tassou'),
}
