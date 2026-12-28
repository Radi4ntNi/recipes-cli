"""Декораторы."""
import functools
import logging
import time
from typing import Callable

logger = logging.getLogger("recipescli")


def log_calls(func: Callable) -> Callable:
    @functools.wraps(func)
    def w(*args, **kwargs):
        logger.debug(f"Вызов {func.__name__}(args={args}, kwargs={kwargs})")
        r = func(*args, **kwargs)
        logger.debug(f"{func.__name__} -> {r}")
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
            for attempt in range(max_attempts):
                try:
                    return func(*args, **kwargs)
                except Exception as e:
                    last = e
                    logger.warning(f"Попытка {attempt + 1}/{max_attempts} не удалась: {e}")
                    if delay:
                        time.sleep(delay)
            raise last
        return w
    return deco
