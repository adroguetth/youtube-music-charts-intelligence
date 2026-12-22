"""
Genre Resolution Constants
============================================================================
Sentinels, role and source weights and the resolution version.

Features
--------
- Defines the unresolved genre and scene sentinels `MULTI_GENRE` and
  `MULTI_SCENE`.
- Defines the role weights applied to the main artist and collaborators.
- Defines the source multipliers applied to each collaborator vote.
- Defines the version written to every catalog row by Script 2.2.

Dependencies
------------
- Internal: none.
- External: typing (stdlib).
- Downstream: `voting`, `resolution`, `report`, `resolver`, `migration`.

Requirements
------------
- None.

Notes
-----
- Source names are matched as substrings, so `MusicBrainz` and
  `musicbrainz_api` both receive the MusicBrainz multiplier.
- A collaborator without source data weighs 1.0; the role weight is applied
  separately before the source multiplier.
- A single main artist weighs 1.5 and each featured/collaborating artist
  weighs 0.5; this weight participates in the weighted leader step, not in
  the strict canonical majority.

Author: Alfonso Droguett
Repository: https://github.com/adroguetth/youtube-music-charts-intelligence
Email: adroguett.consultor@gmail.com
"""

from typing import Dict

# ============================================================================
# SENTINELS
# ============================================================================
MULTI_GENRE = "Multi-genre"
MULTI_SCENE = "Multi-scene"

# ============================================================================
# RESOLUTION VERSION
# ============================================================================
# Stored in every catalog row so a change in the cascade can trigger a
# targeted repair without reprocessing the whole catalog.
RESOLUTION_VERSION = "v11"

# ============================================================================
# ROLE WEIGHTS
# ============================================================================
# The first credited artist is the main artist; every subsequent artist
# parsed from a collaboration separator is a collaborator.
MAIN_ARTIST_WEIGHT: float = 1.5
COLLABORATOR_WEIGHT: float = 0.5

# ============================================================================
# SOURCE WEIGHTS
# ============================================================================
SOURCE_MULTIPLIERS: Dict[str, float] = {
    "musicbrainz": 1.5,
    "wikidata": 1.3,
    "infobox": 1.2,
}