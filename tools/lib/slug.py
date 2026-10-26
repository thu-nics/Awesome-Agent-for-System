"""GitHub heading anchors, reproduced closely enough to be linkable.

The `Contents` block on each page and every outside `#some-heading` link depend
on GitHub's own slug rules, so the generator has to produce the same string
GitHub will. Getting this wrong is silent: the page still renders, the anchor
just goes nowhere.

Rules, in order:

1. lowercase;
2. drop every character that is not a word character, hyphen or space —
   `\\w` under Python 3 is Unicode-aware, which is what keeps CJK headings
   (and therefore their anchors) intact;
3. spaces become hyphens;
4. on collision, append `-1`, `-2`, … to the second and later occurrences.

The duplicate counting is over the whole *file* — not per section, and not
across files either, because GitHub resets it for each document. One Slugger per
page, never shared between pages, or a page inherits suffixes that belong to
another one's repeats.

That reset is why splitting the Parts into their own files retired the `-1`
suffixes this module used to have to produce: "Kernel & Operator Generation" is
a first occurrence in both system-domains.md and benchmarks.md.
"""

from __future__ import annotations

import re

_STRIP = re.compile(r"[^\w\- ]", re.UNICODE)
_SPACES = re.compile(r" ")


def slugify(heading: str) -> str:
    """One heading -> its anchor, ignoring duplicates."""
    s = _STRIP.sub("", heading.strip().lower())
    return _SPACES.sub("-", s)


class Slugger:
    """Stateful slugifier that appends `-1`/`-2` the way GitHub does."""

    def __init__(self) -> None:
        self._seen: dict[str, int] = {}

    def slug(self, heading: str) -> str:
        base = slugify(heading)
        n = self._seen.get(base, 0)
        self._seen[base] = n + 1
        return base if n == 0 else f"{base}-{n}"

    def reset(self) -> None:
        self._seen.clear()
