"""Класс-анализатор."""
from typing import Callable, List


class Analyzer:
    def __init__(self, data: List[str]):
        self._data = list(data)
        self._history: List[str] = []

    def apply(self, func: Callable, name: str = "op") -> "Analyzer":
        self._data = func(self._data)
        self._history.append(name)
        return self

    def history(self) -> List[str]:
        return list(self._history)

    def __call__(self, func: Callable, name: str = "op") -> "Analyzer":
        return self.apply(func, name)

    def __len__(self) -> int:
        return len(self._data)

    def __str__(self) -> str:
        return f"Analyzer(n={len(self._data)}, history={self._history})"

    @property
    def data(self) -> List[str]:
        return list(self._data)