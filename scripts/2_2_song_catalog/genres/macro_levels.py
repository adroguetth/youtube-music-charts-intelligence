"""
Macro Levels
============================================================================
Global macro set, macro regions and scene labels.

Features
--------
- Defines `GLOBAL_MACROS`, the 15 global macro-genres.
- Defines `MACRO_REGIONS`, the region label of every macro-genre.
- Defines `MACRO_TO_SCENE` and `REGION_TO_SCENE`, the display scenes used
  by the genre resolver.

Dependencies
------------
- Internal: none.
- External: typing (stdlib).
- Downstream: `genres`, `resolution`, `report`.

Requirements
------------
- None.

Notes
-----
- `GLOBAL_MACROS` is a set; `MACRO_REGIONS` covers every macro-genre, so a
  missing key signals a taxonomy gap.
- `MACRO_TO_SCENE` covers the global macros; regional macros inherit their
  scene from `MACRO_REGIONS` through `REGION_TO_SCENE`.
- `Soundtrack` is global because it is not tied to a regional scene.
- The regional level tables used by Script 2.1 are not part of this layer.

Author: Alfonso Droguett
Repository: https://github.com/adroguetth/youtube-music-charts-intelligence
Email: adroguett.consultor@gmail.com
"""

from typing import Dict, Set

# ============================================================================
# GLOBAL MACROS
# ============================================================================
GLOBAL_MACROS: Set[str] = {
    'Pop',
    'Rock',
    'Alternative',
    'Metal',
    'Punk',
    'Post-Punk/New Wave',
    'Experimental/Prog/Art',
    'Hip-Hop/Rap',
    'Electrónica/Dance',
    'R&B/Soul',
    'Jazz/Blues',
    'Folklore/Raíces',
    'Country',
    'Classical',
    'Soundtrack',
}

# ============================================================================
# GLOBAL MACRO SCENES
# ============================================================================
MACRO_TO_SCENE: Dict[str, str] = {
    'Pop': 'Global Pop/Rock',
    'Rock': 'Global Pop/Rock',
    'Alternative': 'Global Pop/Rock',
    'Metal': 'Global Pop/Rock',
    'Punk': 'Global Pop/Rock',
    'Post-Punk/New Wave': 'Global Pop/Rock',
    'Experimental/Prog/Art': 'Global Pop/Rock',
    'Jazz/Blues': 'Jazz & Blues',
    'Hip-Hop/Rap': 'Urban',
    'R&B/Soul': 'Urban',
    'Electrónica/Dance': 'Electronic',
    'Country': 'Folk & Country',
    'Folklore/Raíces': 'Folk & Country',
    'Classical': 'Classical',
    'Soundtrack': 'Soundtrack',
}

# ============================================================================
# REGION SCENES
# ============================================================================
REGION_TO_SCENE: Dict[str, str] = {
    'Americas': 'Latin',
    'Europe': 'European Pop',
    'Balkans': 'Balkan Pop',
    'Oriental Asia': 'East Asian Pop',
    'Southeast Asia': 'Southeast Asian Pop',
    'South Asia': 'South Asian Pop',
    'Western Asia': 'West Asian Pop',
    'Central Asia': 'Central Asian Pop',
    'North Asia': 'North Asian Pop',
    'Africa': 'African Pop',
    'Oceania': 'Oceanian Pop',
}

# ============================================================================
# MACRO REGIONS
# ============================================================================
MACRO_REGIONS: Dict[str, str] = {
    'Pop': 'Global',
    'Rock': 'Global',
    'Alternative': 'Global',
    'Metal': 'Global',
    'Punk': 'Global',
    'Post-Punk/New Wave': 'Global',
    'Experimental/Prog/Art': 'Global',
    'Hip-Hop/Rap': 'Global',
    'Electrónica/Dance': 'Global',
    'R&B/Soul': 'Global',
    'Jazz/Blues': 'Global',
    'Folklore/Raíces': 'Global',
    'Country': 'Global',
    'Classical': 'Global',
    'Soundtrack': 'Global',
    'Reggaetón/Trap Latino': 'Americas',
    'Dancehall/Reggae': 'Americas',
    'Bachata': 'Americas',
    'Cumbia': 'Americas',
    'Calypso / Soca': 'Americas',
    'Tropical/Salsa/Merengue/Bolero': 'Americas',
    'Brazilian Regional': 'Americas',
    'Funk Brasileiro': 'Americas',
    'Regional Mexicano': 'Americas',
    'Vallenato': 'Americas',
    'Tango': 'Americas',
    'Schlager': 'Europe',
    'Iskelmä': 'Europe',
    'Klezmer': 'Europe',
    'Roma Music': 'Europe',
    'Dansband': 'Europe',
    'Electroswing': 'Europe',
    'Alpine Folk': 'Europe',
    'Chanson': 'Europe',
    'Flamenco / Copla': 'Europe',
    'Canzone Italiana': 'Europe',
    'Manele': 'Balkans',
    'Turbo-folk': 'Balkans',
    'Tallava': 'Balkans',
    'Laïko': 'Balkans',
    'Chalga': 'Balkans',
    'K-Pop/K-Rock': 'Oriental Asia',
    'J-Pop/J-Rock': 'Oriental Asia',
    'C-Pop/C-Rock': 'Oriental Asia',
    'TW-Pop/TW-Rock': 'Oriental Asia',
    'HK-Pop/HK-Rock': 'Oriental Asia',
    'Mongolian Pop/Rock/Metal': 'Oriental Asia',
    'Tibetan Pop/Rock': 'Oriental Asia',
    'Uyghur Pop/Rock': 'Oriental Asia',
    'Macanese Pop/Rock': 'Oriental Asia',
    'T-Pop/T-Rock': 'Southeast Asia',
    'V-Pop/V-Rock': 'Southeast Asia',
    'OPM': 'Southeast Asia',
    'Indonesian Pop/Dangdut': 'Southeast Asia',
    'Malaysian Pop': 'Southeast Asia',
    'Singaporean Pop': 'Southeast Asia',
    'Bruneian Pop/Rock': 'Southeast Asia',
    'Timorese Pop/Rock': 'Southeast Asia',
    'Burmese Pop/Rock': 'Southeast Asia',
    'Lao Pop/Rock': 'Southeast Asia',
    'Cambodian Pop/Rock': 'Southeast Asia',
    'Hmong Pop/Rock': 'Southeast Asia',
    'Papuan Pop/Rock': 'Southeast Asia',
    'Karen Pop/Rock': 'Southeast Asia',
    'Indian Pop': 'South Asia',
    'Pakistani Pop': 'South Asia',
    'Bangladeshi Pop/Rock': 'South Asia',
    'Nepali Pop/Rock': 'South Asia',
    'Afghan Pop/Rock': 'South Asia',
    'Sri Lankan Pop/Rock': 'South Asia',
    'Northeast Indian Pop/Rock': 'South Asia',
    'Maldivian Pop/Rock': 'South Asia',
    'Bhutanese Pop/Rock': 'South Asia',
    'Kashmiri Pop/Rock': 'South Asia',
    'Turkish Pop/Rock': 'Western Asia',
    'Arabic Pop/Rock': 'Western Asia',
    'Israeli Pop/Rock': 'Western Asia',
    'Q-pop/Q-rock': 'Central Asia',
    'Kurdish Pop/Rock': 'Central Asia',
    'Balochi Pop/Rock': 'Central Asia',
    'Uzbek Pop/Rock': 'Central Asia',
    'Siberian Indigenous Pop/Rock': 'North Asia',
    'Afrobeats': 'Africa',
    'Afro-soul': 'Africa',
    'Amapiano': 'Africa',
    'Apala': 'Africa',
    'Benga': 'Africa',
    'Bongo': 'Africa',
    'Bongo Flava': 'Africa',
    'Coladeira': 'Africa',
    'Coupé-Décalé': 'Africa',
    'Ethio-jazz': 'Africa',
    'Fuji': 'Africa',
    'Funaná': 'Africa',
    'Gengetone': 'Africa',
    'Gnawa': 'Africa',
    'Highlife': 'Africa',
    'Isicathamiya': 'Africa',
    'Jùjú': 'Africa',
    'Kapuka': 'Africa',
    'Kizomba/Zouk': 'Africa',
    'Kuduro': 'Africa',
    'Kwaito': 'Africa',
    'Marrabenta': 'Africa',
    'Maskandi': 'Africa',
    'Mbaqanga': 'Africa',
    'Mbalax': 'Africa',
    'Mbube': 'Africa',
    'Ogene': 'Africa',
    'Sakara': 'Africa',
    'Shangaan Electro': 'Africa',
    'Soukous/Ndombolo': 'Africa',
    'Taarab': 'Africa',
    'Zim Dancehall': 'Africa',
    'Māori Pop/Rock': 'Oceania',
    'Pasifika Pop/Rock': 'Oceania',
    'PNG Pop/Rock': 'Oceania',
    'Hawaiian Pop/Rock': 'Oceania',
    'Aboriginal Australian Pop/Rock': 'Oceania',
    'Pacific Electronica': 'Oceania',
    'Torres Strait Islander Pop/Rock': 'Oceania',
}
