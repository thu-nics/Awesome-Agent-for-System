"""GitHub heading anchors, reproduced closely enough to be linkable.

The README's `## Contents` block and every outside `#some-heading` link depend
on GitHub's own slug rules, so the generator has to produce the same string
GitHub will. Getting this wrong is silent: the README still renders, the anchor
just goes nowhere.

Rules, in order:

1. lowercase;
2. drop every character that is not a word character, hyphen or space —
   `\\w` under Python 3 is Unicode-aware, which is what keeps CJK headings
   (and therefore their anchors) intact;
3. spaces become hyphens;
4. on collision, append `-1`, `-2`, … to the second and later occurrences.

The duplicate counting is over the *whole document*, not per section, because
that is what GitHub does: "Kernel & Operator Generation" appears under both
Part II and Part III, so the Part III one is `#kernel--operator-generation-1`.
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
