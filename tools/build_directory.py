#!/usr/bin/env python3
"""Write `directory/`: the copy of the plugin submitted to Anthropic's plugin directory.

    python3 tools/build_directory.py           # write directory/
    python3 tools/build_directory.py --check   # exit 1 if directory/ is stale

The directory accepts only Markdown, text, JSON, YAML and images from organisations it has not
verified, so this copy of `plugin/` has no scripts (`*.py`) and every `.tsv` file is renamed
`.txt` (still tab-separated), with the references to it in the text rewritten. The skills already
say what to do when a script cannot run (read the paper with a web tool if there is one), which
is the case in the Claude app anyway. Claude Code users install `plugin/` from the repository's
marketplace and keep the scripts. Standard library only.
"""
from __future__ import annotations

import argparse
import re
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "plugin"
OUT = ROOT / "directory"
ALLOWED = {".md", ".txt", ".json", ".yaml", ".yml", ".png", ".jpg", ".jpeg", ".gif", ".webp", ".ico", ""}
TEXT = {".md", ".txt", ".json", ".yaml", ".yml", ""}
TSV_RE = re.compile(r"\.tsv\b")
NOTE = ("> This is the copy of cosmoskill for Anthropic's plugin directory: it has no scripts, and its\n"
        "> tables are `.txt` files. For the scripts (paper fetching, source checks, personal layers),\n"
        "> install the plugin from https://github.com/corentinravoux/cosmoskill in Claude Code.\n\n")


def tracked() -> list[Path]:
    import subprocess
    out = subprocess.run(["git", "-C", str(ROOT), "ls-files", "plugin"], capture_output=True, text=True, check=True).stdout
    return [ROOT / line for line in out.splitlines() if line]


def build() -> dict[str, bytes]:
    """{path relative to directory/: content}"""
    files: dict[str, bytes] = {}
    for path in tracked():
        rel = path.relative_to(SRC)
        if path.suffix == ".py" or "__pycache__" in rel.parts:
            continue
        name = rel.with_suffix(".txt") if path.suffix == ".tsv" else rel
        data = path.read_bytes()
        if path.suffix in TEXT or path.suffix == ".tsv":
            text = TSV_RE.sub(".txt", data.decode("utf-8"))
            if rel.as_posix() == "README.md":
                lines = text.split("\n", 1)
                text = lines[0] + "\n\n" + NOTE + (lines[1].lstrip("\n") if len(lines) > 1 else "")
            data = text.encode("utf-8")
        files[name.as_posix()] = data
    return files


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--check", action="store_true")
    a = ap.parse_args()
    files = build()
    present = {p.relative_to(OUT).as_posix(): p.read_bytes() for p in OUT.rglob("*") if p.is_file()} if OUT.is_dir() else {}
    if a.check:
        if present != files:
            print("directory/ is stale: run python3 tools/build_directory.py", file=sys.stderr)
            return 1
        return 0
    if OUT.exists():
        shutil.rmtree(OUT)
    for name, data in files.items():
        dest = OUT / name
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_bytes(data)
    print(f"directory/: {len(files)} files")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
