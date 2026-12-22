"""
Genre Resolution Normalization
============================================================================
Canonicalization of raw genre labels against the shared taxonomy.

Features
--------
- Normalizes case, whitespace and edge punctuation.
- Resolves exact keys, hyphen/space variants and whole-token substrings.
- Bridges Script 2.1 macro-genre labels to a canonical genre of that macro.
- Returns `None` for empty, stopword or unknown labels.

Dependencies
------------
- Internal: `..` (`GENRE_MAPPINGS`, `GENRE_STOPWORDS`, `GENRE_TO_MACRO`).
- External: re, typing (stdlib).
- Downstream: `resolution`, `resolver`.

Requirements
------------
- None.

Notes
-----
- Script 2.1's `genre_detector` package imports AI clients, so it cannot be
  reused here. This module reproduces its lookup cascade with the shared
  data.
- Labels are not rewritten: `GENRE_MAPPINGS` already maps every raw variant
  to a canonical genre.
- Variants are scanned longest-first and matched on whole tokens to avoid
  partial-word hits.
- Script 2.1 stores a macro label when the detailed genre is still missing.
  `canonicalize_metadata` accepts those labels and falls back to the first
  canonical genre registered for the macro, mirroring 2.1's representative
  rule. `canonicalize` keeps its strict raw-label contract.
- Labels outside both the official macro list and the canonical taxonomy
  (for example legacy `Otro` or a misspelled macro such as
  `Regional Mexican`) return `None`; the resolver excludes them from
  evidence and reports them as `UNKNOWN:<raw>`.

Author: Alfonso Droguett
Repository: https://github.com/adroguetth/youtube-music-charts-intelligence
Email: adroguett.consultor@gmail.com
"""

import re
from typing import Optional

from .. import GENRE_MAPPINGS, GENRE_STOPWORDS, GENRE_TO_MACRO

# ============================================================================
# TEXT NORMALIZATION
# ============================================================================
_EDGE_PUNCTUATION = ".,;:¿?¡!()[]\"'«»…–—"


def normalize_text(text: str) -> str:
    """Lowercase, collapse whitespace and strip edge punctuation."""
    if not text:
        return ""
    text = text.lower().strip()
    text = re.sub(r"\s+", " ", text)
    return text.strip(_EDGE_PUNCTUATION)


# ============================================================================
# CANONICAL LOOKUP
# ============================================================================
_CANONICAL_BY_NORMALIZED = {
    normalize_text(canonical): canonical for canonical in GENRE_TO_MACRO
}
_SORTED_GENRE_VARIANTS = sorted(GENRE_MAPPINGS, key=len, reverse=True)
_MACRO_BY_NORMALIZED = {
    normalize_text(macro): macro for macro in set(GENRE_TO_MACRO.values())
}
_REPRESENTATIVE_BY_MACRO = {}
for _macro, _canonical, _variant in GENRE_MAPPINGS.values():
    _REPRESENTATIVE_BY_MACRO.setdefault(_macro, _canonical)


def _label_in_text(label: str, text: str) -> bool:
    """Return True when `label` appears in `text` as whole tokens."""
    pattern = r"(?<![a-z0-9])" + re.escape(label) + r"(?![a-z0-9])"
    return re.search(pattern, text) is not None


def canonicalize(raw_genre: str) -> Optional[str]:
    """
    Resolve a raw genre label to a canonical genre from the shared taxonomy.

    Returns None when the label is empty, a stopword or unknown.
    """
    if not raw_genre:
        return None

    text_norm = normalize_text(raw_genre)
    if not text_norm or text_norm in GENRE_STOPWORDS:
        return None

    if text_norm in GENRE_MAPPINGS:
        return GENRE_MAPPINGS[text_norm][1]

    text_no_hyphen = text_norm.replace("-", " ")
    text_with_hyphen = text_norm.replace(" ", "-")

    for candidate in dict.fromkeys((text_norm, text_no_hyphen)):
        canonical = _CANONICAL_BY_NORMALIZED.get(candidate)
        if canonical:
            return canonical

    if text_no_hyphen != text_norm and text_no_hyphen in GENRE_MAPPINGS:
        return GENRE_MAPPINGS[text_no_hyphen][1]

    if text_with_hyphen != text_norm and text_with_hyphen in GENRE_MAPPINGS:
        return GENRE_MAPPINGS[text_with_hyphen][1]

    for genre_variant in _SORTED_GENRE_VARIANTS:
        if len(genre_variant) > 3 and _label_in_text(genre_variant, text_norm):
            return GENRE_MAPPINGS[genre_variant][1]

    return None


# ============================================================================
# METADATA LABEL LOOKUP
# ============================================================================
def canonicalize_metadata(raw_label: str) -> Optional[str]:
    """
    Resolve a Script 2.1 artist genre field to a canonical genre.

    A value that is already a detailed genre uses the regular lookup. A
    macro-genre label keeps its own canonical match when that match belongs
    to the same macro, otherwise the macro's first registered canonical
    genre is used as its representative.
    """
    text_norm = normalize_text(raw_label)
    macro = _MACRO_BY_NORMALIZED.get(text_norm)
    if macro is None:
        return canonicalize(raw_label)

    canonical = canonicalize(raw_label)
    if canonical and GENRE_TO_MACRO.get(canonical) == macro:
        return canonical
    return _REPRESENTATIVE_BY_MACRO.get(macro)