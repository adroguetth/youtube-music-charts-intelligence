"""
OPM
============================================================================
Original Pilipino Music: Filipino pop, rock, and ballad traditions.

Metadata
--------
MACRO       : "OPM"
LEVEL       : "regional"
REGION      : "Southeast Asia"
COUNTRY     : "Philippines"
DIASPORA    : ["Thailand", "Vietnam", "Philippines", "Indonesia", "Malaysia",
                "Singapore"]
LANGUAGE    : ["Filipino", "English"]
ERA         : "1970s–present"

Features
--------
- Maps aliases and spelling variants of "OPM" to the canonical (`OPM`, canonical genre, original variant) tuple.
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
# OPM — CANONICAL MAPPING TABLE
# =============================================================================
# Keys are normalized source labels; values are the canonical
# (macro_genre, canonical_genre, original_variant) tuples consumed by `detect_genre()`.

GENRE_MAPPINGS: Dict[str, Tuple[str, str, str]] = {
    ###############################################################################
    # OPM (Original Pilipino Music) / Pilipino rock / Pilipino pop
    ###############################################################################

    ## General OPM
    'opm': ('OPM', 'General OPM', 'opm'),
    'original pilipino music': ('OPM', 'General OPM', 'original pilipino music'),
    'filipino music': ('OPM', 'General OPM', 'filipino music'),
    'música filipina': ('OPM', 'General OPM', 'música filipina'),
    'pinoy music': ('OPM', 'General OPM', 'pinoy music'),

    ## Pinoy pop
    'pinoy pop': ('OPM', 'Pinoy Pop', 'pinoy pop'),
    'p-pop': ('OPM', 'Pinoy Pop', 'p-pop'),
    'ppop': ('OPM', 'Pinoy Pop', 'ppop'),
    'filipino pop': ('OPM', 'Pinoy Pop', 'filipino pop'),
    'pop filipino': ('OPM', 'Pinoy Pop', 'pop filipino'),

    ### Pinoy pop subgenres
    'pinoy pop idol': ('OPM', 'Pinoy Pop', 'pinoy pop idol'),
    'pinoy boy band': ('OPM', 'Pinoy Pop', 'pinoy boy band'),
    'pinoy girl group': ('OPM', 'Pinoy Pop', 'pinoy girl group'),
    'ppop idol': ('OPM', 'Pinoy Pop', 'ppop idol'),
    'ppop group': ('OPM', 'Pinoy Pop', 'ppop group'),

    ## Pinoy rock
    'pinoy rock': ('OPM', 'Pinoy Rock', 'pinoy rock'),
    'filipino rock': ('OPM', 'Pinoy Rock', 'filipino rock'),
    'rock filipino': ('OPM', 'Pinoy Rock', 'rock filipino'),

    ### Pinoy rock subgenres
    'pinoy alternative rock': ('OPM', 'Pinoy Alt Rock', 'pinoy alternative rock'),
    'pinoy indie rock': ('OPM', 'Pinoy Indie', 'pinoy indie rock'),
    'pinoy punk': ('OPM', 'Pinoy Punk', 'pinoy punk'),
    'pinoy metal': ('OPM', 'Pinoy Heavy Metal', 'pinoy metal'),
    'pinoy progressive rock': ('OPM', 'Pinoy Prog Rock', 'pinoy progressive rock'),
    'pinoy classic rock': ('OPM', 'Pinoy Rock', 'pinoy classic rock'),

    ## Pinoy R&B
    'pinoy r&b': ('OPM', 'Pinoy R&B', 'pinoy r&b'),
    'pinoy rnb': ('OPM', 'Pinoy R&B', 'pinoy rnb'),
    'filipino r&b': ('OPM', 'Pinoy R&B', 'filipino r&b'),
    'r&b filipino': ('OPM', 'Pinoy R&B', 'r&b filipino'),

    ## Pinoy hip hop
    'pinoy hip hop': ('OPM', 'Pinoy Hip Hop', 'pinoy hip hop'),
    'pinoy rap': ('OPM', 'Pinoy Hip Hop', 'pinoy rap'),
    'filipino hip hop': ('OPM', 'Pinoy Hip Hop', 'filipino hip hop'),
    'filipino rap': ('OPM', 'Pinoy Hip Hop', 'filipino rap'),
    'rap filipino': ('OPM', 'Pinoy Hip Hop', 'rap filipino'),

    ### Pinoy hip hop subgenres
    'pinoy underground rap': ('OPM', 'Pinoy Hip Hop', 'pinoy underground rap'),
    'pinoy conscious rap': ('OPM', 'Pinoy Hip Hop', 'pinoy conscious rap'),
    'pinoy trap': ('OPM', 'Pinoy Hip Hop', 'pinoy trap'),
    'pinoy old school hip hop': ('OPM', 'Pinoy Old School Hip Hop', 'pinoy old school hip hop'),

    ## Kundiman (traditional ballad)
    'kundiman': ('OPM', 'Kundiman (Traditional Ballad)', 'kundiman'),
    'filipino kundiman': ('OPM', 'Kundiman (Traditional Ballad)', 'filipino kundiman'),
    'traditional kundiman': ('OPM', 'Kundiman (Traditional Ballad)', 'traditional kundiman'),
    'balada filipina': ('OPM', 'Kundiman (Traditional Ballad)', 'balada filipina'),
    'filipino love song': ('OPM', 'Kundiman (Traditional Ballad)', 'filipino love song'),
    'harana': ('OPM', 'Kundiman (Traditional Ballad)', 'harana'),

    ## Manila sound
    'manila sound': ('OPM', 'Manila Sound', 'manila sound'),
    'manila sound music': ('OPM', 'Manila Sound', 'manila sound music'),
    'opm manila sound': ('OPM', 'Manila Sound', 'opm manila sound'),
    'filipino city pop': ('OPM', 'Manila Sound', 'filipino city pop'),
    '70s manila sound': ('OPM', 'Manila Sound', '70s manila sound'),

    ## Pinoy folk
    'pinoy folk': ('OPM', 'Pinoy Folk', 'pinoy folk'),
    'filipino folk': ('OPM', 'Pinoy Folk', 'filipino folk'),
    'folk filipino': ('OPM', 'Pinoy Folk', 'folk filipino'),
    'pinoy folk rock': ('OPM', 'Pinoy Folk', 'pinoy folk rock'),
    'filipino folk music': ('OPM', 'Pinoy Folk', 'filipino folk music'),

    ## Pinoy reggae
    'pinoy reggae': ('OPM', 'Pinoy Reggae', 'pinoy reggae'),
    'filipino reggae': ('OPM', 'Pinoy Reggae', 'filipino reggae'),
    'reggae filipino': ('OPM', 'Pinoy Reggae', 'reggae filipino'),
    'pinoy roots reggae': ('OPM', 'Pinoy Reggae', 'pinoy roots reggae'),
    'pinoy dub': ('OPM', 'Pinoy Reggae', 'pinoy dub'),

    ## Visayan pop (Bisaya)
    'visayan pop': ('OPM', 'Visayan Pop (Bisaya)', 'visayan pop'),
    'bisaya pop': ('OPM', 'Visayan Pop (Bisaya)', 'bisaya pop'),
    'cebuano pop': ('OPM', 'Visayan Pop (Bisaya)', 'cebuano pop'),
    'vispop': ('OPM', 'Visayan Pop (Bisaya)', 'vispop'),
    'bisrock': ('OPM', 'Visayan Pop (Bisaya)', 'bisrock'),
    'visayan music': ('OPM', 'Visayan Pop (Bisaya)', 'visayan music'),
    'cebuano music': ('OPM', 'Visayan Pop (Bisaya)', 'cebuano music'),

    ## Pinoy jazz
    'pinoy jazz': ('OPM', 'Pinoy Jazz', 'pinoy jazz'),
    'filipino jazz': ('OPM', 'Pinoy Jazz', 'filipino jazz'),
    'jazz filipino': ('OPM', 'Pinoy Jazz', 'jazz filipino'),

    ## Pinoy blues
    'pinoy blues': ('OPM', 'Pinoy Blues', 'pinoy blues'),
    'filipino blues': ('OPM', 'Pinoy Blues', 'filipino blues'),

    ## Pinoy bossa nova
    'pinoy bossa nova': ('OPM', 'Pinoy Bossa Nova', 'pinoy bossa nova'),
    'filipino bossa': ('OPM', 'Pinoy Bossa Nova', 'filipino bossa'),

    ## Pinoy electronic
    'pinoy electronic': ('OPM', 'Pinoy Electronic', 'pinoy electronic'),
    'pinoy edm': ('OPM', 'Pinoy Electronic', 'pinoy edm'),
    'filipino electronic': ('OPM', 'Pinoy Electronic', 'filipino electronic'),

    ## Pinoy ballad
    'pinoy ballad': ('OPM', 'Pinoy Ballad', 'pinoy ballad'),
    'filipino ballad': ('OPM', 'Pinoy Ballad', 'filipino ballad'),
    'opm ballad': ('OPM', 'Pinoy Ballad', 'opm ballad'),
    'balada pinoy': ('OPM', 'Pinoy Ballad', 'balada pinoy'),

    ## Pinoy acoustic
    'pinoy acoustic': ('OPM', 'Pinoy Acoustic', 'pinoy acoustic'),
    'acoustic opm': ('OPM', 'Pinoy Acoustic', 'acoustic opm'),
    'filipino acoustic': ('OPM', 'Pinoy Acoustic', 'filipino acoustic'),

    ## OPM by era
    'opm 70s': ('OPM', 'OPM 70s', 'opm 70s'),
    'opm 80s': ('OPM', 'OPM 80s', 'opm 80s'),
    'opm 90s': ('OPM', 'OPM 90s', 'opm 90s'),
    'opm 2000s': ('OPM', 'OPM 2000s', 'opm 2000s'),
    'opm 2010s': ('OPM', 'OPM 2010s', 'opm 2010s'),
    'opm 2020s': ('OPM', 'OPM 2020s', 'opm 2020s'),
    'classic opm': ('OPM', 'Classic OPM', 'classic opm'),
    'opm golden era': ('OPM', 'OPM Golden Era', 'opm golden era'),
    'modern opm': ('OPM', 'Modern OPM', 'modern opm'),

    ## OPM by region
    'tagalog pop': ('OPM', 'Tagalog Pop', 'tagalog pop'),
    'manila pop': ('OPM', 'Manila Pop', 'manila pop'),
    'cebu pop': ('OPM', 'Cebu Pop', 'cebu pop'),
    'davao pop': ('OPM', 'Davao Pop', 'davao pop'),
    'ilocano pop': ('OPM', 'Ilocano Pop', 'ilocano pop'),
    'kapampangan pop': ('OPM', 'Kapampangan Pop', 'kapampangan pop'),
    'bicolano pop': ('OPM', 'Bicolano Pop', 'bicolano pop'),
    'hiligaynon pop': ('OPM', 'Hiligaynon Pop', 'hiligaynon pop'),
    'waray pop': ('OPM', 'Waray Pop', 'waray pop'),

    ## OPM fusion
    'opm fusion': ('OPM', 'OPM Fusion', 'opm fusion'),
    'pinoy fusion': ('OPM', 'OPM Fusion', 'pinoy fusion'),
    'filipino world music': ('OPM', 'OPM Fusion', 'filipino world music'),
    'pinoy ethnic fusion': ('OPM', 'OPM Fusion', 'pinoy ethnic fusion'),

    ## Instrumental OPM
    'opm instrumental': ('OPM', 'Instrumental OPM', 'opm instrumental'),
    'pinoy instrumental': ('OPM', 'Instrumental OPM', 'pinoy instrumental'),
    'filipino instrumental': ('OPM', 'Instrumental OPM', 'filipino instrumental'),

    ## OPM OST
    'opm ost': ('OPM', 'OPM OST', 'opm ost'),
    'filipino drama ost': ('OPM', 'OPM OST', 'filipino drama ost'),
    'pinoy movie soundtrack': ('OPM', 'OPM OST', 'pinoy movie soundtrack'),
    'filipino teleserye ost': ('OPM', 'OPM OST', 'filipino teleserye ost'),

    ## OPM Christmas
    'opm christmas': ('OPM', 'OPM Christmas', 'opm christmas'),
    'pinoy christmas songs': ('OPM', 'OPM Christmas', 'pinoy christmas songs'),
    'filipino pasko': ('OPM', 'OPM Christmas', 'filipino pasko'),
    'christmas opm': ('OPM', 'OPM Christmas', 'christmas opm'),

    ## Classic Original Pinoy Music
    'original pinoy music classic': ('OPM', 'Classic Original Pinoy Music', 'original pinoy music classic'),
    'opm classic': ('OPM', 'Classic Original Pinoy Music', 'opm classic'),
    'pinoy classic': ('OPM', 'Classic Original Pinoy Music', 'pinoy classic'),

    ## Himig (Filipino songs)
    'himig': ('OPM', 'Himig (Filipino Songs)', 'himig'),
    'himig opm': ('OPM', 'Himig (Filipino Songs)', 'himig opm'),
    'filipino melody': ('OPM', 'Himig (Filipino Songs)', 'filipino melody'),
}
