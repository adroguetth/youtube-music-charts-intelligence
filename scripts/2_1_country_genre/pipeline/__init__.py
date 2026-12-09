"""
Pipeline - Artist Database Orchestration
============================================================================
Package initialization for the artist enrichment pipeline.

The former single `__main__.py` is split into two focused layers:

- `resolution`: resolve the missing country/genre/macro of one artist.
- `runner`: iterate chart tables, deduplicate, persist progress and report
  statistics.

`main` is the entry point invoked by the thin `__main__.py` wrapper.

Dependencies
------------
- Internal: `.resolution`, `.runner`.
- External: none directly (re-export only).

Author: Alfonso Droguett
Repository: https://github.com/adroguetth/youtube-music-charts-intelligence
Email: adroguett.consultor@gmail.com
"""

from .resolution import _is_resolved, _resolve_artist
from .runner import main

__all__ = [
    "main",
]
