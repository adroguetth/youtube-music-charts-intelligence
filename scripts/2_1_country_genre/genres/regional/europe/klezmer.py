"""
Klezmer
============================================================================
Ashkenazi Jewish instrumental and vocal tradition and its revival scenes.

Metadata
--------
MACRO       : "Klezmer"
LEVEL       : "regional"
REGION      : "Europe"
COUNTRY     : None
DIASPORA    : ["United Kingdom", "Germany", "France", "Spain", "Italy"]
LANGUAGE    : ["Yiddish", "Hebrew", "English"]
ERA         : "1900s–present"

Features
--------
- Maps aliases and spelling variants of "Klezmer" to the canonical (`Klezmer`, canonical genre, original variant) tuple.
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
# KLEZMER — CANONICAL MAPPING TABLE
# =============================================================================
# Keys are normalized source labels; values are the canonical
# (macro_genre, canonical_genre, original_variant) tuples consumed by `detect_genre()`.

GENRE_MAPPINGS: Dict[str, Tuple[str, str, str]] = {
    ###############################################################################
    # Eastern Europe and Jewish
    ###############################################################################

    ## Klezmer / Jewish Music (Eastern Europe / Diaspora)
    'klezmer': ('Klezmer', 'Klezmer', 'klezmer'),
    'klezmer music': ('Klezmer', 'Klezmer Music', 'klezmer music'),
    'ייִדישע מוזיק': ('Klezmer', 'ייִדישע מוזיק', 'ייִדישע מוזיק'),
    'klezmer fusion': ('Klezmer', 'Klezmer Fusion', 'klezmer fusion'),
    'klezmer jazz': ('Klezmer', 'Klezmer Jazz', 'klezmer jazz'),
    'klezmer rock': ('Klezmer', 'Klezmer Rock', 'klezmer rock'),
    'hasidic music': ('Klezmer', 'Hasidic Music', 'hasidic music'),
    'galician klezmer': ('Klezmer', 'Galician Klezmer', 'galician klezmer'),
    'romanian klezmer': ('Klezmer', 'Romanian Klezmer', 'romanian klezmer'),
    'hungarian klezmer': ('Klezmer', 'Hungarian Klezmer', 'hungarian klezmer'),
}
