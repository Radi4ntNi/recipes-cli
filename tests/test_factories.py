import unittest, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "src"))

from recipescli.factories import (
    create_min_length_filter, create_prefix_filter,
    create_uppercase_transformer, create_dedup_transformer, create_pipeline,
)


class TestFactories(unittest.TestCase):
    def test_min_length(self):
        self.assertEqual(create_min_length_filter(4)(["соль", "перец", "лук"]), ["перец"])

    def test_prefix(self):
        self.assertEqual(create_prefix_filter("по")(["помидор", "лук", "перец"]), ["помидор"])

    def test_uppercase(self):
        self.assertEqual(create_uppercase_transformer()(["лук"]), ["ЛУК"])

    def test_dedup(self):
        self.assertEqual(create_dedup_transformer()(["Лук", "лук", "соль"]), ["Лук", "соль"])

    def test_pipeline_empty(self):
        self.assertEqual(create_pipeline([])([]), [])
