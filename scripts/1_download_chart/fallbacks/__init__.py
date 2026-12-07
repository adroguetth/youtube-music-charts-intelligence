"""
Fallbacks
============================================================================
Synthetic data generators for tests and explicitly allowed offline runs.

Features
--------
- Deterministic synthetic chart rows for the canonical schema.
- Per-country output with the ``is_synthetic`` flag set.
- Explicit opt-in through the ``--allow-fallback`` flag.

Dependencies
------------
- Internal: config, models.chart, persistence.csv_handler.
- External: csv, random, datetime (stdlib).
- Downstream: pipeline.

Requirements
------------
- Python 3.10+

Notes
-----
- Synthetic rows are never written unless the operator opts in; the pipeline
  refuses to persist placeholders by default.

Author: Alfonso Droguett
Repository: https://github.com/adroguetth/youtube-music-charts-intelligence
Email: adroguett.consultor@gmail.com
"""
