"""
Automatic Challenge Recovery
============================================================================
Two-rung recovery ladder for a detected challenge, with no human interaction.

Features
--------
- Reload rung that clears half-rendered interstitials.
- Site-root cycle rung that re-issues consent and session state.
- Jittered settle delays instead of fixed sleeps.
- Hard streak cap that stops the ladder before burning the egress.

Dependencies
------------
- Internal: captcha.base, captcha.detect.
- External: asyncio, logging, random (stdlib); Playwright page object.
- Downstream: captcha, download.playwright.

Requirements
------------
- Python 3.10+
- A Playwright page object.

Notes
-----
- If both rungs fail, the caller rotates egress and retries with backoff; the
  profile is left untouched.

Author: Alfonso Droguett
Repository: https://github.com/adroguetth/youtube-music-charts-intelligence
Email: adroguett.consultor@gmail.com
"""

from __future__ import annotations

import asyncio
import logging
import random

from .base import MAX_CHALLENGE_STREAK, register_challenge
from .detect import wait_for_chart

log = logging.getLogger("youtube_charts")


# ============================================================================
# AUTOMATIC RECOVERY
# ============================================================================
# ============================================================================
# AUTOMATIC RECOVERY
# ============================================================================
async def _settle(seconds: float) -> None:
    """Wait with jitter so the recovery timing is not perfectly regular."""
    await asyncio.sleep(random.uniform(seconds * 0.75, seconds * 1.35))


async def _reload_and_check(page, settle_s: float) -> bool:
    """Recovery rung 1: reload the same URL with a fresh challenge token."""
    try:
        await page.reload(wait_until="domcontentloaded", timeout=60_000)
    except Exception as exc:
        log.info("Reload during recovery failed: %s", exc)
        return False
    await _settle(settle_s)
    return await wait_for_chart(page, timeout_s=10.0)


async def _root_cycle_and_check(
    page, url: str, settle_s: float, root_url: str = "https://charts.youtube.com/"
) -> bool:
    """Recovery rung 2: bounce through the site root, then retry the chart.

    The interstitial is issued per navigation and its token is tied to the
    session's last top-level document. A root navigation re-issues consent and
    session state, so the subsequent chart request is usually served normally.
    """
    try:
        await page.goto(root_url, wait_until="domcontentloaded", timeout=60_000)
        await _settle(settle_s)
        await page.goto(url, wait_until="domcontentloaded", timeout=60_000)
    except Exception as exc:
        log.info("Root cycle during recovery failed: %s", exc)
        return False
    await _settle(settle_s)
    return await wait_for_chart(page, timeout_s=15.0)


async def attempt_challenge_escape(
    page, url: str, settle_s: float = 8.0
) -> bool:
    """Run the automatic recovery ladder; no human is ever involved.

    Rung 1 reloads the document, which clears half-rendered interstitials.
    Rung 2 re-enters from the site root, which re-issues the session state the
    challenge token is bound to. If both fail, the caller rotates egress and
    retries with backoff; the profile is left untouched.
    """
    streak = register_challenge()
    if streak > MAX_CHALLENGE_STREAK:
        log.error(
            "Challenge streak reached %d; stopping recovery to protect the IP",
            streak,
        )
        return False

    log.warning(
        "Challenge detected at %s (streak %d/%d); attempting automatic recovery",
        url,
        streak,
        MAX_CHALLENGE_STREAK,
    )
    if await _reload_and_check(page, settle_s):
        log.info("Challenge cleared after reload; resuming extraction")
        return True
    log.info("Reload did not clear the challenge; retrying via the site root")
    if await _root_cycle_and_check(page, url, settle_s):
        log.info("Challenge cleared after root cycle; resuming extraction")
        return True
    return False
