"""
Selenium Extractor - Headless Browser Fallback Layer
============================================================================
Layer 3 of the metadata fallback chain using a headless Chromium browser.

Features
--------
- Lazily imports Selenium modules only when Layer 3 is actually invoked.
- Handles YouTube cookie-consent dialogs before DOM extraction.
- Extracts title, duration, channel, and upload date from the watch page.
- Classifies video, channel, and collaboration attributes via `detector`.
- Always closes the WebDriver in a finally block.
- Rejects URLs outside the YouTube allowlist before creating the browser.

Dependencies
------------
- Internal: `config`, `metadata.detector`, `metadata.schema`,
  `metadata.selenium`.
- External: Selenium WebDriver (lazy import).
- Downstream: `metadata.extractors.__init__`, `metadata.orchestrator`.

Requirements
------------
- Python 3.10+
- `selenium`, `webdriver-manager` (installed on demand by `selenium.browser`).

Notes
-----
- Selenium cannot provide likes, comment counts, or audio language; those
  fields remain at zero defaults unless Layer 1 populated them.
- Failures are returned as a populated metadata dict with `error` set rather
  than raised, keeping the orchestrator fallback flow intact.

Author: Alfonso Droguett
Repository: https://github.com/adroguetth/youtube-music-charts-intelligence
Email: adroguett.consultor@gmail.com
"""

from ..schema import empty_metadata
from ...config import logger
from ...utils import normalize_youtube_url


# ============================================================================
# LAYER 3 EXTRACTOR
# ============================================================================
def fetch_metadata_via_selenium(url: str, artists_csv: str = "") -> dict:
    """
    Fetch basic video metadata using a headless Chromium browser.

    Parameters
    ----------
    url : str
        Full YouTube video URL.
    artists_csv : str, optional
        Raw `Artist Names` string for collaboration detection.

    Returns
    -------
    dict
        Populated metadata dict; on failure `error` is non-empty.
    """
    from ..detector import (
        detect_channel_type,
        detect_collaboration,
        detect_video_type,
        parse_upload_season,
    )
    from ..selenium.browser import create_driver
    from ..selenium.consent import handle_consent_dialog
    from ..selenium.parser import extract_metadata_from_page

    metadata = empty_metadata()
    safe_url = normalize_youtube_url(url)
    if safe_url is None:
        metadata["error"] = "Selenium: rejected non-YouTube URL"
        return metadata

    errors = []
    driver = None

    try:
        driver = create_driver()
        driver.get(safe_url)

        # Dismiss cookie consent before reading the watch-page DOM.
        handle_consent_dialog(driver)
        page_data = extract_metadata_from_page(driver)

        if page_data.get("duration_s"):
            metadata["Duration (s)"] = page_data["duration_s"]
            metadata["duration (m:s)"] = page_data["duration_ms"]

        if page_data.get("upload_date"):
            metadata["upload_date"] = page_data["upload_date"]
            metadata.update(parse_upload_season(page_data["upload_date"]))

        title = page_data.get("title", "")
        channel = page_data.get("channel", "")

        metadata.update(detect_video_type(title, ""))
        metadata.update(detect_channel_type(channel))
        metadata.update(detect_collaboration(title, artists_csv))

        return metadata

    except Exception as e:
        errors.append(f"Selenium error: {e}")
        logger.warning(f"   ⚠️ Selenium layer failed: {e}")

    finally:
        if driver is not None:
            try:
                driver.quit()
            except Exception:
                pass

    if errors:
        metadata["error"] = " | ".join(errors)

    return metadata
