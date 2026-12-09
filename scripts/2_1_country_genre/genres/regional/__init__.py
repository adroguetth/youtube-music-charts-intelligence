"""
Regional Genres - Country and Scene Macro-Genre Tables
============================================================================
Aggregates every regional subpackage (Americas, Europe, Balkans,
Asia, Africa, Oceania) into a single mapping dictionary.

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

from .americas import GENRE_MAPPINGS as _AMERICAS
GENRE_MAPPINGS.update(_AMERICAS)

from .europe import GENRE_MAPPINGS as _EUROPE
GENRE_MAPPINGS.update(_EUROPE)

from .balkans import GENRE_MAPPINGS as _BALKANS
GENRE_MAPPINGS.update(_BALKANS)

from .oriental_asia import GENRE_MAPPINGS as _ORIENTAL_ASIA
GENRE_MAPPINGS.update(_ORIENTAL_ASIA)

from .southeast_asia import GENRE_MAPPINGS as _SOUTHEAST_ASIA
GENRE_MAPPINGS.update(_SOUTHEAST_ASIA)

from .south_asia import GENRE_MAPPINGS as _SOUTH_ASIA
GENRE_MAPPINGS.update(_SOUTH_ASIA)

from .western_asia import GENRE_MAPPINGS as _WESTERN_ASIA
GENRE_MAPPINGS.update(_WESTERN_ASIA)

from .central_asia import GENRE_MAPPINGS as _CENTRAL_ASIA
GENRE_MAPPINGS.update(_CENTRAL_ASIA)

from .north_asia import GENRE_MAPPINGS as _NORTH_ASIA
GENRE_MAPPINGS.update(_NORTH_ASIA)

from .africa import GENRE_MAPPINGS as _AFRICA
GENRE_MAPPINGS.update(_AFRICA)

from .oceania import GENRE_MAPPINGS as _OCEANIA
GENRE_MAPPINGS.update(_OCEANIA)

__all__ = ["GENRE_MAPPINGS"]
