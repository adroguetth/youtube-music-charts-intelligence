"""
Turbo-folk
============================================================================
Serbian turbo-folk and the wider Balkan pop-folk ecosystem.

Metadata
--------
MACRO       : "Turbo-folk"
LEVEL       : "regional"
REGION      : "Balkans"
COUNTRY     : "Serbia"
DIASPORA    : ["Bulgaria", "Serbia", "Romania", "Greece", "North Macedonia", "Turkey"]
LANGUAGE    : ["Serbian", "Croatian", "Bosnian"]
ERA         : "1980s–present"

Features
--------
- Maps aliases and spelling variants of "Turbo-folk" to the canonical (`Turbo-folk`, canonical genre, original variant) tuple.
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
- **Classification**: regional (Balkans) because the scene's influence crosses national borders and diaspora communities.
- **Taxonomy**: the macro string must match `MACRO_GENRES` exactly; spacing, hyphens, and diacritics are significant.
- **Merge**: mappings are merged into `genres.GENRE_MAPPINGS` at package import time and consumed by `genre_detector.detect_genre()`.

Author: Alfonso Droguett
Repository: https://github.com/adroguetth/youtube-music-charts-intelligence
Email: adroguett.consultor@gmail.com
"""

from typing import Dict, Tuple


# =============================================================================
# TURBO-FOLK — CANONICAL MAPPING TABLE
# =============================================================================
# Keys are normalized source labels; values are the canonical
# (macro_genre, canonical_genre, original_variant) tuples consumed by `detect_genre()`.

GENRE_MAPPINGS: Dict[str, Tuple[str, str, str]] = {
    ###############################################################################
    # Balkans
    ###############################################################################

    ## Turbo-folk (Serbia / Balkans)
    'turbo folk': ('Turbo-folk', 'Turbo-Folk (Serbia / Balkans)', 'turbo folk'),
    'turbofolk': ('Turbo-folk', 'Turbo-Folk (Serbia / Balkans)', 'turbofolk'),
    'турбо фолк': ('Turbo-folk', 'Turbo-Folk (Serbia / Balkans)', 'турбо фолк'),
    'srpski turbo folk': ('Turbo-folk', 'Turbo-Folk (Serbia / Balkans)', 'srpski turbo folk'),
    'bugarski turbo folk': ('Turbo-folk', 'Turbo-Folk (Serbia / Balkans)', 'bugarski turbo folk'),
    'bosanski turbo folk': ('Turbo-folk', 'Turbo-Folk (Serbia / Balkans)', 'bosanski turbo folk'),
    'makedonski turbo folk': ('Turbo-folk', 'Turbo-Folk (Serbia / Balkans)', 'makedonski turbo folk'),
    'crnogorski turbo folk': ('Turbo-folk', 'Turbo-Folk (Serbia / Balkans)', 'crnogorski turbo folk'),
    'pop-folk balcánico': ('Turbo-folk', 'Turbo-Folk (Serbia / Balkans)', 'pop-folk balcánico'),
    'narodna muzika': ('Turbo-folk', 'Turbo-Folk (Serbia / Balkans)', 'narodna muzika'),
}
