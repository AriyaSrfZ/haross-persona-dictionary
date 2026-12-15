import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


class TestPersonaDictionary(unittest.TestCase):
    def test_validate_and_check_index(self):
        res = subprocess.run([sys.executable, str(ROOT / "scripts" / "build_index.py"), "--validate"], capture_output=True, text=True)
        self.assertEqual(res.returncode, 0, res.stderr)
        res2 = subprocess.run([sys.executable, str(ROOT / "scripts" / "build_index.py"), "--check"], capture_output=True, text=True)
        self.assertEqual(res2.returncode, 0, res2.stderr)

    def test_render_prompt_all_tiers(self):
        for tier in ("core", "balanced", "complete"):
            res = subprocess.run(
                [sys.executable, str(ROOT / "scripts" / "render_prompt.py"), "--persona", "systems-reliability-engineer", "--tier", tier],
                capture_output=True,
                text=True,
            )
            self.assertEqual(res.returncode, 0, res.stderr)
            self.assertIn("Universal Behavioral Kernel", res.stdout)
            self.assertIn("## Role", res.stdout)


if __name__ == "__main__":
    unittest.main()
