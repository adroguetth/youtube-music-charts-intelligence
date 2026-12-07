"""
Page Preparation Facade
============================================================================
Stable import surface for navigation, humanized interaction, diagnostics and
the official download-button strategy.

Features
--------
- Re-exports every page helper used by the downloader.
- Keeps the historical ``core.page_prep`` import path.
- Separates navigation, diagnostics and button logic into focused modules.

Dependencies
------------
- Internal: browser.human, browser.navigation, browser.diagnostics,
  browser.download_button.
- External: none.
- Downstream: download.playwright.

Requirements
------------
- Python 3.10+

Notes
-----
- New page helpers belong in the focused module, not in this facade.
- The multi-country phase calls the same helpers once per country page.

Author: Alfonso Droguett
Repository: https://github.com/adroguetth/youtube-music-charts-intelligence
Email: adroguett.consultor@gmail.com
"""

from __future__ import annotations

from .diagnostics import (
    capture_network,
    log_network_capture,
    log_page_structure,
    log_shadow_diagnostics,
)
from .download_button import try_download_button
from .human import human_move_and_click, human_pause
from .navigation import accept_consent, scroll_page, warm_up

__all__ = [
    "accept_consent",
    "capture_network",
    "human_move_and_click",
    "human_pause",
    "log_network_capture",
    "log_page_structure",
    "log_shadow_diagnostics",
    "scroll_page",
    "try_download_button",
    "warm_up",
]
