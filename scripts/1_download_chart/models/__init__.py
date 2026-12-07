"""
Data Models
============================================================================
Typed chart rows, week containers and process control codes.

Features
--------
- Canonical chart row model with schema normalization.
- Week container with CSV serialization.
- Chart type identifiers and process exit codes.

Dependencies
------------
- Internal: none.
- External: dataclasses, enum, typing (stdlib).
- Downstream: persistence, pipeline, fallbacks.

Requirements
------------
- Python 3.10+

Notes
-----
- The canonical column order is defined in ``config`` and reused here, so a
  schema change happens in one place only.

Author: Alfonso Droguett
Repository: https://github.com/adroguetth/youtube-music-charts-intelligence
Email: adroguett.consultor@gmail.com
"""
