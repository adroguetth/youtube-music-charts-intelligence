"""
Pipeline Package - Orchestration Entry Points
============================================================================
Exposes the pipeline CLI entry point and full-run orchestrator function.

Features
--------
- Re-exports `main` for the package CLI wrapper.
- Re-exports `run_pipeline` for programmatic execution and tests.

Dependencies
------------
- Internal: `pipeline.orchestrator`.
- External: None.
- Downstream: `__main__` and external callers invoking the pipeline.

Requirements
------------
- Python 3.10+

Notes
-----
- Importing this package does not start execution; callers must invoke
  `main()` or `run_pipeline()` explicitly.

Author: Alfonso Droguett
Repository: https://github.com/adroguetth/youtube-music-charts-intelligence
Email: adroguett.consultor@gmail.com
"""

# ============================================================================
# PUBLIC API
# ============================================================================
from .orchestrator import main, run_pipeline

__all__ = [
    "main",
    "run_pipeline",
]
