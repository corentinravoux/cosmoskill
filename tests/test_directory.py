"""The copy for Anthropic's directory: current, only accepted file types, within its limits."""

import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
import build_directory  # noqa: E402

OUT = ROOT / "directory"


class DirectoryCopyTest(unittest.TestCase):
    def test_current(self):
        r = subprocess.run([sys.executable, str(ROOT / "tools" / "build_directory.py"), "--check"])
        self.assertEqual(r.returncode, 0, "run python3 tools/build_directory.py")

    def test_only_accepted_types_and_limits(self):
        files = [p for p in OUT.rglob("*") if p.is_file()]
        self.assertLessEqual(len(files), 512)
        for p in files:
            self.assertIn(p.suffix.lower(), build_directory.ALLOWED, p)
            if p.name != "icon.png":   # the icon is an image; the 256 KiB limit is for text files (as in test_layout)
                self.assertLess(p.stat().st_size, 262144, p)

    def test_no_tsv_reference_or_key_name(self):
        for p in OUT.rglob("*.md"):
            text = p.read_text(encoding="utf-8")
            self.assertNotRegex(text, r"\.tsv\b", p)
            self.assertNotIn("API_KEY", text, p)

    def test_index_and_manifest_present(self):
        self.assertTrue((OUT / ".claude-plugin" / "plugin.json").is_file())
        self.assertTrue(any((OUT / "skills" / "observational-cosmology" / "references" / "coverage").glob("*.txt")))


if __name__ == "__main__":
    unittest.main()
