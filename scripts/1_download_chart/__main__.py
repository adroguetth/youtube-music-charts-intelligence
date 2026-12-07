"""
YouTube Charts Data Scraper - Entry Point
============================================================================
Local-first entry point for downloading YouTube Charts weekly data and storing
it in one SQLite database per ISO week, with one table per country.

Features
--------
- Argument parsing and non-interactive cron behavior.
- Logging and runtime directory setup.
- Process lock acquisition before any browser or database work.
- Optional profile wipe and desktop folder opening.
- Delegates the multi-country pipeline to ``pipeline.run_pipeline``.

Dependencies
------------
- Internal: cli, config, pipeline, core.browser, models.enums, utils.*.
- External: sys, datetime (stdlib).
- Downstream: none (this is the entry point).

Requirements
------------
- Python 3.10+
- Playwright with Chromium or Chrome installed.
- A local display for headed Chrome.

Notes
-----
- ``--terminal`` returns before any prompt, so cron runs are always
  non-interactive.
- ``--pause`` and the no-TTY prompt only keep a desktop window open; they are
  unrelated to challenge handling.
- The multi-country pipeline runs under a single process lock so two countries
  can never share the browser profile concurrently.

Author: Alfonso Droguett
Repository: https://github.com/adroguetth/youtube-music-charts-intelligence
Email: adroguett.consultor@gmail.com
"""

from __future__ import annotations

import sys
from datetime import datetime
from typing import List, Optional

from .cli import parse_args
from .config import (
    ARCHIVE_DIR,
    LOCK_FILE,
    ensure_directories,
    parse_country_selection,
)
from .core.browser import wipe_browser_profile
from .models.enums import ExitCode
from .pipeline import run_pipeline
from .utils.locking import LockBusy, process_lock
from .utils.logging_setup import attach_file_handler, configure_logging, get_logger
from .utils.processes import open_folder

log = get_logger()


# ============================================================================
# ENTRY POINT
# ============================================================================
def main(argv: Optional[List[str]] = None) -> int:
    """Run the pipeline, then honour the interactive flags of a manual launch.

    Parameters
    ----------
    argv : list of str or None, optional
        Argument vector; ``None`` reads ``sys.argv[1:]``.

    Returns
    -------
    int
        Process exit code.
    """
    code = _run(argv)
    args_list = list(argv) if argv is not None else sys.argv[1:]

    if "--terminal" in args_list:
        return code
    if "--open-folder" in args_list and code == 0:
        open_folder(ARCHIVE_DIR)

    try:
        has_tty = sys.stdin.isatty()
    except Exception:
        has_tty = False
    if "--pause" in args_list or not has_tty:
        try:
            input("\nPress Enter to close...")
        except Exception:
            pass
    return code


def _run(argv: Optional[List[str]] = None) -> int:
    """Parse arguments, set up logging and execute under the process lock.

    Parameters
    ----------
    argv : list of str or None, optional
        Argument vector; ``None`` reads ``sys.argv[1:]``.

    Returns
    -------
    int
        Process exit code, including ``30`` when the lock is already held.
    """
    args = parse_args(argv)
    configure_logging()
    ensure_directories()
    attach_file_handler(log)

    countries = parse_country_selection(args.country)

    print("\n" + "=" * 70)
    print("YOUTUBE CHARTS - LOCAL EXTRACTOR (100 songs per country)")
    print("Target: local Linux host; CI runners are not supported")
    print(f"Chart: {args.chart} / Countries: {', '.join(countries)}")
    print(datetime.now().strftime("%Y-%m-%d %H:%M:%S"))
    print("=" * 70)

    if args.wipe_profile:
        log.warning("--wipe-profile set: deleting the persistent profile")
        log.warning("The next run will most likely be challenged")
        wipe_browser_profile()

    try:
        with process_lock(LOCK_FILE):
            return run_pipeline(args)
    except LockBusy:
        log.error("Another run already holds %s; exiting", LOCK_FILE)
        return ExitCode.LOCK_BUSY


if __name__ == "__main__":
    sys.exit(main())
