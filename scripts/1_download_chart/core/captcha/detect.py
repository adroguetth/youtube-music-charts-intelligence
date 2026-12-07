"""
Challenge Detection
============================================================================
Detects reCAPTCHA, hCaptcha, Turnstile and Cloudflare interstitials on the
chart page without a human in the loop.

Features
--------
- Frame, shadow-piercing locator and deep JS-walk signals.
- Visible-size checks so 1px background iframes are ignored.
- Page-title and rendered-text checks for Cloudflare interstitials.
- Chart-content probe used to decide whether the page is usable.

Dependencies
------------
- Internal: extraction.dom (shadow text), captcha.base.
- External: asyncio, logging, time (stdlib); Playwright page object.
- Downstream: captcha.recovery, captcha, download.playwright.

Requirements
------------
- Python 3.10+
- A Playwright page object.

Notes
-----
- Solving a challenge programmatically is not attempted. The reliable levers
  are a trusted profile, a headed browser, a warm session and a fresh IP.
- A successful chart render resets the shared challenge streak.

Author: Alfonso Droguett
Repository: https://github.com/adroguetth/youtube-music-charts-intelligence
Email: adroguett.consultor@gmail.com
"""

from __future__ import annotations

import asyncio
import logging
import time

from .base import has_chart_content, reset_challenge_streak
from ..extraction.dom import page_text_with_shadow

log = logging.getLogger("youtube_charts")


# ============================================================================
# JAVASCRIPT PROBE
# ============================================================================
JS_CAPTCHA_PROBE = """() => {
    const SKIP = new Set(['STYLE','SCRIPT','NOSCRIPT','TEMPLATE','LINK','META','HEAD']);
    let found = false;
    let foundText = '';
    function walk(root) {
        if (!root || found) return;
        const els = root.querySelectorAll ? root.querySelectorAll('*') : [];
        for (const el of els) {
            if (found) break;
            // reCAPTCHA iframe at any nesting level.
            if (el.tagName === 'IFRAME') {
                const s = (el.getAttribute('src') || '').toLowerCase();
                const markers = ['recaptcha', 'api2', 'bframe', 'hcaptcha', 'turnstile', 'challenges.cloudflare.com', 'challenge-platform'];
                if (markers.some(m => s.includes(m))) {
                    const r = el.getBoundingClientRect ? el.getBoundingClientRect() : {width:0,height:0};
                    if (r.width >= 200 && r.height >= 80) { found = true; foundText = 'iframe:'+s.slice(0,80); break; }
                }
            }
            const cls = (el.className || '').toString().toLowerCase();
            const id = (el.id || '').toLowerCase();
            const challengeMarker = ['recaptcha', 'hcaptcha', 'turnstile', 'cf-challenge', 'challenge-form', 'challenge-running'];
            if (challengeMarker.some(m => cls.includes(m) || id.includes(m))) {
                const r = el.getBoundingClientRect ? el.getBoundingClientRect() : {width:0,height:0};
                if (r.width >= 200 && r.height >= 80) { found = true; foundText = 'class/id challenge'; break; }
            }
            if (el.shadowRoot) walk(el.shadowRoot);
        }
        // Challenge text rendered directly in this root.
        try {
            const iter = document.createTreeWalker(root, NodeFilter.SHOW_TEXT, null, false);
            let n;
            while (n = iter.nextNode()) {
                const p = n.parentElement;
                if (!p || SKIP.has(p.tagName)) continue;
                const v = (n.nodeValue || '').toLowerCase();
                if (v.includes('select all images') || v.includes('click verify') || v.includes("i'm not a robot") || v.includes('verify you are human') || v.includes('checking your browser') || v.includes('just a moment') || v.includes('unusual traffic')) {
                    found = true; foundText = 'text:'+v.slice(0,80); break;
                }
            }
        } catch(e) {}
    }
    walk(document);
    return found ? foundText : '';
}"""


# ============================================================================
# CONTENT AND SIGNAL CONSTANTS
# ============================================================================
CHALLENGE_FRAME_MARKERS = (
    "recaptcha",
    "google.com/recaptcha",
    "/api2/",
    "bframe",
    "/anchor",
    "hcaptcha",
    "turnstile",
    "challenges.cloudflare.com",
    "challenge-platform",
)

CHALLENGE_SELECTORS = (
    'iframe[src*="recaptcha"]',
    'iframe[src*="google.com/recaptcha"]',
    'iframe[src*="api2"]',
    'iframe[src*="hcaptcha"]',
    'iframe[src*="turnstile"]',
    'iframe[src*="challenges.cloudflare.com"]',
    "div.g-recaptcha",
    "div.h-captcha",
    "div.cf-turnstile",
    "#challenge-form",
    "#challenge-running",
)

CHALLENGE_TEXTS = (
    "Select all images",
    "Click verify",
    "I'm not a robot",
    "Verify you are human",
    "Checking your browser",
    "Just a moment",
    "Enable JavaScript and cookies to continue",
    "unusual traffic",
)

CHALLENGE_TITLES = (
    "just a moment",
    "attention required",
    "verify you are human",
)

# ============================================================================
# DETECTION
# ============================================================================
async def wait_for_chart(
    page, timeout_s: float = 20.0, poll_s: float = 1.0
) -> bool:
    """Poll the rendered shadow text until the chart appears or time runs out."""
    deadline = time.monotonic() + timeout_s
    while time.monotonic() < deadline:
        try:
            if has_chart_content(await page_text_with_shadow(page)):
                reset_challenge_streak()
                return True
        except Exception:
            pass
        await asyncio.sleep(poll_s)
    return False


async def detect_captcha(page) -> bool:
    """True when a visible captcha is present and the chart is not rendered."""
    try:
        shadow_text = await page_text_with_shadow(page)
        lowered = (shadow_text or "").lower()

        if has_chart_content(shadow_text):
            return False
        if len(shadow_text) > 2000 and (
            "weekly top songs" in lowered or "top songs" in lowered
        ):
            return False

        # Playwright frames are the most reliable signal: the challenge iframe
        # is cross-origin, but its URL is still listed here.
        try:
            for frame in page.frames:
                frame_url = (frame.url or "").lower()
                if any(marker in frame_url for marker in CHALLENGE_FRAME_MARKERS):
                    log.info("Captcha detected via frame: %s", frame.url[:200])
                    return True
        except Exception:
            pass

        # Cloudflare and similar interstitials replace the title entirely.
        try:
            title = (await page.title() or "").lower()
            if any(marker in title for marker in CHALLENGE_TITLES):
                log.info("Captcha detected via page title: %s", title[:120])
                return True
        except Exception:
            pass

        # Locators pierce shadow DOM, unlike document.querySelectorAll.
        try:
            locator = page.locator(", ".join(CHALLENGE_SELECTORS))
            if await locator.count() > 0:
                for index in range(await locator.count()):
                    try:
                        box = await locator.nth(index).bounding_box(timeout=1000)
                        if (
                            box
                            and box.get("width", 0) >= 200
                            and box.get("height", 0) >= 80
                        ):
                            log.info(
                                "Captcha detected via visible iframe: %sx%s",
                                box.get("width"),
                                box.get("height"),
                            )
                            return True
                    except Exception:
                        continue
        except Exception:
            pass

        # Deep walk over light and shadow trees, including layout size checks
        # so background 1px iframes are not reported as challenges.
        try:
            marker = await page.evaluate(JS_CAPTCHA_PROBE)
            if marker:
                log.info("Captcha detected via deep walk: %s", marker)
                return True
        except Exception as exc:
            log.info("Captcha deep-walk probe failed: %s", exc)

        try:
            for text in CHALLENGE_TEXTS:
                locator = page.get_by_text(text, exact=False)
                if await locator.count() > 0:
                    log.info("Captcha detected via visible text: %s", text)
                    return True
        except Exception:
            pass

        return False
    except Exception as exc:
        log.info("Captcha detection failed: %s", exc)
        return False
