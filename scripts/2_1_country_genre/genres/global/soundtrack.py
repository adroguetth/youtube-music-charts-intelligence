"""
Soundtrack
============================================================================
Macro dedicated to music written for audiovisual media (film, TV, video
games, musical theatre) and derived formats (trailers, scores).

Metadata
--------
MACRO       : "Soundtrack"
LEVEL       : "global"
REGION      : "Global"
COUNTRY     : None
DIASPORA    : ["Global"]
LANGUAGE    : ["English", "Hindi", "Japanese", "Korean", "Spanish",
               "French", "German", "Italian"]
ERA         : "1930s–present"

Features
--------
- Maps aliases and synonyms of "soundtrack", "score", "OST", "BSO", and
  derived formats (film score, TV score, game music, musical theatre,
  trailer music).
- Includes subgenres: Film Score, TV Score, Video Game Music, Musical
  Theatre, Epic Score, Orchestral Score, Cinematic Electronic, Anime
  Score, Documentary Score, Trailer Music.
- Accepted aliases: "Classical" (when the AI prioritizes orchestral
  instrumentation), "Electronic/Dance" (when the AI prioritizes synthetic
  production), "Experimental/Prog/Art" (when the AI prioritizes
  experimentation).
- Normalizes variants in English, Spanish, French, Italian, and German.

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
- **Classification**: global (usage category, applicable to any country).
  It is neither regional nor local because a soundtrack may come from
  Hollywood, Bollywood, Japanese anime, or a Korean video game; the
  category is transversal.
- **Independence from Experimental/Prog/Art**: Soundtrack is its own
  macro, not an Experimental subgenre. An orchestral soundtrack is not
  "Experimental" by default; it is "Soundtrack → Orchestral Score".
- **Aliases**: if the AI returns "Classical" for an orchestral
  soundtrack, it is accepted as an alias (see SUBGENRE_ALIASES). The same
  applies to "Electronic/Dance" for a synthetic soundtrack and to
  "Experimental/Prog/Art" for an avant-garde soundtrack. The alias
  preserves AI coherence without forcing a correction to Soundtrack.
- **Multi-country**: in the six-country phase, this macro activates when
  the AI returns it explicitly or when the artist has an identifiable
  soundtrack (OST, score, musical). It is not remapped by country: a
  soundtrack is global.
- **Excludes**: Experimental/Prog/Art, Classical, Electronic/Dance. They
  are sibling macros; crossovers are resolved via ALIASES.

Author: Alfonso Droguett
Repository: https://github.com/adroguetth/youtube-music-charts-intelligence
Email: adroguett.consultor@gmail.com
"""

from typing import Dict, Tuple


# =============================================================================
# SOUNDTRACK — CANONICAL MAPPING TABLE
# =============================================================================
# Keys are normalized source labels; values are the canonical
# (macro_genre, canonical_genre, original_variant) tuples consumed by `detect_genre()`.

GENRE_MAPPINGS: Dict[str, Tuple[str, str, str]] = {
    ###############################################################################
    # SOUNDTRACK (Film / TV / Video Games / Musical Theatre)
    ###############################################################################

    ## Original soundtrack / OST
    'banda sonora': ('Soundtrack', 'Original Soundtrack', 'banda sonora'),
    'bandas sonoras': ('Soundtrack', 'Original Soundtrack', 'bandas sonoras'),
    'soundtrack': ('Soundtrack', 'Original Soundtrack', 'soundtrack'),
    'soundtracks': ('Soundtrack', 'Original Soundtrack', 'soundtracks'),
    'original soundtrack': ('Soundtrack', 'Original Soundtrack', 'original soundtrack'),
    'original motion picture soundtrack': ('Soundtrack', 'Original Motion Picture Soundtrack', 'original motion picture soundtrack'),
    'ost': ('Soundtrack', 'OST', 'ost'),
    'bso': ('Soundtrack', 'OST', 'bso'),
    'bande originale': ('Soundtrack', 'Original Soundtrack', 'bande originale'),
    'colonna sonora': ('Soundtrack', 'Original Soundtrack', 'colonna sonora'),

    ## Film score
    'original score': ('Soundtrack', 'Original Score', 'original score'),
    'score': ('Soundtrack', 'Original Score', 'score'),
    'film score': ('Soundtrack', 'Film Score', 'film score'),
    'movie score': ('Soundtrack', 'Film Score', 'movie score'),
    'soundtrack score': ('Soundtrack', 'Film Score', 'soundtrack score'),
    'cine score': ('Soundtrack', 'Film Score', 'cine score'),
    'cinema score': ('Soundtrack', 'Film Score', 'cinema score'),
    'filmmusik': ('Soundtrack', 'Film Score', 'filmmusik'),
    'soundtrack de pelicula': ('Soundtrack', 'Film Score', 'soundtrack de pelicula'),
    'musica de pelicula': ('Soundtrack', 'Film Score', 'musica de pelicula'),

    ## TV / series score
    'tv score': ('Soundtrack', 'TV Score', 'tv score'),
    'television score': ('Soundtrack', 'TV Score', 'television score'),
    'series score': ('Soundtrack', 'Series Score', 'series score'),
    'serie score': ('Soundtrack', 'Series Score', 'serie score'),

    ## Video game / chiptune
    'video game music': ('Soundtrack', 'Video Game Music', 'video game music'),
    'video game score': ('Soundtrack', 'Game Score', 'video game score'),
    'game score': ('Soundtrack', 'Game Score', 'game score'),
    'game music': ('Soundtrack', 'Video Game Music', 'game music'),
    'musica de videojuegos': ('Soundtrack', 'Video Game Music', 'musica de videojuegos'),
    'chiptune score': ('Soundtrack', 'Chiptune Score', 'chiptune score'),
    'chiptune': ('Soundtrack', 'Chiptune Score', 'chiptune'),

    ## Musical theatre
    'musical theatre': ('Soundtrack', 'Musical Theatre', 'musical theatre'),
    'musical theater': ('Soundtrack', 'Musical Theatre', 'musical theater'),
    'musical': ('Soundtrack', 'Musical Theatre', 'musical'),
    'show tunes': ('Soundtrack', 'Show Tunes', 'show tunes'),
    'west end': ('Soundtrack', 'West End', 'west end'),
    'broadway': ('Soundtrack', 'Broadway', 'broadway'),
    'original cast recording': ('Soundtrack', 'Original Cast Recording', 'original cast recording'),
    'cast recording': ('Soundtrack', 'Original Cast Recording', 'cast recording'),

    ## Epic / trailer / orchestral / cinematic
    'epic score': ('Soundtrack', 'Epic Score', 'epic score'),
    'epic music': ('Soundtrack', 'Epic Score', 'epic music'),
    'orchestral score': ('Soundtrack', 'Orchestral Score', 'orchestral score'),
    'symphonic score': ('Soundtrack', 'Symphonic Score', 'symphonic score'),
    'trailer music': ('Soundtrack', 'Trailer Music', 'trailer music'),
    'epic trailer music': ('Soundtrack', 'Epic Trailer Music', 'epic trailer music'),
    'musica epica': ('Soundtrack', 'Epic Score', 'musica epica'),
    'cinematic electronic': ('Soundtrack', 'Cinematic Electronic', 'cinematic electronic'),
    'cinematic electronica': ('Soundtrack', 'Cinematic Electronic', 'cinematic electronica'),
    'score ambient': ('Soundtrack', 'Score Ambient', 'score ambient'),
    'ambient score': ('Soundtrack', 'Score Ambient', 'ambient score'),

    ## Anime / animation / documentary
    'anime score': ('Soundtrack', 'Anime Score', 'anime score'),
    'anime soundtrack': ('Soundtrack', 'Anime Score', 'anime soundtrack'),
    'animation score': ('Soundtrack', 'Animation Score', 'animation score'),
    'animation soundtrack': ('Soundtrack', 'Animation Score', 'animation soundtrack'),
    'documentary score': ('Soundtrack', 'Documentary Score', 'documentary score'),
    'documentary soundtrack': ('Soundtrack', 'Documentary Score', 'documentary soundtrack'),
}
