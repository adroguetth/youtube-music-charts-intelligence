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
    'jpop': ('J-Pop/J-Rock', 'J-Pop', 'jpop'),
    'j-pop': ('J-Pop/J-Rock', 'J-Pop', 'j-pop'),
    'j pop': ('J-Pop/J-Rock', 'J-Pop', 'j pop'),
    'japanese pop': ('J-Pop/J-Rock', 'J-Pop', 'japanese pop'),
    'japonés pop': ('J-Pop/J-Rock', 'J-Pop', 'japonés pop'),
    'pop japonés': ('J-Pop/J-Rock', 'J-Pop', 'pop japonés'),

    ## Mainstream J-pop
    'jpop mainstream': ('J-Pop/J-Rock', 'J-Pop', 'jpop mainstream'),
    'mainstream jpop': ('J-Pop/J-Rock', 'J-Pop', 'mainstream jpop'),
    'jpop comercial': ('J-Pop/J-Rock', 'J-Pop', 'jpop comercial'),
    'commercial jpop': ('J-Pop/J-Rock', 'J-Pop', 'commercial jpop'),

    ## City pop (retro)
    'city pop': ('J-Pop/J-Rock', 'City Pop', 'city pop'),
    'japanese city pop': ('J-Pop/J-Rock', 'City Pop', 'japanese city pop'),
    'citypop': ('J-Pop/J-Rock', 'City Pop', 'citypop'),
    'city pop retro': ('J-Pop/J-Rock', 'City Pop', 'city pop retro'),
    '80s city pop': ('J-Pop/J-Rock', 'City Pop', '80s city pop'),
    'city pop japonés': ('J-Pop/J-Rock', 'City Pop', 'city pop japonés'),

    ## Anisong (anime)
    'anisong': ('J-Pop/J-Rock', 'Anisong', 'anisong'),
    'anime song': ('J-Pop/J-Rock', 'Anisong', 'anime song'),
    'anison': ('J-Pop/J-Rock', 'Anisong', 'anison'),
    'jpop anime': ('J-Pop/J-Rock', 'Anisong', 'jpop anime'),
    'anime opening': ('J-Pop/J-Rock', 'Anisong', 'anime opening'),
    'anime ending': ('J-Pop/J-Rock', 'Anisong', 'anime ending'),
    'anime soundtrack jpop': ('J-Pop/J-Rock', 'Anisong', 'anime soundtrack jpop'),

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
    'j-rock alternativo': ('J-Pop/J-Rock', 'J-Alt Rock', 'j-rock alternativo'),
    'japanese alternative rock': ('J-Pop/J-Rock', 'J-Alt Rock', 'japanese alternative rock'),
    'japanese indie rock': ('J-Pop/J-Rock', 'J-Indie', 'japanese indie rock'),
    'japanese punk': ('J-Pop/J-Rock', 'J-Punk', 'japanese punk'),
    'j-punk': ('J-Pop/J-Rock', 'J-Punk', 'j-punk'),
    'japanese metal': ('J-Pop/J-Rock', 'J-Metal', 'japanese metal'),
    'j-metal': ('J-Pop/J-Rock', 'J-Metal', 'j-metal'),

    ## Visual kei (pop side)
    'visual kei': ('J-Pop/J-Rock', 'Visual Kei', 'visual kei'),
    'visual-kei': ('J-Pop/J-Rock', 'Visual Kei', 'visual-kei'),
    'visual kei pop': ('J-Pop/J-Rock', 'Visual Kei Pop', 'visual kei pop'),
    'visual kei rock': ('J-Pop/J-Rock', 'Visual Kei Rock', 'visual kei rock'),
    'v系': ('J-Pop/J-Rock', 'Visual Kei', 'v系'),

    ### Visual kei subgenres
    'angura kei': ('J-Pop/J-Rock', 'Visual Kei (Angura Kei)', 'angura kei'),
    'oshare kei': ('J-Pop/J-Rock', 'Visual Kei (Oshare Kei)', 'oshare kei'),
    'kote kei': ('J-Pop/J-Rock', 'Visual Kei (Kote Kei)', 'kote kei'),
    'nagoya kei': ('J-Pop/J-Rock', 'Visual Kei (Nagoya Kaei)', 'nagoya kei'),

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
    'jpop edm': ('J-Pop/J-Rock', 'J-pop EDM', 'jpop edm'),
    'jpop electronic': ('J-Pop/J-Rock', 'J-Pop Electronic', 'jpop electronic'),
    'japanese electro': ('J-Pop/J-Rock', 'J-Pop Electronic', 'japanese electro'),
    'jpop dance': ('J-Pop/J-Rock', 'J-Pop Dance', 'jpop dance'),

    ## J-pop ballad
    'jpop ballad': ('J-Pop/J-Rock', 'J-Pop Ballad', 'jpop ballad'),
    'japanese ballad': ('J-Pop/J-Rock', 'J-Pop Ballad', 'japanese ballad'),
    'ballad jpop': ('J-Pop/J-Rock', 'J-Pop Ballad', 'ballad jpop'),
    'jpop romántico': ('J-Pop/J-Rock', 'J-Pop Ballad', 'jpop romántico'),

    ## J-pop by era
    'jpop 80s': ('J-Pop/J-Rock', 'J-Pop 80s', 'jpop 80s'),
    'jpop 90s': ('J-Pop/J-Rock', 'J-Pop 90s', 'jpop 90s'),
    'jpop 2000s': ('J-Pop/J-Rock', 'J-Pop 2000s', 'jpop 2000s'),
    'jpop 2010s': ('J-Pop/J-Rock', 'J-Pop 2010s', 'jpop 2010s'),
    'jpop 2020s': ('J-Pop/J-Rock', 'J-Pop 2020s', 'jpop 2020s'),
    'jpop moderno': ('J-Pop/J-Rock', 'J-Pop Moderno', 'jpop moderno'),
    'modern jpop': ('J-Pop/J-Rock', 'Modern J-Pop', 'modern jpop'),
    'classic jpop': ('J-Pop/J-Rock', 'Classic J-Pop', 'classic jpop'),

    ## J-pop idol
    'jpop idol': ('J-Pop/J-Rock', 'J-Pop', 'jpop idol'),
    'japanese idol': ('J-Pop/J-Rock', 'J-Pop', 'japanese idol'),
    'idol jpop': ('J-Pop/J-Rock', 'J-Pop', 'idol jpop'),
    'jpop boy band': ('J-Pop/J-Rock', 'J-Pop', 'jpop boy band'),
    'jpop girl group': ('J-Pop/J-Rock', 'J-Pop', 'jpop girl group'),
    'japanese boy band': ('J-Pop/J-Rock', 'J-Pop', 'japanese boy band'),
    'japanese girl group': ('J-Pop/J-Rock', 'J-Pop', 'japanese girl group'),

    ## J-pop / J-rock fusion
    'jpop fusion': ('J-Pop/J-Rock', 'J-Pop Fusion', 'jpop fusion'),
    'jpop rock': ('J-Pop/J-Rock', 'J-Pop Rock Fusion', 'jpop rock'),
    'jrock pop': ('J-Pop/J-Rock', 'J-Pop Rock Fusion', 'jrock pop'),
    'jpop jazz': ('J-Pop/J-Rock', 'J-Pop Jazz', 'jpop jazz'),
    'jazz jpop': ('J-Pop/J-Rock', 'J-Pop Jazz', 'jazz jpop'),
    'jpop folk': ('J-Pop/J-Rock', 'J-Pop Folk', 'jpop folk'),
    'folk jpop': ('J-Pop/J-Rock', 'J-Pop Folk', 'folk jpop'),

    ## J-OST (Japanese soundtracks)
    'jost': ('J-Pop/J-Rock', 'J-OST', 'jost'),
    'j-ost': ('J-Pop/J-Rock', 'J-OST', 'j-ost'),
    'japanese ost': ('J-Pop/J-Rock', 'J-OST', 'japanese ost'),
    'japanese soundtrack': ('J-Pop/J-Rock', 'J-OST', 'japanese soundtrack'),
    'drama ost japones': ('J-Pop/J-Rock', 'J-OST', 'drama ost japones'),
    'j-drama ost': ('J-Pop/J-Rock', 'J-OST', 'j-drama ost'),

    ## Instrumental J-pop
    'jpop instrumental': ('J-Pop/J-Rock', 'Instrumental J-Pop', 'jpop instrumental'),
    'instrumental jpop': ('J-Pop/J-Rock', 'Instrumental J-Pop', 'instrumental jpop'),

    ## J-pop by region
    'jpop tokyo': ('J-Pop/J-Rock', 'J-Pop Tokyo', 'jpop tokyo'),
    'tokyo jpop': ('J-Pop/J-Rock', 'J-Pop Tokyo', 'tokyo jpop'),
    'jpop osaka': ('J-Pop/J-Rock', 'J-Pop Osaka', 'jpop osaka'),
    'osaka jpop': ('J-Pop/J-Rock', 'J-Pop Osaka', 'osaka jpop'),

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

    ## Enka
    'enka': ('J-Pop/J-Rock', 'Enka', 'enka'),
    'enka japonés': ('J-Pop/J-Rock', 'Enka', 'enka japonés'),
    'enka japones': ('J-Pop/J-Rock', 'Enka', 'enka japones'),
    'enka music': ('J-Pop/J-Rock', 'Enka', 'enka music'),
    '演歌': ('J-Pop/J-Rock', 'Enka', '演歌'),            # japonés (kanji)
    'えんか': ('J-Pop/J-Rock', 'Enka', 'えんか'),          # japonés (hiragana)
    'kayōkyoku': ('J-Pop/J-Rock', 'Enka', 'kayōkyoku'),  # género relacionado
    'kayokyoku': ('J-Pop/J-Rock', 'Enka', 'kayokyoku'),
    'enka clásico': ('J-Pop/J-Rock', 'Enka', 'enka clásico'),
    'enka moderno': ('J-Pop/J-Rock', 'Enka', 'enka moderno'),
}
