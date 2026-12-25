import copy
import importlib.util
import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1] / "skills/architech-2d-3d-render"
spec = importlib.util.spec_from_file_location("reconstruction", ROOT / "scripts/check_reconstruction.py")
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)
BASE = json.loads((ROOT / "examples/reconstruction-ledger.json").read_text())


class ReconstructionTests(unittest.TestCase):
    def test_pass_and_uncertainty(self):
        ok, errors, unknowns = module.check(BASE)
        self.assertTrue(ok)
        self.assertAlmostEqual(errors[1][2], 10)
        self.assertEqual(unknowns, ["back-of-cabinet"])

    def test_wrong_independent_length(self):
        data = copy.deepcopy(BASE)
        data["dimensions"][1]["model"] = 3.1
        self.assertFalse(module.check(data)[0])

    def test_no_independent_length(self):
        data = copy.deepcopy(BASE)
        data["dimensions"].pop(1)
        self.assertFalse(module.check(data)[0])

    def test_inference_cannot_validate(self):
        data = copy.deepcopy(BASE)
        data["dimensions"][1]["status"] = "inferred"
        with self.assertRaises(ValueError):
            module.check(data)

    def test_duplicate_evidence(self):
        data = copy.deepcopy(BASE)
        data["dimensions"][1]["source"] = data["dimensions"][0]["source"]
        with self.assertRaises(ValueError):
            module.check(data)

    def test_bad_inputs(self):
        for value in (True, float("nan"), float("inf"), -1, "5"):
            data = copy.deepcopy(BASE)
            data["dimensions"][1]["model"] = value
            with self.subTest(value=value), self.assertRaises(ValueError):
                module.check(data)


if __name__ == "__main__":
    unittest.main()
