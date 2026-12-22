"""
Macro Genres
============================================================================
Registry of every valid macro-genre.

Features
--------
- Defines `MACRO_GENRES`, the complete list of macro-genre targets.
- Keeps a deterministic alphabetical order.

Dependencies
------------
- Internal: none.
- External: typing (stdlib).
- Downstream: `genres`.

Requirements
------------
- None.

Notes
-----
- Every macro-genre referenced by a mapping value must be present here with
  exact spelling, spacing, capitalization and diacritics.
- The list, not a set, preserves deterministic iteration order.
- Adding a macro-genre requires updating the leaf module that defines it and
  this list.

Author: Alfonso Droguett
Repository: https://github.com/adroguetth/youtube-music-charts-intelligence
Email: adroguett.consultor@gmail.com
"""

from typing import List

# ============================================================================
# MACRO GENRES
# ============================================================================
MACRO_GENRES: List[str] = [
    'Aboriginal Australian Pop/Rock',
    'Afghan Pop/Rock',
    'Afrobeats',
    'Afro-soul',
    'Alpine Folk',
    'Alternative',
    'Amapiano',
    'Apala',
    'Arabic Pop/Rock',
    'Bachata',
    'Balochi Pop/Rock',
    'Bangladeshi Pop/Rock',
    'Benga',
    'Bhutanese Pop/Rock',
    'Bongo',
    'Bongo Flava',
    'Brazilian Regional',
    'Bruneian Pop/Rock',
    'Burmese Pop/Rock',
    'Calypso / Soca',
    'Cambodian Pop/Rock',
    'Canzone Italiana',
    'Chalga',
    'Chanson',
    'Classical',
    'Coladeira',
    'Country',
    'Coupé-Décalé',
    'Cumbia',
    'C-Pop/C-Rock',
    'Dancehall/Reggae',
    'Dansband',
    'Electrónica/Dance',
    'Electroswing',
    'Ethio-jazz',
    'Experimental/Prog/Art',
    'Flamenco / Copla',
    'Folklore/Raíces',
    'Fuji',
    'Funaná',
    'Funk Brasileiro',
    'Gengetone',
    'Gnawa',
    'Hawaiian Pop/Rock',
    'Highlife',
    'Hip-Hop/Rap',
    'HK-Pop/HK-Rock',
    'Hmong Pop/Rock',
    'Indian Pop',
    'Indonesian Pop/Dangdut',
    'Isicathamiya',
    'Iskelmä',
    'Israeli Pop/Rock',
    'Jazz/Blues',
    'Jùjú',
    'J-Pop/J-Rock',
    'Kapuka',
    'Karen Pop/Rock',
    'Kashmiri Pop/Rock',
    'Kizomba/Zouk',
    'Klezmer',
    'Kuduro',
    'Kurdish Pop/Rock',
    'Kwaito',
    'K-Pop/K-Rock',
    'Lao Pop/Rock',
    'Laïko',
    'Macanese Pop/Rock',
    'Malaysian Pop',
    'Maldivian Pop/Rock',
    'Manele',
    'Māori Pop/Rock',
    'Marrabenta',
    'Maskandi',
    'Mbaqanga',
    'Mbalax',
    'Mbube',
    'Metal',
    'Mongolian Pop/Rock/Metal',
    'Nepali Pop/Rock',
    'Northeast Indian Pop/Rock',
    'Ogene',
    'OPM',
    'Pacific Electronica',
    'Pakistani Pop',
    'Papuan Pop/Rock',
    'Pasifika Pop/Rock',
    'PNG Pop/Rock',
    'Pop',
    'Post-Punk/New Wave',
    'Punk',
    'Q-pop/Q-rock',
    'R&B/Soul',
    'Reggaetón/Trap Latino',
    'Regional Mexicano',
    'Rock',
    'Roma Music',
    'Sakara',
    'Schlager',
    'Shangaan Electro',
    'Siberian Indigenous Pop/Rock',
    'Singaporean Pop',
    'Soukous/Ndombolo',
    'Soundtrack',
    'Sri Lankan Pop/Rock',
    'Taarab',
    'Tallava',
    'Tango',
    'Tibetan Pop/Rock',
    'Timorese Pop/Rock',
    'Torres Strait Islander Pop/Rock',
    'Tropical/Salsa/Merengue/Bolero',
    'Turkish Pop/Rock',
    'Turbo-folk',
    'T-Pop/T-Rock',
    'TW-Pop/TW-Rock',
    'Uyghur Pop/Rock',
    'Uzbek Pop/Rock',
    'Vallenato',
    'V-Pop/V-Rock',
    'Zim Dancehall',
]
