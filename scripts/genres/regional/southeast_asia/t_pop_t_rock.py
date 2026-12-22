"""
T-Pop/T-Rock
============================================================================
Thai pop, rock, luk thung, mor lam, and the domestic entertainment industry.

Metadata
--------
MACRO       : "T-Pop/T-Rock"
LEVEL       : "regional"
REGION      : "Southeast Asia"
COUNTRY     : "Thailand"
DIASPORA    : ["Thailand", "Vietnam", "Philippines", "Indonesia", "Malaysia",
                "Singapore"]
LANGUAGE    : ["Thai", "English"]
ERA         : "1970s–present"

Features
--------
- Maps aliases and spelling variants of "T-Pop/T-Rock" to the canonical (`T-Pop/T-Rock`, canonical genre, original variant) tuple.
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
# T-POP/T-ROCK — CANONICAL MAPPING TABLE
# =============================================================================
# Keys are normalized source labels; values are the canonical
# (macro_genre, canonical_genre, original_variant) tuples consumed by `detect_genre()`.

GENRE_MAPPINGS: Dict[str, Tuple[str, str, str]] = {
    ###############################################################################
    # T-Pop/T-Rock (Thailand)
    ###############################################################################

    ## General T-Pop
    't pop': ('T-Pop/T-Rock', 'General T-Pop', 't pop'),
    't-pop': ('T-Pop/T-Rock', 'General T-Pop', 't-pop'),
    'tpop': ('T-Pop/T-Rock', 'General T-Pop', 'tpop'),
    'thai pop': ('T-Pop/T-Rock', 'General T-Pop', 'thai pop'),
    'pop tailandés': ('T-Pop/T-Rock', 'General T-Pop', 'pop tailandés'),
    'música tailandesa': ('T-Pop/T-Rock', 'General T-Pop', 'música tailandesa'),

    ## Modern T-pop
    'tpop moderno': ('T-Pop/T-Rock', 'Modern T-Pop', 'tpop moderno'),
    'modern tpop': ('T-Pop/T-Rock', 'Modern T-Pop', 'modern tpop'),
    'contemporary thai pop': ('T-Pop/T-Rock', 'Modern T-Pop', 'contemporary thai pop'),
    'thai pop moderno': ('T-Pop/T-Rock', 'Modern T-Pop', 'thai pop moderno'),
    'tpop contemporáneo': ('T-Pop/T-Rock', 'Modern T-Pop', 'tpop contemporáneo'),

    ## Luk thung (Thai rural music)
    'luk thung': ('T-Pop/T-Rock', 'Luk Thung (Thai Rural Music)', 'luk thung'),
    'lukthung': ('T-Pop/T-Rock', 'Luk Thung (Thai Rural Music)', 'lukthung'),
    'luk thung tradicional': ('T-Pop/T-Rock', 'Luk Thung (Thai Rural Music)', 'luk thung tradicional'),

    ## Mor lam (northeastern music)
    'laos music': ('T-Pop/T-Rock', 'Mor Lam (Northeastern Music)', 'laos music'),
    'mor lam isan': ('T-Pop/T-Rock', 'Mor Lam (Northeastern Music)', 'mor lam isan'),
    'noreste tailandés': ('T-Pop/T-Rock', 'Mor Lam (Northeastern Music)', 'noreste tailandés'),

    ## Thai rock
    'thai rock': ('T-Pop/T-Rock', 'Thai Rock', 'thai rock'),
    'rock tailandés': ('T-Pop/T-Rock', 'Thai Rock', 'rock tailandés'),

    ### Thai rock subgenres
    'thai alternative rock': ('T-Pop/T-Rock', 'Thai Alt Rock', 'thai alternative rock'),
    'thai indie rock': ('T-Pop/T-Rock', 'Thai Indie', 'thai indie rock'),
    'thai punk': ('T-Pop/T-Rock', 'Thai Punk', 'thai punk'),
    'thai metal': ('T-Pop/T-Rock', 'Thai Heavy Metal', 'thai metal'),
    'thai progressive rock': ('T-Pop/T-Rock', 'Thai Prog Rock', 'thai progressive rock'),

    ## Thai rap
    'thai rap': ('T-Pop/T-Rock', 'Thai Rap', 'thai rap'),
    'thai hip hop': ('T-Pop/T-Rock', 'Thai Rap', 'thai hip hop'),
    't-hiphop': ('T-Pop/T-Rock', 'Thai Rap', 't-hiphop'),
    'rap tailandés': ('T-Pop/T-Rock', 'Thai Rap', 'rap tailandés'),

    ## Thai R&B
    'thai r&b': ('T-Pop/T-Rock', 'Thai R&B', 'thai r&b'),
    'thai rnb': ('T-Pop/T-Rock', 'Thai R&B', 'thai rnb'),
    'r&b tailandés': ('T-Pop/T-Rock', 'Thai R&B', 'r&b tailandés'),

    ## Thai country
    'thai country': ('T-Pop/T-Rock', 'Thai Country', 'thai country'),
    'country tailandés': ('T-Pop/T-Rock', 'Thai Country', 'country tailandés'),
    'phleng luk thung': ('T-Pop/T-Rock', 'Thai Country', 'phleng luk thung'),
    'luk thung moderno': ('T-Pop/T-Rock', 'Thai Country', 'luk thung moderno'),

    ## T-pop idol
    'tpop idol': ('T-Pop/T-Rock', 'T-Pop Idol', 'tpop idol'),
    'thai idol': ('T-Pop/T-Rock', 'T-Pop Idol', 'thai idol'),
    't-idol': ('T-Pop/T-Rock', 'T-Pop Idol', 't-idol'),
    'thai boy band': ('T-Pop/T-Rock', 'T-Pop Idol', 'thai boy band'),
    'thai girl group': ('T-Pop/T-Rock', 'T-Pop Idol', 'thai girl group'),

    ## Thai fusion
    'thai fusion': ('T-Pop/T-Rock', 'Thai Fusion', 'thai fusion'),
    'tpop fusion': ('T-Pop/T-Rock', 'Thai Fusion', 'tpop fusion'),
    'luk thung pop': ('T-Pop/T-Rock', 'Thai Fusion', 'luk thung pop'),
    'thai electro pop': ('T-Pop/T-Rock', 'Thai Fusion', 'thai electro pop'),

    ## Thai indie
    'thai indie': ('T-Pop/T-Rock', 'Thai Indie', 'thai indie'),
    'indie tailandés': ('T-Pop/T-Rock', 'Thai Indie', 'indie tailandés'),
    'thai independent': ('T-Pop/T-Rock', 'Thai Indie', 'thai independent'),

    ## Thai ballad
    'thai ballad': ('T-Pop/T-Rock', 'Thai Ballad', 'thai ballad'),
    't-ballad': ('T-Pop/T-Rock', 'Thai Ballad', 't-ballad'),
    'balada tailandesa': ('T-Pop/T-Rock', 'Thai Ballad', 'balada tailandesa'),

    ## Thai OST
    'thai ost': ('T-Pop/T-Rock', 'Thai OST', 'thai ost'),
    'thai drama ost': ('T-Pop/T-Rock', 'Thai OST', 'thai drama ost'),
    'thai lakorn ost': ('T-Pop/T-Rock', 'Thai OST', 'thai lakorn ost'),
    'thai movie soundtrack': ('T-Pop/T-Rock', 'Thai OST', 'thai movie soundtrack'),

    ## Thai pop by era
    'tpop 80s': ('T-Pop/T-Rock', 'T-Pop 80s', 'tpop 80s'),
    'tpop 90s': ('T-Pop/T-Rock', 'T-Pop 90s', 'tpop 90s'),
    'tpop 2000s': ('T-Pop/T-Rock', 'T-Pop 2000s', 'tpop 2000s'),
    'tpop 2010s': ('T-Pop/T-Rock', 'T-Pop 2010s', 'tpop 2010s'),
    'tpop 2020s': ('T-Pop/T-Rock', 'T-Pop 2020s', 'tpop 2020s'),
    'thai pop clasico': ('T-Pop/T-Rock', 'Thai Pop Clasico', 'thai pop clasico'),
    'classic thai pop': ('T-Pop/T-Rock', 'Classic Thai Pop', 'classic thai pop'),

    ## Thai pop by region
    'bangkok pop': ('T-Pop/T-Rock', 'Bangkok Pop', 'bangkok pop'),
    'chiang mai pop': ('T-Pop/T-Rock', 'Chiang Mai Pop', 'chiang mai pop'),
    'phuket pop': ('T-Pop/T-Rock', 'Phuket Pop', 'phuket pop'),
    'isan pop': ('T-Pop/T-Rock', 'Isan Pop', 'isan pop'),

    ## Thai traditional fusion
    'thai traditional pop': ('T-Pop/T-Rock', 'Thai Traditional Fusion', 'thai traditional pop'),
    'traditional thai music fusion': ('T-Pop/T-Rock', 'Thai Traditional Fusion', 'traditional thai music fusion'),
    'thai classical fusion': ('T-Pop/T-Rock', 'Thai Traditional Fusion', 'thai classical fusion'),

    ## Thai electronic
    'thai electronic': ('T-Pop/T-Rock', 'Thai Electronic', 'thai electronic'),
    'thai edm': ('T-Pop/T-Rock', 'Thai Electronic', 'thai edm'),
    't-edm': ('T-Pop/T-Rock', 'Thai Electronic', 't-edm'),

    ## Thai pop instrumental
    'thai pop instrumental': ('T-Pop/T-Rock', 'Thai Pop Instrumental', 'thai pop instrumental'),
    'instrumental thai pop': ('T-Pop/T-Rock', 'Thai Pop Instrumental', 'instrumental thai pop'),

    ## Thai jazz pop
    'thai jazz pop': ('T-Pop/T-Rock', 'Thai Jazz Pop', 'thai jazz pop'),
    'jazz thai pop': ('T-Pop/T-Rock', 'Thai Jazz Pop', 'jazz thai pop'),

    ## String combo (classic Thai pop)
    'string combo': ('T-Pop/T-Rock', 'String Combo (Classic Thai Pop)', 'string combo'),
    'thai string': ('T-Pop/T-Rock', 'String Combo (Classic Thai Pop)', 'thai string'),
    'string pop thai': ('T-Pop/T-Rock', 'String Combo (Classic Thai Pop)', 'string pop thai'),
}
