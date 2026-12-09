"""
Bhutanese Pop/Rock
============================================================================
Bhutanese pop/rock and rigsar-derived contemporary styles.

Metadata
--------
MACRO       : "Bhutanese Pop/Rock"
LEVEL       : "regional"
REGION      : "South Asia"
COUNTRY     : "Bhutan"
DIASPORA    : ["Bhutan", "India", "Pakistan", "Bangladesh", "Nepal", "Sri Lanka"]
LANGUAGE    : ["Dzongkha", "English"]
ERA         : "1990s–present"

Features
--------
- Maps aliases and spelling variants of "Bhutanese Pop/Rock" to the canonical (`Bhutanese Pop/Rock`, canonical genre, original variant) tuple.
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
# BHUTANESE POP/ROCK — CANONICAL MAPPING TABLE
# =============================================================================
# Keys are normalized source labels; values are the canonical
# (macro_genre, canonical_genre, original_variant) tuples consumed by `detect_genre()`.

GENRE_MAPPINGS: Dict[str, Tuple[str, str, str]] = {
    ###############################################################################
    # Bhutanese Pop/Rock
    ###############################################################################

    ## Bhutanese Pop General (English / Dzongkha)
    'bhutanese pop': ('Bhutanese Pop/Rock', 'Bhutanese Pop General (English / Dzongkha)', 'bhutanese pop'),
    'bhutan pop': ('Bhutanese Pop/Rock', 'Bhutanese Pop General (English / Dzongkha)', 'bhutan pop'),
    'pop butanés': ('Bhutanese Pop/Rock', 'Bhutanese Pop General (English / Dzongkha)', 'pop butanés'),
    'rigsar': ('Bhutanese Pop/Rock', 'Bhutanese Pop General (English / Dzongkha)', 'rigsar'),
    'རིགས་གསར།': ('Bhutanese Pop/Rock', 'Bhutanese Pop General (English / Dzongkha)', 'རིགས་གསར།'),

    ## Rigsar (main genre)
    'rigsar pop': ('Bhutanese Pop/Rock', 'Rigsar (Main Genre)', 'rigsar pop'),
    'modern rigsar': ('Bhutanese Pop/Rock', 'Rigsar (Main Genre)', 'modern rigsar'),

    ## Bhutanese rock
    'bhutanese rock': ('Bhutanese Pop/Rock', 'Bhutanese Rock', 'bhutanese rock'),
    'rigsar rock': ('Bhutanese Pop/Rock', 'Bhutanese Rock', 'rigsar rock'),

    ### Bhutanese rock subgenres
    'bhutanese alternative rock': ('Bhutanese Pop/Rock', 'Bhutanese Rock', 'bhutanese alternative rock'),
    'bhutanese indie rock': ('Bhutanese Pop/Rock', 'Bhutanese Rock', 'bhutanese indie rock'),
    'bhutanese metal': ('Bhutanese Pop/Rock', 'Bhutanese Rock', 'bhutanese metal'),

    ## Bhutanese hip hop / Rap
    'bhutanese hip hop': ('Bhutanese Pop/Rock', 'Bhutanese Hip Hop / Rap', 'bhutanese hip hop'),
    'bhutanese rap': ('Bhutanese Pop/Rock', 'Bhutanese Hip Hop / Rap', 'bhutanese rap'),
    'rigsar rap': ('Bhutanese Pop/Rock', 'Bhutanese Hip Hop / Rap', 'rigsar rap'),

    ## Bhutanese R&B
    'bhutanese r&b': ('Bhutanese Pop/Rock', 'Bhutanese R&B', 'bhutanese r&b'),
    'bhutanese rnb': ('Bhutanese Pop/Rock', 'Bhutanese R&B', 'bhutanese rnb'),

    ## Traditional fusion music
    'bhutanese folk': ('Bhutanese Pop/Rock', 'Bhutanese Folk', 'bhutanese folk'),
    'zhungdra fusion': ('Bhutanese Pop/Rock', 'Zhungdra Fusion', 'zhungdra fusion'),
    'boedra fusion': ('Bhutanese Pop/Rock', 'Boedra Fusion', 'boedra fusion'),
    'sham fusion': ('Bhutanese Pop/Rock', 'Sham Fusion', 'sham fusion'),
    'dramyin fusion': ('Bhutanese Pop/Rock', 'Dramyin Fusion', 'dramyin fusion'),

    ## Bhutanese fusion
    'bhutanese fusion': ('Bhutanese Pop/Rock', 'Bhutanese Fusion', 'bhutanese fusion'),

    ## Bhutanese pop by region
    'thimphu pop': ('Bhutanese Pop/Rock', 'Bhutanese Pop By Region', 'thimphu pop'),
    'phuentsholing pop': ('Bhutanese Pop/Rock', 'Bhutanese Pop By Region', 'phuentsholing pop'),
    'paro pop': ('Bhutanese Pop/Rock', 'Bhutanese Pop By Region', 'paro pop'),

    ## Bhutanese OST
    'bhutanese ost': ('Bhutanese Pop/Rock', 'Bhutanese OST', 'bhutanese ost'),
    'bhutanese film music': ('Bhutanese Pop/Rock', 'Bhutanese OST', 'bhutanese film music'),

    ## Bhutanese pop by era
    'bhutanese pop 80s': ('Bhutanese Pop/Rock', 'Bhutanese Pop By Era', 'bhutanese pop 80s'),
    'bhutanese pop 90s': ('Bhutanese Pop/Rock', 'Bhutanese Pop By Era', 'bhutanese pop 90s'),
    'bhutanese pop 2000s': ('Bhutanese Pop/Rock', 'Bhutanese Pop By Era', 'bhutanese pop 2000s'),
    'bhutanese pop 2010s': ('Bhutanese Pop/Rock', 'Bhutanese Pop By Era', 'bhutanese pop 2010s'),
    'bhutanese pop 2020s': ('Bhutanese Pop/Rock', 'Bhutanese Pop By Era', 'bhutanese pop 2020s'),
    'classic bhutanese pop': ('Bhutanese Pop/Rock', 'Bhutanese Pop By Era', 'classic bhutanese pop'),
}
