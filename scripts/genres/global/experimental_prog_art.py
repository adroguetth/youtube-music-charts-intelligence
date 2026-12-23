"""
Experimental/Prog/Art
============================================================================
Western umbrella macro for experimental music, progressive rock/pop, art rock/pop, and avant-garde scenes (prog, art, krautrock, RIO, Zeuhl, Math,  etc.).

Metadata
--------
MACRO       : "Experimental/Prog/Art"
LEVEL       : "global"
REGION      : "Global"
COUNTRY     : None
DIASPORA    : ["Global"]
LANGUAGE    : ["English", "Spanish", "Portuguese", "French"]
ERA         : "1970s–present"

Features
--------
- Maps aliases and spelling variants of "Experimental/Prog/Art" to the canonical (`Experimental/Prog/Art`, canonical genre, original variant) tuple.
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
- **Classification**: global (supranational) because the category applies across regions and is not tied to a single country.
- **Taxonomy**: the macro string must match `MACRO_GENRES` exactly; spacing, hyphens, and diacritics are significant.
- **Merge**: mappings are merged into `genres.GENRE_MAPPINGS` at package import time and consumed by `genre_detector.detect_genre()`.

Author: Alfonso Droguett
Repository: https://github.com/adroguetth/youtube-music-charts-intelligence
Email: adroguett.consultor@gmail.com
"""

from typing import Dict, Tuple


# =============================================================================
# EXPERIMENTAL/PROG/ART — CANONICAL MAPPING TABLE
# =============================================================================
# Keys are normalized source labels; values are the canonical
# (macro_genre, canonical_genre, original_variant) tuples consumed by `detect_genre()`.

GENRE_MAPPINGS: Dict[str, Tuple[str, str, str]] = {
    ###############################################################################
    # Art Music / Experimental Music
    ###############################################################################
    
    ## Art rock
    'art rock': ('Experimental/Prog/Art', 'Art Rock', 'art rock'),
    'art-rock': ('Experimental/Prog/Art', 'Art Rock', 'art-rock'),

    ## Art pop
    'art pop': ('Experimental/Prog/Art', 'Art Pop', 'art pop'),
    'art-pop': ('Experimental/Prog/Art', 'Art Pop', 'art-pop'),
    'artpop': ('Experimental/Prog/Art', 'Art Pop', 'artpop'),

    ## Avant-garde
    'avant-garde': ('Experimental/Prog/Art', 'Avant-Garde', 'avant-garde'),
    'experimental rock': ('Experimental/Prog/Art', 'Avant-Garde', 'avant-garde'),
    'vanguardia': ('Experimental/Prog/Art', 'Avant-Garde', 'vanguardia'),
    'avant prog': ('Experimental/Prog/Art', 'Avant-Garde', 'avant prog'),
    'avant-prog': ('Experimental/Prog/Art', 'Avant-Garde', 'avant-prog'),
    'experimental rock': ('Experimental/Prog/Art', 'Avant-Garde', 'experimental rock'),
    'experimental pop': ('Experimental/Prog/Art', 'Avant-Garde', 'experimental pop'),
    'avant pop': ('Experimental/Prog/Art', 'Avant-Garde', 'avant pop'),
    'avant-pop': ('Experimental/Prog/Art', 'Avant-Garde', 'avant-pop'),
    'experimental pop': ('Experimental/Prog/Art', 'Avant-Garde', 'experimental pop'),

    ## Avant-garde Metal
    'avant-garde metal': ('Experimental/Prog/Art', 'Avant-garde Metal', 'avant-garde metal'),
    'avant garde metal': ('Experimental/Prog/Art', 'Avant-garde Metal', 'avant garde metal'),
    'avangarde metal': ('Experimental/Prog/Art', 'Avant-garde Metal', 'avangarde metal'),
    'avantgarde metal': ('Experimental/Prog/Art', 'Avant-garde Metal', 'avantgarde metal'),
    'metal avant-garde': ('Experimental/Prog/Art', 'Avant-garde Metal', 'metal avant-garde'),
    'metal avant garde': ('Experimental/Prog/Art', 'Avant-garde Metal', 'metal avant garde'),
    'metal de vanguardia': ('Experimental/Prog/Art', 'Avant-garde Metal', 'metal de vanguardia'),
    'vanguard metal': ('Experimental/Prog/Art', 'Avant-garde Metal', 'vanguard metal'),
    'experimental metal': ('Experimental/Prog/Art', 'Avant-garde Metal', 'experimental metal'),
    'metal experimental': ('Experimental/Prog/Art', 'Avant-garde Metal', 'metal experimental'),

    ## Musique concrète / Electroacoustic
    'musique concrète': ('Experimental/Prog/Art', 'Musique Concrète / Electroacoustic', 'musique concrète'),
    'musique concrete': ('Experimental/Prog/Art', 'Musique Concrète / Electroacoustic', 'musique concrete'),
    'música concreta': ('Experimental/Prog/Art', 'Musique Concrète / Electroacoustic', 'música concreta'),
    'concrete music': ('Experimental/Prog/Art', 'Musique Concrète / Electroacoustic', 'concrete music'),
    'electroacoustic': ('Experimental/Prog/Art', 'Musique Concrète / Electroacoustic', 'electroacoustic'),
    'electroacústica': ('Experimental/Prog/Art', 'Musique Concrète / Electroacoustic', 'electroacústica'),
    'acousmatic': ('Experimental/Prog/Art', 'Musique Concrète / Electroacoustic', 'acousmatic'),
    'acousmatic music': ('Experimental/Prog/Art', 'Musique Concrète / Electroacoustic', 'acousmatic music'),
    'tape music': ('Experimental/Prog/Art', 'Musique Concrète / Electroacoustic', 'tape music'),
    'música de cinta': ('Experimental/Prog/Art', 'Musique Concrète / Electroacoustic', 'música de cinta'),
    'musica de cinta': ('Experimental/Prog/Art', 'Musique Concrète / Electroacoustic', 'musica de cinta'),
    'sound collage': ('Experimental/Prog/Art', 'Musique Concrète / Electroacoustic', 'sound collage'),
    'collage sonoro': ('Experimental/Prog/Art', 'Musique Concrète / Electroacoustic', 'collage sonoro'),
    'field recording': ('Experimental/Prog/Art', 'Musique Concrète / Electroacoustic', 'field recording'),
    'grabación de campo': ('Experimental/Prog/Art', 'Musique Concrète / Electroacoustic', 'grabación de campo'),
    'grabacion de campo': ('Experimental/Prog/Art', 'Musique Concrète / Electroacoustic', 'grabacion de campo'),
    'sound art': ('Experimental/Prog/Art', 'Musique Concrète / Electroacoustic', 'sound art'),
    'arte sonoro': ('Experimental/Prog/Art', 'Musique Concrète / Electroacoustic', 'arte sonoro'),
    

    ###############################################################################
    # Progressive rock (and its subgenres)
    ###############################################################################

    ## Progressive rock / Prog Rock
    'progressive': ('Experimental/Prog/Art', 'Prog Rock', 'progressive'),
    'prog': ('Experimental/Prog/Art', 'Prog Rock', 'prog'),
    'prog rock': ('Experimental/Prog/Art', 'Prog Rock', 'prog rock'),
    'prog-rock': ('Experimental/Prog/Art', 'Prog Rock', 'prog-rock'),
    'progressive rock': ('Experimental/Prog/Art', 'Prog Rock', 'progressive rock'),
    'rock progresivo': ('Experimental/Prog/Art', 'Prog Rock', 'rock progresivo'),
  
    ## Progressive metal
    'prog metal': ('Experimental/Prog/Art', 'Prog Metal', 'prog metal'),
    'prog-metal': ('Experimental/Prog/Art', 'Prog Metal', 'prog-metal'),
    'progressive metal': ('Experimental/Prog/Art', 'Prog Metal', 'progressive metal'),
    'metal progresivo': ('Experimental/Prog/Art', 'Prog Metal', 'metal progresivo'),

    ## Symphonic rock
    'symphonic rock': ('Experimental/Prog/Art', 'Symphonic Rock', 'symphonic rock'),
    'rock sinfónico': ('Experimental/Prog/Art', 'Symphonic Rock', 'rock sinfónico'),

    ## Space rock
    'space rock': ('Experimental/Prog/Art', 'Space Rock', 'space rock'),
    'space-rock': ('Experimental/Prog/Art', 'Space Rock', 'space-rock'),

    ## Canterbury scene / RIO / Zeuhl
    'canterbury': ('Experimental/Prog/Art', 'Canterbury Scene', 'canterbury'),
    'canterbury scene': ('Experimental/Prog/Art', 'Canterbury Scene', 'canterbury scene'),
    'rio': ('Experimental/Prog/Art', 'RIO', 'rio'),
    'rock in opposition': ('Experimental/Prog/Art', 'RIO', 'rock in opposition'),
    'zeuhl': ('Experimental/Prog/Art', 'Zeuhl', 'zeuhl'),
  
    ###############################################################################
    # "Derivatives and related genres of Progressive Rock
    ###############################################################################

    ## Krautrock
    'krautrock': ('Experimental/Prog/Art', 'Krautrock', 'krautrock'),
   
    ## Math rock
    'math rock': ('Experimental/Prog/Art', 'Math Rock', 'math rock'),
    'math-rock': ('Experimental/Prog/Art', 'Math Rock', 'math-rock'),
    
    ## Mathcore
    'mathcore': ('Experimental/Prog/Art', 'Mathcore', 'mathcore'),
    'math core': ('Experimental/Prog/Art', 'Mathcore', 'math core'),

    ## Djent
    'djent': ('Experimental/Prog/Art', 'Djent', 'djent'),

    ## Post-rock
    'post-rock': ('Experimental/Prog/Art', 'Post-Rock', 'post-rock'),
    'post rock': ('Experimental/Prog/Art', 'Post-Rock', 'post rock'),

    ###############################################################################
    # Experimental Electronic Music
    ###############################################################################

    ## Experimental electronic
    'experimental electronic': ('Experimental/Prog/Art', 'Experimental Electronic', 'experimental electronic'),
    'electrónica experimental': ('Experimental/Prog/Art', 'Experimental Electronic', 'electrónica experimental'),

    ## Intelligent dance music
    'idm': ('Experimental/Prog/Art', 'IDM', 'idm'),
    'intelligent dance music': ('Experimental/Prog/Art', 'IDM', 'intelligent dance music'),
    'braindance': ('Experimental/Prog/Art', 'IDM', 'braindance'),

    ## Glitch
    'glitch': ('Experimental/Prog/Art', 'Glitch', 'glitch'),
    'glitch music': ('Experimental/Prog/Art', 'Glitch', 'glitch music'),


    ###############################################################################
    # Minimalism / New Age
    ###############################################################################

    ## Minimalism
    'minimalism': ('Experimental/Prog/Art', 'Minimalism', 'minimalism'),
    'minimalismo': ('Experimental/Prog/Art', 'Minimalism', 'minimalismo'),
    'minimal music': ('Experimental/Prog/Art', 'Minimalism', 'minimal music'),

    ## General New Age
    'new age': ('Experimental/Prog/Art', 'New Age', 'new age'),
    'new age music': ('Experimental/Prog/Art', 'New Age', 'new age music'),
    'new-age': ('Experimental/Prog/Art', 'New Age', 'new-age'),
    'new age ambient': ('Experimental/Prog/Art', 'New Age', 'new age ambient'),
    'ambient new age': ('Experimental/Prog/Art', 'New Age', 'ambient new age'),
    'nueva era': ('Experimental/Prog/Art', 'New Age', 'nueva era'),
    'música new age': ('Experimental/Prog/Art', 'New Age', 'música new age'),
    'musica new age': ('Experimental/Prog/Art', 'New Age', 'musica new age'),

    ## Substyles / scenes 
    'ambient': ('Experimental/Prog/Art', 'New Age', 'ambient'),
    'ambient music': ('Experimental/Prog/Art', 'New Age', 'ambient music'),
    'dark ambient': ('Experimental/Prog/Art', 'New Age', 'dark ambient'),
    'ambient electronic': ('Experimental/Prog/Art', 'New Age', 'ambient electronic'),
    'meditation music': ('Experimental/Prog/Art', 'New Age', 'meditation music'),
    'música de meditación': ('Experimental/Prog/Art', 'New Age', 'música de meditación'),
    'musica de meditacion': ('Experimental/Prog/Art', 'New Age', 'musica de meditacion'),
    'relaxation music': ('Experimental/Prog/Art', 'New Age', 'relaxation music'),
    'música de relajación': ('Experimental/Prog/Art', 'New Age', 'música de relajación'),
    'musica de relajacion': ('Experimental/Prog/Art', 'New Age', 'musica de relajacion'),
    'healing music': ('Experimental/Prog/Art', 'New Age', 'healing music'),
    'música curativa': ('Experimental/Prog/Art', 'New Age', 'música curativa'),
    'musica curativa': ('Experimental/Prog/Art', 'New Age', 'musica curativa'),
    'spa music': ('Experimental/Prog/Art', 'New Age', 'spa music'),
    'zen music': ('Experimental/Prog/Art', 'New Age', 'zen music'),
    'celtic new age': ('Experimental/Prog/Art', 'New Age', 'celtic new age'),
    'new age celtic': ('Experimental/Prog/Art', 'New Age', 'new age celtic'),
    'space music': ('Experimental/Prog/Art', 'New Age', 'space music'),
    'cosmic music': ('Experimental/Prog/Art', 'New Age', 'cosmic music'),
    'world fusion new age': ('Experimental/Prog/Art', 'New Age', 'world fusion new age'),
    'new age piano': ('Experimental/Prog/Art', 'New Age', 'new age piano'),
    'piano new age': ('Experimental/Prog/Art', 'New Age', 'piano new age'),
    'new age instrumental': ('Experimental/Prog/Art', 'New Age', 'new age instrumental'),
    'instrumental new age': ('Experimental/Prog/Art', 'New Age', 'instrumental new age'),
  
    ###############################################################################
    # Other Genres
    ###############################################################################
    ## Psychedelic pop
    'pop psicodélico': ('Experimental/Prog/Art', 'Psychedelic Pop', 'pop psicodélico'),
    'psychedelic pop': ('Experimental/Prog/Art', 'Psychedelic Pop', 'psychedelic pop'),

    ## Noise / Drone
    'noise': ('Experimental/Prog/Art', 'Noise', 'noise'),
    'noise music': ('Experimental/Prog/Art', 'Noise', 'noise music'),
    'drone': ('Experimental/Prog/Art', 'Drone', 'drone'),
    'drone music': ('Experimental/Prog/Art', 'Drone', 'drone music'),

}
