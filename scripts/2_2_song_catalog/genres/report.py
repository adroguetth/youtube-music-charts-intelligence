"""
Genre Resolution Report
============================================================================
Diagnostic report for the shared taxonomy, scene tables and voting metadata.

Features
--------
- Prints taxonomy size, macro/region coverage and scene counts.
- Prints the role weights and source multipliers used by resolution.
- Runs `validate_taxonomy()` and reports warnings or a clean result.
- Returns a non-zero exit code when validation finds an inconsistency.

Dependencies
------------
- Internal: `..` (`GENRE_MAPPINGS`, `GENRE_TO_MACRO`, `MACRO_GENRES`),
  `.macro_levels` (`GLOBAL_MACROS`, `MACRO_REGIONS`, `MACRO_TO_SCENE`,
  `REGION_TO_SCENE`), `.resolution.constants`
  (`RESOLUTION_VERSION`, `MAIN_ARTIST_WEIGHT`, `COLLABORATOR_WEIGHT`,
  `SOURCE_MULTIPLIERS`), `.resolution.validation`.
- External: none.
- Downstream: `__main__`.

Requirements
------------
- None.

Notes
-----
- This is the module entry point:
  `python3 -m scripts.2_2_song_catalog.genres.report`.
- The resolver does not import this module; it is diagnostic only.
- Exit code is `0` when the taxonomy is consistent and `1` otherwise.

Author: Alfonso Droguett
Repository: https://github.com/adroguetth/youtube-music-charts-intelligence
Email: adroguett.consultor@gmail.com
"""

from . import GENRE_MAPPINGS, GENRE_TO_MACRO, MACRO_GENRES
from .macro_levels import (
    GLOBAL_MACROS,
    MACRO_REGIONS,
    MACRO_TO_SCENE,
    REGION_TO_SCENE,
)
from .resolution.constants import (
    COLLABORATOR_WEIGHT,
    MAIN_ARTIST_WEIGHT,
    RESOLUTION_VERSION,
    SOURCE_MULTIPLIERS,
)
from .resolution.validation import validate_taxonomy


# ============================================================================
# ENTRY POINT
# ============================================================================
def main() -> int:
    """Print the taxonomy diagnostic and return the validation status."""
    print("GENRE RESOLUTION TAXONOMY REPORT")
    print(
        "taxonomy:",
        len(GENRE_MAPPINGS),
        "variants |",
        len(GENRE_TO_MACRO),
        "canonical genres |",
        len(MACRO_GENRES),
        "macros",
    )
    print(
        "regions :",
        len(MACRO_REGIONS) - len(GLOBAL_MACROS),
        "regional macros +",
        len(GLOBAL_MACROS),
        "global macros |",
        len(REGION_TO_SCENE),
        "region scenes +",
        len(MACRO_TO_SCENE),
        "global scenes",
    )
    print(
        "display :",
        len(set(MACRO_TO_SCENE.values()) | set(REGION_TO_SCENE.values())),
        "unique scene labels",
    )
    print(
        "voting  : main x"
        f"{MAIN_ARTIST_WEIGHT}, collaborator x{COLLABORATOR_WEIGHT};",
        "sources:",
        ", ".join(
            f"{name} x{multiplier}"
            for name, multiplier in SOURCE_MULTIPLIERS.items()
        ),
    )
    print(f"version : {RESOLUTION_VERSION}")

    warnings = validate_taxonomy()
    if warnings:
        print("\nTAXONOMY WARNINGS")
        for warning in warnings:
            print("  !", warning)
        print(f"\nRESULT: {len(warnings)} taxonomy warning(s)")
        return 1

    print("\nTAXONOMY OK: labels, macros, scenes and regions agree")
    print("RESULT: taxonomy valid")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
