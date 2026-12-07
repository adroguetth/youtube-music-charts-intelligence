"""
Page Preparation Compatibility Facade
============================================================================
Keeps the historical ``core.page_prep`` import path while the implementation
lives in ``core.browser.page_prep``.

Features
--------
- Re-exports every page helper used by the downloader.
- Lets older callers keep working without changes.

Dependencies
------------
- Internal: core.browser.page_prep.
- External: none.
- Downstream: external callers and compatibility code.

Requirements
------------
- Python 3.10+

Notes
-----
- New code should import from ``core.browser.page_prep`` directly.

Author: Alfonso Droguett
Repository: https://github.com/adroguetth/youtube-music-charts-intelligence
Email: adroguett.consultor@gmail.com
"""

from __future__ import annotations

from .browser.page_prep import *  # noqa: F401,F403
from .browser.page_prep import __all__ as _PAGE_ALL

__all__ = list(_PAGE_ALL)
