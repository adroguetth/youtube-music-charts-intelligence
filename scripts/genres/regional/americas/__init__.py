"""
Americas - Regional Genre Tables
============================================================================
Leaf mapping modules for the americas regional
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

from .reggaeton_trap_latino import GENRE_MAPPINGS as _REGGAETON_TRAP_LATINO
GENRE_MAPPINGS.update(_REGGAETON_TRAP_LATINO)

from .dancehall_reggae import GENRE_MAPPINGS as _DANCEHALL_REGGAE
GENRE_MAPPINGS.update(_DANCEHALL_REGGAE)

from .bachata import GENRE_MAPPINGS as _BACHATA
GENRE_MAPPINGS.update(_BACHATA)

from .cumbia import GENRE_MAPPINGS as _CUMBIA
GENRE_MAPPINGS.update(_CUMBIA)

from .calypso_soca import GENRE_MAPPINGS as _CALYPSO_SOCA
GENRE_MAPPINGS.update(_CALYPSO_SOCA)

from .tropical_salsa_merengue_bolero import GENRE_MAPPINGS as _TROPICAL_SALSA_MERENGUE_BOLERO
GENRE_MAPPINGS.update(_TROPICAL_SALSA_MERENGUE_BOLERO)

from .brazilian_regional import GENRE_MAPPINGS as _BRAZILIAN_REGIONAL
GENRE_MAPPINGS.update(_BRAZILIAN_REGIONAL)

from .funk_brasileiro import GENRE_MAPPINGS as _FUNK_BRASILEIRO
GENRE_MAPPINGS.update(_FUNK_BRASILEIRO)

from .regional_mexicano import GENRE_MAPPINGS as _REGIONAL_MEXICANO
GENRE_MAPPINGS.update(_REGIONAL_MEXICANO)

from .vallenato import GENRE_MAPPINGS as _VALLENATO
GENRE_MAPPINGS.update(_VALLENATO)

from .tango import GENRE_MAPPINGS as _TANGO
GENRE_MAPPINGS.update(_TANGO)

__all__ = ["GENRE_MAPPINGS"]
