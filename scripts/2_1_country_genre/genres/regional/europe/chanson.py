"""
Chanson
============================================================================
French chanson and its francophone singer-songwriter descendants.

Metadata
--------
MACRO       : "Chanson"
LEVEL       : "regional"
REGION      : "Europe"
COUNTRY     : "France"
DIASPORA    : ["United Kingdom", "Germany", "France", "Spain", "Italy"]
LANGUAGE    : ["French"]
ERA         : "1900s–present"

Features
--------
- Maps aliases and spelling variants of "Chanson" to the canonical (`Chanson`, canonical genre, original variant) tuple.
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
- **Classification**: regional (Europe) because the scene's influence crosses national borders and diaspora communities.
- **Taxonomy**: the macro string must match `MACRO_GENRES` exactly; spacing, hyphens, and diacritics are significant.
- **Merge**: mappings are merged into `genres.GENRE_MAPPINGS` at package import time and consumed by `genre_detector.detect_genre()`.

Author: Alfonso Droguett
Repository: https://github.com/adroguetth/youtube-music-charts-intelligence
Email: adroguett.consultor@gmail.com
"""

from typing import Dict, Tuple


# =============================================================================
# CHANSON — CANONICAL MAPPING TABLE
# =============================================================================
# Keys are normalized source labels; values are the canonical
# (macro_genre, canonical_genre, original_variant) tuples consumed by `detect_genre()`.

GENRE_MAPPINGS: Dict[str, Tuple[str, str, str]] = {
    ###############################################################################
    # France and Benelux
    ###############################################################################

    ## Chanson / Variété (France / Belgium / Switzerland)
    'chanson': ('Chanson', 'Chanson', 'chanson'),
    'chanson française': ('Chanson', 'Chanson Française', 'chanson française'),
    'chanson réaliste': ('Chanson', 'Chanson Réaliste', 'chanson réaliste'),
    'chanson à texte': ('Chanson', 'Chanson À Texte', 'chanson à texte'),
    'variété française': ('Chanson', 'Variété Française', 'variété française'),
    'pop française': ('Chanson', 'Pop Française', 'pop française'),
    'rock français': ('Chanson', 'Rock Français', 'rock français'),
    'chanson belge': ('Chanson', 'Chanson Belge', 'chanson belge'),
    'chanson suisse': ('Chanson', 'Chanson Suisse', 'chanson suisse'),
}
