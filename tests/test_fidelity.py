import json
from pathlib import Path
import sys
import unittest

EXAMPLES = Path(__file__).resolve().parents[1] / "examples"
sys.path.insert(0, str(EXAMPLES))
from fidelity import review


class FidelityTests(unittest.TestCase):
    def test_paired_cases(self):
        rows = json.loads((EXAMPLES / "cases.json").read_text(encoding="utf-8"))
        self.assertEqual(len(rows), 12)
        self.assertEqual(len({r[0] for r in rows}), len(rows))
        for label, before, after, keep, old, new in rows:
            with self.subTest(case=label):
                self.assertEqual(review(before, after, keep), [])
                self.assertEqual(after.count(old), 1)
                self.assertTrue(review(before, after.replace(old, new), keep))

    def test_negative_and_literal_controls(self):
        self.assertIn("condition", review("Do not run.", "Do run."))
        self.assertIn("number", review("The limit is 8%.", "The limit is 8."))
        self.assertIn("literal", review("```sh\ncat x\n```", "```sh\ncat y\n```"))
        self.assertIn("required phrase", review("Keep rate.", "Keep rates.", ["rate"]))
        self.assertIn("number", review("Read 2 and 2.", "Read 2."))

    def test_bad_specification(self):
        with self.assertRaises(ValueError):
            review("Text", "", [])
        with self.assertRaises(ValueError):
            review("Pay now", "Pay now", ["nowhere"])


if __name__ == "__main__":
    unittest.main()
