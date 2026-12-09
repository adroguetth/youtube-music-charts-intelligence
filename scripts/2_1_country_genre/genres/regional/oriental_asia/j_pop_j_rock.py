"""
J-Pop/J-Rock
============================================================================
Japanese pop, rock, city pop, anime songs, and the domestic idol industry.

Metadata
--------
MACRO       : "J-Pop/J-Rock"
LEVEL       : "regional"
REGION      : "Oriental Asia"
COUNTRY     : "Japan"
DIASPORA    : ["South Korea", "Japan", "China", "Taiwan", "Hong Kong"]
LANGUAGE    : ["Japanese", "English"]
ERA         : "1970s–present"

Features
--------
- Maps aliases and spelling variants of "J-Pop/J-Rock" to the canonical (`J-Pop/J-Rock`, canonical genre, original variant) tuple.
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
# J-POP/J-ROCK — CANONICAL MAPPING TABLE
# =============================================================================
# Keys are normalized source labels; values are the canonical
# (macro_genre, canonical_genre, original_variant) tuples consumed by `detect_genre()`.

GENRE_MAPPINGS: Dict[str, Tuple[str, str, str]] = {
    ###############################################################################
    # J-Pop/J-Rock (Japan)
    ###############################################################################

    ## General J-Pop
    'jpop': ('J-Pop/J-Rock', 'General J-Pop', 'jpop'),
    'j-pop': ('J-Pop/J-Rock', 'General J-Pop', 'j-pop'),
    'j pop': ('J-Pop/J-Rock', 'General J-Pop', 'j pop'),
    'japanese pop': ('J-Pop/J-Rock', 'General J-Pop', 'japanese pop'),
    'japonés pop': ('J-Pop/J-Rock', 'General J-Pop', 'japonés pop'),
    'pop japonés': ('J-Pop/J-Rock', 'General J-Pop', 'pop japonés'),

    ## Mainstream J-pop
    'jpop mainstream': ('J-Pop/J-Rock', 'Mainstream J-Pop', 'jpop mainstream'),
    'mainstream jpop': ('J-Pop/J-Rock', 'Mainstream J-Pop', 'mainstream jpop'),
    'jpop comercial': ('J-Pop/J-Rock', 'Mainstream J-Pop', 'jpop comercial'),
    'commercial jpop': ('J-Pop/J-Rock', 'Mainstream J-Pop', 'commercial jpop'),

    ## City pop (retro)
    'city pop': ('J-Pop/J-Rock', 'City Pop (Retro)', 'city pop'),
    'japanese city pop': ('J-Pop/J-Rock', 'City Pop (Retro)', 'japanese city pop'),
    'citypop': ('J-Pop/J-Rock', 'City Pop (Retro)', 'citypop'),
    'city pop retro': ('J-Pop/J-Rock', 'City Pop (Retro)', 'city pop retro'),
    '80s city pop': ('J-Pop/J-Rock', 'City Pop (Retro)', '80s city pop'),
    'city pop japonés': ('J-Pop/J-Rock', 'City Pop (Retro)', 'city pop japonés'),

    ## Anisong (anime)
    'anisong': ('J-Pop/J-Rock', 'Anisong (Anime)', 'anisong'),
    'anime song': ('J-Pop/J-Rock', 'Anisong (Anime)', 'anime song'),
    'anison': ('J-Pop/J-Rock', 'Anisong (Anime)', 'anison'),
    'jpop anime': ('J-Pop/J-Rock', 'Anisong (Anime)', 'jpop anime'),
    'anime opening': ('J-Pop/J-Rock', 'Anisong (Anime)', 'anime opening'),
    'anime ending': ('J-Pop/J-Rock', 'Anisong (Anime)', 'anime ending'),
    'anime soundtrack jpop': ('J-Pop/J-Rock', 'Anisong (Anime)', 'anime soundtrack jpop'),

    ## Shibuya-kei
    'shibuya kei': ('J-Pop/J-Rock', 'Shibuya-Kei', 'shibuya kei'),
    'shibuya-kei': ('J-Pop/J-Rock', 'Shibuya-Kei', 'shibuya-kei'),
    'shibuyakei': ('J-Pop/J-Rock', 'Shibuya-Kei', 'shibuyakei'),
    'shibuya pop': ('J-Pop/J-Rock', 'Shibuya-Kei', 'shibuya pop'),

    ## Akishibu-kei
    'akishibu kei': ('J-Pop/J-Rock', 'Akishibu-Kei', 'akishibu kei'),
    'akishibu-kei': ('J-Pop/J-Rock', 'Akishibu-Kei', 'akishibu-kei'),
    'akishibukei': ('J-Pop/J-Rock', 'Akishibu-Kei', 'akishibukei'),

    ## J-rock
    'jrock': ('J-Pop/J-Rock', 'J-Rock', 'jrock'),
    'j-rock': ('J-Pop/J-Rock', 'J-Rock', 'j-rock'),
    'j rock': ('J-Pop/J-Rock', 'J-Rock', 'j rock'),
    'japanese rock': ('J-Pop/J-Rock', 'J-Rock', 'japanese rock'),
    'rock japonés': ('J-Pop/J-Rock', 'J-Rock', 'rock japonés'),

    ### J-rock subgenres
    'j-rock alternativo': ('J-Pop/J-Rock', 'J-Rock', 'j-rock alternativo'),
    'japanese alternative rock': ('J-Pop/J-Rock', 'J-Rock', 'japanese alternative rock'),
    'japanese indie rock': ('J-Pop/J-Rock', 'J-Rock', 'japanese indie rock'),
    'japanese punk': ('J-Pop/J-Rock', 'J-Rock', 'japanese punk'),
    'j-punk': ('J-Pop/J-Rock', 'J-Rock', 'j-punk'),
    'japanese metal': ('J-Pop/J-Rock', 'J-Rock', 'japanese metal'),
    'j-metal': ('J-Pop/J-Rock', 'J-Rock', 'j-metal'),

    ## Visual kei (pop side)
    'visual kei': ('J-Pop/J-Rock', 'Visual Kei (Pop Side)', 'visual kei'),
    'visual-kei': ('J-Pop/J-Rock', 'Visual Kei (Pop Side)', 'visual-kei'),
    'visual kei pop': ('J-Pop/J-Rock', 'Visual Kei (Pop Side)', 'visual kei pop'),
    'visual kei rock': ('J-Pop/J-Rock', 'Visual Kei (Pop Side)', 'visual kei rock'),
    'v系': ('J-Pop/J-Rock', 'Visual Kei (Pop Side)', 'v系'),

    ### Visual kei subgenres
    'angura kei': ('J-Pop/J-Rock', 'Visual Kei (Pop Side)', 'angura kei'),
    'oshare kei': ('J-Pop/J-Rock', 'Visual Kei (Pop Side)', 'oshare kei'),
    'kote kei': ('J-Pop/J-Rock', 'Visual Kei (Pop Side)', 'kote kei'),
    'nagoya kei': ('J-Pop/J-Rock', 'Visual Kei (Pop Side)', 'nagoya kei'),

    ## J-rap / J-hip hop
    'jrap': ('J-Pop/J-Rock', 'J-Rap / J-Hip Hop', 'jrap'),
    'j-rap': ('J-Pop/J-Rock', 'J-Rap / J-Hip Hop', 'j-rap'),
    'jhiphop': ('J-Pop/J-Rock', 'J-Rap / J-Hip Hop', 'jhiphop'),
    'j-hiphop': ('J-Pop/J-Rock', 'J-Rap / J-Hip Hop', 'j-hiphop'),
    'japanese hip hop': ('J-Pop/J-Rock', 'J-Rap / J-Hip Hop', 'japanese hip hop'),
    'japanese rap': ('J-Pop/J-Rock', 'J-Rap / J-Hip Hop', 'japanese rap'),
    'rap japonés': ('J-Pop/J-Rock', 'J-Rap / J-Hip Hop', 'rap japonés'),

    ## Japanese R&B
    'jrnb': ('J-Pop/J-Rock', 'Japanese R&B', 'jrnb'),
    'j-rnb': ('J-Pop/J-Rock', 'Japanese R&B', 'j-rnb'),
    'japanese r&b': ('J-Pop/J-Rock', 'Japanese R&B', 'japanese r&b'),
    'japanese rnb': ('J-Pop/J-Rock', 'Japanese R&B', 'japanese rnb'),
    'r&b japonés': ('J-Pop/J-Rock', 'Japanese R&B', 'r&b japonés'),

    ## Japanese ambient pop
    'japanese ambient pop': ('J-Pop/J-Rock', 'Japanese Ambient Pop', 'japanese ambient pop'),
    'ambient jpop': ('J-Pop/J-Rock', 'Japanese Ambient Pop', 'ambient jpop'),
    'japanese ambient': ('J-Pop/J-Rock', 'Japanese Ambient Pop', 'japanese ambient'),
    'ambient pop japones': ('J-Pop/J-Rock', 'Japanese Ambient Pop', 'ambient pop japones'),

    ## Electronic J-pop / EDM
    'jpop edm': ('J-Pop/J-Rock', 'Electronic J-Pop / EDM', 'jpop edm'),
    'jpop electronic': ('J-Pop/J-Rock', 'Electronic J-Pop / EDM', 'jpop electronic'),
    'japanese electro': ('J-Pop/J-Rock', 'Electronic J-Pop / EDM', 'japanese electro'),
    'jpop dance': ('J-Pop/J-Rock', 'Electronic J-Pop / EDM', 'jpop dance'),

    ## J-pop ballad
    'jpop ballad': ('J-Pop/J-Rock', 'J-Pop Ballad', 'jpop ballad'),
    'japanese ballad': ('J-Pop/J-Rock', 'J-Pop Ballad', 'japanese ballad'),
    'ballad jpop': ('J-Pop/J-Rock', 'J-Pop Ballad', 'ballad jpop'),
    'jpop romántico': ('J-Pop/J-Rock', 'J-Pop Ballad', 'jpop romántico'),

    ## J-pop by era
    'jpop 80s': ('J-Pop/J-Rock', 'J-Pop By Era', 'jpop 80s'),
    'jpop 90s': ('J-Pop/J-Rock', 'J-Pop By Era', 'jpop 90s'),
    'jpop 2000s': ('J-Pop/J-Rock', 'J-Pop By Era', 'jpop 2000s'),
    'jpop 2010s': ('J-Pop/J-Rock', 'J-Pop By Era', 'jpop 2010s'),
    'jpop 2020s': ('J-Pop/J-Rock', 'J-Pop By Era', 'jpop 2020s'),
    'jpop moderno': ('J-Pop/J-Rock', 'J-Pop By Era', 'jpop moderno'),
    'modern jpop': ('J-Pop/J-Rock', 'J-Pop By Era', 'modern jpop'),
    'classic jpop': ('J-Pop/J-Rock', 'J-Pop By Era', 'classic jpop'),

    ## J-pop idol
    'jpop idol': ('J-Pop/J-Rock', 'J-Pop Idol', 'jpop idol'),
    'japanese idol': ('J-Pop/J-Rock', 'J-Pop Idol', 'japanese idol'),
    'idol jpop': ('J-Pop/J-Rock', 'J-Pop Idol', 'idol jpop'),
    'jpop boy band': ('J-Pop/J-Rock', 'J-Pop Idol', 'jpop boy band'),
    'jpop girl group': ('J-Pop/J-Rock', 'J-Pop Idol', 'jpop girl group'),
    'japanese boy band': ('J-Pop/J-Rock', 'J-Pop Idol', 'japanese boy band'),
    'japanese girl group': ('J-Pop/J-Rock', 'J-Pop Idol', 'japanese girl group'),

    ## J-pop / J-rock fusion
    'jpop fusion': ('J-Pop/J-Rock', 'J-Pop / J-Rock Fusion', 'jpop fusion'),
    'jpop rock': ('J-Pop/J-Rock', 'J-Pop / J-Rock Fusion', 'jpop rock'),
    'jrock pop': ('J-Pop/J-Rock', 'J-Pop / J-Rock Fusion', 'jrock pop'),
    'jpop jazz': ('J-Pop/J-Rock', 'J-Pop / J-Rock Fusion', 'jpop jazz'),
    'jazz jpop': ('J-Pop/J-Rock', 'J-Pop / J-Rock Fusion', 'jazz jpop'),
    'jpop folk': ('J-Pop/J-Rock', 'J-Pop / J-Rock Fusion', 'jpop folk'),
    'folk jpop': ('J-Pop/J-Rock', 'J-Pop / J-Rock Fusion', 'folk jpop'),

    ## J-OST (Japanese soundtracks)
    'jost': ('J-Pop/J-Rock', 'J-OST (Japanese Soundtracks)', 'jost'),
    'j-ost': ('J-Pop/J-Rock', 'J-OST (Japanese Soundtracks)', 'j-ost'),
    'japanese ost': ('J-Pop/J-Rock', 'J-OST (Japanese Soundtracks)', 'japanese ost'),
    'japanese soundtrack': ('J-Pop/J-Rock', 'J-OST (Japanese Soundtracks)', 'japanese soundtrack'),
    'drama ost japones': ('J-Pop/J-Rock', 'J-OST (Japanese Soundtracks)', 'drama ost japones'),
    'j-drama ost': ('J-Pop/J-Rock', 'J-OST (Japanese Soundtracks)', 'j-drama ost'),

    ## Instrumental J-pop
    'jpop instrumental': ('J-Pop/J-Rock', 'Instrumental J-Pop', 'jpop instrumental'),
    'instrumental jpop': ('J-Pop/J-Rock', 'Instrumental J-Pop', 'instrumental jpop'),

    ## J-pop by region
    'jpop tokyo': ('J-Pop/J-Rock', 'J-Pop By Region', 'jpop tokyo'),
    'tokyo jpop': ('J-Pop/J-Rock', 'J-Pop By Region', 'tokyo jpop'),
    'jpop osaka': ('J-Pop/J-Rock', 'J-Pop By Region', 'jpop osaka'),
    'osaka jpop': ('J-Pop/J-Rock', 'J-Pop By Region', 'osaka jpop'),

    ## Showa pop
    'showa pop': ('J-Pop/J-Rock', 'Showa Pop', 'showa pop'),
    'showa kayo': ('J-Pop/J-Rock', 'Showa Pop', 'showa kayo'),
    'kayokyoku': ('J-Pop/J-Rock', 'Showa Pop', 'kayokyoku'),

    ## Group sounds
    'group sounds': ('J-Pop/J-Rock', 'Group Sounds', 'group sounds'),
    'gs jpop': ('J-Pop/J-Rock', 'Group Sounds', 'gs jpop'),
    'japanese group sounds': ('J-Pop/J-Rock', 'Group Sounds', 'japanese group sounds'),

    ## Experimental J-pop
    'jpop experimental': ('J-Pop/J-Rock', 'Experimental J-Pop', 'jpop experimental'),
    'experimental jpop': ('J-Pop/J-Rock', 'Experimental J-Pop', 'experimental jpop'),
    'avant jpop': ('J-Pop/J-Rock', 'Experimental J-Pop', 'avant jpop'),
}
