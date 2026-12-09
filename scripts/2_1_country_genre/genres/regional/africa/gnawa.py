"""
Gnawa
============================================================================
Moroccan Gnawa and its sub-Saharan-derived trance tradition.

Metadata
--------
MACRO       : "Gnawa"
LEVEL       : "regional"
REGION      : "Africa"
COUNTRY     : "Morocco"
DIASPORA    : ["Morocco", "Nigeria", "Ghana", "South Africa", "Kenya", "Tanzania",
                "Angola"]
LANGUAGE    : ["Arabic", "Tamazight"]
ERA         : "1500s–present"

Features
--------
- Maps aliases and spelling variants of "Gnawa" to the canonical (`Gnawa`, canonical genre, original variant) tuple.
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
# GNAWA — CANONICAL MAPPING TABLE
# =============================================================================
# Keys are normalized source labels; values are the canonical
# (macro_genre, canonical_genre, original_variant) tuples consumed by `detect_genre()`.

GENRE_MAPPINGS: Dict[str, Tuple[str, str, str]] = {
    ###############################################################################
    # GNAWA (Morocco)
    ###############################################################################

    ## Gnawa General (English / Arabic / French)
    'gnawa': ('Gnawa', 'Gnawa General (English / Arabic / French)', 'gnawa'),
    'gnaoua': ('Gnawa', 'Gnawa General (English / Arabic / French)', 'gnaoua'),
    'gnawa music': ('Gnawa', 'Gnawa General (English / Arabic / French)', 'gnawa music'),
    'musique gnawa': ('Gnawa', 'Gnawa General (English / Arabic / French)', 'musique gnawa'),
    'الݣناوة': ('Gnawa', 'Gnawa General (English / Arabic / French)', 'الݣناوة'),

    ## Subgenres
    'gnawa traditionnel': ('Gnawa', 'Gnawa Traditionnel', 'gnawa traditionnel'),
    'gnawa moderne': ('Gnawa', 'Gnawa Moderne', 'gnawa moderne'),
    'gnawa fusion': ('Gnawa', 'Gnawa Fusion', 'gnawa fusion'),
    'gnawa jazz': ('Gnawa', 'Gnawa Jazz', 'gnawa jazz'),
    'gnawa rock': ('Gnawa', 'Gnawa Rock', 'gnawa rock'),
    'gnawa electro': ('Gnawa', 'Gnawa Electro', 'gnawa electro'),

    ## By region
    'marrakech gnawa': ('Gnawa', 'Marrakech Gnawa', 'marrakech gnawa'),
    'essaouira gnawa': ('Gnawa', 'Essaouira Gnawa', 'essaouira gnawa'),
    'fes gnawa': ('Gnawa', 'Fes Gnawa', 'fes gnawa'),
    'casablanca gnawa': ('Gnawa', 'Casablanca Gnawa', 'casablanca gnawa'),

    ## In Arabic / French
    'gnawa diwan': ('Gnawa', 'In Arabic / French', 'gnawa diwan'),
    'lila gnawa': ('Gnawa', 'In Arabic / French', 'lila gnawa'),
    'krakeb music': ('Gnawa', 'In Arabic / French', 'krakeb music'),  # Instrument
}
