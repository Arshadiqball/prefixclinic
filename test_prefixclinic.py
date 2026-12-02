import unittest
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
import prefixclinic

class PrefixClinicTests(unittest.TestCase):
    def test_reports_shared_prefix(self):
        found = prefixclinic.shared_prefixes([
            "You are careful and brief about ports",
            "You are careful and brief about disks",
        ])
        self.assertEqual(found[0]["prefix"], "You are careful and brief about")
        self.assertEqual(found[0]["prompts"], 2)
        self.assertEqual(found[0]["tokens"], 6)

    def test_short_shared_words_are_ignored_by_default(self):
        found = prefixclinic.shared_prefixes(["Hello there friend", "Goodbye there friend"])
        self.assertEqual(found, [])

    def test_one_prompt_rejected(self):
        with self.assertRaises(ValueError):
            prefixclinic.shared_prefixes(["only one prompt here"])

    def test_min_tokens_floor(self):
        with self.assertRaises(ValueError):
            prefixclinic.shared_prefixes(["a b c d", "a b c e"], 0)

if __name__ == "__main__":
    unittest.main()
