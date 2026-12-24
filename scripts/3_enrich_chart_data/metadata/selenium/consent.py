"""
Selenium Consent - Cookie Consent Dialog Handler
============================================================================
Dismisses YouTube cookie-consent dialogs before watch-page extraction.

Features
--------
- Tries multiple CSS selectors for regional consent layouts.
- Falls back to XPath text matching for accept buttons.
- Reuses the caller-provided wait object or creates one when omitted.
- Uses lazy Selenium imports so the module loads without Selenium installed.

Dependencies
------------
- Internal: `config`.
- External: Selenium WebDriver (lazy import).
- Downstream: `metadata.extractors.selenium_extractor`.

Requirements
------------
- Python 3.10+
- `selenium` only when Layer 3 runs.

Notes
-----
- Selector strings include English and Spanish labels because consent dialogs
  vary by region.
- Failure to find a dialog is not an error; extraction proceeds normally.

Author: Alfonso Droguett
Repository: https://github.com/adroguetth/youtube-music-charts-intelligence
Email: adroguett.consultor@gmail.com
"""

from ...config import logger


# ============================================================================
# CONSENT DIALOG HANDLING
# ============================================================================
def handle_consent_dialog(driver, wait=None) -> bool:
    """
    Dismiss YouTube's cookie-consent dialog when present.

    Tries CSS selectors first, then XPath text-based selectors.

    Parameters
    ----------
    driver : selenium.webdriver.chrome.webdriver.WebDriver
        Active WebDriver instance on a YouTube page.
    wait : WebDriverWait, optional
        Reusable wait instance; a 3-second wait is created when omitted.

    Returns
    -------
    bool
        True when a dialog was found and accepted, False otherwise.
    """
    # Lazy import Selenium so import-time availability is not required.
    from selenium.webdriver.common.by import By
    from selenium.webdriver.support import expected_conditions as EC
    from selenium.webdriver.support.ui import WebDriverWait

    if wait is None:
        wait = WebDriverWait(driver, 3)

    consent_selectors = [
        "button[aria-label*='Accept all']",
        "button[aria-label*='Aceptar todo']",
        "form[action*='consent'] button[type='submit']",
    ]

    for selector in consent_selectors:
        try:
            btn = wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, selector)))
            btn.click()
            logger.debug(f"   🍪 Consent dialog accepted via: {selector}")
            return True
        except Exception:
            continue

    xpath_selectors = [
        "//button[contains(., 'Accept all')]",
        "//button[contains(., 'Aceptar todo')]",
        "//button[contains(., 'Accept')]",
        "//button[contains(., 'Aceptar')]",
        "//button[contains(., 'I agree')]",
        "//button[contains(., 'Acepto')]",
        "//ytd-button-renderer[contains(., 'Accept all')]",
        "//ytd-button-renderer[contains(., 'Aceptar todo')]",
    ]

    for xpath in xpath_selectors:
        try:
            btn = wait.until(EC.element_to_be_clickable((By.XPATH, xpath)))
            btn.click()
            logger.debug(f"   🍪 Consent dialog accepted via XPath: {xpath}")
            return True
        except Exception:
            continue

    logger.debug("   🍪 No consent dialog detected")
    return False
