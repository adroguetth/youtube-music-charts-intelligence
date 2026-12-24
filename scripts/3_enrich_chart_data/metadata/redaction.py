"""
Metadata Redaction - Secret-Safe Error Sanitization
============================================================================
Removes secrets and credential query parameters from diagnostic messages.

Features
--------
- Replaces explicit secret values with `[REDACTED]`.
- Redacts credential query parameters such as `key=` and `token=`.
- Leaves non-sensitive diagnostic text intact for troubleshooting.

Dependencies
------------
- Internal: None.
- External: `re`, `typing`, `urllib.parse` (stdlib).
- Downstream: `metadata.extractors.api_extractor`,
  `metadata.orchestrator`, `pipeline.phases.enrich`.

Requirements
------------
- Python 3.10+

Notes
-----
- Error strings are persisted in the output SQLite database and emitted in
  CI logs, so every layer must sanitize exceptions before storing them.
- Query-parameter redaction is case-insensitive and covers `?`, `&`, and
  whitespace/punctuation boundaries regardless of URL parsing success.

Author: Alfonso Droguett
Repository: https://github.com/adroguetth/youtube-music-charts-intelligence
Email: adroguett.consultor@gmail.com
"""

import re
from typing import Iterable
from urllib.parse import quote, quote_plus

# ============================================================================
# REDACTION PATTERNS
# ============================================================================
_CREDENTIAL_PARAM_PATTERN = re.compile(
    r"(?i)((?:^|[?&\s,;'\"(])(?:key|api_key|apikey|access_token|token)=)"
    r"[^&\s'\"<>]+"
)
_REDACTED = "[REDACTED]"


# ============================================================================
# PUBLIC API
# ============================================================================
def sanitize_error(error: object, secrets: Iterable[str] = ()) -> str:
    """
    Return an error message with secrets and credential parameters redacted.

    Parameters
    ----------
    error : object
        Exception instance or error text to sanitize.
    secrets : Iterable[str], optional
        Secret values that must never appear in diagnostics.

    Returns
    -------
    str
        Sanitized error text safe for logs and persisted `error` columns.
    """
    message = str(error)
    for secret in secrets:
        if not secret or not isinstance(secret, str):
            continue
        variants = {
            secret,
            quote(secret, safe=""),
            quote_plus(secret, safe=""),
        }
        for variant in sorted(variants, key=len, reverse=True):
            if variant:
                message = message.replace(variant, _REDACTED)
    return _CREDENTIAL_PARAM_PATTERN.sub(rf"\1{_REDACTED}", message)


__all__ = ["sanitize_error"]
