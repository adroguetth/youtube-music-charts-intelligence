"""
Cambodian Pop/Rock
============================================================================
Cambodian pop/rock and Khmer-language contemporary scenes.

Metadata
--------
MACRO       : "Cambodian Pop/Rock"
LEVEL       : "regional"
REGION      : "Southeast Asia"
COUNTRY     : "Cambodia"
DIASPORA    : ["Cambodia", "Thailand", "Vietnam", "Philippines", "Indonesia",
                "Malaysia", "Singapore"]
LANGUAGE    : ["Khmer"]
ERA         : "1960s–present"

Features
--------
- Maps aliases and spelling variants of "Cambodian Pop/Rock" to the canonical (`Cambodian Pop/Rock`, canonical genre, original variant) tuple.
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
# CAMBODIAN POP/ROCK — CANONICAL MAPPING TABLE
# =============================================================================
# Keys are normalized source labels; values are the canonical
# (macro_genre, canonical_genre, original_variant) tuples consumed by `detect_genre()`.

GENRE_MAPPINGS: Dict[str, Tuple[str, str, str]] = {
    ###############################################################################
    # Cambodian Pop/Rock
    ###############################################################################

    ## Cambodian Pop General (English / Khmer)
    'cambodian pop': ('Cambodian Pop/Rock', 'Cambodian Pop General (English / Khmer)', 'cambodian pop'),
    'khmer pop': ('Cambodian Pop/Rock', 'Cambodian Pop General (English / Khmer)', 'khmer pop'),
    'pop camboyano': ('Cambodian Pop/Rock', 'Cambodian Pop General (English / Khmer)', 'pop camboyano'),
    'phleng khmer': ('Cambodian Pop/Rock', 'Cambodian Pop General (English / Khmer)', 'phleng khmer'),

    ## Classic Cambodian rock (60s-70s)
    'khmer rock': ('Cambodian Pop/Rock', 'Classic Cambodian Rock (60s-70s)', 'khmer rock'),
    'cambodian rock': ('Cambodian Pop/Rock', 'Classic Cambodian Rock (60s-70s)', 'cambodian rock'),
    'khmer psychedelic': ('Cambodian Pop/Rock', 'Classic Cambodian Rock (60s-70s)', 'khmer psychedelic'),
    'cambodian garage rock': ('Cambodian Pop/Rock', 'Classic Cambodian Rock (60s-70s)', 'cambodian garage rock'),
    'khmer surf rock': ('Cambodian Pop/Rock', 'Classic Cambodian Rock (60s-70s)', 'khmer surf rock'),
    'cambodian rock and roll': ('Cambodian Pop/Rock', 'Classic Cambodian Rock (60s-70s)', 'cambodian rock and roll'),

    ## Modern Cambodian pop
    'modern cambodian pop': ('Cambodian Pop/Rock', 'Modern Cambodian Pop', 'modern cambodian pop'),
    'contemporary khmer pop': ('Cambodian Pop/Rock', 'Modern Cambodian Pop', 'contemporary khmer pop'),
    'khmer pop moderno': ('Cambodian Pop/Rock', 'Modern Cambodian Pop', 'khmer pop moderno'),

    ## Contemporary Cambodian rock
    'cambodian modern rock': ('Cambodian Pop/Rock', 'Contemporary Cambodian Rock', 'cambodian modern rock'),
    'phnom penh rock': ('Cambodian Pop/Rock', 'Contemporary Cambodian Rock', 'phnom penh rock'),

    ### Cambodian rock subgenres
    'cambodian alternative rock': ('Cambodian Pop/Rock', 'Contemporary Cambodian Rock', 'cambodian alternative rock'),
    'cambodian indie rock': ('Cambodian Pop/Rock', 'Contemporary Cambodian Rock', 'cambodian indie rock'),
    'cambodian metal': ('Cambodian Pop/Rock', 'Contemporary Cambodian Rock', 'cambodian metal'),
    'cambodian punk': ('Cambodian Pop/Rock', 'Contemporary Cambodian Rock', 'cambodian punk'),

    ## Cambodian hip hop / Rap
    'cambodian hip hop': ('Cambodian Pop/Rock', 'Cambodian Hip Hop / Rap', 'cambodian hip hop'),
    'khmer rap': ('Cambodian Pop/Rock', 'Cambodian Hip Hop / Rap', 'khmer rap'),
    'phnom penh rap': ('Cambodian Pop/Rock', 'Cambodian Hip Hop / Rap', 'phnom penh rap'),

    ## Cambodian R&B
    'cambodian r&b': ('Cambodian Pop/Rock', 'Cambodian R&B', 'cambodian r&b'),
    'khmer rnb': ('Cambodian Pop/Rock', 'Cambodian R&B', 'khmer rnb'),

    ## Traditional fused music
    'cambodian folk': ('Cambodian Pop/Rock', 'Cambodian Folk', 'cambodian folk'),
    'khmer traditional': ('Cambodian Pop/Rock', 'Khmer Traditional', 'khmer traditional'),
    'pin peat': ('Cambodian Pop/Rock', 'Pin Peat', 'pin peat'),
    'khmer classical': ('Cambodian Pop/Rock', 'Khmer Classical', 'khmer classical'),
    'chapei': ('Cambodian Pop/Rock', 'Chapei', 'chapei'),
    'chapei fusion': ('Cambodian Pop/Rock', 'Chapei Fusion', 'chapei fusion'),
    'bhakti fusion': ('Cambodian Pop/Rock', 'Bhakti Fusion', 'bhakti fusion'),

    ## Cambodian fusion
    'cambodian fusion': ('Cambodian Pop/Rock', 'Cambodian Fusion', 'cambodian fusion'),
    'khmer fusion': ('Cambodian Pop/Rock', 'Cambodian Fusion', 'khmer fusion'),

    ## Cambodian pop by region
    'phnom penh pop': ('Cambodian Pop/Rock', 'Cambodian Pop By Region', 'phnom penh pop'),
    'siem reap pop': ('Cambodian Pop/Rock', 'Cambodian Pop By Region', 'siem reap pop'),
    'battambang pop': ('Cambodian Pop/Rock', 'Cambodian Pop By Region', 'battambang pop'),

    ## Cambodian OST
    'cambodian ost': ('Cambodian Pop/Rock', 'Cambodian OST', 'cambodian ost'),
    'khmer movie songs': ('Cambodian Pop/Rock', 'Cambodian OST', 'khmer movie songs'),

    ## Cambodian pop by era
    'khmer pop 60s': ('Cambodian Pop/Rock', 'Cambodian Pop By Era', 'khmer pop 60s'),
    'khmer pop 70s': ('Cambodian Pop/Rock', 'Cambodian Pop By Era', 'khmer pop 70s'),
    'khmer pop 80s': ('Cambodian Pop/Rock', 'Cambodian Pop By Era', 'khmer pop 80s'),
    'khmer pop 90s': ('Cambodian Pop/Rock', 'Cambodian Pop By Era', 'khmer pop 90s'),
    'khmer pop 2000s': ('Cambodian Pop/Rock', 'Cambodian Pop By Era', 'khmer pop 2000s'),
    'khmer pop 2010s': ('Cambodian Pop/Rock', 'Cambodian Pop By Era', 'khmer pop 2010s'),
    'khmer pop 2020s': ('Cambodian Pop/Rock', 'Cambodian Pop By Era', 'khmer pop 2020s'),
}
