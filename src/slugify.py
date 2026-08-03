"""Slugify utility — converts a feature title into a branch-safe suffix."""

import re


def slugify(text: str) -> str:
    """Convert *text* into a URL-safe slug suitable for branch suffixes.

    Rules
    -----
    1. Lowercase the input.
    2. Replace any run of non-alphanumeric characters with a single hyphen.
    3. Strip leading and trailing hyphens.
    4. Return ``""`` when the input contains no alphanumeric characters.
    """
    lower = text.lower()
    # Replace every run of non-alphanumeric characters with a single hyphen.
    result = re.sub(r"[^a-z0-9]+", "-", lower)
    # Strip leading/trailing hyphens.
    result = result.strip("-")
    return result
