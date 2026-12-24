"""
Module Entry Point - Chart Data Enrichment Pipeline
============================================================================
Command-line entry point for the `3_enrich_chart_data` package.

Features
--------
- Delegates execution to the pipeline orchestrator.
- Returns the orchestrator exit code to the shell.

Dependencies
------------
- Internal: `pipeline`.
- External: `sys` (stdlib).
- Downstream: CLI invocation via `python -m scripts.3_enrich_chart_data`.

Requirements
------------
- Python 3.10+

Notes
-----
- Kept intentionally thin; all orchestration logic lives in `pipeline.orchestrator`.
- Interactive API-key prompts are handled inside the orchestrator.

Author: Alfonso Droguett
Repository: https://github.com/adroguetth/youtube-music-charts-intelligence
Email: adroguett.consultor@gmail.com
"""

import sys

from .pipeline import main


# ============================================================================
# CLI ENTRY POINT
# ============================================================================
if __name__ == "__main__":
    sys.exit(main())
