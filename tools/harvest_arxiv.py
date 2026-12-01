#!/usr/bin/env python3
"""Harvest arXiv metadata (CC0) for the hub's paper index.

    python3 tools/harvest_arxiv.py                 # harvest physics:astro-ph:CO, write tools/data/
    python3 tools/harvest_arxiv.py --from 2026-11-01   # incremental: records changed since a date

Lists the records of an OAI-PMH set (default `physics:astro-ph:CO`) from arXiv's endpoint, keeps
those whose primary category (the first one listed) is in --primary (default `astro-ph.CO`), and
writes `tools/data/arxiv-<primary>.tsv.gz`, one line per paper with the columns `id`,
`first_author` (surname, or the collaboration name), `year` (of the first version) and `title`.
An incremental run merges into the existing table. `tools/build_coverage.py` reads the table:
every paper in it gets a line in the hub's `references/coverage/`, so a model can check that an
arXiv ID is the paper a text says it is. arXiv's metadata is CC0
(https://info.arxiv.org/help/oa/metadataPolicy.html).

Each response page is kept under --cache (default `~/.cache/cosmoskill/oai/`) with its
resumption token, so an interrupted harvest resumes where it stopped. Requests are spaced by
--delay seconds and a 503 is retried after the server's Retry-After. Standard library only.
"""

from __future__ import annotations

import argparse
import gzip
import hashlib
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ENDPOINT = "https://oaipmh.arxiv.org/oai"
NS = {"oai": "http://www.openarchives.org/OAI/2.0/", "ax": "http://arxiv.org/OAI/arXiv/"}
COLUMNS = ["id", "first_author", "year", "title"]
USER_AGENT = "cosmoskill-index-builder (https://github.com/corentinravoux/cosmoskill)"


def clean(text: str | None) -> str:
    return " ".join((text or "").replace("\t", " ").split())


def parse_page(xml: bytes, primary: set[str]) -> tuple[dict[str, list[str]], str | None]:
    """({id: [id, first_author, year, title]} for kept records, resumption token or None)."""
    root = ET.fromstring(xml)
    error = root.find("oai:error", NS)
    if error is not None:
        if error.get("code") == "noRecordsMatch":
            return {}, None
        raise RuntimeError(f"OAI error {error.get('code')}: {error.text}")
    rows = {}
    for rec in root.iterfind(".//oai:record", NS):
        meta = rec.find("oai:metadata/ax:arXiv", NS)
        if meta is None:  # deleted record
            continue
        cats = clean(meta.findtext("ax:categories", "", NS)).split()
        if not cats or cats[0] not in primary:
            continue
        ident = clean(meta.findtext("ax:id", "", NS))
        first = meta.find("ax:authors/ax:author", NS)
        author = clean(first.findtext("ax:keyname", "", NS)) if first is not None else ""
        year = clean(meta.findtext("ax:created", "", NS))[:4]
        rows[ident] = [ident, author, year, clean(meta.findtext("ax:title", "", NS))]
    token = root.find(".//oai:resumptionToken", NS)
    return rows, (token.text.strip() if token is not None and token.text and token.text.strip() else None)


def fetch(params: dict[str, str], delay: float, tries: int = 8) -> bytes:
    url = ENDPOINT + "?" + urllib.parse.urlencode(params)
    for attempt in range(tries):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
            with urllib.request.urlopen(req, timeout=300) as resp:
                data = resp.read()
            time.sleep(delay)
            return data
        except urllib.error.HTTPError as err:
            if err.code != 503 or attempt == tries - 1:
                raise
            wait = int(err.headers.get("Retry-After") or 30)
            print(f"503, retry after {wait} s", file=sys.stderr, flush=True)
            time.sleep(wait)
        except (urllib.error.URLError, TimeoutError) as err:
            if attempt == tries - 1:
                raise
            print(f"{err}, retry in 60 s", file=sys.stderr, flush=True)
            time.sleep(60)
    raise RuntimeError("unreachable")


def harvest(set_spec: str, since: str | None, primary: set[str], cache: Path, delay: float) -> dict[str, list[str]]:
    run = hashlib.sha1(f"{set_spec}|{since}".encode()).hexdigest()[:10]
    pages = cache / run
    pages.mkdir(parents=True, exist_ok=True)
    rows: dict[str, list[str]] = {}
    params = {"verb": "ListRecords", "metadataPrefix": "arXiv", "set": set_spec}
    if since:
        params["from"] = since
    n = 0
    while True:
        page = pages / f"{n:05d}.xml.gz"
        if page.exists():
            xml = gzip.decompress(page.read_bytes())
        else:
            xml = fetch(params, delay)
            page.write_bytes(gzip.compress(xml))
        got, token = parse_page(xml, primary)
        rows.update(got)
        n += 1
        print(f"page {n}: {len(got)} kept, {len(rows)} total", flush=True)
        if not token:
            return rows
        params = {"verb": "ListRecords", "resumptionToken": token}


def read_table(path: Path) -> dict[str, list[str]]:
    if not path.exists():
        return {}
    lines = gzip.decompress(path.read_bytes()).decode("utf-8").splitlines()
    return {line.split("\t", 1)[0]: line.split("\t") for line in lines[1:] if line}


def write_table(path: Path, rows: dict[str, list[str]]) -> None:
    text = "\n".join(["\t".join(COLUMNS)] + ["\t".join(rows[i]) for i in sorted(rows)]) + "\n"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(gzip.compress(text.encode("utf-8"), mtime=0))  # mtime 0: same rows, same bytes


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--set", default="physics:astro-ph:CO")
    ap.add_argument("--primary", default="astro-ph.CO", help="comma-separated primary categories to keep")
    ap.add_argument("--from", dest="since", help="YYYY-MM-DD: only records changed since, merged into the table")
    ap.add_argument("--cache", type=Path, default=Path.home() / ".cache" / "cosmoskill" / "oai")
    ap.add_argument("--delay", type=float, default=5.0, help="seconds between requests")
    a = ap.parse_args()
    primary = set(a.primary.split(","))
    out = ROOT / "tools" / "data" / f"arxiv-{'_'.join(sorted(primary))}.tsv.gz"
    rows = read_table(out) if a.since else {}
    rows.update(harvest(a.set, a.since, primary, a.cache, a.delay))
    write_table(out, rows)
    print(f"{out.relative_to(ROOT)}: {len(rows)} papers")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
