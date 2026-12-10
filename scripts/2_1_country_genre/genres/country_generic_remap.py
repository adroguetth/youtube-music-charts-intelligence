"""
Country Generic Remap
============================================================================
Resolve a global generic macro to the local macro of a country's music scene.

A source may label an artist as just `Pop` or `Rock`. For some countries the
same generic word means the local scene (`Pop` in India is `Indian Pop`,
`Pop` in South Korea is `K-Pop/K-Rock`). `COUNTRY_SPECIFIC_RULES` already
stores the target macro in `map_generic_to`; this module owns the single
decision used by every path that receives a generic label, so structured
sources, AI fallbacks and weighted voting all agree.

The remap is deliberately narrow:

- Only macros in `GENERIC_MACROS` are candidates.
- `map_generic_from` can restrict the remap to specific generic macros.
  India uses `["Pop"]`, so Indian `Rock` and `Hip-Hop/Rap` keep their own
  macro instead of being absorbed into `Indian Pop`.
- Countries without a `map_generic_to` rule return `None`; the caller keeps
  the original macro.

Features
--------
- Single source of truth for generic-to-local macro remapping.
- Optional per-country allow-list (`map_generic_from`).
- Pure function: no I/O, no side effects.

Dependencies
------------
- Internal: `.macro_genres` (GENERIC_MACROS),
  `.regional_macros` (COUNTRY_SPECIFIC_RULES).
- External: typing (stdlib).

Author: Alfonso Droguett
Repository: https://github.com/adroguetth/youtube-music-charts-intelligence
Email: adroguett.consultor@gmail.com
"""

from typing import Optional

from .macro_genres import GENERIC_MACROS
from .regional_macros import COUNTRY_SPECIFIC_RULES


def country_generic_macro(
    macro: Optional[str],
    country: Optional[str],
) -> Optional[str]:
    """
    Return the country-specific macro for a generic macro, or None.

    Parameters
    ----------
    macro : str or None
        Macro-genre derived from a canonical genre.
    country : str or None
        Resolved artist country.

    Returns
    -------
    str or None
        The local macro (for example `Indian Pop` for `Pop` in India) when
        the country defines `map_generic_to` and the macro is allowed by
        `map_generic_from`. `None` means "keep the original macro".
    """
    if not macro or not country:
        return None

    rule = COUNTRY_SPECIFIC_RULES.get(country)
    if not rule:
        return None

    target = rule.get("map_generic_to")
    if not target:
        return None

    allowed = rule.get("map_generic_from", GENERIC_MACROS)
    if macro in GENERIC_MACROS and macro in allowed:
        return target

    return None
