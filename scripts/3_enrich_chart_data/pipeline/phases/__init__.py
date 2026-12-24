"""
Pipeline Phases Package - Single-Responsibility Stage Modules
============================================================================
Exposes the ordered phase modules invoked by the pipeline orchestrator.

Features
--------
- Imports and re-exports all pipeline stage modules.
- Keeps phase discovery centralized for the orchestrator.

Dependencies
------------
- Internal: `pipeline.phases.discover`, `load_catalog`, `load_charts`,
  `prepare_output`, `enrich`, `summarize`.
- External: None.
- Downstream: `pipeline.orchestrator`.

Requirements
------------
- Python 3.10+

Notes
-----
- Each phase module owns one stage and is invoked explicitly by the
  orchestrator to keep execution order visible.

Author: Alfonso Droguett
Repository: https://github.com/adroguetth/youtube-music-charts-intelligence
Email: adroguett.consultor@gmail.com
"""

# ============================================================================
# PUBLIC API
# ============================================================================
from . import discover, load_catalog, load_charts, prepare_output, enrich, summarize

__all__ = [
    "discover",
    "load_catalog",
    "load_charts",
    "prepare_output",
    "enrich",
    "summarize",
]
