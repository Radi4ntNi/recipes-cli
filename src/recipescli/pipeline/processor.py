"""Класс-конвейер."""
from typing import Callable, Iterable, List


class Processor:
    def __init__(self, filters: List[Callable]):
        self._filters = list(filters)

    def process(self, data: List[str]) -> List[str]:
        result = list(data)
        for f in self._filters:
            result = f(result)
        return result

    def __len__(self) -> int:
        return len(self._filters)

    def __iter__(self) -> Iterable[Callable]:
        return iter(self._filters)