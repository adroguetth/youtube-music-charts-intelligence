"""
V-Pop/V-Rock
============================================================================
Vietnamese pop, rock, bolero, and the domestic V-pop industry.

Metadata
--------
MACRO       : "V-Pop/V-Rock"
LEVEL       : "regional"
REGION      : "Southeast Asia"
COUNTRY     : "Vietnam"
DIASPORA    : ["Thailand", "Vietnam", "Philippines", "Indonesia", "Malaysia",
                "Singapore"]
LANGUAGE    : ["Vietnamese"]
ERA         : "1990s–present"

Features
--------
- Maps aliases and spelling variants of "V-Pop/V-Rock" to the canonical (`V-Pop/V-Rock`, canonical genre, original variant) tuple.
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
# V-POP/V-ROCK — CANONICAL MAPPING TABLE
# =============================================================================
# Keys are normalized source labels; values are the canonical
# (macro_genre, canonical_genre, original_variant) tuples consumed by `detect_genre()`.

GENRE_MAPPINGS: Dict[str, Tuple[str, str, str]] = {
    ###############################################################################
    # V-Pop/V-Rock (Vietnam)
    ###############################################################################

    ## General V-Pop
    'vpop': ('V-Pop/V-Rock', 'General V-Pop', 'vpop'),
    'v-pop': ('V-Pop/V-Rock', 'General V-Pop', 'v-pop'),
    'v pop': ('V-Pop/V-Rock', 'General V-Pop', 'v pop'),
    'vietnamese pop': ('V-Pop/V-Rock', 'General V-Pop', 'vietnamese pop'),
    'pop vietnamita': ('V-Pop/V-Rock', 'General V-Pop', 'pop vietnamita'),
    'música vietnamita': ('V-Pop/V-Rock', 'General V-Pop', 'música vietnamita'),

    ## Modern V-pop
    'vpop moderno': ('V-Pop/V-Rock', 'Modern V-Pop', 'vpop moderno'),
    'modern vpop': ('V-Pop/V-Rock', 'Modern V-Pop', 'modern vpop'),
    'contemporary vietnamese pop': ('V-Pop/V-Rock', 'Modern V-Pop', 'contemporary vietnamese pop'),
    'vpop contemporáneo': ('V-Pop/V-Rock', 'Modern V-Pop', 'vpop contemporáneo'),
    'viet pop actual': ('V-Pop/V-Rock', 'Modern V-Pop', 'viet pop actual'),

    ## Nhạc đỏ (red / revolutionary music)
    'nhac do': ('V-Pop/V-Rock', 'Nhạc Đỏ (Red / Revolutionary Music)', 'nhac do'),
    'nhạc đỏ': ('V-Pop/V-Rock', 'Nhạc Đỏ (Red / Revolutionary Music)', 'nhạc đỏ'),
    'red music': ('V-Pop/V-Rock', 'Nhạc Đỏ (Red / Revolutionary Music)', 'red music'),
    'vietnamese revolutionary music': ('V-Pop/V-Rock', 'Nhạc Đỏ (Red / Revolutionary Music)', 'vietnamese revolutionary music'),
    'música roja vietnamita': ('V-Pop/V-Rock', 'Nhạc Đỏ (Red / Revolutionary Music)', 'música roja vietnamita'),
    'nhạc cách mạng': ('V-Pop/V-Rock', 'Nhạc Đỏ (Red / Revolutionary Music)', 'nhạc cách mạng'),

    ## Vietnamese rock
    'vietnamese rock': ('V-Pop/V-Rock', 'Vietnamese Rock', 'vietnamese rock'),
    'v-rock': ('V-Pop/V-Rock', 'Vietnamese Rock', 'v-rock'),
    'vrock': ('V-Pop/V-Rock', 'Vietnamese Rock', 'vrock'),
    'rock vietnamita': ('V-Pop/V-Rock', 'Vietnamese Rock', 'rock vietnamita'),

    ### Vietnamese rock subgenres
    'vietnamese alternative rock': ('V-Pop/V-Rock', 'Vietnamese Rock', 'vietnamese alternative rock'),
    'vietnamese indie rock': ('V-Pop/V-Rock', 'Vietnamese Rock', 'vietnamese indie rock'),
    'vietnamese punk': ('V-Pop/V-Rock', 'Vietnamese Rock', 'vietnamese punk'),
    'vietnamese metal': ('V-Pop/V-Rock', 'Vietnamese Rock', 'vietnamese metal'),
    'vietnamese progressive rock': ('V-Pop/V-Rock', 'Vietnamese Rock', 'vietnamese progressive rock'),

    ## Vietnamese rap
    'vietnamese rap': ('V-Pop/V-Rock', 'Vietnamese Rap', 'vietnamese rap'),
    'v-rap': ('V-Pop/V-Rock', 'Vietnamese Rap', 'v-rap'),
    'vietnamese hip hop': ('V-Pop/V-Rock', 'Vietnamese Rap', 'vietnamese hip hop'),
    'v-hiphop': ('V-Pop/V-Rock', 'Vietnamese Rap', 'v-hiphop'),
    'rap vietnamita': ('V-Pop/V-Rock', 'Vietnamese Rap', 'rap vietnamita'),

    ## Vietnamese folk
    'vietnamese folk': ('V-Pop/V-Rock', 'Vietnamese Folk', 'vietnamese folk'),
    'folk vietnamita': ('V-Pop/V-Rock', 'Vietnamese Folk', 'folk vietnamita'),
    'dan ca': ('V-Pop/V-Rock', 'Vietnamese Folk', 'dan ca'),
    'dân ca': ('V-Pop/V-Rock', 'Vietnamese Folk', 'dân ca'),
    'vietnamese traditional folk': ('V-Pop/V-Rock', 'Vietnamese Folk', 'vietnamese traditional folk'),
    'quan ho': ('V-Pop/V-Rock', 'Vietnamese Folk', 'quan ho'),
    'ca tru': ('V-Pop/V-Rock', 'Vietnamese Folk', 'ca tru'),

    ## Vietnamese bolero
    'vietnamese bolero': ('V-Pop/V-Rock', 'Vietnamese Bolero', 'vietnamese bolero'),
    'bolero vietnamita': ('V-Pop/V-Rock', 'Vietnamese Bolero', 'bolero vietnamita'),
    'nhac bolero': ('V-Pop/V-Rock', 'Vietnamese Bolero', 'nhac bolero'),
    'vietnamese golden music': ('V-Pop/V-Rock', 'Vietnamese Bolero', 'vietnamese golden music'),
    'bolero saigon': ('V-Pop/V-Rock', 'Vietnamese Bolero', 'bolero saigon'),
    'vietnamese sentimental music': ('V-Pop/V-Rock', 'Vietnamese Bolero', 'vietnamese sentimental music'),

    ## Cải lương (musical theater)
    'cai luong': ('V-Pop/V-Rock', 'Cải Lương (Musical Theater)', 'cai luong'),
    'cải lương': ('V-Pop/V-Rock', 'Cải Lương (Musical Theater)', 'cải lương'),
    'vietnamese opera': ('V-Pop/V-Rock', 'Cải Lương (Musical Theater)', 'vietnamese opera'),
    'vietnamese musical theater': ('V-Pop/V-Rock', 'Cải Lương (Musical Theater)', 'vietnamese musical theater'),
    'cai luong theater': ('V-Pop/V-Rock', 'Cải Lương (Musical Theater)', 'cai luong theater'),

    ## V-pop ballad
    'vpop ballad': ('V-Pop/V-Rock', 'V-Pop Ballad', 'vpop ballad'),
    'vietnamese ballad': ('V-Pop/V-Rock', 'V-Pop Ballad', 'vietnamese ballad'),
    'balada vietnamita': ('V-Pop/V-Rock', 'V-Pop Ballad', 'balada vietnamita'),
    'tinh ca': ('V-Pop/V-Rock', 'V-Pop Ballad', 'tinh ca'),

    ## V-pop idol
    'vpop idol': ('V-Pop/V-Rock', 'V-Pop Idol', 'vpop idol'),
    'vietnamese idol': ('V-Pop/V-Rock', 'V-Pop Idol', 'vietnamese idol'),
    'v-idol': ('V-Pop/V-Rock', 'V-Pop Idol', 'v-idol'),
    'vietnamese boy band': ('V-Pop/V-Rock', 'V-Pop Idol', 'vietnamese boy band'),
    'vietnamese girl group': ('V-Pop/V-Rock', 'V-Pop Idol', 'vietnamese girl group'),

    ## V-pop fusion
    'vpop fusion': ('V-Pop/V-Rock', 'V-Pop Fusion', 'vpop fusion'),
    'vietnamese fusion': ('V-Pop/V-Rock', 'V-Pop Fusion', 'vietnamese fusion'),
    'vpop rock': ('V-Pop/V-Rock', 'V-Pop Fusion', 'vpop rock'),
    'vpop edm': ('V-Pop/V-Rock', 'V-Pop Fusion', 'vpop edm'),
    'vpop folk fusion': ('V-Pop/V-Rock', 'V-Pop Fusion', 'vpop folk fusion'),

    ## V-pop by era
    'vpop 80s': ('V-Pop/V-Rock', 'V-Pop By Era', 'vpop 80s'),
    'vpop 90s': ('V-Pop/V-Rock', 'V-Pop By Era', 'vpop 90s'),
    'vpop 2000s': ('V-Pop/V-Rock', 'V-Pop By Era', 'vpop 2000s'),
    'vpop 2010s': ('V-Pop/V-Rock', 'V-Pop By Era', 'vpop 2010s'),
    'vpop 2020s': ('V-Pop/V-Rock', 'V-Pop By Era', 'vpop 2020s'),
    'vpop clasico': ('V-Pop/V-Rock', 'V-Pop By Era', 'vpop clasico'),
    'classic vpop': ('V-Pop/V-Rock', 'V-Pop By Era', 'classic vpop'),
    'vpop pre 75': ('V-Pop/V-Rock', 'V-Pop By Era', 'vpop pre 75'),
    'vpop post 75': ('V-Pop/V-Rock', 'V-Pop By Era', 'vpop post 75'),

    ## V-pop by region
    'saigon pop': ('V-Pop/V-Rock', 'V-Pop By Region', 'saigon pop'),
    'hanoi pop': ('V-Pop/V-Rock', 'V-Pop By Region', 'hanoi pop'),
    'hcmc pop': ('V-Pop/V-Rock', 'V-Pop By Region', 'hcmc pop'),
    'danang pop': ('V-Pop/V-Rock', 'V-Pop By Region', 'danang pop'),

    ## Nhạc trẻ (youth music)
    'nhac tre': ('V-Pop/V-Rock', 'Nhạc Trẻ (Youth Music)', 'nhac tre'),
    'nhạc trẻ': ('V-Pop/V-Rock', 'Nhạc Trẻ (Youth Music)', 'nhạc trẻ'),
    'young music vietnam': ('V-Pop/V-Rock', 'Nhạc Trẻ (Youth Music)', 'young music vietnam'),
    'vietnamese youth music': ('V-Pop/V-Rock', 'Nhạc Trẻ (Youth Music)', 'vietnamese youth music'),

    ## Instrumental V-pop
    'vpop instrumental': ('V-Pop/V-Rock', 'Instrumental V-Pop', 'vpop instrumental'),
    'instrumental vpop': ('V-Pop/V-Rock', 'Instrumental V-Pop', 'instrumental vpop'),

    ## V-pop OST
    'vpop ost': ('V-Pop/V-Rock', 'V-Pop OST', 'vpop ost'),
    'v-ost': ('V-Pop/V-Rock', 'V-Pop OST', 'v-ost'),
    'vietnamese drama ost': ('V-Pop/V-Rock', 'V-Pop OST', 'vietnamese drama ost'),
    'vietnamese movie soundtrack': ('V-Pop/V-Rock', 'V-Pop OST', 'vietnamese movie soundtrack'),

    ## V-pop R&B
    'vpop r&b': ('V-Pop/V-Rock', 'V-Pop R&B', 'vpop r&b'),
    'vietnamese r&b': ('V-Pop/V-Rock', 'V-Pop R&B', 'vietnamese r&b'),
    'v-rnb': ('V-Pop/V-Rock', 'V-Pop R&B', 'v-rnb'),

    ## V-pop electronic
    'vpop electronic': ('V-Pop/V-Rock', 'V-Pop Electronic', 'vpop electronic'),
    'vietnamese edm': ('V-Pop/V-Rock', 'V-Pop Electronic', 'vietnamese edm'),
    'v-edm': ('V-Pop/V-Rock', 'V-Pop Electronic', 'v-edm'),

    ## V-pop acoustic
    'vpop acoustic': ('V-Pop/V-Rock', 'V-Pop Acoustic', 'vpop acoustic'),
    'acoustic vpop': ('V-Pop/V-Rock', 'V-Pop Acoustic', 'acoustic vpop'),
    'vietnamese acoustic': ('V-Pop/V-Rock', 'V-Pop Acoustic', 'vietnamese acoustic'),

    ## Nhạc vàng (yellow music - pre-war)
    'nhac vang': ('V-Pop/V-Rock', 'Nhạc Vàng (Yellow Music - Pre-War)', 'nhac vang'),
    'nhạc vàng': ('V-Pop/V-Rock', 'Nhạc Vàng (Yellow Music - Pre-War)', 'nhạc vàng'),
    'yellow music': ('V-Pop/V-Rock', 'Nhạc Vàng (Yellow Music - Pre-War)', 'yellow music'),
    'south vietnam pre 75': ('V-Pop/V-Rock', 'Nhạc Vàng (Yellow Music - Pre-War)', 'south vietnam pre 75'),
}
