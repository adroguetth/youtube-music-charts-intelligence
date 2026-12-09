"""
Soukous/Ndombolo
============================================================================
Congolese soukous/ndombolo and the DRC/Congo dance-band tradition.

Metadata
--------
MACRO       : "Soukous/Ndombolo"
LEVEL       : "regional"
REGION      : "Africa"
COUNTRY     : "Democratic Republic of Congo"
DIASPORA    : ["Democratic Republic of Congo", "Nigeria", "Ghana", "South Africa",
                "Kenya", "Tanzania", "Angola"]
LANGUAGE    : ["Lingala", "French"]
ERA         : "1960s–present"

Features
--------
- Maps aliases and spelling variants of "Soukous/Ndombolo" to the canonical (`Soukous/Ndombolo`, canonical genre, original variant) tuple.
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
# SOUKOUS/NDOMBOLO — CANONICAL MAPPING TABLE
# =============================================================================
# Keys are normalized source labels; values are the canonical
# (macro_genre, canonical_genre, original_variant) tuples consumed by `detect_genre()`.

GENRE_MAPPINGS: Dict[str, Tuple[str, str, str]] = {
    ###############################################################################
    # SOUKOUS / NDOMBOLO (DRC / Congo)
    ###############################################################################

    ## Soukous General (English / Lingala / French)
    'soukous': ('Soukous/Ndombolo', 'Soukous General (English / Lingala / French)', 'soukous'),
    'soukous music': ('Soukous/Ndombolo', 'Soukous General (English / Lingala / French)', 'soukous music'),
    'lingala music': ('Soukous/Ndombolo', 'Soukous General (English / Lingala / French)', 'lingala music'),
    'congo music': ('Soukous/Ndombolo', 'Soukous General (English / Lingala / French)', 'congo music'),
    'rumba congolaise': ('Soukous/Ndombolo', 'Soukous General (English / Lingala / French)', 'rumba congolaise'),

    ## Ndombolo
    'ndombolo': ('Soukous/Ndombolo', 'Ndombolo', 'ndombolo'),
    'ndombolo dance': ('Soukous/Ndombolo', 'Ndombolo', 'ndombolo dance'),
    'ndombolo moderne': ('Soukous/Ndombolo', 'Ndombolo', 'ndombolo moderne'),

    ## Subgenres
    'soukous classique': ('Soukous/Ndombolo', 'Soukous Classique', 'soukous classique'),
    'soukous moderne': ('Soukous/Ndombolo', 'Soukous Moderne', 'soukous moderne'),
    'soukous rumba': ('Soukous/Ndombolo', 'Soukous Rumba', 'soukous rumba'),
    'soukous pop': ('Soukous/Ndombolo', 'Soukous Pop', 'soukous pop'),
    'soukous rock': ('Soukous/Ndombolo', 'Soukous Rock', 'soukous rock'),

    ## By region
    'kinshasa soukous': ('Soukous/Ndombolo', 'Kinshasa Soukous', 'kinshasa soukous'),
    'brazzaville soukous': ('Soukous/Ndombolo', 'Brazzaville Soukous', 'brazzaville soukous'),
    'lubumbashi soukous': ('Soukous/Ndombolo', 'Lubumbashi Soukous', 'lubumbashi soukous'),

    ## In Lingala / French
    'mboka lingala': ('Soukous/Ndombolo', 'In Lingala / French', 'mboka lingala'),
    'congo rumba': ('Soukous/Ndombolo', 'In Lingala / French', 'congo rumba'),
    'musique congolaise': ('Soukous/Ndombolo', 'In Lingala / French', 'musique congolaise'),
}
