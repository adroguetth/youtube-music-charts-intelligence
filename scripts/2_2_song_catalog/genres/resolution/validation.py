"""
Genre Resolution Validation
============================================================================
Consistency checks for the shared taxonomy and the scene tables.

Features
--------
- Checks that `GENRE_TO_MACRO` uses only registered macro-genres.
- Checks that every `GENRE_HIERARCHY` label is a registered macro-genre.
- Checks that `GENRE_HIERARCHY` and `COUNTRY_TO_CONTINENT` cover the same
  countries.
- Checks scene and region coverage against `macro_levels`.
- Checks that every scene value is a non-empty string.

Dependencies
------------
- Internal: `..` (`GENRE_TO_MACRO`, `GLOBAL_MACROS`, `MACRO_GENRES`,
  `MACRO_REGIONS`), `..macro_levels` (`MACRO_TO_SCENE`, `REGION_TO_SCENE`),
  `...dictionaries.continent_map` (`COUNTRY_TO_CONTINENT`),
  `...dictionaries.genre_hierarchy` (`GENRE_HIERARCHY`), `.constants`.
- External: typing (stdlib).
- Downstream: `report`.

Requirements
------------
- None.

Notes
-----
- Returns a list of warnings; an empty list means the taxonomy is
  consistent.
- The function does not raise and does not mutate any table.

Author: Alfonso Droguett
Repository: https://github.com/adroguetth/youtube-music-charts-intelligence
Email: adroguett.consultor@gmail.com
"""

from typing import List

from ...dictionaries.continent_map import COUNTRY_TO_CONTINENT
from ...dictionaries.genre_hierarchy import GENRE_HIERARCHY
from .. import GENRE_TO_MACRO, GLOBAL_MACROS, MACRO_GENRES, MACRO_REGIONS
from ..macro_levels import MACRO_TO_SCENE, REGION_TO_SCENE
from .constants import MULTI_GENRE, MULTI_SCENE


# ============================================================================
# TAXONOMY VALIDATION
# ============================================================================
def validate_taxonomy() -> List[str]:
    """Return warnings for inconsistencies in the taxonomy and scenes."""
    warnings: List[str] = []
    known_macros = set(MACRO_GENRES)

    unknown_macros = set(GENRE_TO_MACRO.values()) - known_macros
    if unknown_macros:
        warnings.append(
            "GENRE_TO_MACRO uses macros outside MACRO_GENRES: "
            f"{sorted(unknown_macros)}"
        )

    if set(MACRO_TO_SCENE) != set(GLOBAL_MACROS):
        missing = set(GLOBAL_MACROS) - set(MACRO_TO_SCENE)
        extra = set(MACRO_TO_SCENE) - set(GLOBAL_MACROS)
        warnings.append(
            "MACRO_TO_SCENE must cover GLOBAL_MACROS exactly "
            f"(missing={sorted(missing)}, extra={sorted(extra)})"
        )

    expected_regions = set(MACRO_REGIONS.values()) - {"Global"}
    if set(REGION_TO_SCENE) != expected_regions:
        missing = expected_regions - set(REGION_TO_SCENE)
        extra = set(REGION_TO_SCENE) - expected_regions
        warnings.append(
            "REGION_TO_SCENE must cover MACRO_REGIONS exactly "
            f"(missing={sorted(missing)}, extra={sorted(extra)})"
        )

    if MULTI_GENRE in GENRE_TO_MACRO:
        warnings.append(f"GENRE_TO_MACRO: sentinel '{MULTI_GENRE}' is mapped")

    invalid_hierarchy = sorted(
        {label for labels in GENRE_HIERARCHY.values() for label in labels}
        - known_macros
    )
    if invalid_hierarchy:
        warnings.append(
            "GENRE_HIERARCHY uses labels outside MACRO_GENRES: "
            f"{invalid_hierarchy}"
        )

    missing_continents = sorted(
        set(GENRE_HIERARCHY) - set(COUNTRY_TO_CONTINENT)
    )
    if missing_continents:
        warnings.append(
            "GENRE_HIERARCHY countries missing from COUNTRY_TO_CONTINENT: "
            f"{missing_continents}"
        )

    missing_hierarchy = sorted(
        set(COUNTRY_TO_CONTINENT) - set(GENRE_HIERARCHY)
    )
    if missing_hierarchy:
        warnings.append(
            "COUNTRY_TO_CONTINENT countries missing from GENRE_HIERARCHY: "
            f"{missing_hierarchy}"
        )

    scenes = list(MACRO_TO_SCENE.items()) + list(REGION_TO_SCENE.items())
    for key, scene in scenes:
        if not isinstance(scene, str) or not scene:
            warnings.append(f"scene table: '{key}' has an empty scene")
    if not isinstance(MULTI_SCENE, str) or not MULTI_SCENE:
        warnings.append("MULTI_SCENE must be a non-empty string")

    return warnings