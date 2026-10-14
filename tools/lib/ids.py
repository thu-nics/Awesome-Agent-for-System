"""Stable-ID minting and link classification.

IDs are minted once during migration and are immutable afterwards: fixing a
typo in a title must never re-key an entry, because the id is what keeps the
the three list views, the results layer and outside `#anchor` links in sync.
"""

from __future__ import annotations

import re
import unicodedata

# Container repos that many rows cite as their "paper" link. They host a whole
# contest/workshop, so deriving an id from them would collapse unrelated works.
CONTAINER_REPOS = {
    "flashinfer-ai/mlsys26-contest",
    "dl4c.github.io",
    "llm4eda.org",
    "harvard-edge.github.io",
}

# Hosts whose pages merely *list* a work (workshop programs, conference
# catalogs) as opposed to being the work's own page.
PROGRAM_HOSTS = {
    "harvard-edge.github.io",
    "dl4c.github.io",
    "llm4eda.org",
    "cloudintelligenceworkshop.org",
    "adecos-netsoft.com",
    "neurips.cc",
    "iclr.cc",
    "icml.cc",
    "mlsys.org",
    "microarch.org",
    "asplos-conference.org",
    "vldb.org",
    "aspdac.com",
    "acsos.org",
    "sigops.org",
    "eurosys.org",
    "pldi26.sigplan.org",
    "iiswc.org",
    "ssft-sri.github.io",
    "iclad.ai",
    "aaai.org",
    "kdd.org",
    "2026.acsos.org",
    "2026.eurosys.org",
}

PROGRAM_PATH_PATTERNS = (
    "workshop",
    "program",
    "/virtual/",
    "sessions-catalog",
    "/on-demand/",
    "schedule",
    "tutorial",
    "/activities/",
    "conference-activities",
    "call-for-papers",
)

FIRST_HAND_PATTERNS = (
    "arxiv.org",
    "doi.org",
    "aclanthology.org",
    "openreview.net",
    "usenix.org",
    "dl.acm.org",
    "nature.com",
    "ojs.aaai.org",
    "ieeexplore.ieee.org",
    "proceedings.mlr.press",
)

# Publisher-hosted copies of the work itself. These are not `arxiv`-shaped so
# they get no id of their own, but they are first-hand evidence that the row is
# a work rather than a talk about one — without them `provenance` would call a
# proceedings paper workshop-only and the rollup would swallow it.
PUBLISHER_HOSTS = {
    "proceedings.iclr.cc",
    "proceedings.neurips.cc",
    "proceedings.mlr.press",
    "openaccess.thecvf.com",
    "research.google",
    "research.microsoft.com",
    "research.nvidia.com",
    "stars.library.ucf.edu",
}


def normalize_title(title: str) -> str:
    """Casefold + NFKC + strip punctuation, for matching and slug fallback."""
    t = unicodedata.normalize("NFKC", str(title)).casefold()
    return re.sub(r"[^0-9a-z一-鿿]+", "", t)


def slug_title(title: str, limit: int = 60) -> str:
    t = unicodedata.normalize("NFKC", str(title)).casefold()
    t = re.sub(r"[^0-9a-z一-鿿]+", "-", t).strip("-")
    return t[:limit].strip("-")


# --- link source classification -------------------------------------------


def link_source(url: str) -> str:
    u = url.lower()
    host = re.sub(r"^https?://", "", u).split("/")[0]
    if host in PROGRAM_HOSTS or any(p in u for p in PROGRAM_PATH_PATTERNS):
        # A first-hand host under a program path is still first-hand.
        if not any(p in u for p in FIRST_HAND_PATTERNS):
            return "program"
    if "arxiv.org" in host:
        return "arxiv"
    if "doi.org" in host:
        return "doi"
    if "aclanthology.org" in host:
        return "acl"
    if "openreview.net" in host:
        return "openreview"
    if "usenix.org" in host:
        return "usenix"
    if "dl.acm.org" in host:
        return "acm"
    if "nature.com" in host:
        return "nature"
    if "ojs.aaai.org" in host:
        return "aaai"
    if "github.com" in host:
        return "github"
    if host in PUBLISHER_HOSTS:
        return "publisher"
    return "primary"


def is_first_hand(source: str) -> bool:
    return source in {
        "arxiv",
        "doi",
        "acl",
        "openreview",
        "usenix",
        "acm",
        "nature",
        "aaai",
        "github",
        "publisher",
    }


# --- id minting ------------------------------------------------------------


def _arxiv_id(url: str) -> str | None:
    m = re.search(r"arxiv\.org/(?:abs|pdf)/([^?#\s]+)", url)
    if not m:
        return None
    aid = m.group(1)
    aid = re.sub(r"\.pdf$", "", aid)
    aid = re.sub(r"v\d+$", "", aid)
    aid = aid.strip("/")
    if not aid:
        return None
    # Old-style ids (cs/0701001) keep their slash; new-style are bare.
    return f"arxiv:{aid}"


def _doi_id(url: str) -> str | None:
    m = re.search(r"doi\.org/(10\.[^?#\s]+)", url)
    return f"doi:{m.group(1).lower()}" if m else None


def _openreview_id(url: str) -> str | None:
    m = re.search(r"openreview\.net/(?:forum|pdf)\?id=([^&#\s]+)", url)
    return f"openreview:{m.group(1)}" if m else None


def _acl_id(url: str) -> str | None:
    m = re.search(r"aclanthology\.org/([^/?#\s]+)", url)
    return f"acl:{m.group(1)}" if m else None


def _usenix_id(url: str) -> str | None:
    m = re.search(r"usenix\.org/conference/([^/?#\s]+)/presentation/([^/?#\s]+)", url)
    return f"usenix:{m.group(1)}/{m.group(2)}" if m else None


def _gh_id(url: str) -> str | None:
    m = re.search(r"github\.com/([^/?#\s]+)/([^/?#\s]+)", url)
    if not m:
        return None
    owner, repo = m.group(1), re.sub(r"\.git$", "", m.group(2))
    full = f"{owner}/{repo}"
    if full.lower() in CONTAINER_REPOS:
        return None
    return f"gh:{full}"


_SOURCE_TO_ID = {
    "arxiv": _arxiv_id,
    "doi": _doi_id,
    "openreview": _openreview_id,
    "acl": _acl_id,
    "usenix": _usenix_id,
}

_PRECEDENCE = ("arxiv", "doi", "openreview", "acl", "usenix", "github")


def mint_id(title: str, year: int | None, links: list[dict]) -> str:
    """First match wins; falls back to a slug when no first-hand link exists."""
    by_source: dict[str, list[str]] = {}
    for link in links:
        by_source.setdefault(link.get("source", ""), []).append(link.get("url", ""))

    for source in _PRECEDENCE:
        fn = _gh_id if source == "github" else _SOURCE_TO_ID.get(source)
        if fn is None:
            continue
        for url in by_source.get(source, []):
            # A github link only mints an id when it points at a repo root.
            if source == "github" and re.search(r"github\.com/[^/]+/[^/]+/(?:tree|blob|pull|issues)", url):
                continue
            minted = fn(url)
            if minted:
                return minted

    return f"slug:{year if year else '0000'}-{slug_title(title)}"


def derive_provenance(links: list[dict]) -> str:
    if not links:
        return "no-link"
    if any(is_first_hand(l.get("source", "")) for l in links):
        return "primary"
    return "workshop-only"


def derive_kind(url: str) -> str:
    """The `paper`/`blog`/`code` label, re-derived from the URL when absent."""
    u = url.lower()
    if "github.com" in u or "gitlab.com" in u:
        return "code"
    if any(p in u for p in FIRST_HAND_PATTERNS):
        return "paper"
    return "blog"
