"""
Internal YouTubei Endpoint Client
============================================================================
Queries the internal ``youtubei/v1/browse`` endpoint from inside the loaded
page so requests inherit the browser TLS fingerprint, cookies and headers.

Features
--------
- Discovers the current INNERTUBE API key and client version from the DOM.
- Sends requests with ``fetch`` inside the page instead of Playwright's
  request context, avoiding a Node/Python TLS fingerprint mismatch.
- Falls back gracefully when Charts no longer exposes the browse id.
- Parses renderers through ``extraction.json.extract_rows_from_youtubei_json``.

Dependencies
------------
- Internal: config (country normalization), extraction.json.
- External: json, logging, re, typing (stdlib); Playwright page object.
- Downstream: download.playwright, extraction.dom.

Requirements
------------
- Python 3.10+
- A Playwright page already navigated to charts.youtube.com.

Notes
-----
- The endpoint is optional: a 404 is treated as a layout change, not as a
  challenge, and the caller falls through to the DOM strategies.
- Requests run in the page context on purpose; ``page.request`` would expose a
  different TLS fingerprint and bypass the browser cookie jar. If the browser
  blocks the cross-origin request, the client returns an empty list instead of
  retrying with a mismatched fingerprint.
- The multi-country phase calls this client once per country URL.

Author: Alfonso Droguett
Repository: https://github.com/adroguetth/youtube-music-charts-intelligence
Email: adroguett.consultor@gmail.com
"""

from __future__ import annotations

import json
import logging
import re
from typing import Any, Dict, List

from ...config import normalize_country
from .youtubei_json import extract_rows_from_youtubei_json

log = logging.getLogger("youtube_charts")


# ============================================================================
# ENDPOINT CLIENT
# ============================================================================
async def try_youtubei_browse(
    page, chart: str = "TopSongs", country: str = "global"
) -> List[Dict[str, Any]]:
    """Query the internal ``youtubei/v1/browse`` endpoint used by the site.

    Parameters
    ----------
    page : Playwright Page
        Page already navigated to a YouTube Charts document.
    chart : str, optional
        Chart identifier retained for caller compatibility.
    country : str, optional
        Country code used as the ``gl`` client hint.

    Returns
    -------
    list of dict
        Raw rows, or an empty list when the endpoint is unavailable.

    Notes
    -----
    Charts may answer 404 for this browse id; that is a layout change, not a
    captcha, so the caller falls through to the DOM strategies.
    """
    try:
        html = await page.content()
    except Exception as exc:
        log.info("youtubei: page.content unavailable: %s", exc)
        return []

    key_match = re.search(r'"INNERTUBE_API_KEY"\s*:\s*"([^"]+)"', html)
    if not key_match:
        key_match = re.search(r'innertubeApiKey["\']?\s*[:=]\s*["\']([^"\']+)', html)
    api_key = (
        key_match.group(1) if key_match else "AIzaSyAO_FJ2SlqU8Q4STEHLGCilw_Y9_11qcW8"
    )

    version_match = re.search(r'"INNERTUBE_CLIENT_VERSION"\s*:\s*"([^"]+)"', html)
    client_version = version_match.group(1) if version_match else "2.20240111.09.00"
    log.info(
        "youtubei: api_key=%s... client_version=%s", api_key[:8], client_version
    )

    code = normalize_country(country)
    region = "US" if code == "global" else code.upper()
    payloads = (
        {
            "context": {
                "client": {
                    "hl": "en",
                    "gl": region,
                    "clientName": "WEB",
                    "clientVersion": client_version,
                }
            },
            "browseId": "FEmusic_charts",
            "params": "ggM6Y2hhcnRz",
        },
        {
            "context": {
                "client": {
                    "hl": "en",
                    "gl": "US",
                    "clientName": "WEB",
                    "clientVersion": client_version,
                }
            },
            "browseId": "FEmusic_charts",
        },
    )

    for index, payload in enumerate(payloads, start=1):
        try:
            log.info("youtubei: attempt %d POST /youtubei/v1/browse", index)
            result = await page.evaluate(
                """async ({url, payload}) => {
                    try {
                        const response = await fetch(url, {
                            method: 'POST',
                            credentials: 'include',
                            headers: {'Content-Type': 'application/json'},
                            body: JSON.stringify(payload),
                        });
                        const text = await response.text();
                        return {status: response.status, text};
                    } catch (error) {
                        return {status: 0, text: String(error)};
                    }
                }""",
                {
                    "url": (
                        "https://www.youtube.com/youtubei/v1/browse"
                        f"?key={api_key}&prettyPrint=false"
                    ),
                    "payload": payload,
                },
            )
            status = int(result.get("status", 0))
            body = str(result.get("text", ""))
            log.info("youtubei: attempt %d status=%s", index, status)

            if status == 404:
                log.info("youtubei: 404 for browseId, Charts does not expose it")
                return []
            if status != 200:
                log.info("youtubei: attempt %d body[:500]=%s", index, body[:500])
                continue

            data = json.loads(body)
            rows = extract_rows_from_youtubei_json(data)
            log.info("youtubei: attempt %d rows=%d", index, len(rows))
            if len(rows) >= 10:
                return rows
            try:
                keys = list(data.keys()) if isinstance(data, dict) else f"list len {len(data)}"
                log.info("youtubei: keys=%s", keys)
            except Exception:
                pass
        except Exception as exc:
            log.info("youtubei: attempt %d failed: %s", index, exc)

    return []
