"""
Dictionaries
============================================================================
Static country and genre priority data used by the resolver.

Features
--------
- Re-exports `COUNTRY_TO_CONTINENT`, `GENRE_HIERARCHY`, `DEFAULT_GENRE`
  and `DEFAULT_COUNTRY`.
- Keeps data modules free of resolution logic.

Dependencies
------------
- Internal: `.continent_map`, `.genre_hierarchy`.
- External: typing (stdlib).
- Downstream: `resolver`, `genres.resolution.validation`.

Requirements
------------
- Python 3.7+.

Notes
-----
- Countries and macro labels must stay aligned; `validate_taxonomy()` checks
  both dictionaries at runtime.

Author: Alfonso Droguett
Repository: https://github.com/adroguetth/youtube-music-charts-intelligence
Email: adroguett.consultor@gmail.com
"""

from .continent_map import COUNTRY_TO_CONTINENT
from .genre_hierarchy import DEFAULT_COUNTRY, DEFAULT_GENRE, GENRE_HIERARCHY


# ============================================================================
# PUBLIC API
# ============================================================================
__all__ = [
    "COUNTRY_TO_CONTINENT",
    "GENRE_HIERARCHY",
    "DEFAULT_GENRE",
    "DEFAULT_COUNTRY",
]
