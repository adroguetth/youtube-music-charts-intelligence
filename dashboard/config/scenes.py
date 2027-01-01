"""
Scenes
============================================================================
Musical scene taxonomy used to group genre blocks by market.

Features
--------
- GLOBAL_SCENES: the seven scenes shared by every market.
- REGIONAL_SCENES: the eleven regional scenes resolved from continent/region.
- MARKET_TIERS: per-market red (home) and blue (secondary) scene tiers.
- group_for_scene(): maps a genre_scene value to red, blue, green or other.
- legend_entries(): ordered (group, i18n key) pairs for the treemap legend.
- has_market_scenes(): whether a market uses scene-based coloring.

Dependencies
------------
- Internal: none.
- External: none.
- Downstream: utils.calculations, components.charts, app.py.

Requirements
------------
- None.

Notes
-----
- The scene labels mirror scripts/2_2_song_catalog/genres/macro_levels.py:
  GLOBAL_SCENES comes from MACRO_TO_SCENE and REGIONAL_SCENES from
  REGION_TO_SCENE. genre_scene is read from the weekly enriched table.
- MARKET_TIERS maps each country market to its red then blue tier. Green is
  every remaining regional scene; other covers Multi-scene, Other, blank and
  unknown scenes.
- Global has no tier entry and keeps the original red-shade treemap.
- Labels are resolved with i18n keys; this module never holds UI copy.

Author: Alfonso Droguett
Repository: https://github.com/adroguetth/youtube-music-charts-intelligence
Email: adroguett.consultor@gmail.com
"""

# ============================================================================
# TAXONOMY
# ============================================================================
LATIN_SCENE = "Latin"

# Regional scenes close to the UK market: African and Asian pop scenes.
AFRICA_ASIA_SCENES = frozenset(
    {
        "African Pop",
        "East Asian Pop",
        "Southeast Asian Pop",
        "South Asian Pop",
        "West Asian Pop",
        "Central Asian Pop",
        "North Asian Pop",
    }
)

GLOBAL_SCENES = frozenset(
    {
        "Global Pop/Rock",
        "Jazz & Blues",
        "Urban",
        "Electronic",
        "Folk & Country",
        "Classical",
        "Soundtrack",
    }
)

REGIONAL_SCENES = frozenset(
    {
        "Latin",
        "European Pop",
        "Balkan Pop",
        "East Asian Pop",
        "Southeast Asian Pop",
        "South Asian Pop",
        "West Asian Pop",
        "Central Asian Pop",
        "North Asian Pop",
        "African Pop",
        "Oceanian Pop",
    }
)

MULTI_SCENE = "Multi-scene"

# Every non-global scene, used by the UK "Other scenes" breakdown: regional
# scenes (Latin, African, Asian, European, Oceanian...) plus Multi-scene.
OTHER_SCENES = REGIONAL_SCENES | frozenset({MULTI_SCENE})

# ============================================================================
# SCENE GROUPS
# ============================================================================
SCENE_RED_GROUP = "red"
SCENE_BLUE_GROUP = "blue"
SCENE_GREEN_GROUP = "green"
SCENE_OTHER_GROUP = "other"

# Ordered as the legend displays them.
SCENE_GROUPS = (
    SCENE_RED_GROUP,
    SCENE_BLUE_GROUP,
    SCENE_GREEN_GROUP,
    SCENE_OTHER_GROUP,
)

# ============================================================================
# MARKET TIERS
# ============================================================================
# Each tier names a set of scenes; red is the market's home scene(s), blue
# the secondary scene(s) and green the remaining regional scenes.
_TIERS = {
    "global": GLOBAL_SCENES,
    "latin": frozenset({"Latin"}),
    "european": frozenset({"European Pop"}),
    "africa_asia": AFRICA_ASIA_SCENES,
    "south_asian": frozenset({"South Asian Pop"}),
    "east_asian": frozenset({"East Asian Pop"}),
}

# Market key -> (red tier, blue tier) or (red, blue, green) when a market
# names its third tier explicitly; otherwise green is every remaining
# regional scene. Matches constants.ACTIVE_COUNTRIES minus the global default.
MARKET_TIERS = {
    "br": ("latin", "global"),
    "co": ("latin", "global"),
    "in": ("south_asian", "global"),
    "jp": ("east_asian", "global"),
    "kr": ("east_asian", "global"),
    "mx": ("latin", "global"),
    "us": ("global", "latin"),
    "gb": ("global", "africa_asia", "latin"),
}

# Tier name -> i18n key for the legend label.
_TIER_LABEL_KEYS = {
    "global": "scene_global",
    "latin": "scene_latin",
    "european": "scene_european",
    "africa_asia": "scene_africa_asia",
    "south_asian": "scene_south_asian",
    "east_asian": "scene_east_asian",
}

_GREEN_LABEL_KEY = "scene_other_regional"
_GREEN_TIER_LABEL_KEYS = {
    "latin": "scene_latin_scenes",
}
_OTHER_LABEL_KEY = "genre_other"

# Markets whose Top genres red group is the global scenes (plus Multi-genre).
# Their blue group is the market's proximity scenes (US: Latin; GB: Africa/Asia)
# and green is every other world scene.
MARKET_SECONDARY_SCENES = {
    "us": frozenset({LATIN_SCENE}),
    "gb": AFRICA_ASIA_SCENES,
}

_TIERS_FOLDED = {
    tier: frozenset(scene.casefold() for scene in values)
    for tier, values in _TIERS.items()
}
_REGIONAL_FOLDED = frozenset(
    scene.casefold() for scene in REGIONAL_SCENES
)


# ============================================================================
# PUBLIC API
# ============================================================================
def has_market_scenes(market) -> bool:
    """Return True when ``market`` uses scene-based treemap coloring."""
    return market in MARKET_TIERS


def group_for_scene(scene, market):
    """
    Return the scene group for ``scene`` in ``market``.

    Parameters
    ----------
    scene : object
        Raw genre_scene value from the weekly table. Missing, blank,
        Multi-scene and unknown values fall into the other group.
    market : str or None
        Market key; markets without scene tiers return None.

    Returns
    -------
    str or None
        One of SCENE_GROUPS for a market with scene tiers, otherwise None.
    """
    tiers = MARKET_TIERS.get(market)
    if tiers is None:
        return None
    value = str(scene).strip().casefold()
    primary, secondary = tiers[0], tiers[1]
    if value in _TIERS_FOLDED[primary]:
        return SCENE_RED_GROUP
    if value in _TIERS_FOLDED[secondary]:
        return SCENE_BLUE_GROUP
    if len(tiers) > 2:
        if value in _TIERS_FOLDED[tiers[2]]:
            return SCENE_GREEN_GROUP
        return SCENE_OTHER_GROUP
    if value in _REGIONAL_FOLDED:
        return SCENE_GREEN_GROUP
    return SCENE_OTHER_GROUP


def legend_entries(market):
    """
    Return the ordered legend entries for ``market``.

    Each entry is a ``(scene_group, i18n_key)`` pair: red, blue, green and
    other. Markets without scene tiers return an empty list.
    """
    tiers = MARKET_TIERS.get(market)
    if tiers is None:
        return []
    primary, secondary = tiers[0], tiers[1]
    green_key = (
        _GREEN_TIER_LABEL_KEYS.get(tiers[2], _TIER_LABEL_KEYS[tiers[2]])
        if len(tiers) > 2
        else _GREEN_LABEL_KEY
    )
    return [
        (SCENE_RED_GROUP, _TIER_LABEL_KEYS[primary]),
        (SCENE_BLUE_GROUP, _TIER_LABEL_KEYS[secondary]),
        (SCENE_GREEN_GROUP, green_key),
        (SCENE_OTHER_GROUP, _OTHER_LABEL_KEY),
    ]
