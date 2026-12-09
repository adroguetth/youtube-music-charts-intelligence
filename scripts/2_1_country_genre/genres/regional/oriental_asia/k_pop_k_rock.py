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
    'kpop': ('K-Pop/K-Rock', 'General K-Pop', 'kpop'),
    'k-pop': ('K-Pop/K-Rock', 'General K-Pop', 'k-pop'),
    'k pop': ('K-Pop/K-Rock', 'General K-Pop', 'k pop'),
    'korean pop': ('K-Pop/K-Rock', 'General K-Pop', 'korean pop'),
    'corean pop': ('K-Pop/K-Rock', 'General K-Pop', 'corean pop'),
    'música kpop': ('K-Pop/K-Rock', 'General K-Pop', 'música kpop'),

    ## K-pop idol (groups)
    'kpop idol': ('K-Pop/K-Rock', 'K-Pop Idol (Groups)', 'kpop idol'),
    'k-pop idol': ('K-Pop/K-Rock', 'K-Pop Idol (Groups)', 'k-pop idol'),
    'idol group': ('K-Pop/K-Rock', 'K-Pop Idol (Groups)', 'idol group'),
    'kpop group': ('K-Pop/K-Rock', 'K-Pop Idol (Groups)', 'kpop group'),
    'kpop boy group': ('K-Pop/K-Rock', 'K-Pop Idol (Groups)', 'kpop boy group'),
    'kpop girl group': ('K-Pop/K-Rock', 'K-Pop Idol (Groups)', 'kpop girl group'),
    'boy band kpop': ('K-Pop/K-Rock', 'K-Pop Idol (Groups)', 'boy band kpop'),
    'girl group kpop': ('K-Pop/K-Rock', 'K-Pop Idol (Groups)', 'girl group kpop'),

    ## K-pop soloist
    'kpop solo': ('K-Pop/K-Rock', 'K-Pop Soloist', 'kpop solo'),
    'k-pop solo': ('K-Pop/K-Rock', 'K-Pop Soloist', 'k-pop solo'),
    'solo kpop': ('K-Pop/K-Rock', 'K-Pop Soloist', 'solo kpop'),
    'kpop soloist': ('K-Pop/K-Rock', 'K-Pop Soloist', 'kpop soloist'),

    ## Idol group (sub-units)
    'subunit': ('K-Pop/K-Rock', 'Idol Group (Sub-Units)', 'subunit'),
    'kpop subunit': ('K-Pop/K-Rock', 'Idol Group (Sub-Units)', 'kpop subunit'),
    'subunidad kpop': ('K-Pop/K-Rock', 'Idol Group (Sub-Units)', 'subunidad kpop'),
    'idol subunit': ('K-Pop/K-Rock', 'Idol Group (Sub-Units)', 'idol subunit'),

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
    'krock': ('K-Pop/K-Rock', 'Korean Rock (K-Rock)', 'krock'),
    'k-rock': ('K-Pop/K-Rock', 'Korean Rock (K-Rock)', 'k-rock'),
    'korean rock': ('K-Pop/K-Rock', 'Korean Rock (K-Rock)', 'korean rock'),
    'corean rock': ('K-Pop/K-Rock', 'Korean Rock (K-Rock)', 'corean rock'),
    'rock coreano': ('K-Pop/K-Rock', 'Korean Rock (K-Rock)', 'rock coreano'),
    'korean indie rock': ('K-Pop/K-Rock', 'Korean Rock (K-Rock)', 'korean indie rock'),

    ### K-rock subgenres
    'korean metal': ('K-Pop/K-Rock', 'Korean Rock (K-Rock)', 'korean metal'),
    'k-metal': ('K-Pop/K-Rock', 'Korean Rock (K-Rock)', 'k-metal'),
    'korean punk': ('K-Pop/K-Rock', 'Korean Rock (K-Rock)', 'korean punk'),
    'k-punk': ('K-Pop/K-Rock', 'Korean Rock (K-Rock)', 'k-punk'),
    'korean alternative': ('K-Pop/K-Rock', 'Korean Rock (K-Rock)', 'korean alternative'),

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
    'kpop edm': ('K-Pop/K-Rock', 'K-Pop Fusion', 'kpop edm'),
    'kpop electronic': ('K-Pop/K-Rock', 'K-Pop Fusion', 'kpop electronic'),
    'kpop jazz': ('K-Pop/K-Rock', 'K-Pop Fusion', 'kpop jazz'),
    'kpop latin': ('K-Pop/K-Rock', 'K-Pop Fusion', 'kpop latin'),

    ## K-pop generations
    '1st gen kpop': ('K-Pop/K-Rock', 'K-Pop Generations', '1st gen kpop'),
    '2nd gen kpop': ('K-Pop/K-Rock', 'K-Pop Generations', '2nd gen kpop'),
    '3rd gen kpop': ('K-Pop/K-Rock', 'K-Pop Generations', '3rd gen kpop'),
    '4th gen kpop': ('K-Pop/K-Rock', 'K-Pop Generations', '4th gen kpop'),
    '5th gen kpop': ('K-Pop/K-Rock', 'K-Pop Generations', '5th gen kpop'),

    ## K-pop by concept
    'kpop dark': ('K-Pop/K-Rock', 'K-Pop By Concept', 'kpop dark'),
    'kpop cute': ('K-Pop/K-Rock', 'K-Pop By Concept', 'kpop cute'),
    'kpop sexy': ('K-Pop/K-Rock', 'K-Pop By Concept', 'kpop sexy'),
    'kpop girl crush': ('K-Pop/K-Rock', 'K-Pop By Concept', 'kpop girl crush'),
    'kpop teen crush': ('K-Pop/K-Rock', 'K-Pop By Concept', 'kpop teen crush'),
    'kpop concept': ('K-Pop/K-Rock', 'K-Pop By Concept', 'kpop concept'),

    ## K-pop by sound
    'kpop noise music': ('K-Pop/K-Rock', 'K-Pop By Sound', 'kpop noise music'),
    'kpop orchestral': ('K-Pop/K-Rock', 'K-Pop By Sound', 'kpop orchestral'),
    'kpop orchestrada': ('K-Pop/K-Rock', 'K-Pop By Sound', 'kpop orchestrada'),
    'kpop rock': ('K-Pop/K-Rock', 'K-Pop By Sound', 'kpop rock'),
    'kpop pop rock': ('K-Pop/K-Rock', 'K-Pop By Sound', 'kpop pop rock'),

    ## K-OST (Korean soundtracks)
    'kost': ('K-Pop/K-Rock', 'K-OST (Korean Soundtracks)', 'kost'),
    'k-ost': ('K-Pop/K-Rock', 'K-OST (Korean Soundtracks)', 'k-ost'),
    'korean ost': ('K-Pop/K-Rock', 'K-OST (Korean Soundtracks)', 'korean ost'),
    'korean soundtrack': ('K-Pop/K-Rock', 'K-OST (Korean Soundtracks)', 'korean soundtrack'),
    'drama ost': ('K-Pop/K-Rock', 'K-OST (Korean Soundtracks)', 'drama ost'),
    'k-drama ost': ('K-Pop/K-Rock', 'K-OST (Korean Soundtracks)', 'k-drama ost'),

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
    'kpop retro': ('K-Pop/K-Rock', 'Retro / Synth K-Pop', 'kpop retro'),
    'kpop synthwave': ('K-Pop/K-Rock', 'Retro / Synth K-Pop', 'kpop synthwave'),
    'kpop 80s': ('K-Pop/K-Rock', 'Retro / Synth K-Pop', 'kpop 80s'),
    'kpop 90s': ('K-Pop/K-Rock', 'Retro / Synth K-Pop', 'kpop 90s'),

    ## K-pop by region (South Korea)
    'kpop seoul': ('K-Pop/K-Rock', 'K-Pop By Region (South Korea)', 'kpop seoul'),
    'kpop busan': ('K-Pop/K-Rock', 'K-Pop By Region (South Korea)', 'kpop busan'),
    'kpop daegu': ('K-Pop/K-Rock', 'K-Pop By Region (South Korea)', 'kpop daegu'),

    ## K-pop companies (styles)
    'kpop sm': ('K-Pop/K-Rock', 'K-Pop Companies (Styles)', 'kpop sm'),
    'sm entertainment style': ('K-Pop/K-Rock', 'K-Pop Companies (Styles)', 'sm entertainment style'),
    'kpop yg': ('K-Pop/K-Rock', 'K-Pop Companies (Styles)', 'kpop yg'),
    'yg style': ('K-Pop/K-Rock', 'K-Pop Companies (Styles)', 'yg style'),
    'kpop jyp': ('K-Pop/K-Rock', 'K-Pop Companies (Styles)', 'kpop jyp'),
    'jyp style': ('K-Pop/K-Rock', 'K-Pop Companies (Styles)', 'jyp style'),
    'kpop hybe': ('K-Pop/K-Rock', 'K-Pop Companies (Styles)', 'kpop hybe'),
    'hybe style': ('K-Pop/K-Rock', 'K-Pop Companies (Styles)', 'hybe style'),
}
