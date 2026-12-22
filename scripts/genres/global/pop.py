"""
Pop
============================================================================
Mainstream popular music and its western derivatives (dance-pop, teen pop, synth-pop, power pop, and related styles).

Metadata
--------
MACRO       : "Pop"
LEVEL       : "global"
REGION      : "Global"
COUNTRY     : None
DIASPORA    : ["Global"]
LANGUAGE    : ["English", "Spanish", "Portuguese", "French"]
ERA         : "1950s–present"

Features
--------
- Maps aliases and spelling variants of "Pop" to the canonical (`Pop`, canonical genre, original variant) tuple.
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
# POP — CANONICAL MAPPING TABLE
# =============================================================================
# Keys are normalized source labels; values are the canonical
# (macro_genre, canonical_genre, original_variant) tuples consumed by `detect_genre()`.

GENRE_MAPPINGS: Dict[str, Tuple[str, str, str]] = {
    ###############################################################################
    # GLOBAL MUSIC GENRES
    ###############################################################################

    ###############################################################################
    # Pop and derivatives (western)
    ###############################################################################

    ## Mainstream pop
    'pop': ('Pop', 'Pop', 'pop'),
    'pops': ('Pop', 'Pop', 'pops'),
    'pop music': ('Pop', 'Pop', 'pop music'),
    'musica pop': ('Pop', 'Pop', 'musica pop'),
    'contemporary pop': ('Pop', 'Pop', 'contemporary pop'),
    'mainstream pop': ('Pop', 'Pop', 'mainstream pop'),
    'vocal pop': ('Pop', 'Pop', 'vocal pop'),
    'traditional pop': ('Pop', 'Pop', 'traditional pop'),
    'pop tradicional': ('Pop', 'Pop', 'pop tradicional'),

    ## Dance pop
    'dance pop': ('Pop', 'Dance Pop', 'dance pop'),
    'dance-pop': ('Pop', 'Dance Pop', 'dance-pop'),
    'dancepop': ('Pop', 'Dance Pop', 'dancepop'),

    ## Teen pop
    'teen pop': ('Pop', 'Teen Pop', 'teen pop'),
    'teen-pop': ('Pop', 'Teen Pop', 'teen-pop'),
    'teenpop': ('Pop', 'Teen Pop', 'teenpop'),

    ## Power pop
    'power pop': ('Pop', 'Power Pop', 'power pop'),
    'power-pop': ('Pop', 'Power Pop', 'power-pop'),
    'powerpop': ('Pop', 'Power Pop', 'powerpop'),

    ## Synth pop
    'synth pop': ('Pop', 'Synth Pop', 'synth pop'),
    'synth-pop': ('Pop', 'Synth Pop', 'synth-pop'),
    'synthpop': ('Pop', 'Synth Pop', 'synthpop'),

    ##  Electropop
    'electropop': ('Pop', 'Electropop', 'electropop'),
    'electro pop': ('Pop', 'Electropop', 'electro pop'),

    ## Bubblegum
    'bubblegum pop': ('Pop', 'Bubblegum', 'bubblegum pop'),
    'bubblegum': ('Pop', 'Bubblegum', 'bubblegum'),

    ## Pop rock
    'pop rock': ('Pop', 'Pop Rock', 'pop rock'),
    'pop-rock': ('Pop', 'Pop Rock', 'pop-rock'),
    'pop rock español': ('Pop', 'Pop Rock', 'pop rock español'),

    ## Latin pop
    'pop latino': ('Pop', 'Latin Pop', 'pop latino'),
    'latin pop': ('Pop', 'Latin Pop', 'latin pop'),
    'pop en español': ('Pop', 'Latin Pop', 'pop en español'),

    ## Ballad
    'balada': ('Pop', 'Ballad', 'balada'),
    'balada romántica': ('Pop', 'Ballad', 'balada romántica'),
    'balada pop': ('Pop', 'Ballad', 'balada pop'),

    ## Singer-songwriter
    'singer songwriter': ('Pop', 'Singer-Songwriter', 'singer songwriter'),
    'singer-songwriter': ('Pop', 'Singer-Songwriter', 'singer-songwriter'),
    'singer/songwriter': ('Pop', 'Singer-Songwriter', 'singer/songwriter'),
    'cantautor': ('Pop', 'Singer-Songwriter', 'cantautor'),
    'cantautora': ('Pop', 'Singer-Songwriter', 'cantautora'),
    'cantautor pop': ('Pop', 'Singer-Songwriter', 'cantautor pop'),

    ## Chamber pop / Orchestral pop
    'chamber pop': ('Pop', 'Chamber Pop / Orchestral Pop', 'chamber pop'),
    'chamber-pop': ('Pop', 'Chamber Pop / Orchestral Pop', 'chamber-pop'),
    'chamber': ('Pop', 'Chamber Pop / Orchestral Pop', 'chamber'),
    'orchestral pop': ('Pop', 'Chamber Pop / Orchestral Pop', 'orchestral pop'),
    'orchestral-pop': ('Pop', 'Chamber Pop / Orchestral Pop', 'orchestral-pop'),
    'symphonic pop': ('Pop', 'Chamber Pop / Orchestral Pop', 'symphonic pop'),

    ## Baroque pop
    'baroque pop': ('Pop', 'Baroque Pop', 'baroque pop'),
    'baroque-pop': ('Pop', 'Baroque Pop', 'baroque-pop'),

    ## Sunshine pop
    'sunshine pop': ('Pop', 'Sunshine Pop', 'sunshine pop'),

    ## Hyperpop
    'hyperpop': ('Pop', 'Hyperpop', 'hyperpop'),
    'hyper-pop': ('Pop', 'Hyperpop', 'hyper-pop'),
    'hyper pop': ('Pop', 'Hyperpop', 'hyper pop'),
    'hyperpop español': ('Pop', 'Hyperpop', 'hyperpop español'),
    'hyperpop coreano': ('Pop', 'Hyperpop', 'hyperpop coreano'),
    'hyperpop latino': ('Pop', 'Hyperpop', 'hyperpop latino'),
}
