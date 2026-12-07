"""
Download Compatibility Facade
============================================================================
Keeps the historical ``core.downloader`` import path while the implementation
lives in ``core.download``.

Features
--------
- Re-exports both download entry points.
- Lets older callers keep working without changes.

Dependencies
------------
- Internal: core.download.
- External: none.
- Downstream: external callers and compatibility code.

Requirements
------------
- Python 3.10+

Notes
-----
- New code should import from ``core.download`` directly.

Author: Alfonso Droguett
Repository: https://github.com/adroguetth/youtube-music-charts-intelligence
Email: adroguett.consultor@gmail.com
"""

from __future__ import annotations

from .download import *  # noqa: F401,F403
from .download import __all__ as _DOWNLOAD_ALL

__all__ = list(_DOWNLOAD_ALL)
