"""
DOM and Shadow-DOM Extraction
============================================================================
JavaScript probes and Python wrappers that read the chart rows from the live
document, including Polymer shadow roots and flat-text fallbacks.

Features
--------
- Shadow-DOM-aware DOM extractor with video-link pairing.
- Two-pass row extraction: video anchors first, chart-row containers second.
- Flat-text fallback for layouts that render without stable row containers.
- Shared shadow-text probe used by chart detection and diagnostics.

Dependencies
------------
- Internal: utils.parsers (text cleanup).
- External: logging, re, typing (stdlib); Playwright page object.
- Downstream: captcha, download.playwright, browser.diagnostics.

Requirements
------------
- Python 3.10+
- A Playwright page object with an initialized document.

Notes
-----
- JavaScript blobs are plain functions evaluated with ``page.evaluate``; they
  must stay dependency-free and ES5-compatible for older Chromium builds.
- The extractors return raw dictionaries; normalization happens later at the
  persistence boundary.
- In the multi-country phase the same probes run once per country table, so
  they must remain free of country-specific assumptions.

Author: Alfonso Droguett
Repository: https://github.com/adroguetth/youtube-music-charts-intelligence
Email: adroguett.consultor@gmail.com
"""

from __future__ import annotations

import logging
import re
from typing import Any, Dict, List

from ...utils.parsers import clean_text
from .js_probes import JS_EXTRACT_DOM, JS_SHADOW_TEXT

log = logging.getLogger("youtube_charts")


# ============================================================================
# DOM EXTRACTION
# ============================================================================
async def page_text_with_shadow(page) -> str:
    """Collect visible text across the shadow trees.

    Charts is a Polymer application: ``document.body.innerText`` is empty even
    when the chart is rendered, so plain body text is useless for detection.
    """
    try:
        text = await page.evaluate(JS_SHADOW_TEXT)
        return text or ""
    except Exception as exc:
        log.info("Shadow text extraction failed: %s", exc)
        return ""


async def extract_via_dom(page) -> List[Dict[str, Any]]:
    """Run the DOM extractor and drop empty or duplicate rows."""
    try:
        try:
            diagnostics = await page.evaluate(
                "() => ({links: document.querySelectorAll('a').length,"
                " bodyLen: document.body ? document.body.innerText.length : 0,"
                " title: document.title})"
            )
            log.info(
                "DOM diagnostics: links=%s bodyLen=%s title=%s",
                diagnostics.get("links"),
                diagnostics.get("bodyLen"),
                diagnostics.get("title"),
            )
        except Exception:
            pass

        data = await page.evaluate(JS_EXTRACT_DOM)
        if not isinstance(data, list):
            return []

        rows = [row for row in data if clean_text(row.get("Track Name"))]
        seen: set[str] = set()
        deduplicated = []
        for row in rows:
            url = row.get("YouTube URL", "")
            if url and url in seen:
                continue
            seen.add(url)
            deduplicated.append(row)
        return deduplicated
    except Exception as exc:
        log.info("DOM extraction failed: %s", exc)
        return []


async def extract_via_inner_text(page) -> List[Dict[str, Any]]:
    """Last-resort parser over ``body.innerText`` as a flat table.

    Emits a row only when a rank line is followed by title, artist and a numeric
    view count; never fabricates data.
    """
    try:
        text = await page.evaluate("() => document.body ? document.body.innerText : ''")
    except Exception as exc:
        log.info("innerText extraction failed: %s", exc)
        return []

    if not text or len(text) < 1000:
        log.info("innerText too short: len=%d", len(text) if text else 0)
        return []

    lines = [line.strip() for line in text.split("\n") if line.strip()]
    rows: List[Dict[str, Any]] = []
    index = 0
    while index < len(lines):
        if re.fullmatch(r"(\d{1,3})", lines[index] or "") and index + 3 < len(lines):
            rank = int(lines[index])
            if 1 <= rank <= 100:
                title = lines[index + 1]
                artist = lines[index + 2]
                views = lines[index + 3] if index + 3 < len(lines) else ""
                if (
                    re.search(r"[\d,.]+", views)
                    and 1 < len(title) < 120
                    and len(artist) < 120
                ):
                    if title.lower() not in (
                        "last week",
                        "weeks on chart",
                        "weekly views",
                        "title",
                        "artist",
                    ):
                        rows.append(
                            {
                                "Rank": rank,
                                "Track Name": title,
                                "Artist Names": artist,
                                "Views": views,
                                "Views Raw": views,
                                "YouTube URL": "",
                            }
                        )
                        index += 4
                        continue
        index += 1

    log.info("innerText rows parsed: %d from %d lines", len(rows), len(lines))
    return rows

