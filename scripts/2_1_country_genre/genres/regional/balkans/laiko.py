"""
Laïko
============================================================================
Greek laïko and its urban popular-music tradition.

Metadata
--------
MACRO       : "Laïko"
LEVEL       : "regional"
REGION      : "Balkans"
COUNTRY     : "Greece"
DIASPORA    : ["Bulgaria", "Serbia", "Romania", "Greece", "North Macedonia", "Turkey"]
LANGUAGE    : ["Greek"]
ERA         : "1950s–present"

Features
--------
- Maps aliases and spelling variants of "Laïko" to the canonical (`Laïko`, canonical genre, original variant) tuple.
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
# LAÏKO — CANONICAL MAPPING TABLE
# =============================================================================
# Keys are normalized source labels; values are the canonical
# (macro_genre, canonical_genre, original_variant) tuples consumed by `detect_genre()`.

GENRE_MAPPINGS: Dict[str, Tuple[str, str, str]] = {
    ###############################################################################
    # Balkans
    ###############################################################################

    ## Laïko / Skyladiko (Greece / Cyprus)
    'laiko': ('Laïko', 'Laïko / Skyladiko (Greece / Cyprus)', 'laiko'),
    'λαϊκό': ('Laïko', 'Laïko / Skyladiko (Greece / Cyprus)', 'λαϊκό'),
    'laïkó': ('Laïko', 'Laïko / Skyladiko (Greece / Cyprus)', 'laïkó'),
    'skyladiko': ('Laïko', 'Laïko / Skyladiko (Greece / Cyprus)', 'skyladiko'),
    'σκυλάδικο': ('Laïko', 'Laïko / Skyladiko (Greece / Cyprus)', 'σκυλάδικο'),
    'modern laiko': ('Laïko', 'Laïko / Skyladiko (Greece / Cyprus)', 'modern laiko'),
    'laiko pop': ('Laïko', 'Laïko / Skyladiko (Greece / Cyprus)', 'laiko pop'),
    'entechno laiko': ('Laïko', 'Laïko / Skyladiko (Greece / Cyprus)', 'entechno laiko'),
    'kritiko laiko': ('Laïko', 'Laïko / Skyladiko (Greece / Cyprus)', 'kritiko laiko'),
    'nisiotiko laiko': ('Laïko', 'Laïko / Skyladiko (Greece / Cyprus)', 'nisiotiko laiko'),
    'pontiako laiko': ('Laïko', 'Laïko / Skyladiko (Greece / Cyprus)', 'pontiako laiko'),
}
