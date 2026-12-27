import unittest, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "src"))

from recipescli.pipeline import Processor
from recipescli.factories import create_uppercase_transformer, create_dedup_transformer


class TestProcessor(unittest.TestCase):
    def test_process(self):
        p = Processor([create_uppercase_transformer()])
        self.assertEqual(p.process(["лук"]), ["ЛУК"])

    def test_len_iter(self):
        p = Processor([create_dedup_transformer()])
        self.assertEqual(len(p), 1)
        self.assertEqual(len(list(iter(p))), 1)
