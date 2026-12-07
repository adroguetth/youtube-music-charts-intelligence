"""
SQLite Compatibility Facade
============================================================================
Keeps the historical ``persistence.sqlite_handler`` import path while the
implementation lives in ``core.sqlite``.

Features
--------
- Re-exports the public SQLite API used by older callers.
- Lets pipeline and idempotency code migrate to ``core.sqlite`` incrementally.

Dependencies
------------
- Internal: core.sqlite.
- External: none.
- Downstream: external callers and compatibility code.

Requirements
------------
- Python 3.10+

Notes
-----
- New code should import from ``core.sqlite`` directly.

Author: Alfonso Droguett
Repository: https://github.com/adroguetth/youtube-music-charts-intelligence
Email: adroguett.consultor@gmail.com
"""

from __future__ import annotations

from ..core.sqlite import *  # noqa: F401,F403
from ..core.sqlite import __all__ as _SQLITE_ALL

__all__ = list(_SQLITE_ALL)
