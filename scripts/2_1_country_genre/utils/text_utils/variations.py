"""
Artist Name Variations
============================================================================
Generate typographic and prefix-stripped variants of artist names to
maximize match rates across heterogeneous data sources.

Chart data, external APIs, and AI fallbacks rarely agree on the exact
spelling of an artist name: accents may be missing, dots may be added or
dropped, and prefixes (`"DJ"`, `"Lil"`, `"The"`) may be present in one
source and absent in another.

Features
--------
- Accent removal via Unicode NFD decomposition and nonspacing-mark
  filtering.
- Dot and hyphen variants.
- Prefix removal for common artist prefixes.
- A combined, ranked variation list capped at 15 entries.

Dependencies
------------
- External: re, unicodedata, typing (stdlib).

Author: Alfonso Droguett
Repository: https://github.com/adroguetth/youtube-music-charts-intelligence
Email: adroguett.consultor@gmail.com
"""

import re
import unicodedata
from typing import List

_MAX_VARIATIONS = 15
_MIN_VARIATION_LENGTH = 2

# Common prefixes in artist names that may be removed for broader matching.
# Maps prefix base (lowercase) to the casing variants to recognize.
ARTIST_PREFIXES = {
    "dj": ["DJ", "Dj", "dj"],
    "mc": ["MC", "Mc", "mc"],
    "lil": ["Lil", "lil", "LIL"],
    "young": ["Young", "young"],
    "big": ["Big", "big"],
    "the": ["The", "the", "THE"],
    "los": ["Los", "los"],
    "las": ["Las", "las"],
    "el": ["El", "el"],
    "la": ["La", "la"],
}


def generate_name_variations(name: str) -> List[str]:
    """
    Generate basic typographic variations of an artist name.

    The variations are:

    - The original name.
    - Accent-stripped form (if different).
    - Dot-stripped form (if different).
    - Dot- and space-stripped form (compact, if dot-stripped differs).
    - Hyphen-replaced-by-space form (if different).

    Parameters
    ----------
    name : str
        Original artist name.

    Returns
    -------
    list of str
        Unique name variations, starting with the original.

    Notes
    -----
    - Accent removal uses Unicode NFD decomposition and drops characters
      in category `Mn` (nonspacing marks). Safe for Latin scripts.
    - Deduplication uses `dict.fromkeys()` to preserve order.
    """
    variations = [name]

    # --- Accent removal ---
    no_accents = "".join(
        c
        for c in unicodedata.normalize("NFD", name)
        if unicodedata.category(c) != "Mn"
    )
    if no_accents != name:
        variations.append(no_accents)

    # --- Dot removal (with and without internal spaces) ---
    no_dots = name.replace(".", "")
    if no_dots != name:
        variations.append(no_dots)
        variations.append(no_dots.replace(" ", ""))

    # --- Hyphen replacement ---
    no_hyphens = name.replace("-", " ")
    if no_hyphens != name:
        variations.append(no_hyphens)

    return list(dict.fromkeys(variations))


def remove_artist_prefixes(name: str) -> List[str]:
    """
    Remove common prefixes (DJ, MC, Lil, The, etc.) from a name.

    Each prefix variant in `ARTIST_PREFIXES` is matched at the **start**
    of the name via `^prefix\\s+`, and a variation is emitted without it.

    Parameters
    ----------
    name : str
        Artist name.

    Returns
    -------
    list of str
        Unique variations with prefixes removed, starting with the
        original name.

    Notes
    -----
    - Prefix removal is **non-recursive**: `"DJ Lil Wayne"` yields
      `"Lil Wayne"` (DJ removed) but does not further remove `"Lil"`.
      Callers needing full chains should use `generate_all_variations()`.
    - The prefix must be followed by whitespace; `"LilWayne"` (no space)
      is not modified.
    """
    variations = [name]

    for prefix_base, variants in ARTIST_PREFIXES.items():
        for variant in variants:
            pattern = r"^" + re.escape(variant) + r"\s+"
            if re.match(pattern, name):
                without_prefix = re.sub(pattern, "", name)
                if without_prefix:
                    variations.append(without_prefix)

    return list(dict.fromkeys(variations))


def generate_all_variations(name: str) -> List[str]:
    """
    Generate an extensive ranked list of name variations.

    Combines accent removal, dot removal, hyphen replacement, and prefix
    removal in a two-pass fashion: each base variation is generated, then
    prefixes are removed from it, then variations are regenerated on the
    prefix-stripped form.

    Parameters
    ----------
    name : str
        Original artist name.

    Returns
    -------
    list of str
        Up to `_MAX_VARIATIONS` (15) unique variations, starting with the
        original name, then all others sorted by descending length.

    Notes
    -----
    - The two-pass iteration catches chains like
      `"DJ Beyoncé"` → `"DJ Beyonce"` → `"Beyonce"`.
    - The list is capped at 15 entries to bound downstream lookup cost.
    - Variations shorter than `_MIN_VARIATION_LENGTH` (2) are dropped to
      avoid single-character noise.
    - Ordering after the original is by descending length, so longer
      (more specific) variations appear first.
    """
    all_vars = set()

    # --- Pass 1: typographic variations + prefix removal + re-variation ---
    for var in generate_name_variations(name):
        all_vars.add(var)
        for no_prefix in remove_artist_prefixes(var):
            all_vars.add(no_prefix)
            for var2 in generate_name_variations(no_prefix):
                all_vars.add(var2)

    # --- Rank: original first, then by descending length ---
    result = [name]
    for var in sorted(all_vars - {name}, key=len, reverse=True):
        if var and len(var) >= _MIN_VARIATION_LENGTH:
            result.append(var)

    return result[:_MAX_VARIATIONS]
