"""
Metadata Extractors Package - Retrieval Layer Facades
============================================================================
Exposes the three metadata extraction layers used by the orchestrator.

Features
--------
- Layer 1 facade: YouTube Data API v3 extractor.
- Layer 2 facade: yt-dlp extractor.
- Layer 3 facade: Selenium extractor with lazy optional dependency imports.

Dependencies
------------
- Internal: `metadata.extractors.api_extractor`, `ytdlp_extractor`,
  `selenium_extractor`.
- External: None at import time.
- Downstream: `metadata.orchestrator`.

Requirements
------------
- Python 3.10+

Notes
-----
- Optional third-party packages (`googleapiclient`, `isodate`, `yt_dlp`,
  `selenium`) are imported inside extractor functions, so importing this
  package never requires them to be installed.

Author: Alfonso Droguett
Repository: https://github.com/adroguetth/youtube-music-charts-intelligence
Email: adroguett.consultor@gmail.com
"""

# ============================================================================
# PUBLIC API
# ============================================================================
from .api_extractor import fetch_metadata_via_api
from .ytdlp_extractor import fetch_metadata_via_ytdlp
from .selenium_extractor import fetch_metadata_via_selenium

__all__ = [
    "fetch_metadata_via_api",
    "fetch_metadata_via_ytdlp",
    "fetch_metadata_via_selenium",
]
