"""
Pasifika Pop/Rock
============================================================================
Pasifika pop/rock from Samoa, Tonga, Fiji, and the Pacific diaspora.

Metadata
--------
MACRO       : "Pasifika Pop/Rock"
LEVEL       : "regional"
REGION      : "Oceania"
COUNTRY     : None
DIASPORA    : ["Australia", "New Zealand", "Papua New Guinea", "Fiji", "Samoa"]
LANGUAGE    : ["Samoan", "Tongan", "Fijian", "English"]
ERA         : "1990s–present"

Features
--------
- Maps aliases and spelling variants of "Pasifika Pop/Rock" to the canonical (`Pasifika Pop/Rock`, canonical genre, original variant) tuple.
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
- **Classification**: regional (Oceania) because the scene's influence crosses national borders and diaspora communities.
- **Taxonomy**: the macro string must match `MACRO_GENRES` exactly; spacing, hyphens, and diacritics are significant.
- **Merge**: mappings are merged into `genres.GENRE_MAPPINGS` at package import time and consumed by `genre_detector.detect_genre()`.

Author: Alfonso Droguett
Repository: https://github.com/adroguetth/youtube-music-charts-intelligence
Email: adroguett.consultor@gmail.com
"""

from typing import Dict, Tuple


# =============================================================================
# PASIFIKA POP/ROCK — CANONICAL MAPPING TABLE
# =============================================================================
# Keys are normalized source labels; values are the canonical
# (macro_genre, canonical_genre, original_variant) tuples consumed by `detect_genre()`.

GENRE_MAPPINGS: Dict[str, Tuple[str, str, str]] = {
    ###############################################################################
    # Pasifika Pop/Rock (Pacific Islands: Samoa, Tonga, Fiji, etc.)
    ###############################################################################

    ## Pasifika Pop General (English / Pacific languages)
    'pasifika pop': ('Pasifika Pop/Rock', 'Pasifika Pop', 'pasifika pop'),
    'pacific pop': ('Pasifika Pop/Rock', 'Pacific Pop', 'pacific pop'),
    'pop pasifika': ('Pasifika Pop/Rock', 'Pop Pasifika', 'pop pasifika'),
    'island pop': ('Pasifika Pop/Rock', 'Island Pop', 'island pop'),
    'south pacific pop': ('Pasifika Pop/Rock', 'South Pacific Pop', 'south pacific pop'),

    ## Fiji Pop / Rock
    'fiji pop': ('Pasifika Pop/Rock', 'Fiji Pop / Rock', 'fiji pop'),
    'fijian pop': ('Pasifika Pop/Rock', 'Fiji Pop / Rock', 'fijian pop'),
    'fiji rock': ('Pasifika Pop/Rock', 'Fiji Pop / Rock', 'fiji rock'),
    'fijian rock': ('Pasifika Pop/Rock', 'Fiji Pop / Rock', 'fijian rock'),
    'viti pop': ('Pasifika Pop/Rock', 'Fiji Pop / Rock', 'viti pop'),
    'meke fusion': ('Pasifika Pop/Rock', 'Fiji Pop / Rock', 'meke fusion'),

    ## Samoa Pop / Rock
    'samoan pop': ('Pasifika Pop/Rock', 'Samoa Pop / Rock', 'samoan pop'),
    'samoa pop': ('Pasifika Pop/Rock', 'Samoa Pop / Rock', 'samoa pop'),
    'samoan rock': ('Pasifika Pop/Rock', 'Samoa Pop / Rock', 'samoan rock'),
    'fuego samoa': ('Pasifika Pop/Rock', 'Samoa Pop / Rock', 'fuego samoa'),

    ## Tonga Pop / Rock
    'tongan pop': ('Pasifika Pop/Rock', 'Tonga Pop / Rock', 'tongan pop'),
    'tonga pop': ('Pasifika Pop/Rock', 'Tonga Pop / Rock', 'tonga pop'),
    'tongan rock': ('Pasifika Pop/Rock', 'Tonga Pop / Rock', 'tongan rock'),
    'kailao fusion': ('Pasifika Pop/Rock', 'Tonga Pop / Rock', 'kailao fusion'),

    ## Cook Islands / Tahiti / Niue, etc.
    'cook islands pop': ('Pasifika Pop/Rock', 'Cook Islands / Tahiti / Niue, Etc.', 'cook islands pop'),
    'tahitian pop': ('Pasifika Pop/Rock', 'Cook Islands / Tahiti / Niue, Etc.', 'tahitian pop'),
    'tahitian rock': ('Pasifika Pop/Rock', 'Cook Islands / Tahiti / Niue, Etc.', 'tahitian rock'),
    'niuean pop': ('Pasifika Pop/Rock', 'Cook Islands / Tahiti / Niue, Etc.', 'niuean pop'),
    'niuean rock': ('Pasifika Pop/Rock', 'Cook Islands / Tahiti / Niue, Etc.', 'niuean rock'),

    ## Pasifika Hip Hop / Rap
    'pasifika hip hop': ('Pasifika Pop/Rock', 'Pasifika Hip Hop / Rap', 'pasifika hip hop'),
    'pacific hip hop': ('Pasifika Pop/Rock', 'Pasifika Hip Hop / Rap', 'pacific hip hop'),
    'fiji hip hop': ('Pasifika Pop/Rock', 'Pasifika Hip Hop / Rap', 'fiji hip hop'),
    'samoan hip hop': ('Pasifika Pop/Rock', 'Pasifika Hip Hop / Rap', 'samoan hip hop'),
    'tongan hip hop': ('Pasifika Pop/Rock', 'Pasifika Hip Hop / Rap', 'tongan hip hop'),
    'pacific rap': ('Pasifika Pop/Rock', 'Pasifika Hip Hop / Rap', 'pacific rap'),

    ## Pasifika R&B / Soul
    'pasifika r&b': ('Pasifika Pop/Rock', 'Pasifika R&B / Soul', 'pasifika r&b'),
    'pacific r&b': ('Pasifika Pop/Rock', 'Pasifika R&B / Soul', 'pacific r&b'),
    'pacific soul': ('Pasifika Pop/Rock', 'Pasifika R&B / Soul', 'pacific soul'),

    ## Pacific Reggae / Roots
    'pacific reggae': ('Pasifika Pop/Rock', 'Pacific Reggae / Roots', 'pacific reggae'),
    'island reggae': ('Pasifika Pop/Rock', 'Pacific Reggae / Roots', 'island reggae'),
    'pacific roots': ('Pasifika Pop/Rock', 'Pacific Reggae / Roots', 'pacific roots'),
    'fiji reggae': ('Pasifika Pop/Rock', 'Pacific Reggae / Roots', 'fiji reggae'),
    'samoa reggae': ('Pasifika Pop/Rock', 'Pacific Reggae / Roots', 'samoa reggae'),
    'tonga reggae': ('Pasifika Pop/Rock', 'Pacific Reggae / Roots', 'tonga reggae'),

    ## Pacific Dance / Electronic
    'pacific dance': ('Pasifika Pop/Rock', 'Pacific Dance / Electronic', 'pacific dance'),
    'island house': ('Pasifika Pop/Rock', 'Pacific Dance / Electronic', 'island house'),

    ## In Pacific languages
    'musika fiji': ('Pasifika Pop/Rock', 'In Pacific Languages', 'musika fiji'),
    'pehe fiji': ('Pasifika Pop/Rock', 'In Pacific Languages', 'pehe fiji'),
    'pese samoa': ('Pasifika Pop/Rock', 'In Pacific Languages', 'pese samoa'),
    'hiva tonga': ('Pasifika Pop/Rock', 'In Pacific Languages', 'hiva tonga'),
    'ute cook islands': ('Pasifika Pop/Rock', 'In Pacific Languages', 'ute cook islands'),
    'himene tahiti': ('Pasifika Pop/Rock', 'In Pacific Languages', 'himene tahiti'),
}
