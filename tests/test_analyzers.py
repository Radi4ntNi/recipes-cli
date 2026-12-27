import unittest, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "src"))

from recipescli.analyzers import Analyzer


class TestAnalyzer(unittest.TestCase):
    def test_len_history(self):
        a = Analyzer(["лук", "соль"])
        a.apply(lambda x: x + ["перец"], "add")
        self.assertEqual(len(a), 3)
        self.assertEqual(a.history(), ["add"])

    def test_call(self):
        a = Analyzer(["a"])
        a(lambda x: x * 2, "double")
        self.assertEqual(a.data, ["a", "a"])
