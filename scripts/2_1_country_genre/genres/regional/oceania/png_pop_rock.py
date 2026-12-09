"""
PNG Pop/Rock
============================================================================
Papua New Guinea pop/rock and the local Pacific scene.

Metadata
--------
MACRO       : "PNG Pop/Rock"
LEVEL       : "regional"
REGION      : "Oceania"
COUNTRY     : "Papua New Guinea"
DIASPORA    : ["Australia", "New Zealand", "Papua New Guinea", "Fiji", "Samoa"]
LANGUAGE    : ["Tok Pisin", "English"]
ERA         : "1990s–present"

Features
--------
- Maps aliases and spelling variants of "PNG Pop/Rock" to the canonical (`PNG Pop/Rock`, canonical genre, original variant) tuple.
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
- **Classification**: regional (Oceania) because the scene's influence crosses national borders and diaspora communities.
- **Taxonomy**: the macro string must match `MACRO_GENRES` exactly; spacing, hyphens, and diacritics are significant.
- **Merge**: mappings are merged into `genres.GENRE_MAPPINGS` at package import time and consumed by `genre_detector.detect_genre()`.

Author: Alfonso Droguett
Repository: https://github.com/adroguetth/youtube-music-charts-intelligence
Email: adroguett.consultor@gmail.com
"""

from typing import Dict, Tuple


# =============================================================================
# PNG POP/ROCK — CANONICAL MAPPING TABLE
# =============================================================================
# Keys are normalized source labels; values are the canonical
# (macro_genre, canonical_genre, original_variant) tuples consumed by `detect_genre()`.

GENRE_MAPPINGS: Dict[str, Tuple[str, str, str]] = {
    ###############################################################################
    # Papua New Guinea Pop/Rock
    ###############################################################################

    ## PNG Pop General (English / Tok Pisin)
    'png pop': ('PNG Pop/Rock', 'PNG Pop General (English / Tok Pisin)', 'png pop'),
    'papua new guinea pop': ('PNG Pop/Rock', 'PNG Pop General (English / Tok Pisin)', 'papua new guinea pop'),
    'pop bilong PNG': ('PNG Pop/Rock', 'pop bilong PNG', 'pop bilong PNG'),
    'tok pisin pop': ('PNG Pop/Rock', 'PNG Pop General (English / Tok Pisin)', 'tok pisin pop'),

    ## PNG Rock
    'png rock': ('PNG Pop/Rock', 'PNG Rock', 'png rock'),
    'papua new guinea rock': ('PNG Pop/Rock', 'PNG Rock', 'papua new guinea rock'),
    'rock bilong PNG': ('PNG Pop/Rock', 'rock bilong PNG', 'rock bilong PNG'),

    ### PNG rock subgenres
    'png alternative rock': ('PNG Pop/Rock', 'PNG Rock', 'png alternative rock'),
    'png indie rock': ('PNG Pop/Rock', 'PNG Rock', 'png indie rock'),
    'png metal': ('PNG Pop/Rock', 'PNG Rock', 'png metal'),

    ## PNG Hip Hop / Rap
    'png hip hop': ('PNG Pop/Rock', 'PNG Hip Hop / Rap', 'png hip hop'),
    'png rap': ('PNG Pop/Rock', 'PNG Hip Hop / Rap', 'png rap'),
    'rap bilong PNG': ('PNG Pop/Rock', 'rap bilong PNG', 'rap bilong PNG'),
    'png urban music': ('PNG Pop/Rock', 'PNG Hip Hop / Rap', 'png urban music'),

    ## PNG R&B
    'png r&b': ('PNG Pop/Rock', 'PNG R&B', 'png r&b'),
    'png rnb': ('PNG Pop/Rock', 'PNG R&B', 'png rnb'),

    ## PNG Reggae
    'png reggae': ('PNG Pop/Rock', 'PNG Reggae', 'png reggae'),
    'papua new guinea reggae': ('PNG Pop/Rock', 'PNG Reggae', 'papua new guinea reggae'),
    'reggae bilong PNG': ('PNG Pop/Rock', 'reggae bilong PNG', 'reggae bilong PNG'),

    ## PNG Stringband / Acoustic
    'png stringband': ('PNG Pop/Rock', 'PNG Stringband / Acoustic', 'png stringband'),
    'stringband music': ('PNG Pop/Rock', 'PNG Stringband / Acoustic', 'stringband music'),
    'png acoustic': ('PNG Pop/Rock', 'PNG Stringband / Acoustic', 'png acoustic'),

    ## Traditional fusion
    'png fusion': ('PNG Pop/Rock', 'Png Fusion', 'png fusion'),
    'singsing fusion': ('PNG Pop/Rock', 'Singsing Fusion', 'singsing fusion'),
    'garamut fusion': ('PNG Pop/Rock', 'Garamut Fusion', 'garamut fusion'),

    ## By region
    'port moresby pop': ('PNG Pop/Rock', 'Port Moresby Pop', 'port moresby pop'),
    'lae pop': ('PNG Pop/Rock', 'Lae Pop', 'lae pop'),
    'mount hagen pop': ('PNG Pop/Rock', 'Mount Hagen Pop', 'mount hagen pop'),
    'goroka pop': ('PNG Pop/Rock', 'Goroka Pop', 'goroka pop'),
    'rabaul pop': ('PNG Pop/Rock', 'Rabaul Pop', 'rabaul pop'),

    ## In Tok Pisin
    'musik bilong PNG': ('PNG Pop/Rock', 'musik bilong PNG', 'musik bilong PNG'),
    'singsing bilong tumbuna': ('PNG Pop/Rock', 'In Tok Pisin', 'singsing bilong tumbuna'),
    'kundu drums': ('PNG Pop/Rock', 'In Tok Pisin', 'kundu drums'),
}
