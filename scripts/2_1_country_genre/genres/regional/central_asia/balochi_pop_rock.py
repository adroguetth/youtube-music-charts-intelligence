"""
Balochi Pop/Rock
============================================================================
Balochi pop/rock from Balochistan and the diaspora.

Metadata
--------
MACRO       : "Balochi Pop/Rock"
LEVEL       : "regional"
REGION      : "Central Asia"
COUNTRY     : "Pakistan"
DIASPORA    : ["Pakistan", "Kazakhstan", "Uzbekistan", "Kurdistan", "Balochistan"]
LANGUAGE    : ["Balochi", "Urdu"]
ERA         : "1990s–present"

Features
--------
- Maps aliases and spelling variants of "Balochi Pop/Rock" to the canonical (`Balochi Pop/Rock`, canonical genre, original variant) tuple.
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
- **Classification**: regional (Central Asia) because the scene's influence crosses national borders and diaspora communities.
- **Taxonomy**: the macro string must match `MACRO_GENRES` exactly; spacing, hyphens, and diacritics are significant.
- **Merge**: mappings are merged into `genres.GENRE_MAPPINGS` at package import time and consumed by `genre_detector.detect_genre()`.

Author: Alfonso Droguett
Repository: https://github.com/adroguetth/youtube-music-charts-intelligence
Email: adroguett.consultor@gmail.com
"""

from typing import Dict, Tuple


# =============================================================================
# BALOCHI POP/ROCK — CANONICAL MAPPING TABLE
# =============================================================================
# Keys are normalized source labels; values are the canonical
# (macro_genre, canonical_genre, original_variant) tuples consumed by `detect_genre()`.

GENRE_MAPPINGS: Dict[str, Tuple[str, str, str]] = {
    ###############################################################################
    # Balochi Pop/Rock (Balochistan / Pakistan/Iran/Oman)
    ###############################################################################

    ## Balochi Pop General (English / Balochi)
    'balochi pop': ('Balochi Pop/Rock', 'Balochi Pop General (English / Balochi)', 'balochi pop'),
    'baluchi pop': ('Balochi Pop/Rock', 'Balochi Pop General (English / Balochi)', 'baluchi pop'),
    'pop balochi': ('Balochi Pop/Rock', 'Balochi Pop General (English / Balochi)', 'pop balochi'),
    'balochi music': ('Balochi Pop/Rock', 'Balochi Pop General (English / Balochi)', 'balochi music'),
    'بلوچی موسیقی': ('Balochi Pop/Rock', 'Balochi Pop General (English / Balochi)', 'بلوچی موسیقی'),  # romanized: 'balochi musiqi'

    ## Modern Balochi pop / Diaspora
    'balochi diaspora pop': ('Balochi Pop/Rock', 'Modern Balochi Pop / Diaspora', 'balochi diaspora pop'),
    'modern balochi pop': ('Balochi Pop/Rock', 'Modern Balochi Pop / Diaspora', 'modern balochi pop'),
    'contemporary balochi music': ('Balochi Pop/Rock', 'Modern Balochi Pop / Diaspora', 'contemporary balochi music'),

    ## Balochi rock
    'balochi rock': ('Balochi Pop/Rock', 'Balochi Rock', 'balochi rock'),
    'baluchi rock': ('Balochi Pop/Rock', 'Balochi Rock', 'baluchi rock'),
    'rock balochi': ('Balochi Pop/Rock', 'Balochi Rock', 'rock balochi'),

    ### Balochi rock subgenres
    'balochi alternative rock': ('Balochi Pop/Rock', 'Balochi Rock', 'balochi alternative rock'),
    'balochi indie rock': ('Balochi Pop/Rock', 'Balochi Rock', 'balochi indie rock'),
    'balochi metal': ('Balochi Pop/Rock', 'Balochi Rock', 'balochi metal'),

    ## Balochi hip hop / Rap
    'balochi hip hop': ('Balochi Pop/Rock', 'Balochi Hip Hop / Rap', 'balochi hip hop'),
    'balochi rap': ('Balochi Pop/Rock', 'Balochi Hip Hop / Rap', 'balochi rap'),
    'baluchi rap': ('Balochi Pop/Rock', 'Balochi Hip Hop / Rap', 'baluchi rap'),

    ## Balochi R&B
    'balochi r&b': ('Balochi Pop/Rock', 'Balochi R&B', 'balochi r&b'),
    'balochi rnb': ('Balochi Pop/Rock', 'Balochi R&B', 'balochi rnb'),

    ## Traditional fusion music
    'balochi folk': ('Balochi Pop/Rock', 'Balochi Folk', 'balochi folk'),
    'folk balochi': ('Balochi Pop/Rock', 'Folk Balochi', 'folk balochi'),
    'suroz fusion': ('Balochi Pop/Rock', 'Suroz Fusion', 'suroz fusion'),
    'benju fusion': ('Balochi Pop/Rock', 'Benju Fusion', 'benju fusion'),
    'dohol fusion': ('Balochi Pop/Rock', 'Dohol Fusion', 'dohol fusion'),
    'nal fusion': ('Balochi Pop/Rock', 'Nal Fusion', 'nal fusion'),

    ## Balochi fusion
    'balochi fusion': ('Balochi Pop/Rock', 'Balochi Fusion', 'balochi fusion'),

    ## Balochi pop by region
    'makran pop': ('Balochi Pop/Rock', 'Balochi Pop By Region', 'makran pop'),
    'sistan pop': ('Balochi Pop/Rock', 'Balochi Pop By Region', 'sistan pop'),
    'turbat pop': ('Balochi Pop/Rock', 'Balochi Pop By Region', 'turbat pop'),
    'quetta pop': ('Balochi Pop/Rock', 'Balochi Pop By Region', 'quetta pop'),
    'gwadar pop': ('Balochi Pop/Rock', 'Balochi Pop By Region', 'gwadar pop'),
    'iranian balochi pop': ('Balochi Pop/Rock', 'Balochi Pop By Region', 'iranian balochi pop'),
    'omani balochi pop': ('Balochi Pop/Rock', 'Balochi Pop By Region', 'omani balochi pop'),

    ## Balochi OST
    'balochi ost': ('Balochi Pop/Rock', 'Balochi OST', 'balochi ost'),
    'balochi film music': ('Balochi Pop/Rock', 'Balochi OST', 'balochi film music'),

    ## Balochi pop by era
    'balochi pop 80s': ('Balochi Pop/Rock', 'Balochi Pop By Era', 'balochi pop 80s'),
    'balochi pop 90s': ('Balochi Pop/Rock', 'Balochi Pop By Era', 'balochi pop 90s'),
    'balochi pop 2000s': ('Balochi Pop/Rock', 'Balochi Pop By Era', 'balochi pop 2000s'),
    'balochi pop 2010s': ('Balochi Pop/Rock', 'Balochi Pop By Era', 'balochi pop 2010s'),
    'balochi pop 2020s': ('Balochi Pop/Rock', 'Balochi Pop By Era', 'balochi pop 2020s'),
    'classic balochi pop': ('Balochi Pop/Rock', 'Balochi Pop By Era', 'classic balochi pop'),
}
