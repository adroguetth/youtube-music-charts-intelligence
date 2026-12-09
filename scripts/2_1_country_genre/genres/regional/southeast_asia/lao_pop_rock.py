"""
Lao Pop/Rock
============================================================================
Lao pop/rock and mor lam-derived contemporary styles.

Metadata
--------
MACRO       : "Lao Pop/Rock"
LEVEL       : "regional"
REGION      : "Southeast Asia"
COUNTRY     : "Laos"
DIASPORA    : ["Laos", "Thailand", "Vietnam", "Philippines", "Indonesia", "Malaysia",
                "Singapore"]
LANGUAGE    : ["Lao"]
ERA         : "1990s–present"

Features
--------
- Maps aliases and spelling variants of "Lao Pop/Rock" to the canonical (`Lao Pop/Rock`, canonical genre, original variant) tuple.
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
- **Classification**: regional (Southeast Asia) because the scene's influence crosses national borders and diaspora communities.
- **Taxonomy**: the macro string must match `MACRO_GENRES` exactly; spacing, hyphens, and diacritics are significant.
- **Merge**: mappings are merged into `genres.GENRE_MAPPINGS` at package import time and consumed by `genre_detector.detect_genre()`.

Author: Alfonso Droguett
Repository: https://github.com/adroguetth/youtube-music-charts-intelligence
Email: adroguett.consultor@gmail.com
"""

from typing import Dict, Tuple


# =============================================================================
# LAO POP/ROCK — CANONICAL MAPPING TABLE
# =============================================================================
# Keys are normalized source labels; values are the canonical
# (macro_genre, canonical_genre, original_variant) tuples consumed by `detect_genre()`.

GENRE_MAPPINGS: Dict[str, Tuple[str, str, str]] = {
    ###############################################################################
    # Lao Pop/Rock
    ###############################################################################

    ## Lao Pop General (English / Lao)
    'lao pop': ('Lao Pop/Rock', 'Lao Pop General (English / Lao)', 'lao pop'),
    'laos pop': ('Lao Pop/Rock', 'Lao Pop General (English / Lao)', 'laos pop'),
    'pop laosiano': ('Lao Pop/Rock', 'Lao Pop General (English / Lao)', 'pop laosiano'),
    'phleng lao': ('Lao Pop/Rock', 'Lao Pop General (English / Lao)', 'phleng lao'),

    ## Mor Lam (main genre)
    'mor lam': ('Lao Pop/Rock', 'Mor Lam (Main Genre)', 'mor lam'),
    'molam': ('Lao Pop/Rock', 'Mor Lam (Main Genre)', 'molam'),
    'lam lao': ('Lao Pop/Rock', 'Mor Lam (Main Genre)', 'lam lao'),
    'mor lam sing': ('Lao Pop/Rock', 'Mor Lam (Main Genre)', 'mor lam sing'),
    'mor lam tradicional': ('Lao Pop/Rock', 'Mor Lam (Main Genre)', 'mor lam tradicional'),
    'lam saravane': ('Lao Pop/Rock', 'Mor Lam (Main Genre)', 'lam saravane'),
    'lam luang': ('Lao Pop/Rock', 'Mor Lam (Main Genre)', 'lam luang'),

    ## Modern Lao pop / Fusion
    'lao modern pop': ('Lao Pop/Rock', 'Modern Lao Pop / Fusion', 'lao modern pop'),
    'contemporary lao pop': ('Lao Pop/Rock', 'Modern Lao Pop / Fusion', 'contemporary lao pop'),
    'mor lam pop': ('Lao Pop/Rock', 'Modern Lao Pop / Fusion', 'mor lam pop'),
    'mor lam fusion': ('Lao Pop/Rock', 'Modern Lao Pop / Fusion', 'mor lam fusion'),

    ## Lao rock
    'lao rock': ('Lao Pop/Rock', 'Lao Rock', 'lao rock'),
    'vientiane rock': ('Lao Pop/Rock', 'Lao Rock', 'vientiane rock'),
    'rock laosiano': ('Lao Pop/Rock', 'Lao Rock', 'rock laosiano'),

    ### Lao rock subgenres
    'lao alternative rock': ('Lao Pop/Rock', 'Lao Rock', 'lao alternative rock'),
    'lao indie rock': ('Lao Pop/Rock', 'Lao Rock', 'lao indie rock'),
    'lao metal': ('Lao Pop/Rock', 'Lao Rock', 'lao metal'),
    'lao punk': ('Lao Pop/Rock', 'Lao Rock', 'lao punk'),

    ## Lao hip hop / Rap
    'lao hip hop': ('Lao Pop/Rock', 'Lao Hip Hop / Rap', 'lao hip hop'),
    'lao rap': ('Lao Pop/Rock', 'Lao Hip Hop / Rap', 'lao rap'),
    'vientiane rap': ('Lao Pop/Rock', 'Lao Hip Hop / Rap', 'vientiane rap'),

    ## Lao folk / Traditional
    'lao folk': ('Lao Pop/Rock', 'Lao Folk / Traditional', 'lao folk'),
    'lao traditional': ('Lao Pop/Rock', 'Lao Folk / Traditional', 'lao traditional'),
    'khene fusion': ('Lao Pop/Rock', 'Lao Folk / Traditional', 'khene fusion'),

    ## Lao fusion
    'lao fusion': ('Lao Pop/Rock', 'Lao Fusion', 'lao fusion'),

    ## Lao pop by region
    'vientiane pop': ('Lao Pop/Rock', 'Lao Pop By Region', 'vientiane pop'),
    'luang prabang pop': ('Lao Pop/Rock', 'Lao Pop By Region', 'luang prabang pop'),
    'pakse pop': ('Lao Pop/Rock', 'Lao Pop By Region', 'pakse pop'),
    'savannakhet pop': ('Lao Pop/Rock', 'Lao Pop By Region', 'savannakhet pop'),

    ## Lao OST
    'lao ost': ('Lao Pop/Rock', 'Lao OST', 'lao ost'),
    'lao movie songs': ('Lao Pop/Rock', 'Lao OST', 'lao movie songs'),

    ## Lao pop by era
    'lao pop 80s': ('Lao Pop/Rock', 'Lao Pop By Era', 'lao pop 80s'),
    'lao pop 90s': ('Lao Pop/Rock', 'Lao Pop By Era', 'lao pop 90s'),
    'lao pop 2000s': ('Lao Pop/Rock', 'Lao Pop By Era', 'lao pop 2000s'),
    'lao pop 2010s': ('Lao Pop/Rock', 'Lao Pop By Era', 'lao pop 2010s'),
    'lao pop 2020s': ('Lao Pop/Rock', 'Lao Pop By Era', 'lao pop 2020s'),
}
