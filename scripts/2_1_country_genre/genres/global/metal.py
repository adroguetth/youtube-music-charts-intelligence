"""
Metal
============================================================================
Heavy metal and its extreme, melodic, and experimental subgenres.

Metadata
--------
MACRO       : "Metal"
LEVEL       : "global"
REGION      : "Global"
COUNTRY     : None
DIASPORA    : ["Global"]
LANGUAGE    : ["English", "Spanish", "Portuguese", "French"]
ERA         : "1960s–present"

Features
--------
- Maps aliases and spelling variants of "Metal" to the canonical (`Metal`, canonical genre, original variant) tuple.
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
- **Classification**: global (supranational) because the category applies across regions and is not tied to a single country.
- **Taxonomy**: the macro string must match `MACRO_GENRES` exactly; spacing, hyphens, and diacritics are significant.
- **Merge**: mappings are merged into `genres.GENRE_MAPPINGS` at package import time and consumed by `genre_detector.detect_genre()`.

Author: Alfonso Droguett
Repository: https://github.com/adroguetth/youtube-music-charts-intelligence
Email: adroguett.consultor@gmail.com
"""

from typing import Dict, Tuple


# =============================================================================
# METAL — CANONICAL MAPPING TABLE
# =============================================================================
# Keys are normalized source labels; values are the canonical
# (macro_genre, canonical_genre, original_variant) tuples consumed by `detect_genre()`.

GENRE_MAPPINGS: Dict[str, Tuple[str, str, str]] = {
    ###############################################################################
    # Metal
    ###############################################################################

    ## Heavy metal
    'metal': ('Metal', 'Heavy Metal', 'metal'),
    'heavy metal': ('Metal', 'Heavy Metal', 'heavy metal'),
    'heavy-metal': ('Metal', 'Heavy Metal', 'heavy-metal'),
    'traditional heavy metal': ('Metal', 'Heavy Metal', 'traditional heavy metal'),
    'trad heavy metal': ('Metal', 'Heavy Metal', 'trad heavy metal'),
    'nwobhm': ('Metal', 'Heavy Metal', 'nwobhm'),

    ## Thrash metal
    'thrash metal': ('Metal', 'Thrash Metal', 'thrash metal'),
    'thrash-metal': ('Metal', 'Thrash Metal', 'thrash-metal'),
    'thrash': ('Metal', 'Thrash Metal', 'thrash'),

    ## Death metal
    'death metal': ('Metal', 'Death Metal', 'death metal'),
    'death-metal': ('Metal', 'Death Metal', 'death-metal'),
    'death': ('Metal', 'Death Metal', 'death'),
    'melodic death metal': ('Metal', 'Death Metal', 'melodic death metal'),
    'melodeath': ('Metal', 'Death Metal', 'melodeath'),
    'technical death metal': ('Metal', 'Death Metal', 'technical death metal'),
    'tech death': ('Metal', 'Death Metal', 'tech death'),
    'brutal death metal': ('Metal', 'Death Metal', 'brutal death metal'),

    ## Black metal
    'black metal': ('Metal', 'Black Metal', 'black metal'),
    'black-metal': ('Metal', 'Black Metal', 'black-metal'),
    'black': ('Metal', 'Black Metal', 'black'),
    'atmospheric black metal': ('Metal', 'Black Metal', 'atmospheric black metal'),
    'symphonic black metal': ('Metal', 'Black Metal', 'symphonic black metal'),
    'depressive black metal': ('Metal', 'Black Metal', 'depressive black metal'),
    'dsbm': ('Metal', 'Black Metal', 'dsbm'),
    'raw black metal': ('Metal', 'Black Metal', 'raw black metal'),

    ## Power metal
    'power metal': ('Metal', 'Power Metal', 'power metal'),
    'power-metal': ('Metal', 'Power Metal', 'power-metal'),
    'power': ('Metal', 'Power Metal', 'power'),
    'epic power metal': ('Metal', 'Power Metal', 'epic power metal'),
    'symphonic power metal': ('Metal', 'Power Metal', 'symphonic power metal'),

    ## Nu metal
    'nu metal': ('Metal', 'Nu Metal', 'nu metal'),
    'nu-metal': ('Metal', 'Nu Metal', 'nu-metal'),
    'nü-metal': ('Metal', 'Nu Metal', 'nü-metal'),

    ## Metalcore / Deathcore
    'metalcore': ('Metal', 'Metalcore / Deathcore', 'metalcore'),
    'metal core': ('Metal', 'Metalcore / Deathcore', 'metal core'),
    'melodic metalcore': ('Metal', 'Metalcore / Deathcore', 'melodic metalcore'),
    'deathcore': ('Metal', 'Metalcore / Deathcore', 'deathcore'),
    'death core': ('Metal', 'Metalcore / Deathcore', 'death core'),

    ## Doom metal
    'doom metal': ('Metal', 'Doom Metal', 'doom metal'),
    'doom-metal': ('Metal', 'Doom Metal', 'doom-metal'),
    'doom': ('Metal', 'Doom Metal', 'doom'),
    'epic doom': ('Metal', 'Doom Metal', 'epic doom'),
    'funeral doom': ('Metal', 'Doom Metal', 'funeral doom'),
    'death-doom': ('Metal', 'Doom Metal', 'death-doom'),
    'death doom': ('Metal', 'Doom Metal', 'death doom'),

    ## Gothic metal
    'gothic metal': ('Metal', 'Gothic Metal', 'gothic metal'),
    'gothic-metal': ('Metal', 'Gothic Metal', 'gothic-metal'),
    'goth metal': ('Metal', 'Gothic Metal', 'goth metal'),

    ## Symphonic metal
    'symphonic metal': ('Metal', 'Symphonic Metal', 'symphonic metal'),
    'symphonic-metal': ('Metal', 'Symphonic Metal', 'symphonic-metal'),

    ## Folk metal / Pagan metal
    'folk metal': ('Metal', 'Folk Metal / Pagan Metal', 'folk metal'),
    'folk-metal': ('Metal', 'Folk Metal / Pagan Metal', 'folk-metal'),
    'pagan metal': ('Metal', 'Folk Metal / Pagan Metal', 'pagan metal'),
    'viking metal': ('Metal', 'Folk Metal / Pagan Metal', 'viking metal'),
    'viking-metal': ('Metal', 'Folk Metal / Pagan Metal', 'viking-metal'),
    'celtic metal': ('Metal', 'Folk Metal / Pagan Metal', 'celtic metal'),
    'medieval metal': ('Metal', 'Folk Metal / Pagan Metal', 'medieval metal'),
    'nordic folk metal': ('Metal', 'Folk Metal / Pagan Metal', 'nordic folk metal'),
    'eastern european folk metal': ('Metal', 'Folk Metal / Pagan Metal', 'eastern european folk metal'),
    'hurdy gurdy metal': ('Metal', 'Folk Metal / Pagan Metal', 'hurdy gurdy metal'),
    'bagpipe metal': ('Metal', 'Folk Metal / Pagan Metal', 'bagpipe metal'),

    ## Groove metal
    'groove metal': ('Metal', 'Groove Metal', 'groove metal'),
    'groove-metal': ('Metal', 'Groove Metal', 'groove-metal'),
    'post-thrash': ('Metal', 'Groove Metal', 'post-thrash'),

    ## Industrial metal
    'industrial metal': ('Metal', 'Industrial Metal', 'industrial metal'),
    'industrial-metal': ('Metal', 'Industrial Metal', 'industrial-metal'),

    ## Alternative metal
    'alternative metal': ('Metal', 'Alternative Metal', 'alternative metal'),
    'alt-metal': ('Metal', 'Alternative Metal', 'alt-metal'),

    ## Glam metal
    'glam metal': ('Metal', 'Glam Metal', 'glam metal'),
    'glam-metal': ('Metal', 'Glam Metal', 'glam-metal'),
    'hair metal': ('Metal', 'Glam Metal', 'hair metal'),
    'pop metal': ('Metal', 'Glam Metal', 'pop metal'),

    ## Speed metal
    'speed metal': ('Metal', 'Speed Metal', 'speed metal'),
    'speed-metal': ('Metal', 'Speed Metal', 'speed-metal'),

    ## Crossover / Grindcore
    'crossover thrash': ('Metal', 'Crossover / Grindcore', 'crossover thrash'),
    'grindcore': ('Metal', 'Crossover / Grindcore', 'grindcore'),
    'grind': ('Metal', 'Crossover / Grindcore', 'grind'),
    'goregrind': ('Metal', 'Crossover / Grindcore', 'goregrind'),
    'pornogrind': ('Metal', 'Crossover / Grindcore', 'pornogrind'),

    ## Rap metal / Rapcore
    'rap metal': ('Metal', 'Rap Metal / Rapcore', 'rap metal'),
    'rap-metal': ('Metal', 'Rap Metal / Rapcore', 'rap-metal'),
    'rapcore': ('Metal', 'Rap Metal / Rapcore', 'rapcore'),
}
