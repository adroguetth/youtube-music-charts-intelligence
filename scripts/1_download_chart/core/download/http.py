"""
Direct HTTP Download Fallback
============================================================================
Fetches the chart page without a browser and parses the embedded JSON islands.

Features
--------
- ``ytInitialData`` and ``__NEXT_DATA__`` parsing.
- Jittered delays between candidate URLs.
- Extra backoff on 403, 429 and 503 responses.
- Canonical CSV output through the shared persistence layer.

Dependencies
------------
- Internal: config, persistence.csv_handler, extraction.
- External: logging, random, time, urllib, pathlib, typing (stdlib).
- Downstream: download, country_download.

Requirements
------------
- Python 3.10+
- Outbound HTTPS access.

Notes
-----
- HTTP requests do not share Chrome's TLS fingerprint, so this path is a last
  resort; it is skipped after a browser challenge to protect the IP.
- A partial result never overwrites the destination CSV.

Author: Alfonso Droguett
Repository: https://github.com/adroguetth/youtube-music-charts-intelligence
Email: adroguett.consultor@gmail.com
"""

from __future__ import annotations

import logging
import random
import time
import urllib.error
import urllib.request
from pathlib import Path
from typing import Optional

from ...config import (
    DEFAULT_ACCEPT,
    DEFAULT_ACCEPT_LANGUAGE,
    LATEST_CSV,
    MIN_ROWS_PRIMARY,
    USER_AGENT,
    ensure_directories,
    get_chart_urls,
)
from ...persistence.csv_handler import save_rows_to_csv
from ..extraction import parse_next_data, parse_yt_initial_data

log = logging.getLogger("youtube_charts")


# ============================================================================
# CONSTANTS
# ============================================================================
HTTP_RETRY_DELAY_RANGE = (1.5, 4.0)
HTTP_BLOCK_DELAY_RANGE = (4.0, 9.0)
BLOCKED_HTTP_STATUSES = (403, 429, 503)


# ============================================================================
# PUBLIC API
# ============================================================================
def download_via_http(
    chart: str = "TopSongs",
    country: str = "global",
    output_csv: Optional[Path] = None,
) -> Optional[Path]:
    """Fetch the page without a browser and parse the embedded JSON.

    Fast path for hosts without a usable display; usually blocked or empty when
    Google expects a session, in which case the Playwright path takes over.

    Parameters
    ----------
    chart : str, optional
        Chart identifier, by default ``"TopSongs"``.
    country : str, optional
        Country code, by default ``"global"``.
    output_csv : Path or None, optional
        Destination CSV, by default ``latest_chart.csv``.

    Returns
    -------
    Path or None
        Path to the destination CSV when enough rows were parsed, else ``None``.

    Notes
    -----
    Two embedded payloads are attempted, ``ytInitialData`` first and
    ``__NEXT_DATA__`` second; the larger result wins. HTTP requests do not share
    Chrome's TLS fingerprint, so this path is a last resort and backs off on
    403/429/503 instead of retrying immediately.
    """
    destination = Path(output_csv) if output_csv else LATEST_CSV
    for url in get_chart_urls(chart, country):
        try:
            request = urllib.request.Request(
                url,
                headers={
                    "User-Agent": USER_AGENT,
                    "Accept-Language": DEFAULT_ACCEPT_LANGUAGE,
                    "Accept": DEFAULT_ACCEPT,
                    "Referer": "https://charts.youtube.com/",
                },
            )
            with urllib.request.urlopen(request, timeout=30) as response:
                html = response.read().decode("utf-8", errors="ignore")

            rows = parse_yt_initial_data(html)
            if len(rows) < MIN_ROWS_PRIMARY:
                next_rows = parse_next_data(html)
                if len(next_rows) > len(rows):
                    rows = next_rows
                    log.info("HTTP: __NEXT_DATA__ yielded %d rows", len(rows))

            if len(rows) >= MIN_ROWS_PRIMARY:
                ensure_directories()
                return save_rows_to_csv(rows, destination)
            log.info(
                "HTTP direct extraction insufficient on %s (%d rows)",
                url,
                len(rows),
            )
        except urllib.error.HTTPError as exc:
            log.warning("HTTP %s on %s", exc.code, url)
            if exc.code in BLOCKED_HTTP_STATUSES:
                time.sleep(random.uniform(*HTTP_BLOCK_DELAY_RANGE))
        except Exception as exc:
            log.info("HTTP direct request failed on %s: %s", url, exc)
        time.sleep(random.uniform(*HTTP_RETRY_DELAY_RANGE))
    return None
