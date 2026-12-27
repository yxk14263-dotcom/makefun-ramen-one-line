import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from main import ENTRY  # noqa: E402


class EntryGateTest(unittest.TestCase):
    def test_length_within_gate(self):
        self.assertGreaterEqual(len(ENTRY), 1)
        self.assertLessEqual(len(ENTRY), 200)
        self.assertEqual(len(ENTRY), 199)

    def test_single_line_not_blank(self):
        self.assertNotIn("\n", ENTRY)
        self.assertTrue(ENTRY.strip())

    def test_utf8_round_trip(self):
        self.assertEqual(ENTRY.encode("utf-8").decode("utf-8"), ENTRY)

    def test_required_elements_present(self):
        for token in [
            "dashi",          # broth
            "soy milk",       # broth body
            "ginger",
            "miso",           # tare
            "tahini",
            "chili",
            "tare",
            "fresh noodles",  # noodle type
            "90s",            # noodle cooking time
            "6-min egg",      # toppings
            "corn",
            "scallion",
            "nori",
            "frozen butter",  # memorable trick
        ]:
            self.assertIn(token, ENTRY)

    def test_main_writes_entry_txt(self):
        with tempfile.TemporaryDirectory() as tmp:
            env = dict(os.environ, MAKEFUN_OUTPUT_DIR=tmp)
            subprocess.run(
                [sys.executable, str(ROOT / "main.py")],
                check=True,
                env=env,
            )
            written = (Path(tmp) / "entry.txt").read_text(encoding="utf-8")
            self.assertEqual(written, ENTRY)


if __name__ == "__main__":
    unittest.main()
