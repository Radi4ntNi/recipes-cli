"""Профилирование recipes-cli через cProfile и timeit."""
import cProfile
import pstats
import timeit
from io import StringIO
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).parent / "src"))

from recipescli import Analyzer, Processor
from recipescli.factories import (
    create_min_length_filter,
    create_prefix_filter,
    create_uppercase_transformer,
    create_dedup_transformer,
)

DATA = [f"ингредиент_{i}" for i in range(1000)]


def run_process():
    p = Processor([
        create_min_length_filter(12),
        create_prefix_filter("ингредиент"),
        create_uppercase_transformer(),
        create_dedup_transformer(),
    ])
    return p.process(DATA)


def run_analyze():
    a = Analyzer(DATA)
    a.apply(create_min_length_filter(12), "min_length")
    a.apply(create_prefix_filter("ингредиент"), "prefix")
    a.apply(create_uppercase_transformer(), "uppercase")
    a.apply(create_dedup_transformer(), "dedup")
    return a.data


def run_stats():
    lengths = [len(x) for x in DATA]
    return (len(DATA), len(set(DATA)), min(lengths), max(lengths))


def profile(fn, title):
    pr = cProfile.Profile()
    pr.enable()
    fn()
    pr.disable()
    s = StringIO()
    ps = pstats.Stats(pr, stream=s).sort_stats("cumulative")
    ps.print_stats(10)
    print(f"\n===== cProfile: {title} =====")
    print(s.getvalue())


if __name__ == "__main__":
    profile(run_process, "process (1000 элементов)")
    profile(run_analyze, "analyze (1000 элементов)")
    profile(run_stats, "stats (1000 элементов)")

    print("\n===== timeit: 1000 вызовов =====")
    t_filter = timeit.timeit(
        stmt=lambda: create_min_length_filter(12)(DATA), number=100
    )
    print(f"min_length_filter (100 вызовов): {t_filter:.4f} сек")

    t_pipe = timeit.timeit(stmt=run_process, number=100)
    print(f"run_process (100 вызовов): {t_pipe:.4f} сек")

    t_analyze = timeit.timeit(stmt=run_analyze, number=100)
    print(f"run_analyze (100 вызовов): {t_analyze:.4f} сек")

    t_stats = timeit.timeit(stmt=run_stats, number=100)
    print(f"run_stats (100 вызовов): {t_stats:.4f} сек")
