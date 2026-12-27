"""Фабрики-замыкания для списка ингредиентов."""
from typing import Callable, List

RecipeList = List[str]


def create_min_length_filter(min_length: int) -> Callable[[RecipeList], RecipeList]:
    """Оставляет ингредиенты длиной >= min_length."""
    def _f(items: RecipeList) -> RecipeList:
        return [x for x in items if len(x) >= min_length]
    return _f


def create_prefix_filter(prefix: str) -> Callable[[RecipeList], RecipeList]:
    """Оставляет ингредиенты, начинающиеся с prefix."""
    def _f(items: RecipeList) -> RecipeList:
        p = prefix.lower()
        return [x for x in items if x.lower().startswith(p)]
    return _f


def create_uppercase_transformer() -> Callable[[RecipeList], RecipeList]:
    """В верхний регистр."""
    def _f(items: RecipeList) -> RecipeList:
        return [x.upper() for x in items]
    return _f


def create_dedup_transformer() -> Callable[[RecipeList], RecipeList]:
    """Удалить дубликаты (без учёта регистра)."""
    def _f(items: RecipeList) -> RecipeList:
        seen, out = set(), []
        for x in items:
            k = x.lower()
            if k not in seen:
                seen.add(k)
                out.append(x)
        return out
    return _f


def create_pipeline(filters: List[Callable[[RecipeList], RecipeList]]) -> Callable[[RecipeList], RecipeList]:
    """Собрать фильтры в один конвейер."""
    def _p(items: RecipeList) -> RecipeList:
        for f in filters:
            items = f(items)
        return items
    return _p
