"""
Macanese Pop/Rock
============================================================================
Macanese pop/rock and the Sino-Portuguese local scene.

Metadata
--------
MACRO       : "Macanese Pop/Rock"
LEVEL       : "regional"
REGION      : "Oriental Asia"
COUNTRY     : "Macau"
DIASPORA    : ["Macau", "South Korea", "Japan", "China", "Taiwan", "Hong Kong"]
LANGUAGE    : ["Cantonese", "Portuguese"]
ERA         : "1980s–present"

Features
--------
- Maps aliases and spelling variants of "Macanese Pop/Rock" to the canonical (`Macanese Pop/Rock`, canonical genre, original variant) tuple.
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
- **Classification**: regional (Oriental Asia) because the scene's influence crosses national borders and diaspora communities.
- **Taxonomy**: the macro string must match `MACRO_GENRES` exactly; spacing, hyphens, and diacritics are significant.
- **Merge**: mappings are merged into `genres.GENRE_MAPPINGS` at package import time and consumed by `genre_detector.detect_genre()`.

Author: Alfonso Droguett
Repository: https://github.com/adroguetth/youtube-music-charts-intelligence
Email: adroguett.consultor@gmail.com
"""

from typing import Dict, Tuple


# =============================================================================
# MACANESE POP/ROCK — CANONICAL MAPPING TABLE
# =============================================================================
# Keys are normalized source labels; values are the canonical
# (macro_genre, canonical_genre, original_variant) tuples consumed by `detect_genre()`.

GENRE_MAPPINGS: Dict[str, Tuple[str, str, str]] = {
    ###############################################################################
    # Macanese Pop/Rock
    ###############################################################################

    ## Macanese Pop General (English / Portuguese / Cantonese)
    'macanese pop': ('Macanese Pop/Rock', 'Macanese Pop', 'macanese pop'),
    'macau pop': ('Macanese Pop/Rock', 'Macau Pop', 'macau pop'),
    'pop macaense': ('Macanese Pop/Rock', 'Pop Macaense', 'pop macaense'),
    'pop de macau': ('Macanese Pop/Rock', 'Pop de Macau', 'pop de macau'),
    'música macaense': ('Macanese Pop/Rock', 'Música Macaense', 'música macaense'),

    ## Modern Macanese pop
    'modern macanese pop': ('Macanese Pop/Rock', 'Modern Macanese Pop', 'modern macanese pop'),
    'contemporary macau music': ('Macanese Pop/Rock', 'Modern Macanese Pop', 'contemporary macau music'),

    ## Macanese rock
    'macanese rock': ('Macanese Pop/Rock', 'Macanese Rock', 'macanese rock'),
    'macau rock': ('Macanese Pop/Rock', 'Macanese Rock', 'macau rock'),

    ### Macanese rock subgenres
    'macanese alternative rock': ('Macanese Pop/Rock', 'Macanese Rock', 'macanese alternative rock'),
    'macanese indie rock': ('Macanese Pop/Rock', 'Macanese Rock', 'macanese indie rock'),
    'macanese metal': ('Macanese Pop/Rock', 'Macanese Rock', 'macanese metal'),

    ## Macanese hip hop / Rap
    'macanese hip hop': ('Macanese Pop/Rock', 'Macanese Hip Hop / Rap', 'macanese hip hop'),
    'macanese rap': ('Macanese Pop/Rock', 'Macanese Hip Hop / Rap', 'macanese rap'),
    'macau rap': ('Macanese Pop/Rock', 'Macanese Hip Hop / Rap', 'macau rap'),

    ## Macanese R&B
    'macanese r&b': ('Macanese Pop/Rock', 'Macanese R&B', 'macanese r&b'),
    'macanese rnb': ('Macanese Pop/Rock', 'Macanese R&B', 'macanese rnb'),

    ## Luso-Chinese fusion (Macanese Fado, etc.)
    'fado macaense': ('Macanese Pop/Rock', 'Luso-Chinese Fusion (Macanese Fado, Etc.)', 'fado macaense'),
    'música luso-chinesa': ('Macanese Pop/Rock', 'Luso-Chinese Fusion (Macanese Fado, Etc.)', 'música luso-chinesa'),
    'cantonese fado': ('Macanese Pop/Rock', 'Luso-Chinese Fusion (Macanese Fado, Etc.)', 'cantonese fado'),
    'patuá fusion': ('Macanese Pop/Rock', 'Luso-Chinese Fusion (Macanese Fado, Etc.)', 'patuá fusion'),

    ## Traditional fusion music
    'macanese folk': ('Macanese Pop/Rock', 'Macanese Folk', 'macanese folk'),
    'música tradicional macaense': ('Macanese Pop/Rock', 'Música Tradicional Macaense', 'música tradicional macaense'),

    ## Macanese fusion
    'macanese fusion': ('Macanese Pop/Rock', 'Macanese Fusion', 'macanese fusion'),

    ## Macanese pop by region
    'macau peninsula pop': ('Macanese Pop/Rock', 'Macanese Pop By Region', 'macau peninsula pop'),
    'taipa pop': ('Macanese Pop/Rock', 'Macanese Pop By Region', 'taipa pop'),
    'coloane pop': ('Macanese Pop/Rock', 'Macanese Pop By Region', 'coloane pop'),

    ## Macanese OST
    'macanese ost': ('Macanese Pop/Rock', 'Macanese OST', 'macanese ost'),
    'macau film music': ('Macanese Pop/Rock', 'Macanese OST', 'macau film music'),

    ## Macanese pop by era
    'macanese pop 80s': ('Macanese Pop/Rock', 'Macanese Pop By Era', 'macanese pop 80s'),
    'macanese pop 90s': ('Macanese Pop/Rock', 'Macanese Pop By Era', 'macanese pop 90s'),
    'macanese pop 2000s': ('Macanese Pop/Rock', 'Macanese Pop By Era', 'macanese pop 2000s'),
    'macanese pop 2010s': ('Macanese Pop/Rock', 'Macanese Pop By Era', 'macanese pop 2010s'),
    'macanese pop 2020s': ('Macanese Pop/Rock', 'Macanese Pop By Era', 'macanese pop 2020s'),
    'classic macanese pop': ('Macanese Pop/Rock', 'Macanese Pop By Era', 'classic macanese pop'),
}
