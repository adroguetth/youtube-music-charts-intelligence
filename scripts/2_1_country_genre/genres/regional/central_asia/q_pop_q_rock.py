"""
Q-pop/Q-rock
============================================================================
Kazakh Q-pop/Q-rock and the Central Asian pop industry.

Metadata
--------
MACRO       : "Q-pop/Q-rock"
LEVEL       : "regional"
REGION      : "Central Asia"
COUNTRY     : "Kazakhstan"
DIASPORA    : ["Kazakhstan", "Uzbekistan", "Kurdistan", "Balochistan"]
LANGUAGE    : ["Kazakh", "Russian"]
ERA         : "2010s–present"

Features
--------
- Maps aliases and spelling variants of "Q-pop/Q-rock" to the canonical (`Q-pop/Q-rock`, canonical genre, original variant) tuple.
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
# Q-POP/Q-ROCK — CANONICAL MAPPING TABLE
# =============================================================================
# Keys are normalized source labels; values are the canonical
# (macro_genre, canonical_genre, original_variant) tuples consumed by `detect_genre()`.

GENRE_MAPPINGS: Dict[str, Tuple[str, str, str]] = {
    ###############################################################################
    # Q-pop/Q-rock (Kazakhstan)
    ###############################################################################

    ## Q-pop General (English / Kazakh)
    'qpop': ('Q-pop/Q-rock', 'Q-Pop General (English / Kazakh)', 'qpop'),
    'q-pop': ('Q-pop/Q-rock', 'Q-Pop General (English / Kazakh)', 'q-pop'),
    'q pop': ('Q-pop/Q-rock', 'Q-Pop General (English / Kazakh)', 'q pop'),
    'kazakh pop': ('Q-pop/Q-rock', 'Q-Pop General (English / Kazakh)', 'kazakh pop'),
    'pop kazajo': ('Q-pop/Q-rock', 'Q-Pop General (English / Kazakh)', 'pop kazajo'),
    'qazaq pop': ('Q-pop/Q-rock', 'Q-Pop General (English / Kazakh)', 'qazaq pop'),

    ## Q-pop idol (groups)
    'qpop idol': ('Q-pop/Q-rock', 'Q-Pop Idol (Groups)', 'qpop idol'),
    'q-pop idol': ('Q-pop/Q-rock', 'Q-Pop Idol (Groups)', 'q-pop idol'),
    'qpop group': ('Q-pop/Q-rock', 'Q-Pop Idol (Groups)', 'qpop group'),
    'qpop boy band': ('Q-pop/Q-rock', 'Q-Pop Idol (Groups)', 'qpop boy band'),
    'qpop girl group': ('Q-pop/Q-rock', 'Q-Pop Idol (Groups)', 'qpop girl group'),
    'kazakh boy band': ('Q-pop/Q-rock', 'Q-Pop Idol (Groups)', 'kazakh boy band'),
    'kazakh girl group': ('Q-pop/Q-rock', 'Q-Pop Idol (Groups)', 'kazakh girl group'),

    ## Q-pop soloist
    'qpop solo': ('Q-pop/Q-rock', 'Q-Pop Soloist', 'qpop solo'),
    'q-pop solo': ('Q-pop/Q-rock', 'Q-Pop Soloist', 'q-pop solo'),
    'solo qpop': ('Q-pop/Q-rock', 'Q-Pop Soloist', 'solo qpop'),
    'qpop soloist': ('Q-pop/Q-rock', 'Q-Pop Soloist', 'qpop soloist'),

    ## Q-rock
    'qrock': ('Q-pop/Q-rock', 'Q-Rock', 'qrock'),
    'q-rock': ('Q-pop/Q-rock', 'Q-Rock', 'q-rock'),
    'kazakh rock': ('Q-pop/Q-rock', 'Q-Rock', 'kazakh rock'),
    'rock kazajo': ('Q-pop/Q-rock', 'Q-Rock', 'rock kazajo'),
    'qazaq rock': ('Q-pop/Q-rock', 'Q-Rock', 'qazaq rock'),

    ### Q-rock subgenres
    'kazakh alternative rock': ('Q-pop/Q-rock', 'Q-Rock', 'kazakh alternative rock'),
    'kazakh indie rock': ('Q-pop/Q-rock', 'Q-Rock', 'kazakh indie rock'),
    'kazakh metal': ('Q-pop/Q-rock', 'Q-Rock', 'kazakh metal'),
    'kazakh folk metal': ('Q-pop/Q-rock', 'Q-Rock', 'kazakh folk metal'),
    'almaty rock': ('Q-pop/Q-rock', 'Q-Rock', 'almaty rock'),

    ## Q-rap / Q-hip hop
    'qrap': ('Q-pop/Q-rock', 'Q-Rap / Q-Hip Hop', 'qrap'),
    'q-rap': ('Q-pop/Q-rock', 'Q-Rap / Q-Hip Hop', 'q-rap'),
    'qhiphop': ('Q-pop/Q-rock', 'Q-Rap / Q-Hip Hop', 'qhiphop'),
    'q-hiphop': ('Q-pop/Q-rock', 'Q-Rap / Q-Hip Hop', 'q-hiphop'),
    'kazakh hip hop': ('Q-pop/Q-rock', 'Q-Rap / Q-Hip Hop', 'kazakh hip hop'),
    'kazakh rap': ('Q-pop/Q-rock', 'Q-Rap / Q-Hip Hop', 'kazakh rap'),
    'rap kazajo': ('Q-pop/Q-rock', 'Q-Rap / Q-Hip Hop', 'rap kazajo'),

    ## Q-R&B
    'qrnb': ('Q-pop/Q-rock', 'Q-R&B', 'qrnb'),
    'q-rnb': ('Q-pop/Q-rock', 'Q-R&B', 'q-rnb'),
    'kazakh r&b': ('Q-pop/Q-rock', 'Q-R&B', 'kazakh r&b'),
    'kazakh rnb': ('Q-pop/Q-rock', 'Q-R&B', 'kazakh rnb'),

    ## Q-pop ballad
    'qpop ballad': ('Q-pop/Q-rock', 'Q-Pop Ballad', 'qpop ballad'),
    'kazakh ballad': ('Q-pop/Q-rock', 'Q-Pop Ballad', 'kazakh ballad'),
    'balada kazaja': ('Q-pop/Q-rock', 'Q-Pop Ballad', 'balada kazaja'),

    ## Q-pop fusion / Traditional
    'qpop fusion': ('Q-pop/Q-rock', 'Q-Pop Fusion / Traditional', 'qpop fusion'),
    'kazakh fusion': ('Q-pop/Q-rock', 'Q-Pop Fusion / Traditional', 'kazakh fusion'),
    'q-pop folk': ('Q-pop/Q-rock', 'Q-Pop Fusion / Traditional', 'q-pop folk'),
    'kazakh folk pop': ('Q-pop/Q-rock', 'Q-Pop Fusion / Traditional', 'kazakh folk pop'),
    'dombra pop': ('Q-pop/Q-rock', 'Q-Pop Fusion / Traditional', 'dombra pop'),
    'qobyz pop': ('Q-pop/Q-rock', 'Q-Pop Fusion / Traditional', 'qobyz pop'),

    ## Q-pop by era
    'qpop 2010s': ('Q-pop/Q-rock', 'Q-Pop By Era', 'qpop 2010s'),
    'qpop 2020s': ('Q-pop/Q-rock', 'Q-Pop By Era', 'qpop 2020s'),
    'modern qpop': ('Q-pop/Q-rock', 'Q-Pop By Era', 'modern qpop'),
    'contemporary qpop': ('Q-pop/Q-rock', 'Q-Pop By Era', 'contemporary qpop'),
    'classic qpop': ('Q-pop/Q-rock', 'Q-Pop By Era', 'classic qpop'),

    ## Q-pop by region
    'almaty pop': ('Q-pop/Q-rock', 'Q-Pop By Region', 'almaty pop'),
    'astana pop': ('Q-pop/Q-rock', 'Q-Pop By Region', 'astana pop'),
    'nur-sultan pop': ('Q-pop/Q-rock', 'Q-Pop By Region', 'nur-sultan pop'),
    'shymkent pop': ('Q-pop/Q-rock', 'Q-Pop By Region', 'shymkent pop'),

    ## Q-OST
    'qost': ('Q-pop/Q-rock', 'Q-OST', 'qost'),
    'q-ost': ('Q-pop/Q-rock', 'Q-OST', 'q-ost'),
    'kazakh ost': ('Q-pop/Q-rock', 'Q-OST', 'kazakh ost'),
    'kazakh soundtrack': ('Q-pop/Q-rock', 'Q-OST', 'kazakh soundtrack'),
    'kazakh drama ost': ('Q-pop/Q-rock', 'Q-OST', 'kazakh drama ost'),

    ## Q-pop electronic
    'qpop edm': ('Q-pop/Q-rock', 'Q-Pop Electronic', 'qpop edm'),
    'qpop electronic': ('Q-pop/Q-rock', 'Q-Pop Electronic', 'qpop electronic'),
    'kazakh edm': ('Q-pop/Q-rock', 'Q-Pop Electronic', 'kazakh edm'),
    'qpop dance': ('Q-pop/Q-rock', 'Q-Pop Electronic', 'qpop dance'),

    ## Q-pop acoustic
    'qpop acoustic': ('Q-pop/Q-rock', 'Q-Pop Acoustic', 'qpop acoustic'),
    'acoustic qpop': ('Q-pop/Q-rock', 'Q-Pop Acoustic', 'acoustic qpop'),
    'kazakh acoustic': ('Q-pop/Q-rock', 'Q-Pop Acoustic', 'kazakh acoustic'),
}
