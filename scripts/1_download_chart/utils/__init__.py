"""
Utilities
============================================================================
Parsing helpers, logging setup, process locks and browser process cleanup.

Features
--------
- Text, number and view-count parsing.
- Rotating log handlers and a shared logger.
- Cross-platform process lock.
- Orphan browser process reaping and desktop folder opening.

Dependencies
------------
- Internal: config.
- External: logging, re, os, signal, subprocess (stdlib).
- Downstream: core, pipeline, country_download, __main__.

Requirements
------------
- Python 3.10+

Notes
-----
- Utilities never import from ``core`` or ``persistence``; the dependency
  direction is always core/persistence -> utils.

Author: Alfonso Droguett
Repository: https://github.com/adroguetth/youtube-music-charts-intelligence
Email: adroguett.consultor@gmail.com
"""
