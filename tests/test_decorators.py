import unittest, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "src"))

from recipescli.decorators import count_calls, retry


class TestDecorators(unittest.TestCase):
    def test_count(self):
        @count_calls
        def f(x): return x
        f(1); f(2)
        self.assertEqual(f.calls, 2)

    def test_retry(self):
        calls = {"n": 0}
        @retry(max_attempts=3)
        def f():
            calls["n"] += 1
            return "ok"
        self.assertEqual(f(), "ok")
        self.assertEqual(calls["n"], 1)
