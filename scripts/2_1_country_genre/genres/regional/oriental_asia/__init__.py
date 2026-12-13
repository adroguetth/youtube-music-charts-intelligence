"""
Oriental Asia - Regional Genre Tables
============================================================================
Leaf mapping modules for the oriental asia regional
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

from .k_pop_k_rock import GENRE_MAPPINGS as _K_POP_K_ROCK
GENRE_MAPPINGS.update(_K_POP_K_ROCK)

from .j_pop_j_rock import GENRE_MAPPINGS as _J_POP_J_ROCK
GENRE_MAPPINGS.update(_J_POP_J_ROCK)

from .c_pop_c_rock import GENRE_MAPPINGS as _C_POP_C_ROCK
GENRE_MAPPINGS.update(_C_POP_C_ROCK)

from .hk_pop_hk_rock import GENRE_MAPPINGS as _HK_POP_HK_ROCK
GENRE_MAPPINGS.update(_HK_POP_HK_ROCK)

from .mongolian import GENRE_MAPPINGS as _MONGOLIAN
GENRE_MAPPINGS.update(_MONGOLIAN)

from .tibetan import GENRE_MAPPINGS as _TIBETAN
GENRE_MAPPINGS.update(_TIBETAN)

from .uyghur import GENRE_MAPPINGS as _UYGHUR
GENRE_MAPPINGS.update(_UYGHUR)

from .macanese import GENRE_MAPPINGS as _MACANESE
GENRE_MAPPINGS.update(_MACANESE)

__all__ = ["GENRE_MAPPINGS"]
