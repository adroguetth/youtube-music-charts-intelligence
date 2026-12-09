"""
Post-Punk/New Wave
============================================================================
Post-punk, new wave, synth-pop, and the 1980s alternative club lineage.

Metadata
--------
MACRO       : "Post-Punk/New Wave"
LEVEL       : "global"
REGION      : "Global"
COUNTRY     : None
DIASPORA    : ["Global"]
LANGUAGE    : ["English", "Spanish", "Portuguese", "French"]
ERA         : "1970s–present"

Features
--------
- Maps aliases and spelling variants of "Post-Punk/New Wave" to the canonical (`Post-Punk/New Wave`, canonical genre, original variant) tuple.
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
# POST-PUNK/NEW WAVE — CANONICAL MAPPING TABLE
# =============================================================================
# Keys are normalized source labels; values are the canonical
# (macro_genre, canonical_genre, original_variant) tuples consumed by `detect_genre()`.

GENRE_MAPPINGS: Dict[str, Tuple[str, str, str]] = {
    ###############################################################################
    # Post-Punk / New Wave
    ###############################################################################

    ## General post-punk
    'post-punk': ('Post-Punk/New Wave', 'General Post-Punk', 'post-punk'),
    'post punk': ('Post-Punk/New Wave', 'General Post-Punk', 'post punk'),
    'postpunk': ('Post-Punk/New Wave', 'General Post-Punk', 'postpunk'),

    ## New wave
    'new wave': ('Post-Punk/New Wave', 'New Wave', 'new wave'),
    'nueva ola': ('Post-Punk/New Wave', 'New Wave', 'nueva ola'),

    ## Gothic rock
    'gothic rock': ('Post-Punk/New Wave', 'Gothic Rock', 'gothic rock'),
    'gothic-rock': ('Post-Punk/New Wave', 'Gothic Rock', 'gothic-rock'),
    'rock gótico': ('Post-Punk/New Wave', 'Gothic Rock', 'rock gótico'),

    ## Darkwave / Coldwave
    'darkwave': ('Post-Punk/New Wave', 'Darkwave / Coldwave', 'darkwave'),
    'dark wave': ('Post-Punk/New Wave', 'Darkwave / Coldwave', 'dark wave'),
    'coldwave': ('Post-Punk/New Wave', 'Darkwave / Coldwave', 'coldwave'),
    'cold wave': ('Post-Punk/New Wave', 'Darkwave / Coldwave', 'cold wave'),

    ## Ethereal wave
    'ethereal wave': ('Post-Punk/New Wave', 'Ethereal Wave', 'ethereal wave'),
    'ethereal': ('Post-Punk/New Wave', 'Ethereal Wave', 'ethereal'),

    ## Minimal wave
    'minimal wave': ('Post-Punk/New Wave', 'Minimal Wave', 'minimal wave'),

    ## Synthwave
    'synthwave': ('Post-Punk/New Wave', 'Synthwave', 'synthwave'),
    'synth wave': ('Post-Punk/New Wave', 'Synthwave', 'synth wave'),

    ## Electroclash
    'electroclash': ('Post-Punk/New Wave', 'Electroclash', 'electroclash'),

    ## Dance-punk
    'dance-punk': ('Post-Punk/New Wave', 'Dance-Punk', 'dance-punk'),
    'dance punk': ('Post-Punk/New Wave', 'Dance-Punk', 'dance punk'),

    ## No wave
    'no wave': ('Post-Punk/New Wave', 'No Wave', 'no wave'),
    'nowave': ('Post-Punk/New Wave', 'No Wave', 'nowave'),

    ## Yacht rock
    'yacht rock': ('Post-Punk/New Wave', 'Yacht Rock', 'yacht rock'),

    ## Revivals
    'post-punk revival': ('Post-Punk/New Wave', 'Post-Punk Revival', 'post-punk revival'),
    'new wave revival': ('Post-Punk/New Wave', 'New Wave Revival', 'new wave revival'),
    'indie sleaze': ('Post-Punk/New Wave', 'Indie Sleaze', 'indie sleaze'),
}
