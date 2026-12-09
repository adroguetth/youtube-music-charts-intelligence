"""
Countries - Canonical Country Identification Dictionaries
============================================================================
Package initialization and public API surface for the dictionaries that
identify an artist's country of origin. The package currently exposes a
single canonical mapping module:

- `countries.countries`: `COUNTRIES_CANONICAL` (canonical country name to
  a set of variants) and `VARIANT_TO_COUNTRY` (reverse index built once at
  import time).

Features
--------
- Single import surface for country canonicalization data.
- Side-effect-free on import: no I/O, no network calls, and no database
  access; the reverse index is the only derived structure and is built
  deterministically.
- Compatible with `utils.country_utils.validate_and_normalize_country()`,
  which is the only consumer allowed to perform normalization logic.

Dependencies
------------
- Internal: `.countries`.
- External: typing (stdlib).
- Downstream: `utils.country_utils`, `country_detector`, and the AI/API
  clients that validate location metadata.

Requirements
------------
- None.

Notes
-----
- This package is intentionally separate from `genres`: country
  identification data and genre taxonomy data evolve independently.
- Country-aware genre priorities live in `genres.regional_macros`, not
  here, because they describe genre ranking behavior rather than country
  identification.

Author: Alfonso Droguett
Repository: https://github.com/adroguetth/youtube-music-charts-intelligence
Email: adroguett.consultor@gmail.com
"""

from .countries import COUNTRIES_CANONICAL, VARIANT_TO_COUNTRY

__all__ = ["COUNTRIES_CANONICAL", "VARIANT_TO_COUNTRY"]
