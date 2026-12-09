"""
Canzone Italiana
============================================================================
Italian canzone, melodic pop, and the Sanremo singer-songwriter tradition.

Metadata
--------
MACRO       : "Canzone Italiana"
LEVEL       : "regional"
REGION      : "Europe"
COUNTRY     : "Italy"
DIASPORA    : ["United Kingdom", "Germany", "France", "Spain", "Italy"]
LANGUAGE    : ["Italian"]
ERA         : "1900s–present"

Features
--------
- Maps aliases and spelling variants of "Canzone Italiana" to the canonical (`Canzone Italiana`, canonical genre, original variant) tuple.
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
- **Classification**: regional (Europe) because the scene's influence crosses national borders and diaspora communities.
- **Taxonomy**: the macro string must match `MACRO_GENRES` exactly; spacing, hyphens, and diacritics are significant.
- **Merge**: mappings are merged into `genres.GENRE_MAPPINGS` at package import time and consumed by `genre_detector.detect_genre()`.

Author: Alfonso Droguett
Repository: https://github.com/adroguetth/youtube-music-charts-intelligence
Email: adroguett.consultor@gmail.com
"""

from typing import Dict, Tuple


# =============================================================================
# CANZONE ITALIANA — CANONICAL MAPPING TABLE
# =============================================================================
# Keys are normalized source labels; values are the canonical
# (macro_genre, canonical_genre, original_variant) tuples consumed by `detect_genre()`.

GENRE_MAPPINGS: Dict[str, Tuple[str, str, str]] = {
    ###############################################################################
    # Italy
    ###############################################################################

    ## Canzone Italiana / Cantautori (Italy)
    'canzone italiana': ('Canzone Italiana', 'Canzone Italiana / Cantautori (Italy)', 'canzone italiana'),
    'pop italiano': ('Canzone Italiana', 'Canzone Italiana / Cantautori (Italy)', 'pop italiano'),
    'rock italiano': ('Canzone Italiana', 'Canzone Italiana / Cantautori (Italy)', 'rock italiano'),
    'cantautore': ('Canzone Italiana', 'Canzone Italiana / Cantautori (Italy)', 'cantautore'),
    'cantautori italiani': ('Canzone Italiana', 'Canzone Italiana / Cantautori (Italy)', 'cantautori italiani'),
    'sanremo music': ('Canzone Italiana', 'Canzone Italiana / Cantautori (Italy)', 'sanremo music'),
    'canzone napoletana': ('Canzone Italiana', 'Canzone Italiana / Cantautori (Italy)', 'canzone napoletana'),
    'canzone siciliana': ('Canzone Italiana', 'Canzone Italiana / Cantautori (Italy)', 'canzone siciliana'),
    'liscio': ('Canzone Italiana', 'Canzone Italiana / Cantautori (Italy)', 'liscio'),
}
