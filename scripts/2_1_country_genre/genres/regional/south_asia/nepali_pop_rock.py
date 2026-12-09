"""
Nepali Pop/Rock
============================================================================
Nepali pop/rock and the Kathmandu singer-songwriter scene.

Metadata
--------
MACRO       : "Nepali Pop/Rock"
LEVEL       : "regional"
REGION      : "South Asia"
COUNTRY     : "Nepal"
DIASPORA    : ["India", "Pakistan", "Bangladesh", "Nepal", "Sri Lanka"]
LANGUAGE    : ["Nepali"]
ERA         : "1990s–present"

Features
--------
- Maps aliases and spelling variants of "Nepali Pop/Rock" to the canonical (`Nepali Pop/Rock`, canonical genre, original variant) tuple.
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
# NEPALI POP/ROCK — CANONICAL MAPPING TABLE
# =============================================================================
# Keys are normalized source labels; values are the canonical
# (macro_genre, canonical_genre, original_variant) tuples consumed by `detect_genre()`.

GENRE_MAPPINGS: Dict[str, Tuple[str, str, str]] = {
    ###############################################################################
    # Nepali Pop/Rock
    ###############################################################################

    ## Nepali Pop General (English / Nepali)
    'nepali pop': ('Nepali Pop/Rock', 'Nepali Pop General (English / Nepali)', 'nepali pop'),
    'nep pop': ('Nepali Pop/Rock', 'Nepali Pop General (English / Nepali)', 'nep pop'),
    'nepal pop': ('Nepali Pop/Rock', 'Nepali Pop General (English / Nepali)', 'nepal pop'),
    'pop nepalí': ('Nepali Pop/Rock', 'Nepali Pop General (English / Nepali)', 'pop nepalí'),
    'nepali music': ('Nepali Pop/Rock', 'Nepali Pop General (English / Nepali)', 'nepali music'),
    'nepali geet': ('Nepali Pop/Rock', 'Nepali Pop General (English / Nepali)', 'nepali geet'),

    ## Modern Nepop / Adhunik
    'nepop': ('Nepali Pop/Rock', 'Modern Nepop / Adhunik', 'nepop'),
    'modern nepop': ('Nepali Pop/Rock', 'Modern Nepop / Adhunik', 'modern nepop'),
    'contemporary nepali pop': ('Nepali Pop/Rock', 'Modern Nepop / Adhunik', 'contemporary nepali pop'),
    'adhunik geet': ('Nepali Pop/Rock', 'Modern Nepop / Adhunik', 'adhunik geet'),

    ## Nepali rock
    'nepali rock': ('Nepali Pop/Rock', 'Nepali Rock', 'nepali rock'),
    'nep rock': ('Nepali Pop/Rock', 'Nepali Rock', 'nep rock'),
    'rock nepalí': ('Nepali Pop/Rock', 'Nepali Rock', 'rock nepalí'),
    'kathmandu rock': ('Nepali Pop/Rock', 'Nepali Rock', 'kathmandu rock'),

    ### Nepali rock subgenres
    'nepali alternative rock': ('Nepali Pop/Rock', 'Nepali Rock', 'nepali alternative rock'),
    'nepali indie rock': ('Nepali Pop/Rock', 'Nepali Rock', 'nepali indie rock'),
    'nepali punk': ('Nepali Pop/Rock', 'Nepali Rock', 'nepali punk'),
    'nepali metal': ('Nepali Pop/Rock', 'Nepali Rock', 'nepali metal'),
    'nepali folk metal': ('Nepali Pop/Rock', 'Nepali Rock', 'nepali folk metal'),
    'nepali progressive rock': ('Nepali Pop/Rock', 'Nepali Rock', 'nepali progressive rock'),

    ## Nepali hip hop / Rap
    'nepali hip hop': ('Nepali Pop/Rock', 'Nepali Hip Hop / Rap', 'nepali hip hop'),
    'nepali rap': ('Nepali Pop/Rock', 'Nepali Hip Hop / Rap', 'nepali rap'),
    'nep rap': ('Nepali Pop/Rock', 'Nepali Hip Hop / Rap', 'nep rap'),
    'kathmandu rap': ('Nepali Pop/Rock', 'Nepali Hip Hop / Rap', 'kathmandu rap'),

    ## Nepali R&B
    'nepali r&b': ('Nepali Pop/Rock', 'Nepali R&B', 'nepali r&b'),
    'nepali rnb': ('Nepali Pop/Rock', 'Nepali R&B', 'nepali rnb'),

    ## Nepali folk / Lok geet
    'nepali folk': ('Nepali Pop/Rock', 'Nepali Folk / Lok Geet', 'nepali folk'),
    'folk nepalí': ('Nepali Pop/Rock', 'Nepali Folk / Lok Geet', 'folk nepalí'),
    'lok geet': ('Nepali Pop/Rock', 'Nepali Folk / Lok Geet', 'lok geet'),
    'nepali lok': ('Nepali Pop/Rock', 'Nepali Folk / Lok Geet', 'nepali lok'),
    'lok pop': ('Nepali Pop/Rock', 'Nepali Folk / Lok Geet', 'lok pop'),

    ### Regional folk variants
    'tamang selo': ('Nepali Pop/Rock', 'Nepali Folk / Lok Geet', 'tamang selo'),
    'dohori': ('Nepali Pop/Rock', 'Nepali Folk / Lok Geet', 'dohori'),
    'dohori geet': ('Nepali Pop/Rock', 'Nepali Folk / Lok Geet', 'dohori geet'),
    'newa music': ('Nepali Pop/Rock', 'Nepali Folk / Lok Geet', 'newa music'),
    'newari music': ('Nepali Pop/Rock', 'Nepali Folk / Lok Geet', 'newari music'),
    'gurung music': ('Nepali Pop/Rock', 'Nepali Folk / Lok Geet', 'gurung music'),
    'magar music': ('Nepali Pop/Rock', 'Nepali Folk / Lok Geet', 'magar music'),
    'rai music': ('Nepali Pop/Rock', 'Nepali Folk / Lok Geet', 'rai music'),
    'limbu music': ('Nepali Pop/Rock', 'Nepali Folk / Lok Geet', 'limbu music'),

    ## Nepali fusion / World
    'nepali fusion': ('Nepali Pop/Rock', 'Nepali Fusion / World', 'nepali fusion'),

    ## Nepali ballad / Sugam geet
    'nepali ballad': ('Nepali Pop/Rock', 'Nepali Ballad / Sugam Geet', 'nepali ballad'),
    'sugam geet': ('Nepali Pop/Rock', 'Nepali Ballad / Sugam Geet', 'sugam geet'),
    'balada nepalí': ('Nepali Pop/Rock', 'Nepali Ballad / Sugam Geet', 'balada nepalí'),

    ## Nepali indie
    'nepali indie': ('Nepali Pop/Rock', 'Nepali Indie', 'nepali indie'),
    'kathmandu indie': ('Nepali Pop/Rock', 'Nepali Indie', 'kathmandu indie'),
    'indie nepalí': ('Nepali Pop/Rock', 'Nepali Indie', 'indie nepalí'),

    ## Nepali OST / Cinema
    'nepali ost': ('Nepali Pop/Rock', 'Nepali OST / Cinema', 'nepali ost'),
    'nepali movie song': ('Nepali Pop/Rock', 'Nepali OST / Cinema', 'nepali movie song'),
    'kollywood nepal': ('Nepali Pop/Rock', 'Nepali OST / Cinema', 'kollywood nepal'),
    'nepali film music': ('Nepali Pop/Rock', 'Nepali OST / Cinema', 'nepali film music'),
    'nepali cinema geet': ('Nepali Pop/Rock', 'Nepali OST / Cinema', 'nepali cinema geet'),

    ## Nepali pop by era
    'nepop 80s': ('Nepali Pop/Rock', 'Nepali Pop By Era', 'nepop 80s'),
    'nepop 90s': ('Nepali Pop/Rock', 'Nepali Pop By Era', 'nepop 90s'),
    'nepop 2000s': ('Nepali Pop/Rock', 'Nepali Pop By Era', 'nepop 2000s'),
    'nepop 2010s': ('Nepali Pop/Rock', 'Nepali Pop By Era', 'nepop 2010s'),
    'nepop 2020s': ('Nepali Pop/Rock', 'Nepali Pop By Era', 'nepop 2020s'),
    'classic nepop': ('Nepali Pop/Rock', 'Nepali Pop By Era', 'classic nepop'),
    'golden era nepop': ('Nepali Pop/Rock', 'Nepali Pop By Era', 'golden era nepop'),

    ## Nepali pop by region
    'kathmandu pop': ('Nepali Pop/Rock', 'Nepali Pop By Region', 'kathmandu pop'),
    'pokhara pop': ('Nepali Pop/Rock', 'Nepali Pop By Region', 'pokhara pop'),
    'lalitpur pop': ('Nepali Pop/Rock', 'Nepali Pop By Region', 'lalitpur pop'),
    'bhaktapur pop': ('Nepali Pop/Rock', 'Nepali Pop By Region', 'bhaktapur pop'),
    'terai pop': ('Nepali Pop/Rock', 'Nepali Pop By Region', 'terai pop'),
    'himalayan pop': ('Nepali Pop/Rock', 'Nepali Pop By Region', 'himalayan pop'),

    ## Nepali electronic
    'nepali electronic': ('Nepali Pop/Rock', 'Nepali Electronic', 'nepali electronic'),
    'nepali edm': ('Nepali Pop/Rock', 'Nepali Electronic', 'nepali edm'),

    ## Nepali acoustic
    'nepali acoustic': ('Nepali Pop/Rock', 'Nepali Acoustic', 'nepali acoustic'),
    'acoustic nepal': ('Nepali Pop/Rock', 'Nepali Acoustic', 'acoustic nepal'),

    ## Newar classical music
    'newar classical': ('Nepali Pop/Rock', 'Newar Classical Music', 'newar classical'),
    'newa dhimay': ('Nepali Pop/Rock', 'Newar Classical Music', 'newa dhimay'),
}
