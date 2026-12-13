"""
Kashmiri Pop/Rock
============================================================================
Kashmiri pop/rock from Kashmir and the diaspora.

Metadata
--------
MACRO       : "Kashmiri Pop/Rock"
LEVEL       : "regional"
REGION      : "South Asia"
COUNTRY     : "India"
DIASPORA    : ["India", "Pakistan", "Bangladesh", "Nepal", "Sri Lanka"]
LANGUAGE    : ["Kashmiri", "Urdu"]
ERA         : "1990s–present"

Features
--------
- Maps aliases and spelling variants of "Kashmiri Pop/Rock" to the canonical (`Kashmiri Pop/Rock`, canonical genre, original variant) tuple.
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
# KASHMIRI POP/ROCK — CANONICAL MAPPING TABLE
# =============================================================================
# Keys are normalized source labels; values are the canonical
# (macro_genre, canonical_genre, original_variant) tuples consumed by `detect_genre()`.

GENRE_MAPPINGS: Dict[str, Tuple[str, str, str]] = {
    ###############################################################################
    # Kashmiri Pop/Rock (Kashmir / India/Pakistan)
    ###############################################################################

    ## Kashmiri Pop General (English / Kashmiri)
    'kashmiri pop': ('Kashmiri Pop/Rock', 'Kashmiri Pop', 'kashmiri pop'),
    'koshur pop': ('Kashmiri Pop/Rock', 'Kashmiri Pop', 'koshur pop'),
    'pop cachemiro': ('Kashmiri Pop/Rock', 'Kashmiri Pop', 'pop cachemiro'),
    'کٲشُر پاپ': ('Kashmiri Pop/Rock', 'Kashmiri Pop General (English / Kashmiri)', 'کٲشُر پاپ'),

    ## Modern Kashmiri pop / Diaspora
    'kashmiri diaspora pop': ('Kashmiri Pop/Rock', 'Modern Kashmiri Pop', 'kashmiri diaspora pop'),
    'modern kashmiri pop': ('Kashmiri Pop/Rock', 'Modern Kashmiri Pop', 'modern kashmiri pop'),
    'contemporary kashmiri music': ('Kashmiri Pop/Rock', 'Modern Kashmiri Pop', 'contemporary kashmiri music'),

    ## Kashmiri rock
    'kashmiri rock': ('Kashmiri Pop/Rock', 'Kashmiri Rock', 'kashmiri rock'),
    'koshur rock': ('Kashmiri Pop/Rock', 'Kashmiri Rock', 'koshur rock'),
    'rock cachemiro': ('Kashmiri Pop/Rock', 'Kashmiri Rock', 'rock cachemiro'),

    ### Kashmiri rock subgenres
    'kashmiri alternative rock': ('Kashmiri Pop/Rock', 'Kashmiri Alt Rock', 'kashmiri alternative rock'),
    'kashmiri indie rock': ('Kashmiri Pop/Rock', 'Kashmiri Indie', 'kashmiri indie rock'),
    'kashmiri metal': ('Kashmiri Pop/Rock', 'Kashmiri Heavy Metal', 'kashmiri metal'),

    ## Kashmiri hip hop / Rap
    'kashmiri hip hop': ('Kashmiri Pop/Rock', 'Kashmiri Hip Hop / Rap', 'kashmiri hip hop'),
    'kashmiri rap': ('Kashmiri Pop/Rock', 'Kashmiri Hip Hop / Rap', 'kashmiri rap'),

    ## Kashmiri R&B
    'kashmiri r&b': ('Kashmiri Pop/Rock', 'Kashmiri R&B', 'kashmiri r&b'),
    'kashmiri rnb': ('Kashmiri Pop/Rock', 'Kashmiri R&B', 'kashmiri rnb'),

    ## Traditional fusion music (Sufi, Chakri, Rouf)
    'kashmiri folk': ('Kashmiri Pop/Rock', 'Kashmiri Folk', 'kashmiri folk'),
    'kashmiri sufí pop': ('Kashmiri Pop/Rock', 'Kashmiri Sufi Pop', 'kashmiri sufí pop'),
    'sufi kashmir': ('Kashmiri Pop/Rock', 'Kashmiri Sufi', 'sufi kashmir'),
    'chakri fusion': ('Kashmiri Pop/Rock', 'Chakri Fusion', 'chakri fusion'),
    'rouf fusion': ('Kashmiri Pop/Rock', 'Rouf Fusion', 'rouf fusion'),
    'wany fusion': ('Kashmiri Pop/Rock', 'Wany Fusion', 'wany fusion'),

    ## Kashmiri fusion
    'kashmiri fusion': ('Kashmiri Pop/Rock', 'Kashmiri Fusion', 'kashmiri fusion'),
    'kashmir fusion': ('Kashmiri Pop/Rock', 'Kashmiri Fusion', 'kashmir fusion'),

    ## Kashmiri pop by region
    'srinagar pop': ('Kashmiri Pop/Rock', 'Srinagar Pop', 'srinagar pop'),
    'muzaffarabad pop': ('Kashmiri Pop/Rock', 'Muzaffarabad Pop', 'muzaffarabad pop'),
    'kashmir valley pop': ('Kashmiri Pop/Rock', 'Kashmir Valley Pop', 'kashmir valley pop'),
    'jammu pop': ('Kashmiri Pop/Rock', 'Jammu Pop', 'jammu pop'),

    ## Kashmiri OST
    'kashmiri ost': ('Kashmiri Pop/Rock', 'Kashmiri OST', 'kashmiri ost'),
    'kashmiri film music': ('Kashmiri Pop/Rock', 'Kashmiri OST', 'kashmiri film music'),

    ## Kashmiri pop by era
    'kashmiri pop 80s': ('Kashmiri Pop/Rock', 'Kashmiri Pop 80s', 'kashmiri pop 80s'),
    'kashmiri pop 90s': ('Kashmiri Pop/Rock', 'Kashmiri Pop 90s', 'kashmiri pop 90s'),
    'kashmiri pop 2000s': ('Kashmiri Pop/Rock', 'Kashmiri Pop 2000s', 'kashmiri pop 2000s'),
    'kashmiri pop 2010s': ('Kashmiri Pop/Rock', 'Kashmiri Pop 2010s', 'kashmiri pop 2010s'),
    'kashmiri pop 2020s': ('Kashmiri Pop/Rock', 'Kashmiri Pop 2020s', 'kashmiri pop 2020s'),
    'classic kashmiri pop': ('Kashmiri Pop/Rock', 'Classic Kashmiri Pop', 'classic kashmiri pop'),
}
