"""
Malaysian Pop
============================================================================
Malaysian Malay-language pop and the local M-pop industry.

Metadata
--------
MACRO       : "Malaysian Pop"
LEVEL       : "regional"
REGION      : "Southeast Asia"
COUNTRY     : "Malaysia"
DIASPORA    : ["Thailand", "Vietnam", "Philippines", "Indonesia", "Malaysia",
                "Singapore"]
LANGUAGE    : ["Malay", "English", "Mandarin"]
ERA         : "1980s–present"

Features
--------
- Maps aliases and spelling variants of "Malaysian Pop" to the canonical (`Malaysian Pop`, canonical genre, original variant) tuple.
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
# MALAYSIAN POP — CANONICAL MAPPING TABLE
# =============================================================================
# Keys are normalized source labels; values are the canonical
# (macro_genre, canonical_genre, original_variant) tuples consumed by `detect_genre()`.

GENRE_MAPPINGS: Dict[str, Tuple[str, str, str]] = {
    ###############################################################################
    # Malaysian Pop (M-Pop)
    ###############################################################################

    ## General M-Pop
    'mpop': ('Malaysian Pop', 'General M-Pop', 'mpop'),
    'm-pop': ('Malaysian Pop', 'General M-Pop', 'm-pop'),
    'malaysian pop': ('Malaysian Pop', 'General M-Pop', 'malaysian pop'),
    'pop malasio': ('Malaysian Pop', 'General M-Pop', 'pop malasio'),
    'musik malaysia': ('Malaysian Pop', 'General M-Pop', 'musik malaysia'),

    ## Malay pop (Bahasa Malaysia)
    'malay pop': ('Malaysian Pop', 'Malay Pop (Bahasa Malaysia)', 'malay pop'),
    'pop melayu': ('Malaysian Pop', 'Malay Pop (Bahasa Malaysia)', 'pop melayu'),
    'malay mainstream pop': ('Malaysian Pop', 'Malay Pop (Bahasa Malaysia)', 'malay mainstream pop'),

    ## Malaysian rock
    'malaysian rock': ('Malaysian Pop', 'Malaysian Rock', 'malaysian rock'),
    'm-rock': ('Malaysian Pop', 'Malaysian Rock', 'm-rock'),
    'rock malasio': ('Malaysian Pop', 'Malaysian Rock', 'rock malasio'),

    ### Malaysian rock subgenres
    'malaysian alternative rock': ('Malaysian Pop', 'Malaysian Rock', 'malaysian alternative rock'),
    'malaysian indie rock': ('Malaysian Pop', 'Malaysian Rock', 'malaysian indie rock'),
    'malaysian punk': ('Malaysian Pop', 'Malaysian Rock', 'malaysian punk'),
    'malaysian metal': ('Malaysian Pop', 'Malaysian Rock', 'malaysian metal'),
    'kuala lumpur rock': ('Malaysian Pop', 'Malaysian Rock', 'kuala lumpur rock'),

    ## Malaysian R&B
    'malaysian r&b': ('Malaysian Pop', 'Malaysian R&B', 'malaysian r&b'),
    'm-rnb': ('Malaysian Pop', 'Malaysian R&B', 'm-rnb'),
    'r&b malasio': ('Malaysian Pop', 'Malaysian R&B', 'r&b malasio'),

    ## Malaysian hip hop
    'malaysian hip hop': ('Malaysian Pop', 'Malaysian Hip Hop', 'malaysian hip hop'),
    'm-rap': ('Malaysian Pop', 'Malaysian Hip Hop', 'm-rap'),
    'malaysian rap': ('Malaysian Pop', 'Malaysian Hip Hop', 'malaysian rap'),

    ## Malaysian folk / Traditional
    'malaysian folk': ('Malaysian Pop', 'Malaysian Folk / Traditional', 'malaysian folk'),
    'folk malasio': ('Malaysian Pop', 'Malaysian Folk / Traditional', 'folk malasio'),
    'musik tradisional malaysia': ('Malaysian Pop', 'Malaysian Folk / Traditional', 'musik tradisional malaysia'),

    ## Malaysian electronic
    'malaysian electronic': ('Malaysian Pop', 'Malaysian Electronic', 'malaysian electronic'),
    'm-edm': ('Malaysian Pop', 'Malaysian Electronic', 'm-edm'),

    ## Malaysian ballad
    'malaysian ballad': ('Malaysian Pop', 'Malaysian Ballad', 'malaysian ballad'),
    'balada malasia': ('Malaysian Pop', 'Malaysian Ballad', 'balada malasia'),

    ## Malaysian idol / Groups
    'malaysian idol': ('Malaysian Pop', 'Malaysian Idol / Groups', 'malaysian idol'),
    'm-idol': ('Malaysian Pop', 'Malaysian Idol / Groups', 'm-idol'),
    'malaysian boy band': ('Malaysian Pop', 'Malaysian Idol / Groups', 'malaysian boy band'),
    'malaysian girl group': ('Malaysian Pop', 'Malaysian Idol / Groups', 'malaysian girl group'),

    ## Malaysian Chinese pop
    'malaysian chinese pop': ('Malaysian Pop', 'Malaysian Chinese Pop', 'malaysian chinese pop'),
    'malaysian mandopop': ('Malaysian Pop', 'Malaysian Chinese Pop', 'malaysian mandopop'),

    ## Malaysian Indian pop
    'malaysian indian pop': ('Malaysian Pop', 'Malaysian Indian Pop', 'malaysian indian pop'),
    'malaysian tamil pop': ('Malaysian Pop', 'Malaysian Indian Pop', 'malaysian tamil pop'),

    ## Irama Malaysia (traditional Malay music)
    'irama malaysia': ('Malaysian Pop', 'Irama Malaysia (Traditional Malay Music)', 'irama malaysia'),
    'malay traditional pop': ('Malaysian Pop', 'Irama Malaysia (Traditional Malay Music)', 'malay traditional pop'),

    ## Malaysian fusion
    'malaysian fusion': ('Malaysian Pop', 'Malaysian Fusion', 'malaysian fusion'),
    'm-pop fusion': ('Malaysian Pop', 'Malaysian Fusion', 'm-pop fusion'),

    ## Malaysian OST
    'malaysian ost': ('Malaysian Pop', 'Malaysian OST', 'malaysian ost'),
    'malaysian drama ost': ('Malaysian Pop', 'Malaysian OST', 'malaysian drama ost'),

    ## Malaysian indie
    'malaysian indie': ('Malaysian Pop', 'Malaysian Indie', 'malaysian indie'),
    'm-indie': ('Malaysian Pop', 'Malaysian Indie', 'm-indie'),

    ## Malaysian pop by era
    'mpop 80s': ('Malaysian Pop', 'Malaysian Pop By Era', 'mpop 80s'),
    'mpop 90s': ('Malaysian Pop', 'Malaysian Pop By Era', 'mpop 90s'),
    'mpop 2000s': ('Malaysian Pop', 'Malaysian Pop By Era', 'mpop 2000s'),
    'mpop 2010s': ('Malaysian Pop', 'Malaysian Pop By Era', 'mpop 2010s'),
    'mpop 2020s': ('Malaysian Pop', 'Malaysian Pop By Era', 'mpop 2020s'),
    'classic mpop': ('Malaysian Pop', 'Malaysian Pop By Era', 'classic mpop'),

    ## Malaysian pop by region
    'kuala lumpur pop': ('Malaysian Pop', 'Malaysian Pop By Region', 'kuala lumpur pop'),
    'penang pop': ('Malaysian Pop', 'Malaysian Pop By Region', 'penang pop'),
    'johor pop': ('Malaysian Pop', 'Malaysian Pop By Region', 'johor pop'),
    'sarawak pop': ('Malaysian Pop', 'Malaysian Pop By Region', 'sarawak pop'),
    'sabah pop': ('Malaysian Pop', 'Malaysian Pop By Region', 'sabah pop'),
}
