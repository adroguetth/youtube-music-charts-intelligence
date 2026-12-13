"""
Northeast Indian Pop/Rock
============================================================================
Pop/rock from Northeast India (Nagaland, Manipur, Mizoram, and neighbouring states).

Metadata
--------
MACRO       : "Northeast Indian Pop/Rock"
LEVEL       : "regional"
REGION      : "South Asia"
COUNTRY     : "India"
DIASPORA    : ["India", "Pakistan", "Bangladesh", "Nepal", "Sri Lanka"]
LANGUAGE    : ["English", "Mizo", "Nagamese"]
ERA         : "1990s–present"

Features
--------
- Maps aliases and spelling variants of "Northeast Indian Pop/Rock" to the canonical (`Northeast Indian Pop/Rock`, canonical genre, original variant) tuple.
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
# NORTHEAST INDIAN POP/ROCK — CANONICAL MAPPING TABLE
# =============================================================================
# Keys are normalized source labels; values are the canonical
# (macro_genre, canonical_genre, original_variant) tuples consumed by `detect_genre()`.

GENRE_MAPPINGS: Dict[str, Tuple[str, str, str]] = {
    ###############################################################################
    # Northeast Indian Pop/Rock (Nagaland, Manipur, Mizoram, etc.)
    ###############################################################################

    ## Northeast Indian Pop General (English)
    'northeast indian pop': ('Northeast Indian Pop/Rock', 'Northeast Indian Pop', 'northeast indian pop'),
    'north east india music': ('Northeast Indian Pop/Rock', 'Northeast Indian Pop', 'north east india music'),
    'pop del noreste indio': ('Northeast Indian Pop/Rock', 'Northeast Indian Pop', 'pop del noreste indio'),

    ## Naga Pop / Rock
    'naga pop': ('Northeast Indian Pop/Rock', 'Naga Pop', 'naga pop'),
    'naga rock': ('Northeast Indian Pop/Rock', 'Naga Rock', 'naga rock'),
    'naga metal': ('Northeast Indian Pop/Rock', 'Naga Heavy Metal', 'naga metal'),
    'naga fusion': ('Northeast Indian Pop/Rock', 'Naga Fusion', 'naga fusion'),
    'the naga music': ('Northeast Indian Pop/Rock', 'Naga Music', 'the naga music'),

    ## Mizo Pop / Rock
    'mizo pop': ('Northeast Indian Pop/Rock', 'Mizo Pop', 'mizo pop'),
    'mizo rock': ('Northeast Indian Pop/Rock', 'Mizo Rock', 'mizo rock'),
    'mizo gospel': ('Northeast Indian Pop/Rock', 'Mizo Gospel', 'mizo gospel'),
    'mizo fusion': ('Northeast Indian Pop/Rock', 'Mizo Fusion', 'mizo fusion'),

    ## Manipuri Pop / Rock
    'manipuri pop': ('Northeast Indian Pop/Rock', 'Manipuri Pop', 'manipuri pop'),
    'manipuri rock': ('Northeast Indian Pop/Rock', 'Manipuri Rock', 'manipuri rock'),
    'manipuri fusion': ('Northeast Indian Pop/Rock', 'Manipuri Fusion', 'manipuri fusion'),
    'sankirtan fusion': ('Northeast Indian Pop/Rock', 'Manipuri Fusion', 'sankirtan fusion'),

    ## Khasi Pop / Rock
    'khasi pop': ('Northeast Indian Pop/Rock', 'Khasi Pop', 'khasi pop'),
    'khasi rock': ('Northeast Indian Pop/Rock', 'Khasi Rock', 'khasi rock'),

    ## Garo Pop / Rock
    'garo pop': ('Northeast Indian Pop/Rock', 'Garo Pop', 'garo pop'),
    'garo rock': ('Northeast Indian Pop/Rock', 'Garo Rock', 'garo rock'),

    ## Arunachali / Sikkimese
    'arunachali pop': ('Northeast Indian Pop/Rock', 'Arunachali Pop', 'arunachali pop'),
    'sikkimese pop': ('Northeast Indian Pop/Rock', 'Sikkimese Pop', 'sikkimese pop'),

    ## Northeast Indian hip hop / Rap
    'northeast indian hip hop': ('Northeast Indian Pop/Rock', 'Northeast Indian Hip Hop / Rap', 'northeast indian hip hop'),
    'northeast indian rap': ('Northeast Indian Pop/Rock', 'Northeast Indian Hip Hop / Rap', 'northeast indian rap'),
    'naga rap': ('Northeast Indian Pop/Rock', 'Northeast Indian Hip Hop / Rap', 'naga rap'),
    'mizo rap': ('Northeast Indian Pop/Rock', 'Northeast Indian Hip Hop / Rap', 'mizo rap'),

    ## Northeast Indian R&B
    'northeast indian r&b': ('Northeast Indian Pop/Rock', 'Northeast Indian R&B', 'northeast indian r&b'),

    ## Northeast Indian fusion
    'northeast indian fusion': ('Northeast Indian Pop/Rock', 'Northeast Indian Fusion', 'northeast indian fusion'),

    ## Northeast Indian pop by region
    'kohima pop': ('Northeast Indian Pop/Rock', 'Kohima Pop', 'kohima pop'),
    'dimapur pop': ('Northeast Indian Pop/Rock', 'Dimapur Pop', 'dimapur pop'),
    'aizawl pop': ('Northeast Indian Pop/Rock', 'Aizawl Pop', 'aizawl pop'),
    'imphal pop': ('Northeast Indian Pop/Rock', 'Imphal Pop', 'imphal pop'),
    'shillong pop': ('Northeast Indian Pop/Rock', 'Shillong Pop', 'shillong pop'),
    'gangtok pop': ('Northeast Indian Pop/Rock', 'Gangtok Pop', 'gangtok pop'),
    'itanagar pop': ('Northeast Indian Pop/Rock', 'Itanagar Pop', 'itanagar pop'),

    ## Northeast Indian OST
    'northeast indian ost': ('Northeast Indian Pop/Rock', 'Northeast Indian OST', 'northeast indian ost'),
    'northeast indian film music': ('Northeast Indian Pop/Rock', 'Northeast Indian OST', 'northeast indian film music'),

    ## Northeast Indian pop by era
    'northeast indian pop 80s': ('Northeast Indian Pop/Rock', 'Northeast Indian Pop 80s', 'northeast indian pop 80s'),
    'northeast indian pop 90s': ('Northeast Indian Pop/Rock', 'Northeast Indian Pop 90s', 'northeast indian pop 90s'),
    'northeast indian pop 2000s': ('Northeast Indian Pop/Rock', 'Northeast Indian Pop 2000s', 'northeast indian pop 2000s'),
    'northeast indian pop 2010s': ('Northeast Indian Pop/Rock', 'Northeast Indian Pop 2010s', 'northeast indian pop 2010s'),
    'northeast indian pop 2020s': ('Northeast Indian Pop/Rock', 'Northeast Indian Pop 2020s', 'northeast indian pop 2020s'),
    'classic northeast indian pop': ('Northeast Indian Pop/Rock', 'Classic Northeast Indian Pop', 'classic northeast indian pop'),
}
