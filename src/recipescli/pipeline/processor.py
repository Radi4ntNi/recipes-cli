"""Класс-конвейер с логированием."""
import logging
from typing import Callable, Iterable, List

logger = logging.getLogger("recipescli")


class Processor:
    def __init__(self, filters: List[Callable]):
        self._filters = list(filters)

    def process(self, data: List[str]) -> List[str]:
        result = list(data)
        logger.debug(f"Старт конвейера: {len(result)} элементов")
        for i, f in enumerate(self._filters, 1):
            name = getattr(f, '__name__', str(f))
            before = len(result)
            result = f(result)
            logger.debug(f"Шаг {i}/{len(self._filters)} [{name}]: {before} -> {len(result)}")
        logger.info(f"Конвейер завершён: {len(result)} элементов")
        return result

    def __len__(self) -> int:
        return len(self._filters)

    def __iter__(self) -> Iterable[Callable]:
        return iter(self._filters)
