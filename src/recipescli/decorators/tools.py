"""Декораторы."""
import functools
import time
from typing import Callable


def log_calls(func: Callable) -> Callable:
    @functools.wraps(func)
    def w(*args, **kwargs):
        print(f"[LOG] {func.__name__}({args}, {kwargs})")
        r = func(*args, **kwargs)
        print(f"[LOG] {func.__name__} -> {r}")
        return r
    return w


def count_calls(func: Callable) -> Callable:
    @functools.wraps(func)
    def w(*args, **kwargs):
        w.calls += 1
        return func(*args, **kwargs)
    w.calls = 0
    return w


def retry(max_attempts: int = 3, delay: float = 0.0) -> Callable:
    def deco(func: Callable) -> Callable:
        @functools.wraps(func)
        def w(*args, **kwargs):
            last = None
            for _ in range(max_attempts):
                try:
                    return func(*args, **kwargs)
                except Exception as e:
                    last = e
                    if delay:
                        time.sleep(delay)
            raise last
        return w
    return deco