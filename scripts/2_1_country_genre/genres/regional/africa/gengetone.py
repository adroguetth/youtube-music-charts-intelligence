"""
Gengetone
============================================================================
Kenyan gengetone and the Nairobi urban youth scene.

Metadata
--------
MACRO       : "Gengetone"
LEVEL       : "regional"
REGION      : "Africa"
COUNTRY     : "Kenya"
DIASPORA    : ["Nigeria", "Ghana", "South Africa", "Kenya", "Tanzania", "Angola"]
LANGUAGE    : ["Swahili", "Sheng"]
ERA         : "2010s–present"

Features
--------
- Maps aliases and spelling variants of "Gengetone" to the canonical (`Gengetone`, canonical genre, original variant) tuple.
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
- **Classification**: regional (Africa) because the scene's influence crosses national borders and diaspora communities.
- **Taxonomy**: the macro string must match `MACRO_GENRES` exactly; spacing, hyphens, and diacritics are significant.
- **Merge**: mappings are merged into `genres.GENRE_MAPPINGS` at package import time and consumed by `genre_detector.detect_genre()`.

Author: Alfonso Droguett
Repository: https://github.com/adroguetth/youtube-music-charts-intelligence
Email: adroguett.consultor@gmail.com
"""

from typing import Dict, Tuple


# =============================================================================
# GENGETONE — CANONICAL MAPPING TABLE
# =============================================================================
# Keys are normalized source labels; values are the canonical
# (macro_genre, canonical_genre, original_variant) tuples consumed by `detect_genre()`.

GENRE_MAPPINGS: Dict[str, Tuple[str, str, str]] = {
    ###############################################################################
    # GENGETONE (Kenya)
    ###############################################################################

    ## Gengetone General (English / Swahili / Sheng)
    'gengetone': ('Gengetone', 'Gengetone General (English / Swahili / Sheng)', 'gengetone'),
    'genge tone': ('Gengetone', 'Gengetone General (English / Swahili / Sheng)', 'genge tone'),
    'kenyan gengetone': ('Gengetone', 'Gengetone General (English / Swahili / Sheng)', 'kenyan gengetone'),

    ## Subgenres
    'gengetone classic': ('Gengetone', 'Gengetone Classic', 'gengetone classic'),
    'gengetone modern': ('Gengetone', 'Gengetone Modern', 'gengetone modern'),
    'gengetone dance': ('Gengetone', 'Gengetone Dance', 'gengetone dance'),
    'gengetone rap': ('Gengetone', 'Gengetone Rap', 'gengetone rap'),

    ## Fusion
    'gengetone pop': ('Gengetone', 'Gengetone Pop', 'gengetone pop'),
    'gengetone afrobeat': ('Gengetone', 'Gengetone Afrobeat', 'gengetone afrobeat'),
    'gengetone r&b': ('Gengetone', 'Gengetone R&B', 'gengetone r&b'),
    'gengetone bongo': ('Gengetone', 'Gengetone Bongo', 'gengetone bongo'),

    ## By region
    'nairobi gengetone': ('Gengetone', 'Nairobi Gengetone', 'nairobi gengetone'),
    'kiambu gengetone': ('Gengetone', 'Kiambu Gengetone', 'kiambu gengetone'),
    'mathare gengetone': ('Gengetone', 'Mathare Gengetone', 'mathare gengetone'),

    ## In Sheng
    'gengetone sheng': ('Gengetone', 'In Sheng', 'gengetone sheng'),
    'sheng rap': ('Gengetone', 'In Sheng', 'sheng rap'),
}
