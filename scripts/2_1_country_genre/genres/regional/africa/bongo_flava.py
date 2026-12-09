"""
Bongo Flava
============================================================================
Tanzanian Bongo Flava and the Swahili-language urban scene.

Metadata
--------
MACRO       : "Bongo Flava"
LEVEL       : "regional"
REGION      : "Africa"
COUNTRY     : "Tanzania"
DIASPORA    : ["Nigeria", "Ghana", "South Africa", "Kenya", "Tanzania", "Angola"]
LANGUAGE    : ["Swahili", "English"]
ERA         : "1990s–present"

Features
--------
- Maps aliases and spelling variants of "Bongo Flava" to the canonical (`Bongo Flava`, canonical genre, original variant) tuple.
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
# BONGO FLAVA — CANONICAL MAPPING TABLE
# =============================================================================
# Keys are normalized source labels; values are the canonical
# (macro_genre, canonical_genre, original_variant) tuples consumed by `detect_genre()`.

GENRE_MAPPINGS: Dict[str, Tuple[str, str, str]] = {
    ###############################################################################
    # BONGO FLAVA (Tanzania)
    ###############################################################################

    ## Bongo Flava General (English / Swahili)
    'bongo flava': ('Bongo Flava', 'Bongo Flava General (English / Swahili)', 'bongo flava'),
    'bongo flavour': ('Bongo Flava', 'Bongo Flava General (English / Swahili)', 'bongo flavour'),
    'tanzanian pop': ('Bongo Flava', 'Bongo Flava General (English / Swahili)', 'tanzanian pop'),
    'bongo fleva': ('Bongo Flava', 'Bongo Flava General (English / Swahili)', 'bongo fleva'),

    ## Subgenres
    'bongo flava clásico': ('Bongo Flava', 'Bongo Flava Clásico', 'bongo flava clásico'),
    'bongo flava classic': ('Bongo Flava', 'Bongo Flava Classic', 'bongo flava classic'),
    'bongo rnb': ('Bongo Flava', 'Bongo Rnb', 'bongo rnb'),
    'bongo rap': ('Bongo Flava', 'Bongo Rap', 'bongo rap'),
    'bongo flava romántico': ('Bongo Flava', 'Bongo Flava Romántico', 'bongo flava romántico'),
    'bongo love': ('Bongo Flava', 'Bongo Love', 'bongo love'),

    ## Related styles
    'singeli': ('Bongo Flava', 'Singeli', 'singeli'),
    'singeli music': ('Bongo Flava', 'Singeli Music', 'singeli music'),
    'tanzanian zouk': ('Bongo Flava', 'Tanzanian Zouk', 'tanzanian zouk'),
    'afrobeat tanzano': ('Bongo Flava', 'Afrobeat Tanzano', 'afrobeat tanzano'),

    ## Fusions
    'bongo flava pop': ('Bongo Flava', 'Bongo Flava Pop', 'bongo flava pop'),
    'bongo flava dance': ('Bongo Flava', 'Bongo Flava Dance', 'bongo flava dance'),
    'bongo flava reggae': ('Bongo Flava', 'Bongo Flava Reggae', 'bongo flava reggae'),

    ## By region
    'dar es salaam pop': ('Bongo Flava', 'Dar Es Salaam Pop', 'dar es salaam pop'),
    'arusha pop': ('Bongo Flava', 'Arusha Pop', 'arusha pop'),
    'mwanza pop': ('Bongo Flava', 'Mwanza Pop', 'mwanza pop'),
    'zanzibar pop': ('Bongo Flava', 'Zanzibar Pop', 'zanzibar pop'),

    ## In Swahili
    'bongo flava kiswahili': ('Bongo Flava', 'Bongo Flava Kiswahili', 'bongo flava kiswahili'),
    'muziki wa kisasa tanzania': ('Bongo Flava', 'Muziki Wa Kisasa Tanzania', 'muziki wa kisasa tanzania'),
}
