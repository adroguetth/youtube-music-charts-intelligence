"""
Selenium Browser - WebDriver Lifecycle Management
============================================================================
Creates configured headless Chrome WebDriver instances for Layer 3.

Features
--------
- Process-wide ChromeDriver path singleton guarded by a lock.
- Lazy Selenium imports so the package loads without Selenium installed.
- On-demand installation of `selenium` and `webdriver-manager`.
- Headless Chrome options with dynamic user-agent and page-load timeout.
- Quits the WebDriver if post-creation setup raises an exception.
- Bounds pip installs and ChromeDriver downloads with timeouts.

Dependencies
------------
- Internal: `config`, `metadata.selenium.utils`.
- External: `threading`, `subprocess`, `sys` (stdlib), `selenium`,
  `webdriver_manager`.
- Downstream: `metadata.extractors.selenium_extractor`.

Requirements
------------
- Python 3.10+
- `selenium`, `webdriver-manager` (auto-installed on first use).

Notes
-----
- ChromeDriver installation is cached per process to avoid repeated downloads
  across videos; the lock prevents concurrent install races.
- The user-agent is resolved in `metadata.selenium.utils` to avoid duplicate
  Chrome version detection logic.
- Chrome's process sandbox is kept enabled; `--no-sandbox` is not used.

Author: Alfonso Droguett
Repository: https://github.com/adroguetth/youtube-music-charts-intelligence
Email: adroguett.consultor@gmail.com
"""

import subprocess
import sys
import threading

from ...config import DRIVER_INSTALL_TIMEOUT, PIP_INSTALL_TIMEOUT, logger
from .utils import get_user_agent


# ============================================================================
# DRIVER SINGLETON
# ============================================================================
# Module-level singleton for the ChromeDriver path (one download per process).
_chromedriver_path: str | None = None
_chromedriver_lock = threading.Lock()


def _run_with_timeout(label: str, func, timeout: float):
    """Run `func` in a daemon thread and fail after `timeout` seconds."""
    outcome = {}

    def worker():
        try:
            outcome["value"] = func()
        except BaseException as exc:  # propagate the original failure
            outcome["error"] = exc

    thread = threading.Thread(target=worker, name=label, daemon=True)
    thread.start()
    thread.join(timeout)
    if thread.is_alive():
        raise TimeoutError(f"{label} timed out after {timeout} seconds")
    if "error" in outcome:
        raise outcome["error"]
    return outcome.get("value")


def _get_chromedriver_path() -> str:
    """Return the ChromeDriver path, installing webdriver-manager on demand."""
    global _chromedriver_path
    if _chromedriver_path is not None:
        return _chromedriver_path
    with _chromedriver_lock:
        if _chromedriver_path is None:
            try:
                from webdriver_manager.chrome import ChromeDriverManager
            except ImportError:
                logger.info("   📦 Installing webdriver-manager...")
                subprocess.check_call(
                    [sys.executable, "-m", "pip", "install", "webdriver-manager"],
                    timeout=PIP_INSTALL_TIMEOUT,
                )
                from webdriver_manager.chrome import ChromeDriverManager
            _chromedriver_path = _run_with_timeout(
                "ChromeDriver install",
                lambda: ChromeDriverManager().install(),
                DRIVER_INSTALL_TIMEOUT,
            )
            logger.debug(f"   🔧 ChromeDriver installed at: {_chromedriver_path}")
    return _chromedriver_path


# ============================================================================
# DRIVER CREATION
# ============================================================================
def create_driver():
    """
    Create a configured headless Chrome WebDriver.

    Returns
    -------
    selenium.webdriver.chrome.webdriver.WebDriver
        Configured Chrome WebDriver with a 30-second page-load timeout.
    """
    # Lazy import Selenium so package import works without the optional dependency.
    try:
        from selenium import webdriver
        from selenium.webdriver.chrome.options import Options
        from selenium.webdriver.chrome.service import Service
    except ImportError:
        logger.info("   📦 Installing selenium...")
        subprocess.check_call(
            [sys.executable, "-m", "pip", "install", "selenium"],
            timeout=PIP_INSTALL_TIMEOUT,
        )
        from selenium import webdriver
        from selenium.webdriver.chrome.options import Options
        from selenium.webdriver.chrome.service import Service

    chrome_options = Options()
    chrome_options.add_argument("--headless=new")
    chrome_options.add_argument("--disable-dev-shm-usage")
    chrome_options.add_argument("--disable-gpu")
    chrome_options.add_argument("--window-size=1920,1080")
    chrome_options.add_argument(f"--user-agent={get_user_agent()}")

    service = Service(_get_chromedriver_path())
    driver = webdriver.Chrome(service=service, options=chrome_options)
    try:
        driver.set_page_load_timeout(30)
    except Exception:
        try:
            driver.quit()
        except Exception:
            pass
        raise

    return driver
