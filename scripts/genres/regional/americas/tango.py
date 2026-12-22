"""
Tango
============================================================================
Rioplatense genre (Argentina and Uruguay) with roots in Afro-Rioplatense,
European (Italian, Spanish) and Creole music. UNESCO Intangible Cultural
Heritage (2009) and national symbol of Argentina.

Metadata
--------
MACRO       : "Tango"
LEVEL       : "regional"
REGION      : "South America"
COUNTRY     : "Argentina"
DIASPORA    : ["Argentina", "Uruguay", "France", "Japan", "Finland",
               "United States", "Germany", "Italy", "Spain", "Brazil"]
LANGUAGE    : ["Spanish", "Lunfardo"]
ERA         : "1880s–present"

Features
--------
- Maps variants of "tango" and synonyms to (Tango, genre, variant) tuples.
- Includes subgenres: Tango Clásico, Tango Nuevo, Tango Electrónico,
  Tango Vanguardista, Tango Canción, Tango Milonguero, Tango Salón,
  Tango Escenario, Neotango, ElectroTango.
- Accepted aliases: "Folklore/Raíces" (if AI prioritizes folk root),
  "Latin" (if AI groups with other Latin genres),
  "Classical" (if AI prioritizes orchestral instrumentation),
  "Jazz/Blues" (if AI prioritizes improvisation).
- Normalizes variants in Spanish, English, French, Italian and Japanese.

Dependencies
------------
- Internal: none (leaf data module).
- External: none (pure Python).
- Downstream: `genres/__init__.py` (merge), `genre_detector`
  (via GENRE_MAPPINGS).

Requirements
------------
- None.

Notes
-----
- **Classification**: regional (South America), not local, because its
  scene and influence cross Argentina, Uruguay and the diaspora (Paris,
  Japan, Finland). Although the country of origin is Argentina, it shares
  ecosystem with the Uruguayan scene and global diaspora.
- **Own macro**: "Tango" did not exist in `MACRO_GENRES`. It must be added
  (see integration below). Alternative: `Folklore/Raíces` + `genre = Tango`
  (if you prefer not to create a new macro).
- **Alias**: if AI returns "Folklore/Raíces" for a Tango artist,
  it is accepted as alias (not forced to Tango).
- **Multi-country**: in the 6-country phase, this macro activates if
  `country == "Argentina"` (or Uruguay) or if AI returns it explicitly.
- **Subgenres**: Tango Nuevo (Astor Piazzolla), ElectroTango (Bajofondo,
  Gotan Project), Tango Canción (Carlos Gardel, Julio Sosa) are the most
  relevant. The rest are grouped into "Tango Clásico".

Author: Alfonso Droguett
Repository: https://github.com/adroguetth/youtube-music-charts-intelligence
Email: adroguett.consultor@gmail.com
"""

from typing import Dict, Tuple


# =============================================================================
# TANGO — CANONICAL MAPPING TABLE
# =============================================================================
# Keys are normalized source labels; values are the canonical
# (macro_genre, canonical_genre, original_variant) tuples consumed by `detect_genre()`.

GENRE_MAPPINGS: Dict[str, Tuple[str, str, str]] = {
    ###############################################################################
    # Tango
    ###############################################################################

    ## General Tango
    'tango': ('Tango', 'Tango', 'tango'),
    'tango argentino': ('Tango', 'Tango', 'tango argentino'),
    'tango buenos aires': ('Tango', 'Tango', 'tango buenos aires'),
    'tango rioplatense': ('Tango', 'Tango', 'tango rioplatense'),
    'tango uruguayo': ('Tango', 'Tango', 'tango uruguayo'),
    'tango montevideo': ('Tango', 'Tango', 'tango montevideo'),
    'tango music': ('Tango', 'Tango', 'tango music'),
    'musica de tango': ('Tango', 'Tango', 'musica de tango'),

    ## Tango Clásico / Classic Tango
    'tango clasico': ('Tango', 'Tango Clásico', 'tango clasico'),
    'classic tango': ('Tango', 'Tango Clásico', 'classic tango'),
    'tango tradicional': ('Tango', 'Tango Clásico', 'tango tradicional'),
    'tango de la guardia vieja': ('Tango', 'Tango Clásico', 'tango de la guardia vieja'),
    'guardia vieja': ('Tango', 'Tango Clásico', 'guardia vieja'),

    ## Tango Nuevo / New Tango
    'tango nuevo': ('Tango', 'Tango Nuevo', 'tango nuevo'),
    'nuevo tango': ('Tango', 'Tango Nuevo', 'nuevo tango'),
    'new tango': ('Tango', 'Tango Nuevo', 'new tango'),

    ## Tango Electrónico / ElectroTango / Neotango
    'tango electronico': ('Tango', 'Tango Electrónico', 'tango electronico'),
    'electronic tango': ('Tango', 'Tango Electrónico', 'electronic tango'),
    'electrotango': ('Tango', 'ElectroTango', 'electrotango'),
    'electro tango': ('Tango', 'ElectroTango', 'electro tango'),
    'neotango': ('Tango', 'Neotango', 'neotango'),
    'neo tango': ('Tango', 'Neotango', 'neo tango'),

    ## Tango Vanguardista
    'tango vanguardista': ('Tango', 'Tango Vanguardista', 'tango vanguardista'),
    'avant-garde tango': ('Tango', 'Tango Vanguardista', 'avant-garde tango'),

    # Tango Canción
    'tango cancion': ('Tango', 'Tango Canción', 'tango cancion'),
    'tango song': ('Tango', 'Tango Canción', 'tango song'),

    # Tango Milonguero / Salón / Escenario
    'tango milonguero': ('Tango', 'Tango Milonguero', 'tango milonguero'),
    'milonga': ('Tango', 'Tango Milonguero', 'milonga'),
    'tango salon': ('Tango', 'Tango Salón', 'tango salon'),
    'salon tango': ('Tango', 'Tango Salón', 'salon tango'),
    'tango escenario': ('Tango', 'Tango Escenario', 'tango escenario'),
    'stage tango': ('Tango', 'Tango Escenario', 'stage tango'),

    # Tango Rock
    'tango rock': ('Tango', 'Tango Rock', 'tango rock'),
    'tango-rock': ('Tango', 'Tango Rock', 'tango-rock'),
    'rock tango': ('Tango', 'Tango Rock', 'rock tango'),
    'tango rock argentino': ('Tango', 'Tango Rock', 'tango rock argentino'),
    'rock con tango': ('Tango', 'Tango Rock', 'rock con tango'),

    # Variants in other languages
    'tango frances': ('Tango', 'Tango Clásico', 'tango frances'),
    'tango japones': ('Tango', 'Tango Clásico', 'tango japones'),
    'tango finlandes': ('Tango', 'Tango Clásico', 'tango finlandes'),
    'tango brasileño': ('Tango', 'Tango Clásico', 'tango brasileño'),
    'tango brasileiro': ('Tango', 'Tango Clásico', 'tango brasileiro'),

    # Related terms
    'milonga campera': ('Tango', 'Tango Milonguero', 'milonga campera'),
    'v milonga': ('Tango', 'Tango Milonguero', 'v milonga'),
    'canyengue': ('Tango', 'Tango Clásico', 'canyengue'),
    'tango canyengue': ('Tango', 'Tango Clásico', 'tango canyengue'),

}
