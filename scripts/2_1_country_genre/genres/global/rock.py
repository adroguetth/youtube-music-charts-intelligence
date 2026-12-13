"""
Rock
============================================================================
Guitar-driven popular music and its classic, hard, garage, and indie descendants.

Metadata
--------
MACRO       : "Rock"
LEVEL       : "global"
REGION      : "Global"
COUNTRY     : None
DIASPORA    : ["Global"]
LANGUAGE    : ["English", "Spanish", "Portuguese", "French"]
ERA         : "1950s–present"

Features
--------
- Maps aliases and spelling variants of "Rock" to the canonical (`Rock`, canonical genre, original variant) tuple.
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
# ROCK — CANONICAL MAPPING TABLE
# =============================================================================
# Keys are normalized source labels; values are the canonical
# (macro_genre, canonical_genre, original_variant) tuples consumed by `detect_genre()`.

GENRE_MAPPINGS: Dict[str, Tuple[str, str, str]] = {
    ###############################################################################
    # Rock (main genre)
    ###############################################################################

    ## Rock & Roll
    'rock': ('Rock', 'Rock & Roll', 'rock'),
    'rock and roll': ('Rock', 'Rock & Roll', 'rock and roll'),
    'rock & roll': ('Rock', 'Rock & Roll', 'rock & roll'),
    'rock n roll': ('Rock', 'Rock & Roll', 'rock n roll'),
    'rocanrol': ('Rock', 'Rock & Roll', 'rocanrol'),
    'rockabilly': ('Rock', 'Rock & Roll', 'rockabilly'),

    ## Classic rock
    'classic rock': ('Rock', 'Classic Rock', 'classic rock'),
    'rock clásico': ('Rock', 'Classic Rock', 'rock clásico'),

    ## Hard rock
    'hard rock': ('Rock', 'Hard Rock', 'hard rock'),
    'hard-rock': ('Rock', 'Hard Rock', 'hard-rock'),

    ## Blues rock
    'blues rock': ('Rock', 'Blues Rock', 'blues rock'),
    'blues-rock': ('Rock', 'Blues Rock', 'blues-rock'),

    ## Folk rock
    'folk rock': ('Rock', 'Folk Rock', 'folk rock'),
    'folk-rock': ('Rock', 'Folk Rock', 'folk-rock'),

    ## Garage rock
    'garage rock': ('Rock', 'Garage Rock', 'garage rock'),
    'garage-rock': ('Rock', 'Garage Rock', 'garage-rock'),

    ## Glam rock
    'glam rock': ('Rock', 'Glam Rock', 'glam rock'),
    'glam-rock': ('Rock', 'Glam Rock', 'glam-rock'),

    ## Psychedelic rock
    'psychedelic rock': ('Rock', 'Psychedelic Rock', 'psychedelic rock'),
    'rock psicodélico': ('Rock', 'Psychedelic Rock', 'rock psicodélico'),

    ## Southern rock
    'southern rock': ('Rock', 'Southern Rock', 'southern rock'),

    ## Roots rock
    'roots rock': ('Rock', 'Roots Rock', 'roots rock'),
    'roots-rock': ('Rock', 'Roots Rock', 'roots-rock'),

    ## Swamp rock
    'swamp rock': ('Rock', 'Swamp Rock', 'swamp rock'),
    'swamp-rock': ('Rock', 'Swamp Rock', 'swamp-rock'),

    ## Arena rock / Stadium rock
    'arena rock': ('Rock', 'Arena Rock / Stadium Rock', 'arena rock'),
    'stadium rock': ('Rock', 'Arena Rock / Stadium Rock', 'stadium rock'),

    ## Heartland rock
    'heartland rock': ('Rock', 'Heartland Rock', 'heartland rock'),

    ## Rock en español / Latin rock
    'rock en español': ('Rock', 'Rock en Español / Latin Rock', 'rock en español'),
    'rock español': ('Rock', 'Rock en Español / Latin Rock', 'rock español'),
    'rock latino': ('Rock', 'Rock en Español / Latin Rock', 'rock latino'),

    ## Soft rock
    'soft rock': ('Rock', 'Soft Rock', 'soft rock'),
}
