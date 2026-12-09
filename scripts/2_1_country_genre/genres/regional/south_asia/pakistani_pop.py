"""
Pakistani Pop
============================================================================
Pakistani pop, Urdu-language music, and the Lollywood/Coke Studio ecosystem.

Metadata
--------
MACRO       : "Pakistani Pop"
LEVEL       : "regional"
REGION      : "South Asia"
COUNTRY     : "Pakistan"
DIASPORA    : ["India", "Pakistan", "Bangladesh", "Nepal", "Sri Lanka"]
LANGUAGE    : ["Urdu", "Punjabi", "English"]
ERA         : "1970s–present"

Features
--------
- Maps aliases and spelling variants of "Pakistani Pop" to the canonical (`Pakistani Pop`, canonical genre, original variant) tuple.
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
# PAKISTANI POP — CANONICAL MAPPING TABLE
# =============================================================================
# Keys are normalized source labels; values are the canonical
# (macro_genre, canonical_genre, original_variant) tuples consumed by `detect_genre()`.

GENRE_MAPPINGS: Dict[str, Tuple[str, str, str]] = {
    ###############################################################################
    # Pakistani Pop
    ###############################################################################

    ## General Pakistani Pop
    'pakistani pop': ('Pakistani Pop', 'General Pakistani Pop', 'pakistani pop'),
    'pak pop': ('Pakistani Pop', 'General Pakistani Pop', 'pak pop'),
    'pop pakistaní': ('Pakistani Pop', 'General Pakistani Pop', 'pop pakistaní'),
    'música pakistaní': ('Pakistani Pop', 'General Pakistani Pop', 'música pakistaní'),

    ## Lollywood (Pakistani film industry)
    'lollywood': ('Pakistani Pop', 'Lollywood (Pakistani Film Industry)', 'lollywood'),
    'lollywood music': ('Pakistani Pop', 'Lollywood (Pakistani Film Industry)', 'lollywood music'),
    'pakistani film music': ('Pakistani Pop', 'Lollywood (Pakistani Film Industry)', 'pakistani film music'),

    ## Pakistani pop / Desi pop Pakistani
    'pakistani pop music': ('Pakistani Pop', 'Pakistani Pop / Desi Pop Pakistani', 'pakistani pop music'),
    'pakistani mainstream': ('Pakistani Pop', 'Pakistani Pop / Desi Pop Pakistani', 'pakistani mainstream'),

    ## Ghazal (Pakistani)
    'pakistani ghazal': ('Pakistani Pop', 'Ghazal (Pakistani)', 'pakistani ghazal'),
    'urdu ghazal pakistan': ('Pakistani Pop', 'Ghazal (Pakistani)', 'urdu ghazal pakistan'),

    ## Qawwali (Pakistani)
    'pakistani qawwali': ('Pakistani Pop', 'Qawwali (Pakistani)', 'pakistani qawwali'),
    'sufi qawwali pakistan': ('Pakistani Pop', 'Qawwali (Pakistani)', 'sufi qawwali pakistan'),

    ## Sufi rock / Sufi pop (Pakistan)
    'pakistani sufi rock': ('Pakistani Pop', 'Sufi Rock / Sufi Pop (Pakistan)', 'pakistani sufi rock'),
    'sufi rock pakistan': ('Pakistani Pop', 'Sufi Rock / Sufi Pop (Pakistan)', 'sufi rock pakistan'),
    'sufi pop pakistan': ('Pakistani Pop', 'Sufi Rock / Sufi Pop (Pakistan)', 'sufi pop pakistan'),

    ## Pakistani rock
    'pakistani rock': ('Pakistani Pop', 'Pakistani Rock', 'pakistani rock'),
    'pak rock': ('Pakistani Pop', 'Pakistani Rock', 'pak rock'),

    ### Pakistani rock subgenres
    'pakistani alternative rock': ('Pakistani Pop', 'Pakistani Rock', 'pakistani alternative rock'),
    'pakistani indie rock': ('Pakistani Pop', 'Pakistani Rock', 'pakistani indie rock'),
    'pakistani metal': ('Pakistani Pop', 'Pakistani Rock', 'pakistani metal'),
    'pakistani progressive rock': ('Pakistani Pop', 'Pakistani Rock', 'pakistani progressive rock'),

    ## Pakistani hip hop
    'pakistani hip hop': ('Pakistani Pop', 'Pakistani Hip Hop', 'pakistani hip hop'),
    'pakistani rap': ('Pakistani Pop', 'Pakistani Hip Hop', 'pakistani rap'),
    'urdu hip hop': ('Pakistani Pop', 'Pakistani Hip Hop', 'urdu hip hop'),

    ## Pakistani R&B
    'pakistani r&b': ('Pakistani Pop', 'Pakistani R&B', 'pakistani r&b'),

    ## Punjabi pop (Pakistan)
    'pakistani punjabi pop': ('Pakistani Pop', 'Punjabi Pop (Pakistan)', 'pakistani punjabi pop'),
    'punjabi pop pakistan': ('Pakistani Pop', 'Punjabi Pop (Pakistan)', 'punjabi pop pakistan'),

    ## Sindhi Pop (improved)
    'sindhi pop': ('Pakistani Pop', 'Sindhi Pop (Improved)', 'sindhi pop'),
    'sindhi music': ('Pakistani Pop', 'Sindhi Pop (Improved)', 'sindhi music'),
    'sindhi rock': ('Pakistani Pop', 'Sindhi Pop (Improved)', 'sindhi rock'),
    'sindhi fusion': ('Pakistani Pop', 'Sindhi Pop (Improved)', 'sindhi fusion'),
    'sindhi sufí pop': ('Pakistani Pop', 'Sindhi Pop (Improved)', 'sindhi sufí pop'),
    'sindhi rap': ('Pakistani Pop', 'Sindhi Pop (Improved)', 'sindhi rap'),

    ## Pashto Pop (improved)
    'pashto music': ('Pakistani Pop', 'Pashto Pop (Improved)', 'pashto music'),
    'pashto rock': ('Pakistani Pop', 'Pashto Pop (Improved)', 'pashto rock'),
    'pashto fusion': ('Pakistani Pop', 'Pashto Pop (Improved)', 'pashto fusion'),
    'pashto sufí pop': ('Pakistani Pop', 'Pashto Pop (Improved)', 'pashto sufí pop'),
    'pashto rap': ('Pakistani Pop', 'Pashto Pop (Improved)', 'pashto rap'),

    ## Pakistani folk
    'pakistani folk': ('Pakistani Pop', 'Pakistani Folk', 'pakistani folk'),
    'folk pakistaní': ('Pakistani Pop', 'Pakistani Folk', 'folk pakistaní'),

    ## Pakistani electronic
    'pakistani electronic': ('Pakistani Pop', 'Pakistani Electronic', 'pakistani electronic'),

    ## Pakistani fusion
    'pakistani fusion': ('Pakistani Pop', 'Pakistani Fusion', 'pakistani fusion'),

    ## Pakistani indie
    'pakistani indie': ('Pakistani Pop', 'Pakistani Indie', 'pakistani indie'),

    ## Pakistani pop by era
    'pak pop 80s': ('Pakistani Pop', 'Pakistani Pop By Era', 'pak pop 80s'),
    'pak pop 90s': ('Pakistani Pop', 'Pakistani Pop By Era', 'pak pop 90s'),
    'pak pop 2000s': ('Pakistani Pop', 'Pakistani Pop By Era', 'pak pop 2000s'),
    'pak pop 2010s': ('Pakistani Pop', 'Pakistani Pop By Era', 'pak pop 2010s'),
    'pak pop 2020s': ('Pakistani Pop', 'Pakistani Pop By Era', 'pak pop 2020s'),
    'classic pakistani pop': ('Pakistani Pop', 'Pakistani Pop By Era', 'classic pakistani pop'),

    ## Pakistani pop by region
    'karachi pop': ('Pakistani Pop', 'Pakistani Pop By Region', 'karachi pop'),
    'lahore pop': ('Pakistani Pop', 'Pakistani Pop By Region', 'lahore pop'),
    'islamabad pop': ('Pakistani Pop', 'Pakistani Pop By Region', 'islamabad pop'),
    'peshawar pop': ('Pakistani Pop', 'Pakistani Pop By Region', 'peshawar pop'),
}
