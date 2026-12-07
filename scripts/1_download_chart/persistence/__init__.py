"""
Persistence
============================================================================
CSV normalization and backup retention. SQLite lives in ``core.sqlite``.

Features
--------
- Canonical CSV reads and writes.
- Backup creation and retention cleanup.
- Compatibility shim for the historical SQLite import path.

Dependencies
------------
- Internal: config, models.chart, core.reassembler.
- External: csv, shutil, datetime (stdlib).
- Downstream: pipeline, core.sqlite.

Requirements
------------
- Python 3.10+
- Write access to the configured archive directory.

Notes
-----
- Country table writes live in ``core.sqlite``; this package only handles CSV
  and file retention.

Author: Alfonso Droguett
Repository: https://github.com/adroguetth/youtube-music-charts-intelligence
Email: adroguett.consultor@gmail.com
"""
