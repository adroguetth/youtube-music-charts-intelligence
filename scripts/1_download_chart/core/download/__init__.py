"""
Download Package
============================================================================
Browser and direct-HTTP download strategies behind one import surface.

Features
--------
- Playwright orchestration for every extraction strategy.
- Direct HTTP fallback with embedded JSON parsing.
- Jittered retries and canonical CSV output.

Dependencies
------------
- Internal: download.playwright, download.http.
- External: playwright, urllib, logging (stdlib).
- Downstream: country_download, compatibility ``core.downloader``.

Requirements
------------
- Python 3.10+
- Playwright for the browser path.

Notes
-----
- The direct HTTP path is a last resort and is skipped after a challenge.

Author: Alfonso Droguett
Repository: https://github.com/adroguetth/youtube-music-charts-intelligence
Email: adroguett.consultor@gmail.com
"""

from __future__ import annotations

from .http import download_via_http
from .playwright import download_youtube_charts

__all__ = ["download_via_http", "download_youtube_charts"]
