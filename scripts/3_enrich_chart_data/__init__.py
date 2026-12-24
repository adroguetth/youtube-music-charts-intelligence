"""
Package Initializer - Chart Data Enrichment Pipeline
============================================================================
Exposes the public metadata API for the `3_enrich_chart_data` package.

Features
--------
- Re-exports `fetch_video_metadata` from the metadata subpackage.
- Declares the package version using Semantic Versioning.

Dependencies
------------
- Internal: `metadata`.
- External: None.
- Downstream: pipeline entry points and external callers importing the package.

Requirements
------------
- Python 3.10+

Notes
-----
- Importing the package does not execute the pipeline; call `main()` or run
  `python -m scripts.3_enrich_chart_data` to start enrichment.
- The version string follows Semantic Versioning (SemVer).

Author: Alfonso Droguett
Repository: https://github.com/adroguetth/youtube-music-charts-intelligence
Email: adroguett.consultor@gmail.com
"""

__version__ = "1.0.0"

# ============================================================================
# PUBLIC API
# ============================================================================
# Expose the metadata entry point without leaking the internal package layout.
from .metadata import fetch_video_metadata

__all__ = [
    "__version__",
    "fetch_video_metadata",
]
