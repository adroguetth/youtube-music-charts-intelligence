"""
Selenium Parser - Watch-Page DOM Metadata Extraction
============================================================================
Extracts title, duration, channel, and upload date from the YouTube DOM.

Features
--------
- Waits explicitly for each target element with a 10-second timeout.
- Parses YouTube duration labels into seconds and `M:SS` format.
- Reads upload date from the `datePublished` structured-data meta tag.
- Logs per-field extraction failures at debug level and continues.

Dependencies
------------
- Internal: `config`, `metadata.selenium.utils`.
- External: Selenium WebDriver (lazy import).
- Downstream: `metadata.extractors.selenium_extractor`.

Requirements
------------
- Python 3.10+
- `selenium` only when Layer 3 runs.

Notes
-----
- Page extraction is best-effort; missing fields are simply omitted from the
  returned dict and default metadata values apply.
- Selectors target YouTube's watch-page renderers and may require updates if
  the DOM changes.

Author: Alfonso Droguett
Repository: https://github.com/adroguetth/youtube-music-charts-intelligence
Email: adroguett.consultor@gmail.com
"""

from ...config import logger
from .utils import parse_duration_text


# ============================================================================
# DOM EXTRACTION
# ============================================================================
def extract_metadata_from_page(driver) -> dict:
    """
    Extract available metadata from the current YouTube video page.

    Parameters
    ----------
    driver : selenium.webdriver.chrome.webdriver.WebDriver
        WebDriver instance navigated to a video page.

    Returns
    -------
    dict
        Extracted fields (`title`, `duration_s`, `duration_ms`, `channel`,
        `upload_date`); omitted when extraction fails.
    """
    # Lazy import Selenium so the package imports without the optional dependency.
    from selenium.webdriver.common.by import By
    from selenium.webdriver.support import expected_conditions as EC
    from selenium.webdriver.support.ui import WebDriverWait

    wait = WebDriverWait(driver, 10)
    data = {}

    try:
        title_el = wait.until(
            EC.presence_of_element_located(
                (By.CSS_SELECTOR, "h1.ytd-video-primary-info-renderer")
            )
        )
        data["title"] = title_el.text
    except Exception as e:
        logger.debug(f"   ⚠️ Selenium: could not extract title: {e}")

    try:
        dur_el = wait.until(
            EC.presence_of_element_located((By.CSS_SELECTOR, "span.ytp-time-duration"))
        )
        data["duration_s"] = parse_duration_text(dur_el.text)
        if data["duration_s"]:
            data["duration_ms"] = f"{data['duration_s'] // 60}:{data['duration_s'] % 60:02d}"
    except Exception as e:
        logger.debug(f"   ⚠️ Selenium: could not extract duration: {e}")

    try:
        channel_el = wait.until(
            EC.presence_of_element_located((By.CSS_SELECTOR, "a.ytd-channel-name"))
        )
        data["channel"] = channel_el.text
    except Exception as e:
        logger.debug(f"   ⚠️ Selenium: could not extract channel: {e}")

    try:
        date_el = driver.find_element(
            By.CSS_SELECTOR, "meta[itemprop='datePublished']"
        )
        date_str = date_el.get_attribute("content")[:10]
        if date_str:
            data["upload_date"] = date_str
    except Exception as e:
        logger.debug(f"   ⚠️ Selenium: could not extract upload date: {e}")

    return data
