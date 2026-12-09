"""
Māori Pop/Rock
============================================================================
Māori pop/rock from Aotearoa/New Zealand and the diaspora.

Metadata
--------
MACRO       : "Māori Pop/Rock"
LEVEL       : "regional"
REGION      : "Oceania"
COUNTRY     : "New Zealand"
DIASPORA    : ["Australia", "New Zealand", "Papua New Guinea", "Fiji", "Samoa"]
LANGUAGE    : ["Māori", "English"]
ERA         : "1990s–present"

Features
--------
- Maps aliases and spelling variants of "Māori Pop/Rock" to the canonical (`Māori Pop/Rock`, canonical genre, original variant) tuple.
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
# MĀORI POP/ROCK — CANONICAL MAPPING TABLE
# =============================================================================
# Keys are normalized source labels; values are the canonical
# (macro_genre, canonical_genre, original_variant) tuples consumed by `detect_genre()`.

GENRE_MAPPINGS: Dict[str, Tuple[str, str, str]] = {
    ###############################################################################
    # OCEANIA - Regional scenes (Indigenous and Pacific)
    ###############################################################################
    # NOTE: Australia and New Zealand as Western countries have generic pop/rock
    # already covered in the global sections. Here we focus on indigenous
    # and Pacific island scenes with their own identity.

    ###############################################################################
    # Māori Pop/Rock (New Zealand / Aotearoa)
    ###############################################################################

    ## Māori Pop General (English / Māori)
    'maori pop': ('Māori Pop/Rock', 'Māori Pop General (English / Māori)', 'maori pop'),
    'māori pop': ('Māori Pop/Rock', 'Māori Pop General (English / Māori)', 'māori pop'),
    'pop māori': ('Māori Pop/Rock', 'Māori Pop General (English / Māori)', 'pop māori'),
    'aotearoa pop': ('Māori Pop/Rock', 'Māori Pop General (English / Māori)', 'aotearoa pop'),
    'waiata': ('Māori Pop/Rock', 'Māori Pop General (English / Māori)', 'waiata'),
    'waiata pop': ('Māori Pop/Rock', 'Māori Pop General (English / Māori)', 'waiata pop'),
    'waiata r&b': ('Māori Pop/Rock', 'Māori Pop General (English / Māori)', 'waiata r&b'),
    'waiata hip hop': ('Māori Pop/Rock', 'Māori Pop General (English / Māori)', 'waiata hip hop'),

    ## Māori Rock
    'maori rock': ('Māori Pop/Rock', 'Māori Rock', 'maori rock'),
    'māori rock': ('Māori Pop/Rock', 'Māori Rock', 'māori rock'),
    'rock māori': ('Māori Pop/Rock', 'Māori Rock', 'rock māori'),
    'aotearoa rock': ('Māori Pop/Rock', 'Māori Rock', 'aotearoa rock'),

    ### Rock subgenres
    'maori alternative rock': ('Māori Pop/Rock', 'Māori Rock', 'maori alternative rock'),
    'maori indie rock': ('Māori Pop/Rock', 'Māori Rock', 'maori indie rock'),
    'maori metal': ('Māori Pop/Rock', 'Māori Rock', 'maori metal'),

    ## Māori Hip Hop / Rap
    'maori hip hop': ('Māori Pop/Rock', 'Māori Hip Hop / Rap', 'maori hip hop'),
    'maori rap': ('Māori Pop/Rock', 'Māori Hip Hop / Rap', 'maori rap'),
    'aotearoa hip hop': ('Māori Pop/Rock', 'Māori Hip Hop / Rap', 'aotearoa hip hop'),
    'waiata rap': ('Māori Pop/Rock', 'Māori Hip Hop / Rap', 'waiata rap'),

    ## Māori R&B / Soul
    'maori r&b': ('Māori Pop/Rock', 'Māori R&B / Soul', 'maori r&b'),
    'maori soul': ('Māori Pop/Rock', 'Māori R&B / Soul', 'maori soul'),
    'waiata soul': ('Māori Pop/Rock', 'Māori R&B / Soul', 'waiata soul'),

    ## Traditional fusion
    'maori fusion': ('Māori Pop/Rock', 'Maori Fusion', 'maori fusion'),
    'taonga puoro fusion': ('Māori Pop/Rock', 'Taonga Puoro Fusion', 'taonga puoro fusion'),
    'haka fusion': ('Māori Pop/Rock', 'Haka Fusion', 'haka fusion'),
    'kapa haka pop': ('Māori Pop/Rock', 'Kapa Haka Pop', 'kapa haka pop'),

    ## Pacific reggae (NZ version)
    'pacific reggae nz': ('Māori Pop/Rock', 'Pacific Reggae (NZ Version)', 'pacific reggae nz'),
    'new zealand reggae': ('Māori Pop/Rock', 'Pacific Reggae (NZ Version)', 'new zealand reggae'),

    ## By region (Aotearoa)
    'auckland maori pop': ('Māori Pop/Rock', 'By Region (Aotearoa)', 'auckland maori pop'),
    'wellington maori pop': ('Māori Pop/Rock', 'By Region (Aotearoa)', 'wellington maori pop'),
    'rotorua maori pop': ('Māori Pop/Rock', 'By Region (Aotearoa)', 'rotorua maori pop'),
    'gisborne maori pop': ('Māori Pop/Rock', 'By Region (Aotearoa)', 'gisborne maori pop'),

    ## In Māori
    'waiata Māori': ('Māori Pop/Rock', 'waiata Māori', 'waiata Māori'),
    'puoro Māori': ('Māori Pop/Rock', 'puoro Māori', 'puoro Māori'),
    'waiata taketake': ('Māori Pop/Rock', 'In Māori', 'waiata taketake'),
}
