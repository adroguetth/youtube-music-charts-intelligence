"""
YouTube Charts Song Catalog Builder
============================================================================
Package initialization and public API for Script 2.2.

Features
--------
- Automates the canonical song catalog built from weekly YouTube Charts
  databases and the Script 2.1 artist metadata database.
- Exposes `migrate_data` and `list_catalog_summary` from the package root.
- Organizes code into migration, resolver, storage, utils, dictionaries and
  genres subpackages.

Dependencies
------------
- Internal: `.migrate`, `.catalog_summary`, `.config`, `.migration`,
  `.resolver`, `.storage`, `.utils`, `.dictionaries`, `.genres`.
- External: sqlite3, pathlib, re, sys (stdlib).
- Downstream: CLI execution, workflows and external callers.

Requirements
------------
- Python 3.7+.

Notes
-----
- Importing this package does not trigger the ETL pipeline; call
  `migrate_data()` explicitly.
- The version string follows Semantic Versioning (SemVer).

Author: Alfonso Droguett
Repository: https://github.com/adroguetth/youtube-music-charts-intelligence
Email: adroguett.consultor@gmail.com
"""

__version__ = "1.0.0"


# ============================================================================
# PUBLIC API
# ============================================================================
from .catalog_summary import list_catalog_summary
from .migrate import migrate_data

__all__ = [
    "__version__",
    "migrate_data",
    "list_catalog_summary",
]
