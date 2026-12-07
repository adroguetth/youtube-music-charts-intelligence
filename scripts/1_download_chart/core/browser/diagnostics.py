"""
Page Diagnostics and Network Capture
============================================================================
Collects structural, shadow-DOM and network evidence for a chart page.

Features
--------
- Element, shadow-host and iframe inventory.
- Rendered shadow text and title logging.
- Response capture for JSON, text and JavaScript payloads.
- Blocked-status and Cloudflare mitigation warnings.
- Full network log persisted for post-mortem analysis.

Dependencies
------------
- Internal: config (LOGS_DIR), extraction.dom (shadow text).
- External: logging, re, datetime, pathlib, typing (stdlib).
- Downstream: browser.page_prep, download.playwright.

Requirements
------------
- Python 3.10+
- Write access to the configured logs directory.

Notes
-----
- Diagnostics never abort a run: every probe is best-effort.
- The network log file name is sanitized so chart/country segments are safe on
  every filesystem.

Author: Alfonso Droguett
Repository: https://github.com/adroguetth/youtube-music-charts-intelligence
Email: adroguett.consultor@gmail.com
"""

from __future__ import annotations

import logging
import re
from datetime import datetime
from typing import Any, List, Tuple

from ...config import LOGS_DIR
from ..extraction.dom import page_text_with_shadow

log = logging.getLogger("youtube_charts")


# ============================================================================
# CONSTANTS
# ============================================================================
STATIC_ASSET_MARKERS = (
    ".js",
    ".css",
    "fonts.gstatic",
    "googletagmanager",
    "google-analytics",
    "feedback",
    "g/collect",
)

BLOCKED_STATUS_CODES = (403, 429, 503)


# ============================================================================
# STRUCTURE AND SHADOW DIAGNOSTICS
# ============================================================================
async def log_page_structure(page) -> None:
    """Log element counts and shadow hosts; the layout changes without notice."""
    try:
        structure = await page.evaluate(
            """() => {
                const all = document.querySelectorAll('*');
                const counts = {};
                let shadowHosts = 0;
                const iframes = document.querySelectorAll('iframe').length;
                const ytmc = [];
                for (const el of all) {
                    const tag = el.tagName.toLowerCase();
                    counts[tag] = (counts[tag] || 0) + 1;
                    if (el.shadowRoot) shadowHosts++;
                    if (tag.startsWith('ytmc')) {
                        ytmc.push(tag + ' textLen=' + (el.innerText || '').length);
                    }
                }
                const top = Object.entries(counts)
                    .sort((a, b) => b[1] - a[1])
                    .slice(0, 15)
                    .map(([k, v]) => k + ':' + v)
                    .join(', ');
                return {total: all.length, shadowHosts, iframes, top, ytmc: ytmc.slice(0, 20)};
            }"""
        )
        log.info(
            "Structure: total=%s shadowHosts=%s iframes=%s top=[%s] ytmc=%s",
            structure.get("total"),
            structure.get("shadowHosts"),
            structure.get("iframes"),
            structure.get("top"),
            structure.get("ytmc"),
        )
    except Exception as exc:
        log.info("Structure diagnostics failed: %s", exc)


async def log_shadow_diagnostics(page) -> None:
    """Log the rendered shadow text, which is the real page content here."""
    try:
        text = await page_text_with_shadow(page)
        log.info(
            "Shadow diagnostics: len=%d snippet=%s",
            len(text),
            text[:500].replace("\n", " | "),
        )
        title = await page.evaluate("() => document.title")
        log.info(
            "Page diagnostics: title=%s final_url=%s text_len=%d",
            title,
            page.url,
            len(text),
        )
        if len(text) < 500:
            log.warning(
                "Rendered text is very short (%d). The page may be empty, "
                "blocked or challenged; run with --show-browser --use-chrome "
                "to inspect and solve it.",
                len(text),
            )
    except Exception as exc:
        log.info("Shadow diagnostics failed: %s", exc)


def capture_network(page) -> Tuple[List[Any], List[str]]:
    """Record response URLs and JSON bodies for the network fallback."""
    payloads: List[Any] = []
    urls: List[str] = []

    async def on_response(response) -> None:
        try:
            content_type = (response.headers.get("content-type") or "").lower()
            url = response.url or ""
            status = int(response.status or 0)
            urls.append(f"{status} {url} ct={content_type}")
            if status in BLOCKED_STATUS_CODES:
                log.warning("Blocked response %s on %s", status, url[:300])
            mitigated = (response.headers.get("cf-mitigated") or "").lower()
            if mitigated:
                log.warning("Cloudflare mitigation header on %s", url[:300])
            if not (
                "json" in content_type
                or "text" in content_type
                or "javascript" in content_type
            ):
                return
            try:
                payloads.append(await response.json())
            except Exception:
                try:
                    text = await response.text()
                    if len(text) > 200 and (
                        "TopSongs" in text
                        or "Weekly views" in text
                        or "chart" in text.lower()[:2000]
                    ):
                        payloads.append({"_raw_text": text[:20000], "_url": url})
                except Exception:
                    pass
        except Exception:
            pass

    page.on("response", on_response)
    return payloads, urls


# ============================================================================
# NETWORK LOG
# ============================================================================
def log_network_capture(urls: List[str], page_url: str) -> None:
    """Log captured responses and dump the full list for post-mortem analysis."""
    try:
        log.info("Network captured: %d responses", len(urls))
        for entry in urls[:15]:
            log.info("  net: %s", entry[:300])

        interesting = [
            entry
            for entry in urls
            if not any(marker in entry for marker in STATIC_ASSET_MARKERS)
        ]
        log.info("Network interesting (static assets excluded): %d", len(interesting))
        for entry in interesting[:40]:
            log.info("  net-interesting: %s", entry[:500])

        parts = [part for part in page_url.split("/") if part]
        suffix = "_".join(parts[-2:]) if len(parts) >= 2 else "chart"
        safe_suffix = re.sub(r"[^A-Za-z0-9_.-]+", "-", suffix)[:80]
        name = f"red_{safe_suffix}_{datetime.now():%Y%m%d_%H%M%S}.txt"
        target = LOGS_DIR / "debug" / name
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text("\n".join(urls), encoding="utf-8")
        log.info("Full network log written to %s", target)
    except Exception:
        pass
