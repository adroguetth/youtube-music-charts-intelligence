"""
Main
============================================================================
Command-line entry point for the song catalog builder.

Features
--------
- Runs the ETL pipeline and prints the catalog summary on success.
- Returns exit code `0` on success, `1` on failure and `130` on interrupt.
- Keeps reporting failures from masking a successful migration.

Dependencies
------------
- Internal: `.migration` (`migrate_data`), `.catalog_summary`
  (`list_catalog_summary`), `.config` (logger).
- External: sys (stdlib).
- Downstream: `python3 -m scripts.2_2_song_catalog`, workflows.

Requirements
------------
- Python 3.7+.

Notes
-----
- This module is deliberately thin; logic lives in the subpackages.

Author: Alfonso Droguett
Repository: https://github.com/adroguetth/youtube-music-charts-intelligence
Email: adroguett.consultor@gmail.com
"""

import sys

from .catalog_summary import list_catalog_summary
from .config import logger
from .migration import migrate_data


# ============================================================================
# ENTRY POINT
# ============================================================================
def main() -> int:
    """
    Execute the catalog builder pipeline and print the summary.

    Returns
    -------
    int
        Exit code (0 = success, 1 = error, 130 = interrupt).
    """
    try:
        exit_code = migrate_data()

        if exit_code == 0:
            try:
                list_catalog_summary()
            except Exception as e:
                logger.warning(
                    f"\n   ⚠️  Could not generate catalog summary: {e}"
                )
        else:
            logger.error("\n❌ Migration failed. See errors above.")

        return exit_code

    except KeyboardInterrupt:
        logger.warning("\n\n⚠️  Process interrupted by user (Ctrl+C).")
        return 130

    except Exception as e:
        logger.error(f"\n❌ Unexpected error during execution: {e}")
        return 1


if __name__ == "__main__":
    sys.exit(main())
