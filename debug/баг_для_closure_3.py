# -*- coding: utf-8 -*-
"""Исправленный скрипт для отладки (ЛР 11, Этап 2, Closure_3)."""
import functools
import logging
from typing import Callable, List

Ingredient = str
Operation = Callable[[List[Ingredient]], List[Ingredient]]

logger = logging.getLogger("recipescli")


def create_slicer(thickness: float) -> Operation:
    """Возвращает операцию, «нарезающую» каждый ингредиент на кусочки заданной толщины."""
    def slicer(ingredients: List[Ingredient]) -> List[Ingredient]:
        return [f"_sliced_{thickness}mm_{ing}" for ing in ingredients]
    slicer.__name__ = f"slicer({thickness}mm)"
    return slicer


def create_marinator(sauce: str) -> Operation:
    """Возвращает операцию, «маринующую» ингредиенты в заданном соусе."""
    def marinator(ingredients: List[Ingredient]) -> List[Ingredient]:
        result = []
        for ing in ingredients:
            result.append(f"{ing}_in_{sauce}")
        return result
    marinator.__name__ = f"marinator('{sauce}')"
    return marinator


def create_heater(temperature: int) -> Operation:
    """Возвращает операцию, «нагревающую» ингредиенты до заданной температуры."""
    def heater(ingredients: List[Ingredient]) -> List[Ingredient]:
        return [f"{ing}_heated_{temperature}C" for ing in ingredients]
    heater.__name__ = f"heater({temperature})"
    return heater


def create_pipeline(operations: List[Operation]) -> Operation:
    """Возвращает функцию, применяющую список операций последовательно."""
    def pipeline(ingredients: List[Ingredient]) -> List[Ingredient]:
        result = ingredients
        for op in operations:
            result = op(result)
        return result
    pipeline.__name__ = "pipeline"
    return pipeline


def log_calls(func: Callable) -> Callable:
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        result = func(*args, **kwargs)
        logger.debug(f"[LOG] {func.__name__}(args={args}, kwargs={kwargs}) -> {result}")
        return result
    return wrapper


def count_calls(func: Callable) -> Callable:
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        wrapper.call_count += 1
        return func(*args, **kwargs)
    wrapper.call_count = 0
    return wrapper


def retry(times: int = 3) -> Callable:
    def decorator(func: Callable) -> Callable:
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            last_exception = None
            for attempt in range(times):
                try:
                    return func(*args, **kwargs)
                except Exception as e:
                    last_exception = e
                    logger.warning(f"[RETRY] Попытка {attempt + 1}/{times} не удалась: {e}")
            raise last_exception
        return wrapper
    return decorator


class Recipe:
    """Класс-рецепт, хранящий список ингредиентов и применяющий к ним операции."""

    def __init__(self, ingredients: List[Ingredient], history: List[str] | None = None):
        self._ingredients = list(ingredients)
        self._history = list(history) if history else []

    def __call__(self, operation: Callable) -> None:
        self._ingredients = operation(self._ingredients)
        name = getattr(operation, '__name__', str(operation))
        self._history.append(name)

    def __len__(self) -> int:
        return len(self._ingredients)

    def __str__(self) -> str:
        preview = self._ingredients[:3]
        lines = [f"  - {ing}" for ing in preview]
        result = "Рецепт:\n" + "\n".join(lines)
        if len(self._ingredients) > 3:
            result += f"\n  ... и ещё {len(self._ingredients) - 3} ингредиентов"
        return result

    def history(self) -> List[str]:
        return list(self._history)

    @property
    def ingredients(self) -> List[Ingredient]:
        return list(self._ingredients)


class CookingPipeline:
    """Класс-конвейер, применяющий список операций к ингредиентам последовательно."""

    def __init__(self, operations: List[Operation]):
        self._operations = list(operations)

    def process(self, ingredients: List[Ingredient]) -> List[Ingredient]:
        """Применяет все операции последовательно с логированием."""
        current = list(ingredients)
        for op in self._operations:
            name = getattr(op, '__name__', str(op))
            current = op(current)
            logger.debug(f"[{name}] ингредиентов: {len(current)}")
        logger.info(f"[FINAL] Итоговый результат: {len(current)} ингредиентов")
        return current

    def __len__(self) -> int:
        return len(self._operations)

    def __iter__(self):
        return iter(self._operations)


INGREDIENTS = ["курица", "лук", "морковь", "картофель"]


if __name__ == "__main__":
    logging.basicConfig(level=logging.DEBUG, format="[%(levelname)s] %(message)s")

    # Тест 1: slicer
    slicer = create_slicer(2.0)
    assert slicer(["морковь"])[0] == "_sliced_2.0mm_морковь"

    # Тест 2: heater (C, не F)
    assert create_heater(180)(["курица"])[0] == "курица_heated_180C"

    # Тест 3: marinator маринует ВСЕ ингредиенты
    marinated = create_marinator("соевый")(INGREDIENTS)
    assert all("_in_соевый" in x for x in marinated), marinated

    # Тест 4: pipeline применяет ВСЕ операции по порядку
    p = create_pipeline([
        create_slicer(2.0),
        create_marinator("соевый"),
        create_heater(180),
        create_slicer(5.0),
    ])
    result = p(["морковь"])
    logger.info(f"Результат pipeline: {result[0]}")
    assert "_sliced_5.0mm" in result[0]
    assert "_in_соевый" in result[0]
    assert "_heated_180C" in result[0]
    assert "_sliced_2.0mm" in result[0]

    # Тест 5: Recipe.__init__ — история не общая
    r1 = Recipe(INGREDIENTS)
    r2 = Recipe(INGREDIENTS)
    r1(create_slicer(2.0))
    assert r1.history() != r2.history()
    assert r2.history() == []

    # Тест 6: __str__ показывает только первые 3
    s = str(Recipe(INGREDIENTS))
    assert "и ещё 1 ингредиентов" in s

    # Тест 7: process возвращает список
    cp = CookingPipeline([create_heater(180)])
    res = cp.process(INGREDIENTS)
    assert isinstance(res, list), f"ожидали list, получили {type(res)}"
    assert len(res) == 4

    logger.info("Все проверки пройдены ✅")
