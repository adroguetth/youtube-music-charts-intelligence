"""
Browser Package
============================================================================
Browser lifecycle, identity, humanized interaction, navigation and page
diagnostics.

Features
--------
- Persistent or ephemeral Chromium/Chrome sessions.
- Coherent navigator fingerprint and proxy injection.
- Humanized consent, scroll and click helpers.
- Page structure and network diagnostics.

Dependencies
------------
- Internal: browser.session, browser.identity, browser.human,
  browser.navigation, browser.diagnostics, browser.page_prep.
- External: playwright, logging, random (stdlib).
- Downstream: download, country_download, pipeline.

Requirements
------------
- Python 3.10+
- Playwright with Chromium or Chrome installed.

Notes
-----
- Page helpers are exported from ``browser.page_prep``; the base package keeps
  the session API used by the downloader.

Author: Alfonso Droguett
Repository: https://github.com/adroguetth/youtube-music-charts-intelligence
Email: adroguett.consultor@gmail.com
"""

from __future__ import annotations

from .session import (
    browser_session,
    ensure_playwright_available,
    is_browser_launch_error,
    wipe_browser_profile,
)

__all__ = [
    "browser_session",
    "ensure_playwright_available",
    "is_browser_launch_error",
    "wipe_browser_profile",
]
