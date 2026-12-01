"""The answering rules of 1.2 and 1.3: look up first, a missing paper is silent, memory is marked, no blanket stop."""

import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TEMPLATE = ROOT / "tools" / "templates" / "fixed-block.md"
SKILLS = ROOT / "plugin" / "skills"
HUB = SKILLS / "observational-cosmology" / "SKILL.md"
BLOCKED = sorted(p for p in SKILLS.glob("*/SKILL.md") if (p.parent / "references").is_dir())


def flat(path: Path) -> str:
    return " ".join(path.read_text(encoding="utf-8").split())


class RuleTextTest(unittest.TestCase):
    def check_rules(self, text: str) -> None:
        self.assertIn("references/coverage/", text)
        self.assertIn("before answering from memory", text)
        self.assertIn("no evidence about it", text)
        self.assertIn("`memory, not read`", text)
        self.assertIn("If you do not know the paper, say you cannot verify it", text)
        self.assertIn("be less sure of the ID than of the result", text)
        self.assertIn("strict provenance", text)
        self.assertIn('"to check against', text)
        # 1.3: the index identifies papers; a mismatch between ID and paper is a wrong citation
        self.assertIn("first author, year, title", text)
        self.assertIn("the citation is wrong", text)
        self.assertIn("not what the paper found", text)
        self.assertIn("every astro-ph.CO paper", text)

    def test_template(self):
        text = flat(TEMPLATE)
        self.check_rules(text)
        self.assertIn("When you check claims, give each verdict its source", text)
        self.assertIn("[cosmoskill — not cited by the skills; memory, not read]", text)
        self.assertIn("written as checked into a manuscript", text)

    def test_hub_description_triggers_on_citation_checks(self):
        head = HUB.read_text(encoding="utf-8").split("\n---", 1)[0]
        self.assertIn("when checking whether cited cosmology papers (arXiv IDs) support what a text says of them", head)

    def test_hub(self):
        text = flat(HUB)
        self.check_rules(text)
        self.assertIn("**Missing is silent.**", text)
        self.assertIn("**Check the ID.**", text)
        self.assertIn("**Checking claims.**", text)

    def test_old_stop_gone_everywhere(self):
        self.assertEqual(len(BLOCKED), 29)
        for path in BLOCKED + [TEMPLATE]:
            with self.subTest(path=path.relative_to(ROOT)):
                text = flat(path)
                self.assertNotIn("never give its content from memory", text)
                self.assertNotIn("A skill file is never the verification", text)
                self.assertNotIn("L4 was required and not done", text)
                self.assertNotIn("before a number goes into a manuscript", text)

    def test_every_block_has_the_rules(self):
        for path in BLOCKED:
            with self.subTest(path=path.relative_to(ROOT)):
                self.check_rules(flat(path))


if __name__ == "__main__":
    unittest.main()
