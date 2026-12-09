"""
Artist Database Orchestrator - Entry Point
============================================================================
Thin executable wrapper for `python -m scripts.2_1_country_genre`.

The pipeline logic lives in the `pipeline` subpackage:

- `pipeline.resolution`: resolve the missing metadata of one artist.
- `pipeline.runner`: iterate chart tables, persist progress and report.

This module only prepares the import path and invokes `main()`.

Author: Alfonso Droguett
Repository: https://github.com/adroguetth/youtube-music-charts-intelligence
Email: adroguett.consultor@gmail.com
"""

import sys
from pathlib import Path

# ============================================================================
# PATH CONFIGURATION (for running as a module)
# ============================================================================
# Go up 3 levels: __main__.py -> 2_1_country_genre -> scripts -> project root
PROJECT_ROOT = Path(__file__).parent.parent.parent.absolute()
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

# ============================================================================
# IMPORTS FROM MODULAR PACKAGE
# ============================================================================
from .pipeline import main

# ==============================================================================
# SCRIPT ENTRY POINT
# ==============================================================================
if __name__ == "__main__":
    main()
