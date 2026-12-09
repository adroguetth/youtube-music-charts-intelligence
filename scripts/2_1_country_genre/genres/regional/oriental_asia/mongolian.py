"""
Mongolian Pop/Rock/Metal
============================================================================
Mongolian pop, rock, metal, and throat-singing-derived contemporary scenes.

Metadata
--------
MACRO       : "Mongolian Pop/Rock/Metal"
LEVEL       : "regional"
REGION      : "Oriental Asia"
COUNTRY     : "Mongolia"
DIASPORA    : ["Mongolia", "South Korea", "Japan", "China", "Taiwan", "Hong Kong"]
LANGUAGE    : ["Mongolian"]
ERA         : "1990s–present"

Features
--------
- Maps aliases and spelling variants of "Mongolian Pop/Rock/Metal" to the canonical (`Mongolian Pop/Rock/Metal`, canonical genre, original variant) tuple.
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
- **Classification**: regional (Oriental Asia) because the scene's influence crosses national borders and diaspora communities.
- **Taxonomy**: the macro string must match `MACRO_GENRES` exactly; spacing, hyphens, and diacritics are significant.
- **Merge**: mappings are merged into `genres.GENRE_MAPPINGS` at package import time and consumed by `genre_detector.detect_genre()`.

Author: Alfonso Droguett
Repository: https://github.com/adroguetth/youtube-music-charts-intelligence
Email: adroguett.consultor@gmail.com
"""

from typing import Dict, Tuple


# =============================================================================
# MONGOLIAN POP/ROCK/METAL — CANONICAL MAPPING TABLE
# =============================================================================
# Keys are normalized source labels; values are the canonical
# (macro_genre, canonical_genre, original_variant) tuples consumed by `detect_genre()`.

GENRE_MAPPINGS: Dict[str, Tuple[str, str, str]] = {
    ###############################################################################
    # Mongolian Pop/Rock/Metal
    ###############################################################################

    ## Mongolian Pop General (English / Mongolian)
    'mongolian pop': ('Mongolian Pop/Rock/Metal', 'Mongolian Pop General (English / Mongolian)', 'mongolian pop'),
    'mongol pop': ('Mongolian Pop/Rock/Metal', 'Mongolian Pop General (English / Mongolian)', 'mongol pop'),
    'pop mongol': ('Mongolian Pop/Rock/Metal', 'Mongolian Pop General (English / Mongolian)', 'pop mongol'),
    'mongol hiip hop': ('Mongolian Pop/Rock/Metal', 'Mongolian Pop General (English / Mongolian)', 'mongol hiip hop'),

    ## Mongolian rock
    'mongolian rock': ('Mongolian Pop/Rock/Metal', 'Mongolian Rock', 'mongolian rock'),
    'mongol rock': ('Mongolian Pop/Rock/Metal', 'Mongolian Rock', 'mongol rock'),
    'rock mongol': ('Mongolian Pop/Rock/Metal', 'Mongolian Rock', 'rock mongol'),
    'ulaanbaatar rock': ('Mongolian Pop/Rock/Metal', 'Mongolian Rock', 'ulaanbaatar rock'),

    ### Mongolian rock subgenres
    'mongolian alternative rock': ('Mongolian Pop/Rock/Metal', 'Mongolian Rock', 'mongolian alternative rock'),
    'mongolian indie rock': ('Mongolian Pop/Rock/Metal', 'Mongolian Rock', 'mongolian indie rock'),
    'mongolian punk': ('Mongolian Pop/Rock/Metal', 'Mongolian Rock', 'mongolian punk'),

    ## Mongolian metal / Folk metal
    'mongolian metal': ('Mongolian Pop/Rock/Metal', 'Mongolian Metal / Folk Metal', 'mongolian metal'),
    'mongol metal': ('Mongolian Pop/Rock/Metal', 'Mongolian Metal / Folk Metal', 'mongol metal'),
    'mongolian folk metal': ('Mongolian Pop/Rock/Metal', 'Mongolian Metal / Folk Metal', 'mongolian folk metal'),
    'hunnu rock': ('Mongolian Pop/Rock/Metal', 'Mongolian Metal / Folk Metal', 'hunnu rock'),
    'the hu style': ('Mongolian Pop/Rock/Metal', 'Mongolian Metal / Folk Metal', 'the hu style'),

    ## Khoomei fusion (throat singing)
    'khoomei fusion': ('Mongolian Pop/Rock/Metal', 'Khoomei Fusion (Throat Singing)', 'khoomei fusion'),
    'throat singing fusion': ('Mongolian Pop/Rock/Metal', 'Khoomei Fusion (Throat Singing)', 'throat singing fusion'),
    'mongolian throat singing rock': ('Mongolian Pop/Rock/Metal', 'Khoomei Fusion (Throat Singing)', 'mongolian throat singing rock'),

    ## Mongolian hip hop / Rap
    'mongolian hip hop': ('Mongolian Pop/Rock/Metal', 'Mongolian Hip Hop / Rap', 'mongolian hip hop'),
    'mongolian rap': ('Mongolian Pop/Rock/Metal', 'Mongolian Hip Hop / Rap', 'mongolian rap'),
    'mongol rap': ('Mongolian Pop/Rock/Metal', 'Mongolian Hip Hop / Rap', 'mongol rap'),
    'ulaanbaatar rap': ('Mongolian Pop/Rock/Metal', 'Mongolian Hip Hop / Rap', 'ulaanbaatar rap'),

    ## Mongolian folk / Traditional
    'mongolian folk': ('Mongolian Pop/Rock/Metal', 'Mongolian Folk / Traditional', 'mongolian folk'),
    'mongol folk': ('Mongolian Pop/Rock/Metal', 'Mongolian Folk / Traditional', 'mongol folk'),
    'morin khuur fusion': ('Mongolian Pop/Rock/Metal', 'Mongolian Folk / Traditional', 'morin khuur fusion'),

    ## Mongolian fusion
    'mongolian fusion': ('Mongolian Pop/Rock/Metal', 'Mongolian Fusion', 'mongolian fusion'),
    'steppe fusion': ('Mongolian Pop/Rock/Metal', 'Mongolian Fusion', 'steppe fusion'),

    ## Mongolian pop by region
    'ulaanbaatar pop': ('Mongolian Pop/Rock/Metal', 'Mongolian Pop By Region', 'ulaanbaatar pop'),
    'darkhan pop': ('Mongolian Pop/Rock/Metal', 'Mongolian Pop By Region', 'darkhan pop'),
    'erdent pop': ('Mongolian Pop/Rock/Metal', 'Mongolian Pop By Region', 'erdent pop'),
}
