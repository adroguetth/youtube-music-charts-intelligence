"""
Maldivian Pop/Rock
============================================================================
Maldivian pop/rock and Dhivehi-language contemporary music.

Metadata
--------
MACRO       : "Maldivian Pop/Rock"
LEVEL       : "regional"
REGION      : "South Asia"
COUNTRY     : "Maldives"
DIASPORA    : ["Maldives", "India", "Pakistan", "Bangladesh", "Nepal", "Sri Lanka"]
LANGUAGE    : ["Dhivehi", "English"]
ERA         : "1990s–present"

Features
--------
- Maps aliases and spelling variants of "Maldivian Pop/Rock" to the canonical (`Maldivian Pop/Rock`, canonical genre, original variant) tuple.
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
- **Classification**: regional (South Asia) because the scene's influence crosses national borders and diaspora communities.
- **Taxonomy**: the macro string must match `MACRO_GENRES` exactly; spacing, hyphens, and diacritics are significant.
- **Merge**: mappings are merged into `genres.GENRE_MAPPINGS` at package import time and consumed by `genre_detector.detect_genre()`.

Author: Alfonso Droguett
Repository: https://github.com/adroguetth/youtube-music-charts-intelligence
Email: adroguett.consultor@gmail.com
"""

from typing import Dict, Tuple


# =============================================================================
# MALDIVIAN POP/ROCK — CANONICAL MAPPING TABLE
# =============================================================================
# Keys are normalized source labels; values are the canonical
# (macro_genre, canonical_genre, original_variant) tuples consumed by `detect_genre()`.

GENRE_MAPPINGS: Dict[str, Tuple[str, str, str]] = {
    ###############################################################################
    # Maldivian Pop/Rock
    ###############################################################################

    ## Maldivian Pop General (English / Dhivehi)
    'maldivian pop': ('Maldivian Pop/Rock', 'Maldivian Pop General (English / Dhivehi)', 'maldivian pop'),
    'dhivehi pop': ('Maldivian Pop/Rock', 'Maldivian Pop General (English / Dhivehi)', 'dhivehi pop'),
    'pop maldivo': ('Maldivian Pop/Rock', 'Maldivian Pop General (English / Dhivehi)', 'pop maldivo'),
    'ދިވެހި ޕޮޕް': ('Maldivian Pop/Rock', 'Maldivian Pop General (English / Dhivehi)', 'ދިވެހި ޕޮޕް'),

    ## Modern Maldivian pop
    'modern maldivian pop': ('Maldivian Pop/Rock', 'Modern Maldivian Pop', 'modern maldivian pop'),
    'contemporary dhivehi pop': ('Maldivian Pop/Rock', 'Modern Maldivian Pop', 'contemporary dhivehi pop'),

    ## Maldivian rock
    'maldivian rock': ('Maldivian Pop/Rock', 'Maldivian Rock', 'maldivian rock'),
    'dhivehi rock': ('Maldivian Pop/Rock', 'Maldivian Rock', 'dhivehi rock'),

    ### Maldivian rock subgenres
    'maldivian alternative rock': ('Maldivian Pop/Rock', 'Maldivian Rock', 'maldivian alternative rock'),
    'maldivian indie rock': ('Maldivian Pop/Rock', 'Maldivian Rock', 'maldivian indie rock'),
    'maldivian metal': ('Maldivian Pop/Rock', 'Maldivian Rock', 'maldivian metal'),
    'maldivian punk': ('Maldivian Pop/Rock', 'Maldivian Rock', 'maldivian punk'),

    ## Maldivian hip hop / Rap
    'maldivian hip hop': ('Maldivian Pop/Rock', 'Maldivian Hip Hop / Rap', 'maldivian hip hop'),
    'maldivian rap': ('Maldivian Pop/Rock', 'Maldivian Hip Hop / Rap', 'maldivian rap'),
    'dhivehi rap': ('Maldivian Pop/Rock', 'Maldivian Hip Hop / Rap', 'dhivehi rap'),

    ## Maldivian R&B
    'maldivian r&b': ('Maldivian Pop/Rock', 'Maldivian R&B', 'maldivian r&b'),
    'maldivian rnb': ('Maldivian Pop/Rock', 'Maldivian R&B', 'maldivian rnb'),

    ## Traditional fusion music
    'maldivian folk': ('Maldivian Pop/Rock', 'Maldivian Folk', 'maldivian folk'),
    'boduberu fusion': ('Maldivian Pop/Rock', 'Boduberu Fusion', 'boduberu fusion'),
    'raivaru pop': ('Maldivian Pop/Rock', 'Raivaru Pop', 'raivaru pop'),
    'thara fusion': ('Maldivian Pop/Rock', 'Thara Fusion', 'thara fusion'),
    'gaa odi fusion': ('Maldivian Pop/Rock', 'Gaa Odi Fusion', 'gaa odi fusion'),

    ## Maldivian fusion
    'maldivian fusion': ('Maldivian Pop/Rock', 'Maldivian Fusion', 'maldivian fusion'),

    ## Maldivian pop by region
    'male pop': ('Maldivian Pop/Rock', 'Maldivian Pop By Region', 'male pop'),
    'addu pop': ('Maldivian Pop/Rock', 'Maldivian Pop By Region', 'addu pop'),
    'fuvahmulah pop': ('Maldivian Pop/Rock', 'Maldivian Pop By Region', 'fuvahmulah pop'),

    ## Maldivian OST
    'maldivian ost': ('Maldivian Pop/Rock', 'Maldivian OST', 'maldivian ost'),
    'dhivehi film music': ('Maldivian Pop/Rock', 'Maldivian OST', 'dhivehi film music'),

    ## Maldivian pop by era
    'maldivian pop 80s': ('Maldivian Pop/Rock', 'Maldivian Pop By Era', 'maldivian pop 80s'),
    'maldivian pop 90s': ('Maldivian Pop/Rock', 'Maldivian Pop By Era', 'maldivian pop 90s'),
    'maldivian pop 2000s': ('Maldivian Pop/Rock', 'Maldivian Pop By Era', 'maldivian pop 2000s'),
    'maldivian pop 2010s': ('Maldivian Pop/Rock', 'Maldivian Pop By Era', 'maldivian pop 2010s'),
    'maldivian pop 2020s': ('Maldivian Pop/Rock', 'Maldivian Pop By Era', 'maldivian pop 2020s'),
    'classic maldivian pop': ('Maldivian Pop/Rock', 'Maldivian Pop By Era', 'classic maldivian pop'),
}
