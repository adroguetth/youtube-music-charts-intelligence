"""
Indian Pop
============================================================================
Indian pop, filmi, playback, bhangra, and the subcontinent's popular-music industry.

Metadata
--------
MACRO       : "Indian Pop"
LEVEL       : "regional"
REGION      : "South Asia"
COUNTRY     : "India"
DIASPORA    : ["India", "Pakistan", "Bangladesh", "Nepal", "Sri Lanka"]
LANGUAGE    : ["Hindi", "Punjabi", "Tamil", "Telugu", "Bengali"]
ERA         : "1950s–present"

Features
--------
- Maps aliases and spelling variants of "Indian Pop" to the canonical (`Indian Pop`, canonical genre, original variant) tuple.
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
# INDIAN POP — CANONICAL MAPPING TABLE
# =============================================================================
# Keys are normalized source labels; values are the canonical
# (macro_genre, canonical_genre, original_variant) tuples consumed by `detect_genre()`.

GENRE_MAPPINGS: Dict[str, Tuple[str, str, str]] = {
    ###############################################################################
    # Indian Pop / Desi
    ###############################################################################

    ## General Indian Pop
    'indian pop': ('Indian Pop', 'Indian Pop', 'indian pop'),
    'desi pop': ('Indian Pop', 'Indian Pop', 'desi pop'),
    'desi': ('Indian Pop', 'Indian Pop', 'desi'),
    'indipop': ('Indian Pop', 'Indian Pop', 'indipop'),
    'indi pop': ('Indian Pop', 'Indian Pop', 'indi pop'),
    'indian mainstream pop': ('Indian Pop', 'Indian Pop', 'indian mainstream pop'),
    'pop indio': ('Indian Pop', 'Indian Pop', 'pop indio'),
    'música india': ('Indian Pop', 'Indian Pop', 'música india'),
    'indian music': ('Indian Pop', 'Indian Pop', 'indian music'),

    ## Language-only labels (mapped to real genres, never stored as "languages")
    'hindi': ('Indian Pop', 'Hindi Pop', 'hindi'),
    'hindi pop': ('Indian Pop', 'Hindi Pop', 'hindi pop'),
    'hindi music': ('Indian Pop', 'Hindi Pop', 'hindi music'),
    'punjabi': ('Indian Pop', 'Punjabi / Bhangra', 'punjabi'),
    'tamil': ('Indian Pop', 'Tamil Pop', 'tamil'),
    'telugu': ('Indian Pop', 'Telugu Pop', 'telugu'),
    'bengali': ('Indian Pop', 'Bengali Pop', 'bengali'),
    'marathi': ('Indian Pop', 'Marathi Pop', 'marathi'),
    'gujarati': ('Indian Pop', 'Gujarati Pop', 'gujarati'),
    'kannada': ('Indian Pop', 'Kannada Pop', 'kannada'),
    'malayalam': ('Indian Pop', 'Malayalam Pop', 'malayalam'),
    'bhojpuri': ('Indian Pop', 'Bhojpuri Pop', 'bhojpuri'),
    'haryanvi': ('Indian Pop', 'Haryanvi Pop', 'haryanvi'),
    'haryanvi pop': ('Indian Pop', 'Haryanvi Pop', 'haryanvi pop'),
    'urdu': ('Indian Pop', 'Urdu Pop', 'urdu'),

    ## Bollywood / Filmi
    'bollywood': ('Indian Pop', 'Bollywood', 'bollywood'),
    'bolly wood': ('Indian Pop', 'Bollywood', 'bolly wood'),
    'bollywood music': ('Indian Pop', 'Bollywood', 'bollywood music'),
    'bollywood pop': ('Indian Pop', 'Bollywood', 'bollywood pop'),
    'bollywood soundtrack': ('Indian Pop', 'Bollywood', 'bollywood soundtrack'),
    'bollywood songs': ('Indian Pop', 'Bollywood', 'bollywood songs'),
    'filmi': ('Indian Pop', 'Bollywood', 'filmi'),
    'filmi music': ('Indian Pop', 'Bollywood', 'filmi music'),
    'indian film music': ('Indian Pop', 'Bollywood', 'indian film music'),
    'indian cinema': ('Indian Pop', 'Bollywood', 'indian cinema'),

    ## Regional Film Industries (Woods) — stored as playback, not as "woods"
    'kollywood': ('Indian Pop', 'Kollywood', 'kollywood'),
    'kollywood music': ('Indian Pop', 'Kollywood', 'kollywood music'),
    'tollywood': ('Indian Pop', 'Kollywood', 'tollywood'),
    'tollywood music': ('Indian Pop', 'Kollywood', 'tollywood music'),
    'mollywood': ('Indian Pop', 'Kollywood', 'mollywood'),
    'mollywood music': ('Indian Pop', 'Kollywood', 'mollywood music'),
    'sandalwood': ('Indian Pop', 'Kollywood', 'sandalwood'),
    'sandalwood music': ('Indian Pop', 'Kollywood', 'sandalwood music'),

    ## Punjabi / Bhangra
    'punjabi pop': ('Indian Pop', 'Punjabi / Bhangra', 'punjabi pop'),
    'punjabi music': ('Indian Pop', 'Punjabi / Bhangra', 'punjabi music'),
    'bhangra': ('Indian Pop', 'Punjabi / Bhangraa', 'bhangra'),
    'punjabi bhangra': ('Indian Pop', 'Punjabi / Bhangra', 'punjabi bhangra'),
    'bhangra pop': ('Indian Pop', 'Punjabi / Bhangra', 'bhangra pop'),

    ## Indian Hip Hop / Rap
    'indian hip hop': ('Indian Pop', 'Indian Hip Hop / Rap', 'indian hip hop'),
    'desi hip hop': ('Indian Pop', 'Indian Hip Hop / Rap', 'desi hip hop'),
    'indian rap': ('Indian Pop', 'Indian Hip Hop / Rap', 'indian rap'),
    'desi rap': ('Indian Pop', 'Indian Hip Hop / Rap', 'desi rap'),
    'gully rap': ('Indian Pop', 'Indian Hip Hop / Rap', 'gully rap'),
    'gully boy': ('Indian Pop', 'Indian Hip Hop / Rap', 'gully boy'),
    'indian drill': ('Indian Pop', 'Indian Hip Hop / Rap', 'indian drill'),
    'punjabi rap': ('Indian Pop', 'Indian Hip Hop / Rap', 'punjabi rap'),

    ## Indian Rock / Indie / Fusion
    'indian rock': ('Indian Pop', 'Indian Rock', 'indian rock'),
    'desi rock': ('Indian Pop', 'Desi Rock', 'desi rock'),
    'indian indie': ('Indian Pop', 'Indian Indie Rock', 'indian indie'),
    'indie india': ('Indian Pop', 'Indian Indie Rock', 'indie india'),
    'indian fusion': ('Indian Pop', 'Indian Fusion Rock', 'indian fusion'),
    'desi fusion': ('Indian Pop', 'Desi Fusion Rock', 'desi fusion'),
    'indo fusion': ('Indian Pop', 'Desi Fusion Rock', 'indo fusion'),

    ## Indian R&B
    'indian r&b': ('Indian Pop', 'Indian R&B', 'indian r&b'),
    'indian rnb': ('Indian Pop', 'Indian R&B', 'indian rnb'),
    'desi r&b': ('Indian Pop', 'Indian R&B', 'desi r&b'),

    ## Devotional / Classical / Folk
    'devotional': ('Indian Pop', 'Devotional Music', 'devotional'),
    'bhajan': ('Indian Pop', 'Devotional / Classical / Folk', 'bhajan'),
    'kirtan': ('Indian Pop', 'Devotional / Classical / Folk', 'kirtan'),
    'mantra': ('Indian Pop', 'Devotional / Classical / Folk', 'mantra'),
    'ghazal': ('Indian Pop', 'Devotional / Classical / Folk', 'ghazal'),
    'ghazals': ('Indian Pop', 'Devotional / Classical / Folk', 'ghazals'),
    'urdu ghazal': ('Indian Pop', 'Devotional / Classical / Folk', 'urdu ghazal'),
    'hindi ghazal': ('Indian Pop', 'Devotional / Classical / Folk', 'hindi ghazal'),
    'qawwali': ('Indian Pop', 'Devotional / Classical / Folk', 'qawwali'),
    'qawwali music': ('Indian Pop', 'Devotional / Classical / Folk', 'qawwali music'),
    'sufi qawwali': ('Indian Pop', 'Devotional / Classical / Folk', 'sufi qawwali'),
    'sufi': ('Indian Pop', 'Devotional / Classical / Folk', 'sufi'),
    'sufi rock': ('Indian Pop', 'Devotional / Classical / Folk', 'sufi rock'),
    'sufi pop': ('Indian Pop', 'Devotional / Classical / Folk', 'sufi pop'),
    'sufi fusion': ('Indian Pop', 'Devotional / Classical / Folk', 'sufi fusion'),

    ## Classical
    'carnatic': ('Indian Pop', 'Indian Classical', 'carnatic'),
    'carnatic music': ('Indian Pop', 'Indian Classical', 'carnatic music'),
    'carnatic classical': ('Indian Pop', 'Indian Classical', 'carnatic classical'),
    'south indian classical': ('Indian Pop', 'Indian Classical', 'south indian classical'),
    'hindustani': ('Indian Pop', 'Indian Classical', 'hindustani'),
    'hindustani classical': ('Indian Pop', 'Indian Classical', 'hindustani classical'),
    'north indian classical': ('Indian Pop', 'Indian Classical', 'north indian classical'),
    'indian classical': ('Indian Pop', 'Indian Classical', 'indian classical'),

    ## Regional Folk
    'indian folk': ('Indian Pop', 'Regional Folk', 'indian folk'),
    'desi folk': ('Indian Pop', 'Regional Folk', 'desi folk'),
    'rajasthani folk': ('Indian Pop', 'Regional Folk', 'rajasthani folk'),
    'rajasthani music': ('Indian Pop', 'Regional Folk', 'rajasthani music'),
    'garba': ('Indian Pop', 'Regional Folk', 'garba'),
    'dandiya': ('Indian Pop', 'Regional Folk', 'dandiya'),
    'bihu': ('Indian Pop', 'Regional Folk', 'bihu'),
    'lavani': ('Indian Pop', 'Regional Folk', 'lavani'),

    ## Indian pop by era
    'indipop 80s': ('Indian Pop', 'Indian Pop', 'indipop 80s'),
    'indipop 90s': ('Indian Pop', 'Indian Pop', 'indipop 90s'),
    'indipop 2000s': ('Indian Pop', 'Indian Pop', 'indipop 2000s'),
    'indipop 2010s': ('Indian Pop', 'Indian Pop', 'indipop 2010s'),
    'indipop 2020s': ('Indian Pop', 'Indian Pop', 'indipop 2020s'),
    'classic bollywood': ('Indian Pop', 'Classic Bollywood', 'classic bollywood'),
    'golden era bollywood': ('Indian Pop', 'Classic Bollywood', 'golden era bollywood'),

    ##  Playback Singing (Indian film industry)
    # NOTE: "playback" is a real sub-genre in the Indian film context
    'playback singing': ('Indian Pop', 'Indian Film Industry', 'playback singing'),
    'playback singer': ('Indian Pop', 'Indian Film Industry', 'playback singer'),
    'playback singing artist': ('Indian Pop', 'Indian Film Industry', 'playback singing artist'),
    'playback artist': ('Indian Pop', 'Indian Film Industry', 'playback artist'),
    'playback vocalist': ('Indian Pop', 'Indian Film Industry', 'playback vocalist'),
    'playback': ('Indian Pop', 'Indian Film Industry', 'playback'),
    'playback music': ('Indian Pop', 'Indian Film Industry', 'playback music'),
    'playback songs': ('Indian Pop', 'Indian Film Industry', 'playback songs'),
    'cantante de playback': ('Indian Pop', 'Indian Film Industry', 'cantante de playback'),
    'cantante playback': ('Indian Pop', 'Indian Film Industry', 'cantante playback'),
    'bollywood playback': ('Indian Pop', 'Indian Film Industry', 'bollywood playback'),
    'bollywood playback singer': ('Indian Pop', 'Indian Film Industry', 'bollywood playback singer'),
    'kollywood playback': ('Indian Pop', 'Indian Film Industry', 'kollywood playback'),
    'tollywood playback': ('Indian Pop', 'Indian Film Industry', 'tollywood playback'),
    'mollywood playback': ('Indian Pop', 'Indian Film Industry', 'mollywood playback'),
    'sandalwood playback': ('Indian Pop', 'Indian Film Industry', 'sandalwood playback'),
}
