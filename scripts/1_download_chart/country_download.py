"""
Per-Country Download and Validation
============================================================================
Downloads one country's chart CSV with retries, egress rotation and a strict
validation gate before the row reaches SQLite.

Features
--------
- Bounded retry ladder with jittered exponential backoff.
- Proxy rotation across attempts and orphan browser reaping between retries.
- Direct HTTP fallback, skipped after a challenge to protect the IP.
- Header-aware row counting and minimum-row validation.
- Explicit synthetic fallback gate per country.

Dependencies
------------
- Internal: config, browser, captcha, download,
  fallbacks.synthetic, utils.locking, utils.processes.
- External: asyncio, random, time, pathlib, typing (stdlib).
- Downstream: pipeline.

Requirements
------------
- Python 3.10+
- Playwright with Chromium or Chrome installed.

Notes
-----
- Every helper is country-agnostic: the country code is passed through to the
  URL builder, the CSV resolver and the database writer.
- A challenge disables the direct HTTP fallback for that country, because a
  second TLS fingerprint from the same IP usually worsens the block.

Author: Alfonso Droguett
Repository: https://github.com/adroguetth/youtube-music-charts-intelligence
Email: adroguett.consultor@gmail.com
"""

from __future__ import annotations

import asyncio
import random
import time
from pathlib import Path
from typing import List, Optional, Tuple

from .config import MIN_ROWS_PRIMARY, get_country_csv
from .core.browser import is_browser_launch_error
from .core.captcha import ChallengeDetected
from .core.download import download_via_http, download_youtube_charts
from .fallbacks.synthetic import create_fallback_file
from .utils.locking import cleanup_browser_locks
from .utils.logging_setup import get_logger
from .utils.processes import kill_orphan_browser_processes

log = get_logger()


# ============================================================================
# CONSTANTS
# ============================================================================
MAX_DOWNLOAD_ATTEMPTS = 3
RETRY_BACKOFF_SECONDS = 10
RETRY_JITTER_RANGE = (0.7, 1.3)


# ============================================================================
# PER-COUNTRY HELPERS
# ============================================================================
def _count_csv_rows(csv_path: Path) -> int:
    """Header-aware row count; returns ``0`` when the file cannot be read."""
    try:
        with open(csv_path, "r", encoding="utf-8", errors="ignore") as handle:
            return max(0, sum(1 for _ in handle) - 1)
    except Exception:
        return 0


def download_country(
    args,
    country: str,
    playwright_ready: bool,
    show_browser: bool,
    proxies: List[Optional[dict]],
) -> Tuple[Optional[Path], bool]:
    """Download one country's CSV, retrying on challenge or short output.

    Returns
    -------
    tuple
        ``(csv_path_or_none, challenge_was_detected)``.
    """
    output_csv = get_country_csv(country)
    csv_path: Optional[Path] = None
    challenged = False

    if playwright_ready:
        for attempt in range(1, MAX_DOWNLOAD_ATTEMPTS + 1):
            proxy = proxies[(attempt - 1) % len(proxies)]
            log.info(
                "Country %s - download attempt %d/%d (proxy=%s)",
                country,
                attempt,
                MAX_DOWNLOAD_ATTEMPTS,
                proxy["server"] if proxy else "direct",
            )
            if attempt >= 2:
                kill_orphan_browser_processes()
                cleanup_browser_locks()

            try:
                csv_path = asyncio.run(
                    download_youtube_charts(
                        chart=args.chart,
                        country=country,
                        show_browser=show_browser,
                        use_chrome=args.use_chrome,
                        keep_profile=not args.no_profile,
                        proxy=proxy,
                        output_csv=output_csv,
                    )
                )
            except ChallengeDetected as exc:
                challenged = True
                csv_path = None
                log.warning(
                    "Country %s attempt %d/%d blocked by a challenge: %s",
                    country,
                    attempt,
                    MAX_DOWNLOAD_ATTEMPTS,
                    exc.url,
                )
            except Exception as exc:
                log.error(
                    "Playwright download failed for %s (attempt %d): %s",
                    country,
                    attempt,
                    exc,
                    exc_info=True,
                )
                csv_path = None
                if is_browser_launch_error(exc) and attempt < MAX_DOWNLOAD_ATTEMPTS:
                    log.warning(
                        "Browser launch failure; reaping orphans and retrying "
                        "(profile preserved)"
                    )

            if csv_path and Path(csv_path).exists():
                rows = _count_csv_rows(Path(csv_path))
                if rows >= MIN_ROWS_PRIMARY:
                    return Path(csv_path), challenged
                log.warning(
                    "CSV for %s has %d rows (<%d); retrying",
                    country,
                    rows,
                    MIN_ROWS_PRIMARY,
                )

            if attempt < MAX_DOWNLOAD_ATTEMPTS:
                backoff = (
                    RETRY_BACKOFF_SECONDS
                    * (2 ** (attempt - 1))
                    * random.uniform(*RETRY_JITTER_RANGE)
                )
                log.info("Waiting %.1fs before retry", backoff)
                time.sleep(backoff)
            else:
                log.error(
                    "All Playwright attempts failed for %s; profile left untouched",
                    country,
                )
                log.error(
                    "If this persists, reset manually: --wipe-profile --use-chrome"
                )

    if challenged:
        log.warning(
            "Skipping direct HTTP for %s after a challenge to protect the IP",
            country,
        )
        return None, challenged

    log.info("Trying direct HTTP for %s", country)
    http_path = download_via_http(
        chart=args.chart,
        country=country,
        output_csv=output_csv,
    )
    if http_path and Path(http_path).exists():
        return Path(http_path), challenged
    return None, challenged


def resolve_csv(
    args,
    country: str,
    week_id: str,
    csv_path: Optional[Path],
) -> Tuple[Optional[Path], bool]:
    """Validate one country's CSV and apply the explicit fallback gate.

    Returns
    -------
    tuple
        ``(csv_path_or_none, is_synthetic)``.
    """
    if csv_path is None or not Path(csv_path).exists():
        log.warning("Automatic download failed for %s", country)
        if args.allow_fallback:
            log.warning(
                "Writing SYNTHETIC rows for %s because --allow-fallback is set",
                country,
            )
            fallback = create_fallback_file(
                week_id,
                reason="download failed",
                country=country,
            )
            return (fallback, True) if fallback else (None, False)
        log.error(
            "CRITICAL: no CSV available for %s; refusing to write placeholder data",
            country,
        )
        log.error("For tests, run with --allow-fallback")
        return None, False

    print(f"\n2. VALIDATING CSV FOR {country.upper()}...")
    try:
        with open(csv_path, "r", encoding="utf-8", errors="ignore") as handle:
            lines = handle.readlines()
        num_songs = len(lines) - 1 if len(lines) > 1 else 0
        log.info("Songs in %s CSV: %d", country, num_songs)
        if lines:
            log.info("Headers: %s", lines[0].strip()[:200])
        if num_songs < MIN_ROWS_PRIMARY:
            log.warning(
                "CSV for %s holds few songs (%d); it may be incomplete",
                country,
                num_songs,
            )
            if args.allow_fallback:
                log.warning(
                    "Incomplete CSV for %s; switching to synthetic fallback",
                    country,
                )
                fallback = create_fallback_file(
                    week_id,
                    reason=f"CSV incomplete with {num_songs} rows",
                    country=country,
                )
                return (fallback, True) if fallback else (None, False)
            log.error(
                "CSV for %s incomplete and --allow-fallback is off; aborting "
                "without writing",
                country,
            )
            return None, False
    except Exception as exc:
        log.error("Could not read CSV for %s: %s", country, exc)
        return None, False
    return Path(csv_path), False
