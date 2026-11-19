from __future__ import annotations

import re

_WORD = re.compile(r"[a-z0-9]+(?:'[a-z]+)?")


def slugify(title: str) -> str:
    return "-".join(_WORD.findall(title.lower()))


def word_count(text: str) -> int:
    return len(_WORD.findall(text.lower()))


def truncate(text: str, limit: int, suffix: str = "...") -> str:
    if limit < 0:
        raise ValueError("limit cannot be negative")
    if len(text) <= limit:
        return text
    if limit <= len(suffix):
        return text[:limit]
    return text[: limit - len(suffix)].rstrip() + suffix