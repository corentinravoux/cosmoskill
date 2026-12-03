"""The hub's paper index (1.2, arXiv metadata in 1.3): current, complete, within the directory's limits,
and pointing at places that exist."""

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
    for path in sorted(INDEX.glob("*.txt")):
        lines = path.read_text(encoding="utf-8").splitlines()
        header = lines[0].split("\t")
        table += [dict(zip(header, line.split("\t"))) for line in lines[1:]]
    return header, table


class CoverageIndexTest(unittest.TestCase):
    def test_current(self):
        present = {p.name: p.read_text(encoding="utf-8") for p in INDEX.glob("*.txt")}
        self.assertEqual(present, build_coverage.shards(build_coverage.build()),
                         "the coverage directory is stale: run python3 tools/build_coverage.py")

    def test_files_within_directory_limit(self):
        for path in INDEX.glob("*.txt"):
            self.assertLess(path.stat().st_size, 262144, path.name)

    def test_each_id_in_its_file(self):
        for path in INDEX.glob("*.txt"):
            prefix = path.stem.rsplit("-", 1)[0]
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
                self.assertIn(ident, indexed, f"{skill.name}/sources.txt: {ident}")
            for path in skill.rglob("*.md"):
                if path.name.startswith("_"):
                    continue
                for ident in build_coverage.CITE_RE.findall(path.read_text(encoding="utf-8")):
                    self.assertIn(ident, indexed, f"{path.relative_to(SKILLS)}: {ident}")

    def test_places_exist(self):
        cited = [row for row in rows()[1] if row["places"]]
        for row in cited[::10]:  # a sample keeps the test fast
            for place in row["places"].split("; "):
                if place.startswith("+"):
                    continue
                skill, _, rest = place.partition("/")
                file, _, key = rest.partition("#")
                if file == "sources":
                    path = SKILLS / skill / "references" / "sources.txt"
                else:
                    path = SKILLS / skill / ("SKILL.md" if file == "skill" else f"{file}.md")
                self.assertTrue(path.is_file(), place)
                if key:
                    self.assertIn(f"<!-- key: {key} -->", path.read_text(encoding="utf-8"), place)

    def test_lines_stay_short_and_lowest_level_first(self):
        for row in rows()[1]:
            places = [p for p in row["places"].split("; ") if p and not p.startswith("+")]
            self.assertLessEqual(len(places), build_coverage.MAX_PLACES)
            levels = [build_coverage.level(p) for p in places]
            self.assertEqual(levels, sorted(levels), row["id"])

    def test_known_paper(self):
        table = {row["id"]: row for row in rows()[1]}
        planck = table["1807.06209"]
        self.assertEqual(planck["year"], "2018")
        self.assertIn("cosmo-cmb/", planck["places"])
        self.assertRegex(planck["places"], r"\+\d+ more: ")

    def test_arxiv_metadata_rows(self):
        """A paper of the arXiv tables that the skills do not cite gets a line with empty places;
        a cited paper keeps its places."""
        fake = {"2101.99999": ["2101.99999", "Doe", "2021", "A paper the skills do not cite"],
                "1807.06209": ["1807.06209", "Aghanim", "2018", "Planck 2018 results. VI."]}
        lines = build_coverage.build(metadata=fake)
        self.assertEqual(lines["2101.99999"], "2101.99999\tDoe\t2021\tA paper the skills do not cite\t")
        self.assertIn("cosmo-cmb/", lines["1807.06209"].split("\t")[4])

    def test_tables_present_and_indexed(self):
        tables = build_coverage.arxiv_tables()
        self.assertGreater(len(tables), 40000, "tools/data/arxiv-*.tsv.gz missing or small: run tools/harvest_arxiv.py")
        indexed = {row["id"]: row for row in rows()[1]}
        for ident in list(tables)[::997]:
            self.assertIn(ident, indexed)
            self.assertTrue(indexed[ident]["title"], ident)

    def test_shards_fit_and_stay_few(self):
        lines = {f"21{k:02d}.{k:05d}": "x" * 300 for k in range(1, 100)}
        lines.update({f"22{k % 12 + 1:02d}.{k:05d}": "y" * 3000 for k in range(400)})
        files = build_coverage.shards(lines)
        self.assertTrue(all(len(t.encode()) < build_coverage.SHARD_BYTES for t in files.values()))
        self.assertEqual(sorted(n for n in files if n.startswith("21")), ["21-1.txt"])
        need = -(-sum(len(v) + 1 for k, v in lines.items() if k.startswith("22")) // build_coverage.SHARD_BYTES)
        self.assertLessEqual(len([n for n in files if n.startswith("22")]), need + 1)

    def test_old_style_ids(self):
        self.assertTrue(build_coverage.ID_RE.match("astro-ph/0110414"))
        self.assertEqual(build_coverage.CITE_RE.findall("see arXiv:astro-ph/0110414v2 and arXiv:2409.06015"),
                         ["astro-ph/0110414", "2409.06015"])


if __name__ == "__main__":
    unittest.main()
