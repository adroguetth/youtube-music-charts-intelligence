"""
Extraction Compatibility Facade
============================================================================
Keeps the historical ``core.extractor`` import path while the implementation
lives in ``core.extraction``.

Features
--------
- Re-exports the full extraction API.
- Lets older callers keep working without changes.

Dependencies
------------
- Internal: core.extraction.
- External: none.
- Downstream: external callers and compatibility code.

Requirements
------------
- Python 3.10+

Notes
-----
- New code should import from ``core.extraction`` directly.

Author: Alfonso Droguett
Repository: https://github.com/adroguetth/youtube-music-charts-intelligence
Email: adroguett.consultor@gmail.com
"""

from __future__ import annotations

from .extraction import *  # noqa: F401,F403
from .extraction import __all__ as _EXTRACTION_ALL

__all__ = list(_EXTRACTION_ALL)
