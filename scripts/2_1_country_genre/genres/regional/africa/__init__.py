"""
Africa - Regional Genre Tables
============================================================================
Leaf mapping modules for the africa regional
genre families.

Features
--------
- Aggregates every leaf mapping module in this package into a single
  `GENRE_MAPPINGS` dictionary.
- Keeps the public import surface stable for `genres` and `genre_detector`.
- Pure re-export/merge logic; no I/O and no side effects beyond building
  the merged dictionary once at import time.

Dependencies
------------
- Internal: sibling mapping modules in this package.
- External: typing (stdlib).
- Downstream: the parent package's `GENRE_MAPPINGS`.

Requirements
------------
- None.

Notes
-----
- Duplicate keys are not expected across leaf modules: each source label
  belongs to exactly one macro-genre table. If a duplicate appears, the
  later module in this import order wins.
- The merged dictionary preserves insertion order, which keeps debugging
  output deterministic.

Author: Alfonso Droguett
Repository: https://github.com/adroguetth/youtube-music-charts-intelligence
Email: adroguett.consultor@gmail.com
"""

from typing import Dict, Tuple

GENRE_MAPPINGS: Dict[str, Tuple[str, str, str]] = {}

from .afrobeats import GENRE_MAPPINGS as _AFROBEATS
GENRE_MAPPINGS.update(_AFROBEATS)

from .afro_soul import GENRE_MAPPINGS as _AFRO_SOUL
GENRE_MAPPINGS.update(_AFRO_SOUL)

from .amapiano import GENRE_MAPPINGS as _AMAPIANO
GENRE_MAPPINGS.update(_AMAPIANO)

from .apala import GENRE_MAPPINGS as _APALA
GENRE_MAPPINGS.update(_APALA)

from .benga import GENRE_MAPPINGS as _BENGA
GENRE_MAPPINGS.update(_BENGA)

from .bongo import GENRE_MAPPINGS as _BONGO
GENRE_MAPPINGS.update(_BONGO)

from .bongo_flava import GENRE_MAPPINGS as _BONGO_FLAVA
GENRE_MAPPINGS.update(_BONGO_FLAVA)

from .coladeira import GENRE_MAPPINGS as _COLADEIRA
GENRE_MAPPINGS.update(_COLADEIRA)

from .coupe_decale import GENRE_MAPPINGS as _COUPE_DECALE
GENRE_MAPPINGS.update(_COUPE_DECALE)

from .ethio_jazz import GENRE_MAPPINGS as _ETHIO_JAZZ
GENRE_MAPPINGS.update(_ETHIO_JAZZ)

from .fuji import GENRE_MAPPINGS as _FUJI
GENRE_MAPPINGS.update(_FUJI)

from .funana import GENRE_MAPPINGS as _FUNANA
GENRE_MAPPINGS.update(_FUNANA)

from .gengetone import GENRE_MAPPINGS as _GENGETONE
GENRE_MAPPINGS.update(_GENGETONE)

from .gnawa import GENRE_MAPPINGS as _GNAWA
GENRE_MAPPINGS.update(_GNAWA)

from .highlife import GENRE_MAPPINGS as _HIGHLIFE
GENRE_MAPPINGS.update(_HIGHLIFE)

from .isicathamiya import GENRE_MAPPINGS as _ISICATHAMIYA
GENRE_MAPPINGS.update(_ISICATHAMIYA)

from .juju import GENRE_MAPPINGS as _JUJU
GENRE_MAPPINGS.update(_JUJU)

from .kapuka import GENRE_MAPPINGS as _KAPUKA
GENRE_MAPPINGS.update(_KAPUKA)

from .kizomba_zouk import GENRE_MAPPINGS as _KIZOMBA_ZOUK
GENRE_MAPPINGS.update(_KIZOMBA_ZOUK)

from .kuduro import GENRE_MAPPINGS as _KUDURO
GENRE_MAPPINGS.update(_KUDURO)

from .kwaito import GENRE_MAPPINGS as _KWAITO
GENRE_MAPPINGS.update(_KWAITO)

from .marrabenta import GENRE_MAPPINGS as _MARRABENTA
GENRE_MAPPINGS.update(_MARRABENTA)

from .maskandi import GENRE_MAPPINGS as _MASKANDI
GENRE_MAPPINGS.update(_MASKANDI)

from .mbaqanga import GENRE_MAPPINGS as _MBAQANGA
GENRE_MAPPINGS.update(_MBAQANGA)

from .mbalax import GENRE_MAPPINGS as _MBALAX
GENRE_MAPPINGS.update(_MBALAX)

from .mbube import GENRE_MAPPINGS as _MBUBE
GENRE_MAPPINGS.update(_MBUBE)

from .ogene import GENRE_MAPPINGS as _OGENE
GENRE_MAPPINGS.update(_OGENE)

from .sakara import GENRE_MAPPINGS as _SAKARA
GENRE_MAPPINGS.update(_SAKARA)

from .shangaan_electro import GENRE_MAPPINGS as _SHANGAAN_ELECTRO
GENRE_MAPPINGS.update(_SHANGAAN_ELECTRO)

from .soukous_ndombolo import GENRE_MAPPINGS as _SOUKOUS_NDOMBOLO
GENRE_MAPPINGS.update(_SOUKOUS_NDOMBOLO)

from .taarab import GENRE_MAPPINGS as _TAARAB
GENRE_MAPPINGS.update(_TAARAB)

from .zim_dancehall import GENRE_MAPPINGS as _ZIM_DANCEHALL
GENRE_MAPPINGS.update(_ZIM_DANCEHALL)

__all__ = ["GENRE_MAPPINGS"]
