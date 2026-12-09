"""
Highlife
============================================================================
Ghanaian/Nigerian highlife and its guitar/brass dance-band tradition.

Metadata
--------
MACRO       : "Highlife"
LEVEL       : "regional"
REGION      : "Africa"
COUNTRY     : "Ghana"
DIASPORA    : ["Nigeria", "Ghana", "South Africa", "Kenya", "Tanzania", "Angola"]
LANGUAGE    : ["English", "Akan", "Igbo"]
ERA         : "1900s–present"

Features
--------
- Maps aliases and spelling variants of "Highlife" to the canonical (`Highlife`, canonical genre, original variant) tuple.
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
# HIGHLIFE — CANONICAL MAPPING TABLE
# =============================================================================
# Keys are normalized source labels; values are the canonical
# (macro_genre, canonical_genre, original_variant) tuples consumed by `detect_genre()`.

GENRE_MAPPINGS: Dict[str, Tuple[str, str, str]] = {
    ###############################################################################
    # HIGHLIFE (Ghana / Nigeria)
    ###############################################################################

    ## Highlife General (English / Twi / Yoruba)
    'highlife': ('Highlife', 'Highlife General (English / Twi / Yoruba)', 'highlife'),
    'ghana highlife': ('Highlife', 'Highlife General (English / Twi / Yoruba)', 'ghana highlife'),
    'nigerian highlife': ('Highlife', 'Highlife General (English / Twi / Yoruba)', 'nigerian highlife'),
    'west african highlife': ('Highlife', 'Highlife General (English / Twi / Yoruba)', 'west african highlife'),

    ## Subgenres
    'highlife classic': ('Highlife', 'Highlife Classic', 'highlife classic'),
    'highlife modern': ('Highlife', 'Highlife Modern', 'highlife modern'),
    'highlife pop': ('Highlife', 'Highlife Pop', 'highlife pop'),
    'highlife dance': ('Highlife', 'Highlife Dance', 'highlife dance'),
    'highlife guitar': ('Highlife', 'Highlife Guitar', 'highlife guitar'),
    'highlife brass': ('Highlife', 'Highlife Brass', 'highlife brass'),

    ## Related styles
    'palm wine music': ('Highlife', 'Palm Wine Music', 'palm wine music'),
    'palm wine highlife': ('Highlife', 'Palm Wine Highlife', 'palm wine highlife'),
    'west african guitar music': ('Highlife', 'West African Guitar Music', 'west african guitar music'),

    ## Fusion
    'highlife fusion': ('Highlife', 'Highlife Fusion', 'highlife fusion'),
    'highlife afrobeat': ('Highlife', 'Highlife Afrobeat', 'highlife afrobeat'),
    'highlife jazz': ('Highlife', 'Highlife Jazz', 'highlife jazz'),

    ## By region
    'accra highlife': ('Highlife', 'Accra Highlife', 'accra highlife'),
    'lagos highlife': ('Highlife', 'Lagos Highlife', 'lagos highlife'),
    'kumasi highlife': ('Highlife', 'Kumasi Highlife', 'kumasi highlife'),
    'ibadan highlife': ('Highlife', 'Ibadan Highlife', 'ibadan highlife'),

    ## In Twi / Yoruba / Ga
    'highlife twi': ('Highlife', 'In Twi / Yoruba / Ga', 'highlife twi'),
    'highlife yoruba': ('Highlife', 'In Twi / Yoruba / Ga', 'highlife yoruba'),
    'osibisa style': ('Highlife', 'In Twi / Yoruba / Ga', 'osibisa style'),  # Iconic band
}
