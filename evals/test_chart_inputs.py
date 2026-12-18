"""Check that chart input mistakes cannot silently change the story."""
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
import xml.etree.ElementTree as ET

SCRIPT = Path(__file__).resolve().parents[1] / "skills/architech-data-visualisation/scripts/svg_chart.py"

class ChartInputTests(unittest.TestCase):
    def render(self, csv_text, *args):
        with tempfile.TemporaryDirectory() as tmp:
            source, target = Path(tmp) / "data.csv", Path(tmp) / "chart.svg"
            source.write_text(csv_text)
            result = subprocess.run([sys.executable, str(SCRIPT), str(source), "--title", "Study", "--out", str(target), *args], capture_output=True, text=True)
            return result, target.read_text() if target.exists() else None

    def assert_rejected(self, data, message, *args):
        result, svg = self.render(data, *args)
        self.assertNotEqual(result.returncode, 0)
        self.assertIn(message, result.stderr)
        self.assertIsNone(svg)

    def test_multiple_bar_series_fail(self):
        for mode in ("bar", "hbar"):
            self.assert_rejected("Name,A,B\nHall,1,2\n", "exactly one series", "--kind", mode)

    def test_missing_is_not_zero(self):
        self.assert_rejected("Name,A\nHall,\n", "missing or non-numeric")
        result, svg = self.render("Name,A\nHall,0\n")
        self.assertEqual(result.returncode, 0)
        self.assertIn(">0</text>", svg)

    def test_non_finite_values_fail(self):
        for value in ("NaN", "Infinity", "-Infinity"):
            self.assert_rejected(f"Name,A\nHall,{value}\n", "non-finite")

    def test_duplicate_series_fail(self):
        self.assert_rejected("Month,A,A\nJanuary,1,2\n", "non-empty and unique", "--kind", "line")

    def test_uneven_dates_preserve_spacing(self):
        result, svg = self.render("Date,Count\n2026-01-01,1\n2026-01-02,4\n2026-01-11,8\n", "--kind", "line", "--x-axis", "date")
        self.assertEqual(result.returncode, 0, result.stderr)
        xml = ET.fromstring(svg)
        points = xml.find("{http://www.w3.org/2000/svg}polyline").attrib["points"]
        xs = [float(point.split(",")[0]) for point in points.split()]
        self.assertAlmostEqual((xs[1]-xs[0])/(xs[2]-xs[0]), 0.1, places=4)

    def test_out_of_order_dates_fail(self):
        self.assert_rejected("Date,A\n2026-02-01,1\n2026-01-01,2\n", "strictly increasing", "--kind", "line", "--x-axis", "date")

if __name__ == "__main__":
    unittest.main()
