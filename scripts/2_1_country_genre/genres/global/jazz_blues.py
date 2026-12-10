"""
Jazz/Blues
============================================================================
Jazz, blues, and their vocal and instrumental traditions.

Metadata
--------
MACRO       : "Jazz/Blues"
LEVEL       : "global"
REGION      : "Global"
COUNTRY     : None
DIASPORA    : ["Global"]
LANGUAGE    : ["English", "Spanish", "Portuguese", "French"]
ERA         : "1900s–present"

Features
--------
- Maps aliases and spelling variants of "Jazz/Blues" to the canonical (`Jazz/Blues`, canonical genre, original variant) tuple.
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
# JAZZ/BLUES — CANONICAL MAPPING TABLE
# =============================================================================
# Keys are normalized source labels; values are the canonical
# (macro_genre, canonical_genre, original_variant) tuples consumed by `detect_genre()`.

GENRE_MAPPINGS: Dict[str, Tuple[str, str, str]] = {
    ###############################################################################
    # Jazz / Blues
    ###############################################################################

    ## General Jazz
    'jazz': ('Jazz/Blues', 'General Jazz', 'jazz'),
    'jazz music': ('Jazz/Blues', 'General Jazz', 'jazz music'),

    ## Traditional jazz / Dixieland
    'trad jazz': ('Jazz/Blues', 'Traditional Jazz / Dixieland', 'trad jazz'),
    'traditional jazz': ('Jazz/Blues', 'Traditional Jazz / Dixieland', 'traditional jazz'),
    'dixieland': ('Jazz/Blues', 'Traditional Jazz / Dixieland', 'dixieland'),
    'new orleans jazz': ('Jazz/Blues', 'Traditional Jazz / Dixieland', 'new orleans jazz'),

    ## Swing / Big band
    'swing': ('Jazz/Blues', 'Swing / Big Band', 'swing'),
    'big band': ('Jazz/Blues', 'Swing / Big Band', 'big band'),
    'bigband': ('Jazz/Blues', 'Swing / Big Band', 'bigband'),

    ## Bebop
    'bebop': ('Jazz/Blues', 'Bebop', 'bebop'),
    'bop': ('Jazz/Blues', 'Bebop', 'bop'),

    ## Cool jazz
    'cool jazz': ('Jazz/Blues', 'Cool Jazz', 'cool jazz'),
    'west coast jazz': ('Jazz/Blues', 'Cool Jazz', 'west coast jazz'),

    ## Hard bop
    'hard bop': ('Jazz/Blues', 'Hard Bop', 'hard bop'),

    ## Free jazz
    'free jazz': ('Jazz/Blues', 'Free Jazz', 'free jazz'),
    'avant-garde jazz': ('Jazz/Blues', 'Free Jazz', 'avant-garde jazz'),

    ## Smooth jazz
    'smooth jazz': ('Jazz/Blues', 'Smooth Jazz', 'smooth jazz'),

    ## Acid jazz
    'acid jazz': ('Jazz/Blues', 'Acid Jazz', 'acid jazz'),

    ## Soul jazz
    'soul jazz': ('Jazz/Blues', 'Soul Jazz', 'soul jazz'),

    ## General Blues
    'blues': ('Jazz/Blues', 'General Blues', 'blues'),
    'blues music': ('Jazz/Blues', 'General Blues', 'blues music'),

    ## Delta blues
    'delta blues': ('Jazz/Blues', 'Delta Blues', 'delta blues'),

    ## Chicago blues
    'chicago blues': ('Jazz/Blues', 'Chicago Blues', 'chicago blues'),
    'electric blues': ('Jazz/Blues', 'Chicago Blues', 'electric blues'),

    ## Rhythm and blues (classic)
    'rhythm and blues clasico': ('Jazz/Blues', 'Rhythm and Blues (Classic)', 'rhythm and blues clasico'),
    'r&b clasico': ('Jazz/Blues', 'Rhythm and Blues (Classic)', 'r&b clasico'),
    'classic r&b': ('Jazz/Blues', 'Rhythm and Blues (Classic)', 'classic r&b'),

    ## Other blues styles
    'piedmont blues': ('Jazz/Blues', 'Other Blues Styles', 'piedmont blues'),
    'texas blues': ('Jazz/Blues', 'Other Blues Styles', 'texas blues'),
    'memphis blues': ('Jazz/Blues', 'Other Blues Styles', 'memphis blues'),
    'swamp blues': ('Jazz/Blues', 'Other Blues Styles', 'swamp blues'),
    'british blues': ('Jazz/Blues', 'Other Blues Styles', 'british blues'),
    'country blues': ('Jazz/Blues', 'Other Blues Styles', 'country blues'),
}
