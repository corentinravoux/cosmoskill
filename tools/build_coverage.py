#!/usr/bin/env python3
"""Write the hub's coverage index: every arXiv paper the base skills cite, and where.

    python3 tools/build_coverage.py           # write plugin/skills/observational-cosmology/references/coverage/
    python3 tools/build_coverage.py --check   # exit 1 if a file is stale, missing or left over

One line per arXiv ID, with the columns
`id`, `first_author`, `year`, `title` (from the first `sources.tsv` that lists the paper, empty if none does)
and `places`: the `<skill>/<file>#<key>` whose text cites `arXiv:<id>`, joined by `; `,
`<file>` being `skill` for a `SKILL.md`, otherwise the path below the skill without `.md`; `#<key>` is
the key of the section the citation sits in, left out above the first key. Places are listed lowest
level first (L1 `skill`, L2 `references/`, L3 `deep/`), at most MAX_PLACES of them; the rest are counted
per skill (`+12 more: cosmo-cmb 9, cosmo-weak-lensing 3`), so a Grep hit stays one short line. A
paper listed in a `sources.tsv` but cited in no text gets `<skill>/sources` in its places.

The index is split into `coverage/<prefix>.tsv` files, each with the header line, because
Anthropic's directory refuses files of 256 KiB or more: `old` holds the old-style IDs
(`astro-ph/0110414`); a new-style ID goes by its first two digits (the year), and a file that would
pass SHARD_BYTES is split again by one more character of the ID (`2501`, `2502`, ...). The skills tell
the model to Grep an ID in the directory before answering about a paper: a line means the skills
cite it, and where to read; no line means they do not, so the skills have nothing to add.
Personal and project layers are not indexed (they are read with `layers.py`). Standard library only.
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(Path(__file__).resolve().parent))
from layout import SKILLS  # noqa: E402

OUT = ROOT / SKILLS / "observational-cosmology" / "references" / "coverage"
SHARD_BYTES = 192 * 1024
COLUMNS = ["id", "first_author", "year", "title", "places"]
NEW_ID = r"\d{4}\.\d{4,5}"
OLD_ID = r"[a-z][a-z\-]*(?:\.[A-Z]{2})?/\d{7}"
ID_RE = re.compile(rf"^(?:{NEW_ID}|{OLD_ID})$")
CITE_RE = re.compile(rf"arXiv:\s?({NEW_ID}|{OLD_ID})(?:v\d+)?")
KEY_RE = re.compile(r"<!--\s*key:\s*([A-Za-z0-9][\w\-]*)\s*-->")
MAX_PLACES = 8


def clean(field: str) -> str:
    return " ".join(field.replace("\t", " ").split())


def place_name(skill: Path, path: Path) -> str:
    rel = path.relative_to(skill)
    return "skill" if rel.as_posix() == "SKILL.md" else rel.with_suffix("").as_posix()


def cited_places(skill: Path) -> dict[str, list[str]]:
    """{arXiv id: [<skill>/<file>#<key>, ...]} for the text of one skill, in file order."""
    found: dict[str, list[str]] = {}
    for path in sorted(skill.rglob("*.md")):
        if path.name.startswith("_"):
            continue  # a run's progress checkpoint, not skill text
        name, key = place_name(skill, path), None
        for line in path.read_text(encoding="utf-8").splitlines():
            m = KEY_RE.search(line)
            if m:
                key = m.group(1)
            for ident in CITE_RE.findall(line):
                place = f"{skill.name}/{name}" + (f"#{key}" if key else "")
                if place not in found.setdefault(ident, []):
                    found[ident].append(place)
    return found


def listed(skill: Path) -> dict[str, dict[str, str]]:
    """{arXiv id: row} from the skill's `references/sources.tsv`; non-arXiv rows are skipped."""
    table = skill / "references" / "sources.tsv"
    if not table.is_file():
        return {}
    lines = table.read_text(encoding="utf-8").splitlines()
    if not lines:
        return {}
    header = lines[0].split("\t")
    rows = {}
    for line in lines[1:]:
        row = dict(zip(header, line.split("\t")))
        ident = row.get("id", "").strip()
        if ID_RE.match(ident):
            rows.setdefault(ident, row)
    return rows


def level(place: str) -> int:
    file = place.split("/", 1)[1]
    return 1 if file.startswith("skill") else 2 if file.startswith("references/") else 3 if file.startswith("deep/") else 4


def places_field(where: list[str]) -> str:
    ordered = sorted(where, key=level)  # stable: file order kept within a level
    shown, rest = ordered[:MAX_PLACES], ordered[MAX_PLACES:]
    field = "; ".join(shown)
    if rest:
        counts: dict[str, int] = {}
        for place in rest:
            counts[place.split("/", 1)[0]] = counts.get(place.split("/", 1)[0], 0) + 1
        field += f"; +{len(rest)} more: " + ", ".join(f"{k} {v}" for k, v in sorted(counts.items(), key=lambda kv: (-kv[1], kv[0])))
    return field


def build(root: Path = ROOT) -> str:
    skills = sorted(p for p in (root / SKILLS).iterdir() if (p / "SKILL.md").is_file())
    meta: dict[str, dict[str, str]] = {}
    places: dict[str, list[str]] = {}
    for skill in skills:
        rows = listed(skill)
        for ident, row in rows.items():
            meta.setdefault(ident, row)
        cites = cited_places(skill)
        for ident, where in cites.items():
            places.setdefault(ident, []).extend(p for p in where if p not in places.get(ident, []))
        for ident in rows:
            if ident not in cites:
                places.setdefault(ident, []).append(f"{skill.name}/sources")
    lines = {}
    for ident in sorted(places):
        row = meta.get(ident, {})
        lines[ident] = "\t".join([ident, clean(row.get("first_author", "")), clean(row.get("year", "")),
                                  clean(row.get("title", "")), places_field(places[ident])])
    return lines


def shards(lines: dict[str, str]) -> dict[str, str]:
    """{file name: text} for the coverage directory, every file under SHARD_BYTES."""
    header = "\t".join(COLUMNS)
    old = [i for i in lines if "/" in i]
    out = {"old.tsv": old} if old else {}
    pending = [(2, [i for i in lines if "/" not in i])]
    while pending:
        width, ids = pending.pop()
        groups: dict[str, list[str]] = {}
        for ident in ids:
            groups.setdefault(ident[:width], []).append(ident)
        for prefix, members in groups.items():
            size = sum(len(lines[i]) + 1 for i in members)
            if size >= SHARD_BYTES and width < 9:
                pending.append((width + 1, members))
            else:
                out[f"{prefix}.tsv"] = members
    return {name: "\n".join([header] + [lines[i] for i in sorted(ids)]) + "\n" for name, ids in sorted(out.items())}


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--check", action="store_true", help="exit 1 if the coverage directory is stale")
    args = parser.parse_args()
    files = shards(build())
    present = {p.name: p.read_text(encoding="utf-8") for p in OUT.glob("*.tsv")} if OUT.is_dir() else {}
    if args.check:
        if present != files:
            print(f"{OUT.relative_to(ROOT)}/ is stale: run python3 tools/build_coverage.py", file=sys.stderr)
            return 1
        return 0
    OUT.mkdir(parents=True, exist_ok=True)
    for name in set(present) - set(files):
        (OUT / name).unlink()
    for name, text in files.items():
        if present.get(name) != text:
            (OUT / name).write_text(text, encoding="utf-8")
    papers = sum(text.count("\n") - 1 for text in files.values())
    print(f"{OUT.relative_to(ROOT)}/: {papers} papers in {len(files)} files")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
