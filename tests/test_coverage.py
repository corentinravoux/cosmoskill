"""The hub's coverage index (1.2): current, complete, and pointing at places that exist."""

import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
import build_coverage  # noqa: E402

SKILLS = ROOT / "plugin" / "skills"
INDEX = SKILLS / "observational-cosmology" / "references" / "coverage"


def rows():
    header, table = None, []
    for path in sorted(INDEX.glob("*.tsv")):
        lines = path.read_text(encoding="utf-8").splitlines()
        header = lines[0].split("\t")
        table += [dict(zip(header, line.split("\t"))) for line in lines[1:]]
    return header, table


class CoverageIndexTest(unittest.TestCase):
    def test_current(self):
        present = {p.name: p.read_text(encoding="utf-8") for p in INDEX.glob("*.tsv")}
        self.assertEqual(present, build_coverage.shards(build_coverage.build()),
                         "the coverage directory is stale: run python3 tools/build_coverage.py")

    def test_files_within_directory_limit(self):
        for path in INDEX.glob("*.tsv"):
            self.assertLess(path.stat().st_size, 262144, path.name)

    def test_each_id_in_its_file(self):
        for path in INDEX.glob("*.tsv"):
            prefix = path.stem
            for line in path.read_text(encoding="utf-8").splitlines()[1:]:
                ident = line.split("\t", 1)[0]
                self.assertTrue(("/" in ident) if prefix == "old" else ident.startswith(prefix), (path.name, ident))

    def test_columns_and_one_line_per_id(self):
        header, table = rows()
        self.assertEqual(header, build_coverage.COLUMNS)
        ids = [row["id"] for row in table]
        self.assertEqual(len(ids), len(set(ids)))
        self.assertTrue(all(build_coverage.ID_RE.match(i) for i in ids))
        self.assertTrue(all(len(row) == len(header) for row in table))

    def test_every_listed_and_cited_id_is_indexed(self):
        indexed = {row["id"] for row in rows()[1]}
        for skill in sorted(p for p in SKILLS.iterdir() if (p / "SKILL.md").is_file()):
            for ident in build_coverage.listed(skill):
                self.assertIn(ident, indexed, f"{skill.name}/sources.tsv: {ident}")
            for path in skill.rglob("*.md"):
                if path.name.startswith("_"):
                    continue
                for ident in build_coverage.CITE_RE.findall(path.read_text(encoding="utf-8")):
                    self.assertIn(ident, indexed, f"{path.relative_to(SKILLS)}: {ident}")

    def test_places_exist(self):
        for row in rows()[1][:400]:  # a sample keeps the test fast
            for place in row["places"].split("; "):
                if place.startswith("+"):
                    continue
                skill, _, rest = place.partition("/")
                file, _, key = rest.partition("#")
                if file == "sources":
                    path = SKILLS / skill / "references" / "sources.tsv"
                else:
                    path = SKILLS / skill / ("SKILL.md" if file == "skill" else f"{file}.md")
                self.assertTrue(path.is_file(), place)
                if key:
                    self.assertIn(f"<!-- key: {key} -->", path.read_text(encoding="utf-8"), place)

    def test_lines_stay_short_and_lowest_level_first(self):
        for row in rows()[1]:
            places = [p for p in row["places"].split("; ") if not p.startswith("+")]
            self.assertLessEqual(len(places), build_coverage.MAX_PLACES)
            levels = [build_coverage.level(p) for p in places]
            self.assertEqual(levels, sorted(levels), row["id"])

    def test_known_paper(self):
        table = {row["id"]: row for row in rows()[1]}
        planck = table["1807.06209"]
        self.assertEqual(planck["year"], "2018")
        self.assertIn("cosmo-cmb/", planck["places"])
        self.assertRegex(planck["places"], r"\+\d+ more: ")

    def test_old_style_ids(self):
        self.assertTrue(build_coverage.ID_RE.match("astro-ph/0110414"))
        self.assertEqual(build_coverage.CITE_RE.findall("see arXiv:astro-ph/0110414v2 and arXiv:2409.06015"),
                         ["astro-ph/0110414", "2409.06015"])


if __name__ == "__main__":
    unittest.main()
