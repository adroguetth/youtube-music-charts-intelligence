"""
K-Pop/K-Rock
============================================================================
South Korean idol pop, Korean rock, and the broader Hallyu music industry.

Metadata
--------
MACRO       : "K-Pop/K-Rock"
LEVEL       : "regional"
REGION      : "Oriental Asia"
COUNTRY     : "South Korea"
DIASPORA    : ["South Korea", "Japan", "China", "Taiwan", "Hong Kong"]
LANGUAGE    : ["Korean", "English"]
ERA         : "1990s–present"

Features
--------
- Maps aliases and spelling variants of "K-Pop/K-Rock" to the canonical (`K-Pop/K-Rock`, canonical genre, original variant) tuple.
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
- **Classification**: regional (Oriental Asia) because the scene's influence crosses national borders and diaspora communities.
- **Taxonomy**: the macro string must match `MACRO_GENRES` exactly; spacing, hyphens, and diacritics are significant.
- **Merge**: mappings are merged into `genres.GENRE_MAPPINGS` at package import time and consumed by `genre_detector.detect_genre()`.

Author: Alfonso Droguett
Repository: https://github.com/adroguetth/youtube-music-charts-intelligence
Email: adroguett.consultor@gmail.com
"""

from typing import Dict, Tuple


# =============================================================================
# K-POP/K-ROCK — CANONICAL MAPPING TABLE
# =============================================================================
# Keys are normalized source labels; values are the canonical
# (macro_genre, canonical_genre, original_variant) tuples consumed by `detect_genre()`.

GENRE_MAPPINGS: Dict[str, Tuple[str, str, str]] = {
    ###############################################################################
    # ASIA - Regional scenes
    ###############################################################################

    ###############################################################################
    # K-Pop/K-Rock (Korea)
    ###############################################################################

    ## General K-Pop
    'kpop': ('K-Pop/K-Rock', 'K-Pop', 'kpop'),
    'k-pop': ('K-Pop/K-Rock', 'K-Pop', 'k-pop'),
    'k pop': ('K-Pop/K-Rock', 'K-Pop', 'k pop'),
    'korean pop': ('K-Pop/K-Rock', 'K-Pop', 'korean pop'),
    'corean pop': ('K-Pop/K-Rock', 'K-Pop', 'corean pop'),
    'música kpop': ('K-Pop/K-Rock', 'K-Pop', 'música kpop'),

    ## K-pop idol (groups)
    'kpop idol': ('K-Pop/K-Rock', 'K-Pop', 'kpop idol'),
    'k-pop idol': ('K-Pop/K-Rock', 'K-Pop', 'k-pop idol'),
    'idol group': ('K-Pop/K-Rock', 'K-Pop', 'idol group'),
    'kpop group': ('K-Pop/K-Rock', 'K-Pop', 'kpop group'),
    'kpop boy group': ('K-Pop/K-Rock', 'K-Pop', 'kpop boy group'),
    'kpop girl group': ('K-Pop/K-Rock', 'K-Pop', 'kpop girl group'),
    'boy band kpop': ('K-Pop/K-Rock', 'K-Pop', 'boy band kpop'),
    'girl group kpop': ('K-Pop/K-Rock', 'K-Pop', 'girl group kpop'),

    ## K-pop soloist
    'kpop solo': ('K-Pop/K-Rock', 'K-Pop Soloist', 'kpop solo'),
    'k-pop solo': ('K-Pop/K-Rock', 'K-Pop Soloist', 'k-pop solo'),
    'solo kpop': ('K-Pop/K-Rock', 'K-Pop Soloist', 'solo kpop'),
    'kpop soloist': ('K-Pop/K-Rock', 'K-Pop Soloist', 'kpop soloist'),

    ## Idol group (sub-units)
    'subunit': ('K-Pop/K-Rock', 'K-Pop', 'subunit'),
    'kpop subunit': ('K-Pop/K-Rock', 'K-Pop', 'kpop subunit'),
    'subunidad kpop': ('K-Pop/K-Rock', 'K-Pop', 'subunidad kpop'),
    'idol subunit': ('K-Pop/K-Rock', 'K-Pop', 'idol subunit'),

    ## K-rap / K-hip hop
    'khiphop': ('K-Pop/K-Rock', 'K-Rap / K-Hip Hop', 'khiphop'),
    'k-hiphop': ('K-Pop/K-Rock', 'K-Rap / K-Hip Hop', 'k-hiphop'),
    'khip hop': ('K-Pop/K-Rock', 'K-Rap / K-Hip Hop', 'khip hop'),
    'k-rap': ('K-Pop/K-Rock', 'K-Rap / K-Hip Hop', 'k-rap'),
    'korean hip hop': ('K-Pop/K-Rock', 'K-Rap / K-Hip Hop', 'korean hip hop'),
    'corean rap': ('K-Pop/K-Rock', 'K-Rap / K-Hip Hop', 'corean rap'),
    'korean rap': ('K-Pop/K-Rock', 'K-Rap / K-Hip Hop', 'korean rap'),

    ## K-R&B
    'krnb': ('K-Pop/K-Rock', 'K-R&B', 'krnb'),
    'k-rnb': ('K-Pop/K-Rock', 'K-R&B', 'k-rnb'),
    'k rnb': ('K-Pop/K-Rock', 'K-R&B', 'k rnb'),
    'korean rnb': ('K-Pop/K-Rock', 'K-R&B', 'korean rnb'),
    'korean r&b': ('K-Pop/K-Rock', 'K-R&B', 'korean r&b'),
    'corean r&b': ('K-Pop/K-Rock', 'K-R&B', 'corean r&b'),

    ## Korean ballad
    'korean ballad': ('K-Pop/K-Rock', 'Korean Ballad', 'korean ballad'),
    'k-ballad': ('K-Pop/K-Rock', 'Korean Ballad', 'k-ballad'),
    'kballad': ('K-Pop/K-Rock', 'Korean Ballad', 'kballad'),
    'corean ballad': ('K-Pop/K-Rock', 'Korean Ballad', 'corean ballad'),
    'balada coreana': ('K-Pop/K-Rock', 'Korean Ballad', 'balada coreana'),

    ## Korean rock (K-rock)
    'krock': ('K-Pop/K-Rock', 'K-Rock', 'krock'),
    'k-rock': ('K-Pop/K-Rock', 'K-Rock', 'k-rock'),
    'korean rock': ('K-Pop/K-Rock', 'K-Rock', 'korean rock'),
    'corean rock': ('K-Pop/K-Rock', 'K-Rock', 'corean rock'),
    'rock coreano': ('K-Pop/K-Rock', 'K-Rock', 'rock coreano'),
    'korean indie rock': ('K-Pop/K-Rock', 'K-Indie Rock', 'korean indie rock'),

    ### K-rock subgenres
    'korean metal': ('K-Pop/K-Rock', 'K-Heavy Metal', 'korean metal'),
    'k-metal': ('K-Pop/K-Rock', 'K-Heavy Metal', 'k-metal'),
    'korean punk': ('K-Pop/K-Rock', 'K-Punk', 'korean punk'),
    'k-punk': ('K-Pop/K-Rock', 'K-Punk', 'k-punk'),
    'korean alternative': ('K-Pop/K-Rock', 'K-Alt Rock', 'korean alternative'),

    ## Korean indie
    'kindie': ('K-Pop/K-Rock', 'Korean Indie', 'kindie'),
    'k-indie': ('K-Pop/K-Rock', 'Korean Indie', 'k-indie'),
    'korean indie': ('K-Pop/K-Rock', 'Korean Indie', 'korean indie'),
    'indie coreano': ('K-Pop/K-Rock', 'Korean Indie', 'indie coreano'),

    ## Korean trot
    'ktrot': ('K-Pop/K-Rock', 'Korean Trot', 'ktrot'),
    'k-trot': ('K-Pop/K-Rock', 'Korean Trot', 'k-trot'),
    'korean trot': ('K-Pop/K-Rock', 'Korean Trot', 'korean trot'),
    'trot coreano': ('K-Pop/K-Rock', 'Korean Trot', 'trot coreano'),
    'ppongjjak': ('K-Pop/K-Rock', 'Korean Trot', 'ppongjjak'),

    ## Experimental K-pop
    'kpop experimental': ('K-Pop/K-Rock', 'Experimental K-Pop', 'kpop experimental'),
    'experimental kpop': ('K-Pop/K-Rock', 'Experimental K-Pop', 'experimental kpop'),
    'kpop avantgarde': ('K-Pop/K-Rock', 'Experimental K-Pop', 'kpop avantgarde'),

    ## K-pop fusion
    'kpop fusion': ('K-Pop/K-Rock', 'K-Pop Fusion', 'kpop fusion'),
    'kpop edm': ('K-Pop/K-Rock', 'K-Pop EDM', 'kpop edm'),
    'kpop electronic': ('K-Pop/K-Rock', 'K-Pop Electronic', 'kpop electronic'),
    'kpop jazz': ('K-Pop/K-Rock', 'K-Pop Jazz', 'kpop jazz'),
    'kpop latin': ('K-Pop/K-Rock', 'K-Pop Latin', 'kpop latin'),

    ## K-pop generations
    '1st gen kpop': ('K-Pop/K-Rock', 'K-Pop 1st Gen', '1st gen kpop'),
    '2nd gen kpop': ('K-Pop/K-Rock', 'K-Pop 2nd Gen', '2nd gen kpop'),
    '3rd gen kpop': ('K-Pop/K-Rock', 'K-Pop 3rd Gen', '3rd gen kpop'),
    '4th gen kpop': ('K-Pop/K-Rock', 'K-Pop 4th Gen', '4th gen kpop'),
    '5th gen kpop': ('K-Pop/K-Rock', 'K-Pop 5th Gen', '5th gen kpop'),

    ## K-pop by concept
    'kpop dark': ('K-Pop/K-Rock', 'K-Pop Dark', 'kpop dark'),
    'kpop cute': ('K-Pop/K-Rock', 'K-Pop Cute', 'kpop cute'),
    'kpop sexy': ('K-Pop/K-Rock', 'K-Pop Sexy', 'kpop sexy'),
    'kpop girl crush': ('K-Pop/K-Rock', 'K-Pop Girl Crush', 'kpop girl crush'),
    'kpop teen crush': ('K-Pop/K-Rock', 'K-Pop Teen Crush', 'kpop teen crush'),
    'kpop concept': ('K-Pop/K-Rock', 'K-Pop Concept', 'kpop concept'),

    ## K-pop by sound
    'kpop noise music': ('K-Pop/K-Rock', 'K-Pop Noise Music', 'kpop noise music'),
    'kpop orchestral': ('K-Pop/K-Rock', 'K-Pop Orchestral', 'kpop orchestral'),
    'kpop orchestrada': ('K-Pop/K-Rock', 'K-Pop Orchestral', 'kpop orchestrada'),
    'kpop rock': ('K-Pop/K-Rock', 'K-Pop Rock', 'kpop rock'),
    'kpop pop rock': ('K-Pop/K-Rock', 'K-Pop Pop Rock', 'kpop pop rock'),

    ## K-OST (Korean soundtracks)
    'kost': ('K-Pop/K-Rock', 'K-OST', 'kost'),
    'k-ost': ('K-Pop/K-Rock', 'K-OST', 'k-ost'),
    'korean ost': ('K-Pop/K-Rock', 'K-OST', 'korean ost'),
    'korean soundtrack': ('K-Pop/K-Rock', 'K-OST', 'korean soundtrack'),
    'drama ost': ('K-Pop/K-Rock', 'K-OST', 'drama ost'),
    'k-drama ost': ('K-Pop/K-Rock', 'K-OST', 'k-drama ost'),

    ## Acoustic K-pop / Ballad
    'kpop acoustic': ('K-Pop/K-Rock', 'Acoustic K-Pop / Ballad', 'kpop acoustic'),
    'acoustic kpop': ('K-Pop/K-Rock', 'Acoustic K-Pop / Ballad', 'acoustic kpop'),
    'kpop ballad': ('K-Pop/K-Rock', 'Acoustic K-Pop / Ballad', 'kpop ballad'),
    'ballad kpop': ('K-Pop/K-Rock', 'Acoustic K-Pop / Ballad', 'ballad kpop'),

    ## K-pop dance
    'kpop dance': ('K-Pop/K-Rock', 'K-Pop Dance', 'kpop dance'),
    'dance kpop': ('K-Pop/K-Rock', 'K-Pop Dance', 'dance kpop'),
    'kpop choreo': ('K-Pop/K-Rock', 'K-Pop Dance', 'kpop choreo'),

    ## Korean city pop
    'korean city pop': ('K-Pop/K-Rock', 'Korean City Pop', 'korean city pop'),
    'k-city pop': ('K-Pop/K-Rock', 'Korean City Pop', 'k-city pop'),
    'city pop coreano': ('K-Pop/K-Rock', 'Korean City Pop', 'city pop coreano'),

    ## Retro / synth K-pop
    'kpop retro': ('K-Pop/K-Rock', 'Retro K-Pop', 'kpop retro'),
    'kpop synthwave': ('K-Pop/K-Rock', 'Synth K-Pop', 'kpop synthwave'),
    'kpop 80s': ('K-Pop/K-Rock', '80s K-Pop', 'kpop 80s'),
    'kpop 90s': ('K-Pop/K-Rock', '90s K-Pop', 'kpop 90s'),

    ## K-pop by region (South Korea)
    'kpop seoul': ('K-Pop/K-Rock', 'K-Pop Seoul', 'kpop seoul'),
    'kpop busan': ('K-Pop/K-Rock', 'K-Pop Busan', 'kpop busan'),
    'kpop daegu': ('K-Pop/K-Rock', 'K-Pop Daegu', 'kpop daegu'),

    ## K-pop companies (styles)
    'kpop sm': ('K-Pop/K-Rock', 'K-Pop SM Entertainment', 'kpop sm'),
    'sm entertainment style': ('K-Pop/K-Rock', 'K-Pop SM Entertainment', 'sm entertainment style'),
    'kpop yg': ('K-Pop/K-Rock', 'K-Pop YG', 'kpop yg'),
    'yg style': ('K-Pop/K-Rock', 'K-Pop YG', 'yg style'),
    'kpop jyp': ('K-Pop/K-Rock', 'K-Pop JYP', 'kpop jyp'),
    'jyp style': ('K-Pop/K-Rock', 'K-Pop JYP', 'jyp style'),
    'kpop hybe': ('K-Pop/K-Rock', 'K-Pop HYBE', 'kpop hybe'),
    'hybe style': ('K-Pop/K-Rock', 'K-Pop HYBE', 'hybe style'),
}
