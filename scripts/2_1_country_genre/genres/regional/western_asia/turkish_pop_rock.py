"""
Turkish Pop/Rock
============================================================================
Turkish pop, rock, arabesk, and the domestic music industry.

Metadata
--------
MACRO       : "Turkish Pop/Rock"
LEVEL       : "regional"
REGION      : "Western Asia"
COUNTRY     : "Turkey"
DIASPORA    : ["Turkey", "Lebanon", "Egypt", "Israel", "United Arab Emirates"]
LANGUAGE    : ["Turkish"]
ERA         : "1960s–present"

Features
--------
- Maps aliases and spelling variants of "Turkish Pop/Rock" to the canonical (`Turkish Pop/Rock`, canonical genre, original variant) tuple.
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
- **Classification**: regional (Western Asia) because the scene's influence crosses national borders and diaspora communities.
- **Taxonomy**: the macro string must match `MACRO_GENRES` exactly; spacing, hyphens, and diacritics are significant.
- **Merge**: mappings are merged into `genres.GENRE_MAPPINGS` at package import time and consumed by `genre_detector.detect_genre()`.

Author: Alfonso Droguett
Repository: https://github.com/adroguetth/youtube-music-charts-intelligence
Email: adroguett.consultor@gmail.com
"""

from typing import Dict, Tuple


# =============================================================================
# TURKISH POP/ROCK — CANONICAL MAPPING TABLE
# =============================================================================
# Keys are normalized source labels; values are the canonical
# (macro_genre, canonical_genre, original_variant) tuples consumed by `detect_genre()`.

GENRE_MAPPINGS: Dict[str, Tuple[str, str, str]] = {
    ###############################################################################
    # Turkish Pop/Rock
    ###############################################################################

    ## General Turkish Pop
    'turkish pop': ('Turkish Pop/Rock', 'General Turkish Pop', 'turkish pop'),
    'turk pop': ('Turkish Pop/Rock', 'General Turkish Pop', 'turk pop'),
    'pop turco': ('Turkish Pop/Rock', 'General Turkish Pop', 'pop turco'),
    'türkçe pop': ('Turkish Pop/Rock', 'General Turkish Pop', 'türkçe pop'),
    'turkish mainstream': ('Turkish Pop/Rock', 'General Turkish Pop', 'turkish mainstream'),

    ## Arabesk (Turkish genre)
    'arabesk': ('Turkish Pop/Rock', 'Arabesk (Turkish Genre)', 'arabesk'),
    'turkish arabesk': ('Turkish Pop/Rock', 'Arabesk (Turkish Genre)', 'turkish arabesk'),
    'arabesque': ('Turkish Pop/Rock', 'Arabesk (Turkish Genre)', 'arabesque'),

    ## Turkish rock
    'turkish rock': ('Turkish Pop/Rock', 'Turkish Rock', 'turkish rock'),
    'turk rock': ('Turkish Pop/Rock', 'Turkish Rock', 'turk rock'),
    'rock turco': ('Turkish Pop/Rock', 'Turkish Rock', 'rock turco'),
    'türkçe rock': ('Turkish Pop/Rock', 'Turkish Rock', 'türkçe rock'),

    ### Turkish rock subgenres
    'turkish alternative rock': ('Turkish Pop/Rock', 'Turkish Rock', 'turkish alternative rock'),
    'turkish indie rock': ('Turkish Pop/Rock', 'Turkish Rock', 'turkish indie rock'),
    'turkish punk': ('Turkish Pop/Rock', 'Turkish Rock', 'turkish punk'),
    'turkish metal': ('Turkish Pop/Rock', 'Turkish Rock', 'turkish metal'),
    'istanbul rock': ('Turkish Pop/Rock', 'Turkish Rock', 'istanbul rock'),
    'anatolian rock': ('Turkish Pop/Rock', 'Turkish Rock', 'anatolian rock'),
    'turkish psychedelic rock': ('Turkish Pop/Rock', 'Turkish Rock', 'turkish psychedelic rock'),

    ## Turkish hip hop
    'turkish hip hop': ('Turkish Pop/Rock', 'Turkish Hip Hop', 'turkish hip hop'),
    'turkish rap': ('Turkish Pop/Rock', 'Turkish Hip Hop', 'turkish rap'),
    'rap turco': ('Turkish Pop/Rock', 'Turkish Hip Hop', 'rap turco'),

    ## Turkish folk / Halk müziği
    'turkish folk': ('Turkish Pop/Rock', 'Turkish Folk / Halk Müziği', 'turkish folk'),
    'türk halk müziği': ('Turkish Pop/Rock', 'Turkish Folk / Halk Müziği', 'türk halk müziği'),
    'turkish folk pop': ('Turkish Pop/Rock', 'Turkish Folk / Halk Müziği', 'turkish folk pop'),

    ## Turkish classical / Sanat müziği
    'turkish classical': ('Turkish Pop/Rock', 'Turkish Classical / Sanat Müziği', 'turkish classical'),
    'türk sanat müziği': ('Turkish Pop/Rock', 'Turkish Classical / Sanat Müziği', 'türk sanat müziği'),
    'turkish art music': ('Turkish Pop/Rock', 'Turkish Classical / Sanat Müziği', 'turkish art music'),

    ## Turkish pop by era
    'turkish pop 80s': ('Turkish Pop/Rock', 'Turkish Pop By Era', 'turkish pop 80s'),
    'turkish pop 90s': ('Turkish Pop/Rock', 'Turkish Pop By Era', 'turkish pop 90s'),
    'turkish pop 2000s': ('Turkish Pop/Rock', 'Turkish Pop By Era', 'turkish pop 2000s'),
    'turkish pop 2010s': ('Turkish Pop/Rock', 'Turkish Pop By Era', 'turkish pop 2010s'),
    'turkish pop 2020s': ('Turkish Pop/Rock', 'Turkish Pop By Era', 'turkish pop 2020s'),

    ## Turkish pop by region
    'istanbul pop': ('Turkish Pop/Rock', 'Turkish Pop By Region', 'istanbul pop'),
    'ankara pop': ('Turkish Pop/Rock', 'Turkish Pop By Region', 'ankara pop'),
    'izmir pop': ('Turkish Pop/Rock', 'Turkish Pop By Region', 'izmir pop'),
}
