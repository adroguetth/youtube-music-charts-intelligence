"""
Artist Splitter
============================================================================
Splits "Artist Names" chart fields into individual artists and roles.

Features
--------
- Recognizes collaboration markers in English, Spanish, Portuguese, French
  and German plus ampersands, `x`/`×`, versus, commas and feature
  abbreviations.
- Replaces brackets with spaces and normalizes all Unicode whitespace before
  matching separators.
- Filters placeholder names before assigning roles.
- Preserves valid single-character alphanumeric artist names.
- Assigns the main role to the first parsed artist and collaborator to the
  rest (`parse_artist_roles`).

Dependencies
------------
- Internal: none.
- External: re, typing (stdlib).
- Downstream: `artist_parser`, `resolver.artist_info`.

Requirements
------------
- Python 3.7+.

Notes
-----
- Separator matching is case-insensitive and spaces are significant, so
  names such as `R&B` are not split by the ampersand rule.
- Punctuated feature markers (`feat.`, `feat:`, `ft.`, `ft:`,
  `featuring.`) also match without a trailing space.
- The splitting logic is permissive; an unusual separator that is not covered
  keeps the full string as a single artist, which is the safest fallback.

Author: Alfonso Droguett
Repository: https://github.com/adroguetth/youtube-music-charts-intelligence
Email: adroguett.consultor@gmail.com
"""

import re
from typing import List, Tuple


# ============================================================================
# ROLES AND SEPARATORS
# ============================================================================
# Roles assigned by `parse_artist_roles`.
MAIN_ARTIST_ROLE = "main"
COLLABORATOR_ROLE = "collaborator"

# Recognized collaboration separators in YouTube Charts "Artist Names"
# fields. Longer/more specific markers must precede shorter/overlapping ones.
# Spaces are significant: `" & "` must not split names such as `"R&B"`, and
# `" x "` must not split single words. Matching is case-insensitive.
_SEPARATORS = [
    " junto con ",
    " junto a ",
    " featuring. ",
    " featuring.",
    " featuring ",
    " feat. ",
    " feat.",
    " feat: ",
    " feat:",
    " feat ",
    " ft. ",
    " ft.",
    " ft: ",
    " ft:",
    " ft ",
    " f/ ",
    " w/ ",
    " presented by ",
    " versus ",
    " vs. ",
    " vs ",
    " with ",
    " & ",
    " and ",
    " y ",
    " e ",
    " con ",
    " com ",
    " avec ",
    " mit ",
    " et ",
    " und ",
    " x ",
    " × ",
    " + ",
    ", ",
    ",",  # Handle commas without trailing space
]

_SEPARATOR_PATTERN = re.compile(
    "|".join(
        re.escape(sep)
        for sep in sorted(_SEPARATORS, key=len, reverse=True)
    ),
    re.IGNORECASE,
)

# Placeholder strings that should be discarded (not real artists).
_PLACEHOLDERS = {
    "various",
    "various artists",
    "unknown",
    "varios",
    "varios artistas",
}


# ============================================================================
# ARTIST LIST SPLITTING
# ============================================================================
def parse_artist_list(artist_names: str) -> List[str]:
    """
    Split a raw "Artist Names" field into individual artist name strings.

    Handles the most common delimiters found in YouTube Charts exports:

    - Explicit features: "feat.", "feat", "ft.", "ft", "featuring", "f/".
    - Multilingual collaboration markers: "with", "w/", "&", "and", "y",
      "e", "con", "com", "avec", "mit", "et", "und", "junto a/con".
    - Other collaborator separators: "x", "×", "+", "vs", "vs.", "versus",
      "presented by".
    - Commas: with or without trailing space.
    - Brackets: parentheses, square brackets, and curly braces are replaced
      with spaces before separator matching, so parenthesized feature markers
      still split and adjacent names do not fuse.

    All Unicode whitespace (including non-breaking spaces) is collapsed to
    plain single spaces before matching. Separator matching is
    case-insensitive and requires the surrounding spaces shown in
    `_SEPARATORS`, so names like `R&B` are not split by the ampersand rule.
    Punctuated feature markers (`feat.`, `feat:`, `ft.`, `ft:`,
    `featuring.`) also match without a trailing space, so
    `"Artist feat.Collab"` is split.

    Placeholders like "various", "various artists", "unknown", "varios",
    and "varios artistas" are discarded.

    Parameters
    ----------
    artist_names : str
        Raw string from the "Artist Names" chart column. May be None.

    Returns
    -------
    list of str
        Individual artist names, whitespace-stripped. Empty strings and
        tokens without alphanumeric characters are discarded;
        single-character alphanumeric names are preserved. Returns an empty
        list if the input is None or empty.
    """
    if not artist_names:
        return []

    # Work on a copy to avoid mutating the caller's string
    text = str(artist_names)

    # Replace brackets with spaces so surrounding tokens do not fuse,
    # then normalize all Unicode whitespace (including non-breaking spaces)
    # so separator patterns can match consistently.
    text = re.sub(r"[\(\)\[\]\{\}]", " ", text)
    text = re.sub(r"\s+", " ", text)

    # Replace all separators with a single pipe character
    text = _SEPARATOR_PATTERN.sub("|", text)

    # Split on the pipe and clean up
    parts = [part.strip() for part in text.split("|")]

    # Drop empty tokens, tokens without alphanumeric characters and
    # placeholders. Single-character alphanumeric names (for example "X")
    # are real artists and must be preserved.
    result = []
    for part in parts:
        if not part or not any(char.isalnum() for char in part):
            continue
        if part.lower() in _PLACEHOLDERS:
            continue
        result.append(part)

    return result


def parse_artist_roles(artist_names: str) -> List[Tuple[str, str]]:
    """
    Split an "Artist Names" field and assign a role to every artist.

    The first parsed artist is the main artist; every subsequent artist is a
    collaborator. Roles are assigned after placeholder filtering, so a
    discarded placeholder never consumes the main-artist role.

    Parameters
    ----------
    artist_names : str
        Raw string from the "Artist Names" chart column. May be None.

    Returns
    -------
    list of tuple
        Pairs `(artist_name, role)` where role is `"main"` for the first
        artist and `"collaborator"` for the rest.
    """
    names = parse_artist_list(artist_names)
    return [
        (name, MAIN_ARTIST_ROLE if index == 0 else COLLABORATOR_ROLE)
        for index, name in enumerate(names)
    ]
