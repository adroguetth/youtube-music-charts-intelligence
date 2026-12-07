"""
Browser Identity Script
============================================================================
Initialization script injected into every document to keep the navigator
surface coherent with a real headed Chrome session.

Features
--------
- Removes the ``navigator.webdriver`` automation marker.
- Reports English languages consistent with the context locale.
- Provides plugin and mime-type collections with the usual helper methods.
- Exposes ``window.chrome`` and a consistent notification permission answer.

Dependencies
------------
- Internal: none.
- External: none (plain JavaScript evaluated by Playwright).
- Downstream: core.browser.

Requirements
------------
- Python 3.10+
- A Chromium-based browser.

Notes
-----
- The script is intentionally minimal: over-spoofing creates inconsistencies
  that are easier to detect than the original headless markers.
- It runs as an init script, so it must not depend on page globals that are not
  available before the document loads.

Author: Alfonso Droguett
Repository: https://github.com/adroguetth/youtube-music-charts-intelligence
Email: adroguett.consultor@gmail.com
"""

from __future__ import annotations


ANTI_DETECTION_SCRIPT = """
Object.defineProperty(navigator, 'webdriver', { get: () => undefined });
Object.defineProperty(navigator, 'languages', { get: () => ['en-US','en'] });
const fakePlugins = [
    {name: 'PDF Viewer', filename: 'internal-pdf-viewer'},
    {name: 'Chrome PDF Viewer', filename: 'internal-pdf-viewer'},
    {name: 'Chromium PDF Viewer', filename: 'internal-pdf-viewer'},
];
fakePlugins.item = (index) => fakePlugins[index] || null;
fakePlugins.namedItem = (name) => fakePlugins.find((plugin) => plugin.name === name) || null;
fakePlugins.refresh = () => {};
Object.defineProperty(navigator, 'plugins', { get: () => fakePlugins });
const fakeMimeTypes = [
    {type: 'application/pdf', suffixes: 'pdf', description: 'Portable Document Format'},
    {type: 'text/pdf', suffixes: 'pdf', description: 'Portable Document Format'},
];
fakeMimeTypes.item = (index) => fakeMimeTypes[index] || null;
fakeMimeTypes.namedItem = (name) => fakeMimeTypes.find((mime) => mime.type === name) || null;
Object.defineProperty(navigator, 'mimeTypes', { get: () => fakeMimeTypes });
if (!window.chrome) {
    Object.defineProperty(window, 'chrome', { value: { runtime: {} } });
}
const originalQuery = window.navigator.permissions.query;
window.navigator.permissions.query = (parameters) => (
    parameters && parameters.name === 'notifications'
        ? Promise.resolve({ state: Notification.permission })
        : originalQuery(parameters)
);
"""
