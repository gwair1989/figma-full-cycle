import base64
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest


SKILL = Path(__file__).resolve().parents[2] / "skills" / "swiftui-compact-layout"


class BudgetTests(unittest.TestCase):
    def budget(self, *args):
        return subprocess.run([sys.executable, str(SKILL / "scripts/height_budget.py"), *args],
                              text=True, capture_output=True)

    def test_translation_and_collapsed_gap_do_not_distort_total(self):
        result = self.budget("--before", "0", "5", "35", "--after", "30", "30", "65",
                             "--labels", "gap", "art")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("released_pt=5 gained_pt=5 net_saved_pt=0", result.stdout)

    def test_rejects_mismatched_unordered_or_invalid_measurements(self):
        for after in (("1",), ("2", "1"), ("1", "nan"), ("1", "inf"),
                      ("1", "2", "--labels", "a", "b")):
            with self.subTest(after=after):
                result = self.budget("--before", "0", "2", "--after", *after)
                self.assertEqual(result.returncode, 2)
                self.assertFalse(result.stdout)


@unittest.skipUnless(sys.platform == "darwin" and shutil.which("swift"), "requires macOS Swift")
class ArtworkTests(unittest.TestCase):
    # Asymmetric 4x4 fixtures. Faint at (1,0), strong at (2,1), remaining pixels clear or black.
    transparent = "iVBORw0KGgoAAAANSUhEUgAAAAQAAAAECAYAAACp8Z5+AAAAFElEQVR4nGNgAAIJMEID/8GIGAAAXHsCL3iN+bwAAAAASUVORK5CYII="
    opaque = "iVBORw0KGgoAAAANSUhEUgAAAAQAAAAECAYAAACp8Z5+AAAAGklEQVR4nGNgYGD4LwHEDAgMYfxHF8BQAcMANhgRCHcvdCYAAAAASUVORK5CYII="

    @classmethod
    def setUpClass(cls):
        temp = tempfile.TemporaryDirectory()
        cls.addClassCleanup(temp.cleanup)
        cls.probe = Path(temp.name) / "probe"
        subprocess.run(["swiftc", str(SKILL / "scripts/artwork_bounds.swift"),
                        "-o", str(cls.probe)], check=True)

    def measure(self, fixture, *args):
        path = self.probe.with_suffix(".png")
        path.write_bytes(base64.b64decode(fixture))
        return subprocess.run([str(self.probe), str(path), *args], text=True, capture_output=True)

    def test_alpha_and_opaque_region_use_top_left_absolute_coordinates(self):
        for result in (self.measure(self.transparent), self.measure(self.opaque, "0", "0", "4", "4")):
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertIn(">15 [1, 0, 3, 2]", result.stdout)
            self.assertIn(">60 [2, 1, 3, 2]", result.stdout)
        self.assertIn(">60 [2, 1, 3, 2]", self.measure(self.opaque, "1", "1", "3", "2").stdout)

    def test_wrong_modes_and_invalid_region_fail(self):
        for result in (self.measure(self.opaque), self.measure(self.transparent, "0", "0", "4", "4"),
                       self.measure(self.opaque, "0", "3", "4", "4")):
            self.assertEqual(result.returncode, 2)
            self.assertFalse(result.stdout)
