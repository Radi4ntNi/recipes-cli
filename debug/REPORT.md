# Отчёт об отладке (ЛР 11, Этап 2, Closure_3)

| № | Строка кода | Как проявлялся | Как нашёл (отладчик) | Как исправил |
|---|---|---|---|---|
| 1 | `create_marinator` | Мариновался только первый ингредиент | Точка останова на `if i == 0:`, Step Over → `i` = 0 для первого, 1 для остальных, `append` срабатывает только раз | Убрал условие `if i == 0` |
| 2 | `create_heater` | Суффикс `_heated_180F` вместо `_heated_180C` | Точка останова на `return [...]`, посмотрел результат → `F` | Заменил `F` на `C` |
| 3 | `create_pipeline` | Выполнялись только 1-я и 3-я операции | Точка останова на `for op in operations[::2]:`, увидел срез `[::2]` | Заменил на `for op in operations` |
| 4 | `Recipe.__init__` | `recipe1` и `recipe2` делили одну историю | Точка останова в `__init__`, два вызова `Recipe(...)` → у обоих один и тот же объект `history` (id одинаковый) | `history: List[str] = None` + `list(history) if history else []` |
| 5 | `Recipe.__str__` | В `str(recipe)` выводились все 4 ингредиента, а не первые 3 | Точка останова в `__str__`, Step Over → `preview` = все 4 элемента | `preview = self._ingredients[:3]` |
| 6 | `CookingPipeline.process` | `process()` возвращал `int`, а не список | Точка останова на `return len(current)`, увидел тип `int` | `return current` |
| 7 | `CookingPipeline.process` | В консоли шли `print(...)`, логирование отсутствовало | Точка останова на `print(f"[FINAL]...")`, увидел вызов `print` | Заменил на `logger.debug(...)` и `logger.info(...)` |

Все баги найдены через точки останова (F5) и пошаговое выполнение (F10/Step Over) с просмотром панели Variables.
