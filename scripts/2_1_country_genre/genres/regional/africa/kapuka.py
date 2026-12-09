"""
Kapuka
============================================================================
Kenyan kapuka and the Nairobi pop scene.

Metadata
--------
MACRO       : "Kapuka"
LEVEL       : "regional"
REGION      : "Africa"
COUNTRY     : "Kenya"
DIASPORA    : ["Nigeria", "Ghana", "South Africa", "Kenya", "Tanzania", "Angola"]
LANGUAGE    : ["Swahili", "English"]
ERA         : "2000s–present"

Features
--------
- Maps aliases and spelling variants of "Kapuka" to the canonical (`Kapuka`, canonical genre, original variant) tuple.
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
# KAPUKA — CANONICAL MAPPING TABLE
# =============================================================================
# Keys are normalized source labels; values are the canonical
# (macro_genre, canonical_genre, original_variant) tuples consumed by `detect_genre()`.

GENRE_MAPPINGS: Dict[str, Tuple[str, str, str]] = {
    ###############################################################################
    # KAPUKA (Kenya)
    ###############################################################################

    ## Kapuka General (English / Swahili / Sheng)
    'kapuka': ('Kapuka', 'Kapuka General (English / Swahili / Sheng)', 'kapuka'),
    'kenyan kapuka': ('Kapuka', 'Kapuka General (English / Swahili / Sheng)', 'kenyan kapuka'),
    'kapuka music': ('Kapuka', 'Kapuka General (English / Swahili / Sheng)', 'kapuka music'),

    ## Subgenres
    'kapuka classic': ('Kapuka', 'Kapuka Classic', 'kapuka classic'),
    'kapuka modern': ('Kapuka', 'Kapuka Modern', 'kapuka modern'),
    'kapuka dance': ('Kapuka', 'Kapuka Dance', 'kapuka dance'),
    'kapuka pop': ('Kapuka', 'Kapuka Pop', 'kapuka pop'),

    ## Fusion
    'kapuka hip hop': ('Kapuka', 'Kapuka Hip Hop', 'kapuka hip hop'),
    'kapuka r&b': ('Kapuka', 'Kapuka R&B', 'kapuka r&b'),
    'kapuka reggae': ('Kapuka', 'Kapuka Reggae', 'kapuka reggae'),

    ## By region
    'nairobi kapuka': ('Kapuka', 'Nairobi Kapuka', 'nairobi kapuka'),
    'mombasa kapuka': ('Kapuka', 'Mombasa Kapuka', 'mombasa kapuka'),
    'kisumu kapuka': ('Kapuka', 'Kisumu Kapuka', 'kisumu kapuka'),

    ## In Sheng / Swahili
    'kapuka sheng': ('Kapuka', 'In Sheng / Swahili', 'kapuka sheng'),
    'muziki wa kapuka': ('Kapuka', 'In Sheng / Swahili', 'muziki wa kapuka'),
}
