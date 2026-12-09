"""
Indonesian Pop/Dangdut
============================================================================
Indonesian pop, dangdut, and the archipelago's regional scenes.

Metadata
--------
MACRO       : "Indonesian Pop/Dangdut"
LEVEL       : "regional"
REGION      : "Southeast Asia"
COUNTRY     : "Indonesia"
DIASPORA    : ["Thailand", "Vietnam", "Philippines", "Indonesia", "Malaysia",
                "Singapore"]
LANGUAGE    : ["Indonesian", "Javanese"]
ERA         : "1960s–present"

Features
--------
- Maps aliases and spelling variants of "Indonesian Pop/Dangdut" to the canonical (`Indonesian Pop/Dangdut`, canonical genre, original variant) tuple.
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
- **Classification**: regional (Southeast Asia) because the scene's influence crosses national borders and diaspora communities.
- **Taxonomy**: the macro string must match `MACRO_GENRES` exactly; spacing, hyphens, and diacritics are significant.
- **Merge**: mappings are merged into `genres.GENRE_MAPPINGS` at package import time and consumed by `genre_detector.detect_genre()`.

Author: Alfonso Droguett
Repository: https://github.com/adroguetth/youtube-music-charts-intelligence
Email: adroguett.consultor@gmail.com
"""

from typing import Dict, Tuple


# =============================================================================
# INDONESIAN POP/DANGDUT — CANONICAL MAPPING TABLE
# =============================================================================
# Keys are normalized source labels; values are the canonical
# (macro_genre, canonical_genre, original_variant) tuples consumed by `detect_genre()`.

GENRE_MAPPINGS: Dict[str, Tuple[str, str, str]] = {
    ###############################################################################
    # Indonesian Pop / Dangdut
    ###############################################################################

    ## General Indonesian Pop
    'indonesian pop': ('Indonesian Pop/Dangdut', 'General Indonesian Pop', 'indonesian pop'),
    'indo-pop': ('Indonesian Pop/Dangdut', 'General Indonesian Pop', 'indo-pop'),
    'indopop': ('Indonesian Pop/Dangdut', 'General Indonesian Pop', 'indopop'),
    'pop indonesia': ('Indonesian Pop/Dangdut', 'General Indonesian Pop', 'pop indonesia'),
    'musik indonesia': ('Indonesian Pop/Dangdut', 'General Indonesian Pop', 'musik indonesia'),

    ## Modern Indo-Pop
    'indo pop moderno': ('Indonesian Pop/Dangdut', 'Modern Indo-Pop', 'indo pop moderno'),
    'modern indonesian pop': ('Indonesian Pop/Dangdut', 'Modern Indo-Pop', 'modern indonesian pop'),
    'contemporary indo pop': ('Indonesian Pop/Dangdut', 'Modern Indo-Pop', 'contemporary indo pop'),
    'indonesian mainstream pop': ('Indonesian Pop/Dangdut', 'Modern Indo-Pop', 'indonesian mainstream pop'),

    ## Indonesian rock
    'indonesian rock': ('Indonesian Pop/Dangdut', 'Indonesian Rock', 'indonesian rock'),
    'indo-rock': ('Indonesian Pop/Dangdut', 'Indonesian Rock', 'indo-rock'),
    'rock indonesia': ('Indonesian Pop/Dangdut', 'Indonesian Rock', 'rock indonesia'),

    ### Indonesian rock subgenres
    'indonesian alternative rock': ('Indonesian Pop/Dangdut', 'Indonesian Rock', 'indonesian alternative rock'),
    'indonesian indie rock': ('Indonesian Pop/Dangdut', 'Indonesian Rock', 'indonesian indie rock'),
    'indonesian punk': ('Indonesian Pop/Dangdut', 'Indonesian Rock', 'indonesian punk'),
    'indonesian metal': ('Indonesian Pop/Dangdut', 'Indonesian Rock', 'indonesian metal'),
    'jakarta rock': ('Indonesian Pop/Dangdut', 'Indonesian Rock', 'jakarta rock'),

    ## Indonesian R&B
    'indonesian r&b': ('Indonesian Pop/Dangdut', 'Indonesian R&B', 'indonesian r&b'),
    'indo r&b': ('Indonesian Pop/Dangdut', 'Indonesian R&B', 'indo r&b'),
    'r&b indonesia': ('Indonesian Pop/Dangdut', 'Indonesian R&B', 'r&b indonesia'),

    ## Indonesian hip hop
    'indonesian hip hop': ('Indonesian Pop/Dangdut', 'Indonesian Hip Hop', 'indonesian hip hop'),
    'indo rap': ('Indonesian Pop/Dangdut', 'Indonesian Hip Hop', 'indo rap'),
    'indonesian rap': ('Indonesian Pop/Dangdut', 'Indonesian Hip Hop', 'indonesian rap'),

    ## Indonesian folk / Traditional
    'indonesian folk': ('Indonesian Pop/Dangdut', 'Indonesian Folk / Traditional', 'indonesian folk'),
    'folk indonesia': ('Indonesian Pop/Dangdut', 'Indonesian Folk / Traditional', 'folk indonesia'),
    'musik tradisional': ('Indonesian Pop/Dangdut', 'Indonesian Folk / Traditional', 'musik tradisional'),
    'gamelan pop': ('Indonesian Pop/Dangdut', 'Indonesian Folk / Traditional', 'gamelan pop'),

    ## Indonesian electronic
    'indonesian electronic': ('Indonesian Pop/Dangdut', 'Indonesian Electronic', 'indonesian electronic'),
    'indo edm': ('Indonesian Pop/Dangdut', 'Indonesian Electronic', 'indo edm'),

    ###############################################################################
    ### Dangdut (Subcategory within Indonesian Pop/Dangdut)
    ###############################################################################

    ## General Dangdut
    'dangdut': ('Indonesian Pop/Dangdut', 'General Dangdut', 'dangdut'),
    'dangdut music': ('Indonesian Pop/Dangdut', 'General Dangdut', 'dangdut music'),
    'musik dangdut': ('Indonesian Pop/Dangdut', 'General Dangdut', 'musik dangdut'),

    ## Classic Dangdut
    'dangdut clásico': ('Indonesian Pop/Dangdut', 'Classic Dangdut', 'dangdut clásico'),
    'classic dangdut': ('Indonesian Pop/Dangdut', 'Classic Dangdut', 'classic dangdut'),
    'dangdut klasik': ('Indonesian Pop/Dangdut', 'Classic Dangdut', 'dangdut klasik'),
    'dangdut tradicional': ('Indonesian Pop/Dangdut', 'Classic Dangdut', 'dangdut tradicional'),
    'traditional dangdut': ('Indonesian Pop/Dangdut', 'Classic Dangdut', 'traditional dangdut'),
    'dangdut 80s': ('Indonesian Pop/Dangdut', 'Classic Dangdut', 'dangdut 80s'),
    'dangdut 90s': ('Indonesian Pop/Dangdut', 'Classic Dangdut', 'dangdut 90s'),

    ## Dangdut koplo
    'dangdut koplo': ('Indonesian Pop/Dangdut', 'Dangdut Koplo', 'dangdut koplo'),
    'koplo': ('Indonesian Pop/Dangdut', 'Dangdut Koplo', 'koplo'),
    'dangdut koplo modern': ('Indonesian Pop/Dangdut', 'Dangdut Koplo', 'dangdut koplo modern'),
    'koplo dangdut': ('Indonesian Pop/Dangdut', 'Dangdut Koplo', 'koplo dangdut'),
    'dangdut jawa timur': ('Indonesian Pop/Dangdut', 'Dangdut Koplo', 'dangdut jawa timur'),

    ## Modern Dangdut
    'dangdut moderno': ('Indonesian Pop/Dangdut', 'Modern Dangdut', 'dangdut moderno'),
    'modern dangdut': ('Indonesian Pop/Dangdut', 'Modern Dangdut', 'modern dangdut'),
    'contemporary dangdut': ('Indonesian Pop/Dangdut', 'Modern Dangdut', 'contemporary dangdut'),
    'dangdut masa kini': ('Indonesian Pop/Dangdut', 'Modern Dangdut', 'dangdut masa kini'),

    ## Dangdut house
    'dangdut house': ('Indonesian Pop/Dangdut', 'Dangdut House', 'dangdut house'),
    'house dangdut': ('Indonesian Pop/Dangdut', 'Dangdut House', 'house dangdut'),
    'dangdut house music': ('Indonesian Pop/Dangdut', 'Dangdut House', 'dangdut house music'),

    ## Dangdut remix
    'dangdut remix': ('Indonesian Pop/Dangdut', 'Dangdut Remix', 'dangdut remix'),
    'remix dangdut': ('Indonesian Pop/Dangdut', 'Dangdut Remix', 'remix dangdut'),
    'dangdut remix dj': ('Indonesian Pop/Dangdut', 'Dangdut Remix', 'dangdut remix dj'),

    ## Electro dangdut
    'dangdut elektro': ('Indonesian Pop/Dangdut', 'Electro Dangdut', 'dangdut elektro'),
    'dangdut electro': ('Indonesian Pop/Dangdut', 'Electro Dangdut', 'dangdut electro'),
    'electro dangdut': ('Indonesian Pop/Dangdut', 'Electro Dangdut', 'electro dangdut'),
    'dangdut electronic': ('Indonesian Pop/Dangdut', 'Electro Dangdut', 'dangdut electronic'),

    ## Campursari (Javanese fusion)
    'campursari': ('Indonesian Pop/Dangdut', 'Campursari (Javanese Fusion)', 'campursari'),
    'campur sari': ('Indonesian Pop/Dangdut', 'Campursari (Javanese Fusion)', 'campur sari'),
    'dangdut campursari': ('Indonesian Pop/Dangdut', 'Campursari (Javanese Fusion)', 'dangdut campursari'),
    'javanese fusion': ('Indonesian Pop/Dangdut', 'Campursari (Javanese Fusion)', 'javanese fusion'),
    'musik jawa': ('Indonesian Pop/Dangdut', 'Campursari (Javanese Fusion)', 'musik jawa'),

    ## Modern Qasidah
    'qasidah': ('Indonesian Pop/Dangdut', 'Modern Qasidah', 'qasidah'),
    'qasidah modern': ('Indonesian Pop/Dangdut', 'Modern Qasidah', 'qasidah modern'),
    'kasidah': ('Indonesian Pop/Dangdut', 'Modern Qasidah', 'kasidah'),
    'dangdut qasidah': ('Indonesian Pop/Dangdut', 'Modern Qasidah', 'dangdut qasidah'),
    'islamic dangdut': ('Indonesian Pop/Dangdut', 'Modern Qasidah', 'islamic dangdut'),

    ## Dangdut by region
    'dangdut jakarta': ('Indonesian Pop/Dangdut', 'Dangdut By Region', 'dangdut jakarta'),
    'jakarta dangdut': ('Indonesian Pop/Dangdut', 'Dangdut By Region', 'jakarta dangdut'),
    'dangdut jawa': ('Indonesian Pop/Dangdut', 'Dangdut By Region', 'dangdut jawa'),
    'javanese dangdut': ('Indonesian Pop/Dangdut', 'Dangdut By Region', 'javanese dangdut'),
    'dangdut sumatra': ('Indonesian Pop/Dangdut', 'Dangdut By Region', 'dangdut sumatra'),
    'dangdut sunda': ('Indonesian Pop/Dangdut', 'Dangdut By Region', 'dangdut sunda'),
    'sundanese dangdut': ('Indonesian Pop/Dangdut', 'Dangdut By Region', 'sundanese dangdut'),
    'dangdut bali': ('Indonesian Pop/Dangdut', 'Dangdut By Region', 'dangdut bali'),

    ## Dangdut fusion
    'dangdut fusion': ('Indonesian Pop/Dangdut', 'Dangdut Fusion', 'dangdut fusion'),
    'dangdut pop': ('Indonesian Pop/Dangdut', 'Dangdut Fusion', 'dangdut pop'),
    'pop dangdut': ('Indonesian Pop/Dangdut', 'Dangdut Fusion', 'pop dangdut'),
    'dangdut rock': ('Indonesian Pop/Dangdut', 'Dangdut Fusion', 'dangdut rock'),
    'rock dangdut': ('Indonesian Pop/Dangdut', 'Dangdut Fusion', 'rock dangdut'),
    'dangdut reggae': ('Indonesian Pop/Dangdut', 'Dangdut Fusion', 'dangdut reggae'),

    ## Dangdutan (dance style)
    'dangdutan': ('Indonesian Pop/Dangdut', 'Dangdutan (Dance Style)', 'dangdutan'),
    'dangdut dance': ('Indonesian Pop/Dangdut', 'Dangdutan (Dance Style)', 'dangdut dance'),
    'dangdut party': ('Indonesian Pop/Dangdut', 'Dangdutan (Dance Style)', 'dangdut party'),

    ## Modern koplo
    'koplo modern': ('Indonesian Pop/Dangdut', 'Modern Koplo', 'koplo modern'),
    'modern koplo': ('Indonesian Pop/Dangdut', 'Modern Koplo', 'modern koplo'),
    'koplo remix': ('Indonesian Pop/Dangdut', 'Modern Koplo', 'koplo remix'),

    ## Indo-Pop by era
    'indopop 80s': ('Indonesian Pop/Dangdut', 'Indo-Pop By Era', 'indopop 80s'),
    'indopop 90s': ('Indonesian Pop/Dangdut', 'Indo-Pop By Era', 'indopop 90s'),
    'indopop 2000s': ('Indonesian Pop/Dangdut', 'Indo-Pop By Era', 'indopop 2000s'),
    'indopop 2010s': ('Indonesian Pop/Dangdut', 'Indo-Pop By Era', 'indopop 2010s'),
    'indopop 2020s': ('Indonesian Pop/Dangdut', 'Indo-Pop By Era', 'indopop 2020s'),
    'classic indopop': ('Indonesian Pop/Dangdut', 'Indo-Pop By Era', 'classic indopop'),
    'modern indopop': ('Indonesian Pop/Dangdut', 'Indo-Pop By Era', 'modern indopop'),

    ## Indo-Pop by region
    'jakarta pop': ('Indonesian Pop/Dangdut', 'Indo-Pop By Region', 'jakarta pop'),
    'bandung pop': ('Indonesian Pop/Dangdut', 'Indo-Pop By Region', 'bandung pop'),
    'surabaya pop': ('Indonesian Pop/Dangdut', 'Indo-Pop By Region', 'surabaya pop'),
    'bali pop': ('Indonesian Pop/Dangdut', 'Indo-Pop By Region', 'bali pop'),
    'yogyakarta pop': ('Indonesian Pop/Dangdut', 'Indo-Pop By Region', 'yogyakarta pop'),

    ## Indonesian OST
    'indonesian ost': ('Indonesian Pop/Dangdut', 'Indonesian OST', 'indonesian ost'),
    'sinetron ost': ('Indonesian Pop/Dangdut', 'Indonesian OST', 'sinetron ost'),
    'indonesian drama ost': ('Indonesian Pop/Dangdut', 'Indonesian OST', 'indonesian drama ost'),
    'indonesian movie soundtrack': ('Indonesian Pop/Dangdut', 'Indonesian OST', 'indonesian movie soundtrack'),

    ## Indonesian indie
    'indonesian indie': ('Indonesian Pop/Dangdut', 'Indonesian Indie', 'indonesian indie'),
    'indo indie': ('Indonesian Pop/Dangdut', 'Indonesian Indie', 'indo indie'),
    'indie indonesia': ('Indonesian Pop/Dangdut', 'Indonesian Indie', 'indie indonesia'),

    ## Indonesian acoustic
    'indonesian acoustic': ('Indonesian Pop/Dangdut', 'Indonesian Acoustic', 'indonesian acoustic'),
    'akustik indonesia': ('Indonesian Pop/Dangdut', 'Indonesian Acoustic', 'akustik indonesia'),
}
