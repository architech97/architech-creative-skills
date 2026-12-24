#!/usr/bin/env python3
"""Deterministic checks for annotation statistics, not video quality."""
import copy
import importlib.util
import json
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "skills" / "architech-video-editor"
spec = importlib.util.spec_from_file_location("edit_style", SKILL / "scripts" / "measure_edit_style.py")
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)
SAMPLE = json.loads((SKILL / "examples" / "style-observations.json").read_text())


class EditStyleTests(unittest.TestCase):
    def test_sample(self):
        result = module.summarize(SAMPLE)
        film = result["formats"]["architecture-film"]
        self.assertEqual(result["excluded_nonapproved_clips"], 1)
        self.assertEqual(film["approved_clips"], 2)
        self.assertEqual(film["median_beat_s"], 2.5)
        self.assertEqual(film["caption_beats_unknown"], 1)
        self.assertEqual(film["median_caption_words"], 3)
        self.assertEqual(result["formats"]["product-demo"]["beats"], 1)

    def test_overlap_and_missing_tail(self):
        for field, value in (("start_s", 1.5), ("start_s", 2.5), ("end_s", 4)):
            data = copy.deepcopy(SAMPLE)
            data["clips"][0]["beats"][1][field] = value
            with self.assertRaises(ValueError):
                module.summarize(data)

    def test_empty_and_duplicate(self):
        with self.assertRaises(ValueError):
            module.summarize({"clips": [SAMPLE["clips"][-1]]})
        data = copy.deepcopy(SAMPLE)
        data["clips"].append(data["clips"][0])
        with self.assertRaises(ValueError):
            module.summarize(data)

    def test_null_and_nonfinite(self):
        data = copy.deepcopy(SAMPLE)
        data["clips"][2]["beats"][0]["caption_words"] = None
        self.assertIsNone(module.summarize(data)["formats"]["product-demo"]["median_caption_words"])
        data["clips"][0]["duration_s"] = float("nan")
        with self.assertRaises(ValueError):
            module.summarize(data)

    def test_caption_boolean_rejected(self):
        data = copy.deepcopy(SAMPLE)
        data["clips"][0]["beats"][0]["caption_words"] = False
        with self.assertRaises(ValueError):
            module.summarize(data)


if __name__ == "__main__":
    unittest.main()
