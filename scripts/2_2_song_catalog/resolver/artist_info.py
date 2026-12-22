"""
Resolver Artist Info
============================================================================
Expands a chart "Artist Names" field into per-artist metadata records.

Features
--------
- Resolves registered acts as a single credit before splitting.
- Splits collaborations into main and collaborator roles.
- Attaches role weights (`1.5` main, `0.5` collaborator) and looked-up
  metadata fields.
- Emits `None` metadata for artists absent from the lookup.

Dependencies
------------
- Internal: `..genres.resolution` (`MAIN_ARTIST_WEIGHT`,
  `COLLABORATOR_WEIGHT`), `..utils.artist_key` (`artist_key`),
  `..utils.artist_splitter` (`MAIN_ARTIST_ROLE`, `COLLABORATOR_ROLE`,
  `parse_artist_roles`), `..storage.models` (`ArtistMetadata`).
- External: typing (stdlib).
- Downstream: `resolver.resolution`, `resolver.__init__`, `migration`.

Requirements
------------
- Python 3.7+.

Notes
-----
- The full raw string is checked first so a registered duo or band whose
  name contains a collaboration marker stays one main artist.
- Unknown artists keep their role and weight so they still count in the
  country majority.

Author: Alfonso Droguett
Repository: https://github.com/adroguetth/youtube-music-charts-intelligence
Email: adroguett.consultor@gmail.com
"""

from typing import Dict, List

from ..genres.resolution import (
    COLLABORATOR_WEIGHT,
    MAIN_ARTIST_WEIGHT,
)
from ..storage.models import ArtistMetadata
from ..utils.artist_key import artist_key
from ..utils.artist_splitter import (
    COLLABORATOR_ROLE,
    MAIN_ARTIST_ROLE,
    parse_artist_roles,
)


# ============================================================================
# ARTIST INFO RESOLUTION
# ============================================================================
def get_artist_info(
    artist_names: str,
    artist_lookup: Dict[str, ArtistMetadata],
) -> List[Dict]:
    """
    Resolve each artist in a track's "Artist Names" field against the lookup
    dict.

    The full raw string is checked first so registered acts whose names
    contain collaboration markers (for example `Felipe e Rodrigo`) resolve
    as a single credit. Only when the full string is absent from the lookup
    is it split with `parse_artist_roles()`.

    Parameters
    ----------
    artist_names : str
        Raw "Artist Names" string from the chart row.
    artist_lookup : dict
        Dict returned by `load_artist_lookup()`, mapping normalized names to
        `ArtistMetadata(country, genre, macro_genre, source)`.

    Returns
    -------
    list of dict
        One entry per artist with keys `'name'`, `'country'`, `'genre'`,
        `'macro_genre'`, `'source'`, `'role'` and `'weight'`. The first
        credited artist has role `"main"` and weight 1.5; every following
        artist has role `"collaborator"` and weight 0.5. Artists not found
        in the lookup get `None` for every metadata field but keep their
        role and weight.
    """
    whole_key = artist_key(artist_names)
    if whole_key and artist_lookup.get(whole_key) is not None:
        credits = [(str(artist_names).strip(), MAIN_ARTIST_ROLE)]
    else:
        credits = parse_artist_roles(artist_names)
    if not credits:
        return []

    result = []
    for name, role in credits:
        weight = (
            COLLABORATOR_WEIGHT
            if role == COLLABORATOR_ROLE
            else MAIN_ARTIST_WEIGHT
        )
        metadata = artist_lookup.get(artist_key(name))
        if metadata is None:
            result.append(
                {
                    "name": name,
                    "country": None,
                    "genre": None,
                    "macro_genre": None,
                    "source": None,
                    "role": role,
                    "weight": weight,
                }
            )
            continue
        result.append(
            {
                "name": name,
                "country": metadata.country,
                "genre": metadata.genre,
                "macro_genre": metadata.macro_genre,
                "source": metadata.source,
                "role": role,
                "weight": weight,
            }
        )
    return result
