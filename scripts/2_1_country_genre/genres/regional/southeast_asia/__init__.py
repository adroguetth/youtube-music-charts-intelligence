"""
Southeast Asia - Regional Genre Tables
============================================================================
Leaf mapping modules for the southeast asia regional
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

from .t_pop_t_rock import GENRE_MAPPINGS as _T_POP_T_ROCK
GENRE_MAPPINGS.update(_T_POP_T_ROCK)

from .v_pop_v_rock import GENRE_MAPPINGS as _V_POP_V_ROCK
GENRE_MAPPINGS.update(_V_POP_V_ROCK)

from .opm import GENRE_MAPPINGS as _OPM
GENRE_MAPPINGS.update(_OPM)

from .indonesian_pop_dangdut import GENRE_MAPPINGS as _INDONESIAN_POP_DANGDUT
GENRE_MAPPINGS.update(_INDONESIAN_POP_DANGDUT)

from .malaysian_pop import GENRE_MAPPINGS as _MALAYSIAN_POP
GENRE_MAPPINGS.update(_MALAYSIAN_POP)

from .singaporean_pop import GENRE_MAPPINGS as _SINGAPOREAN_POP
GENRE_MAPPINGS.update(_SINGAPOREAN_POP)

from .bruneian_pop_rock import GENRE_MAPPINGS as _BRUNEIAN_POP_ROCK
GENRE_MAPPINGS.update(_BRUNEIAN_POP_ROCK)

from .timorese_pop_rock import GENRE_MAPPINGS as _TIMORESE_POP_ROCK
GENRE_MAPPINGS.update(_TIMORESE_POP_ROCK)

from .burmese_pop_rock import GENRE_MAPPINGS as _BURMESE_POP_ROCK
GENRE_MAPPINGS.update(_BURMESE_POP_ROCK)

from .lao_pop_rock import GENRE_MAPPINGS as _LAO_POP_ROCK
GENRE_MAPPINGS.update(_LAO_POP_ROCK)

from .cambodian_pop_rock import GENRE_MAPPINGS as _CAMBODIAN_POP_ROCK
GENRE_MAPPINGS.update(_CAMBODIAN_POP_ROCK)

from .hmong_pop_rock import GENRE_MAPPINGS as _HMONG_POP_ROCK
GENRE_MAPPINGS.update(_HMONG_POP_ROCK)

from .papuan_pop_rock import GENRE_MAPPINGS as _PAPUAN_POP_ROCK
GENRE_MAPPINGS.update(_PAPUAN_POP_ROCK)

from .karen_pop_rock import GENRE_MAPPINGS as _KAREN_POP_ROCK
GENRE_MAPPINGS.update(_KAREN_POP_ROCK)

__all__ = ["GENRE_MAPPINGS"]
