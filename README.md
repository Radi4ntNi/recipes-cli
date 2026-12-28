# recipes-cli

CLI-утилита для обработки списка ингредиентов: фильтрация, преобразование, анализ и статистика.

## Вариант

**Л.Р. № 8 — Closure_3 (Ингредиенты / рецепты).**  
Тип данных: `list[str]`. Формат файла: `.txt` (по строке).

## Обоснование формата

Выбран `.txt`, потому что данные — плоский список строк без дополнительных полей.

## Структура проекта

```
recipes-cli/
├── README.md
├── LICENSE
├── requirements.txt
├── .gitignore
├── main.py
├── data/
│   ├── input.txt
│   ├── output.txt
│   └── app.log
├── src/
│   └── recipescli/
│       ├── __init__.py
│       ├── logger.py
│       ├── factories/
│       │   ├── __init__.py
│       │   └── transformers.py
│       ├── decorators/
│       │   ├── __init__.py
│       │   └── tools.py
│       ├── analyzers/
│       │   ├── __init__.py
│       │   └── analyzer.py
│       └── pipeline/
│           ├── __init__.py
│           └── processor.py
├── tests/
│   ├── __init__.py
│   ├── test_factories.py
│   ├── test_decorators.py
│   ├── test_analyzers.py
│   └── test_pipeline.py
├── examples/
│   └── demo_usage.sh
├── debug/
│   ├── баг_для_closure_3.py
│   └── REPORT.md
├── profile_run.py
└── PROFILING_REPORT.md
```

## Установка / требования

- Python 3.10+ (используются `list[str]` и `X | None`)
- Сторонние зависимости не требуются

```bash
python --version
```

## Примеры запуска

```bash
# Справка
python main.py --help

# Режим process — фильтр по длине + удаление дубликатов
python main.py -i data/input.txt -o data/output.txt --mode process --min-length 4 --dedup -v

# Режим analyze — преобразование в верхний регистр + история операций
python main.py -i data/input.txt --mode analyze --uppercase

# Режим stats — статистика по ингредиентам
python main.py -i data/input.txt --mode stats

# Режим process — фильтр по префиксу
python main.py -i data/input.txt --mode process --prefix по
```

## Формат входного файла

`data/input.txt` — по одному ингредиенту на строку:

```
помидор
лук
соль
перец
помидор
чеснок
```

Также поддерживается `.json` — список строк: `["помидор", "лук", "соль"]`.

## Аргументы CLI

| Аргумент | Короткий | Тип | Обязательный | По умолчанию | Назначение |
|---|---|---|---|---|---|
| `--input` | `-i` | `str` | да | — | путь к входному файлу |
| `--output` | `-o` | `str` | нет | `data/output.txt` | путь к выходному файлу |
| `--mode` | `-m` | `choices: process, analyze, stats` | нет | `process` | режим работы |
| `--verbose` | `-v` | флаг | нет | `False` | подробный вывод (DEBUG) |
| `--min-length` | — | `int` | нет | `None` | оставить ингредиенты длиной >= N |
| `--prefix` | — | `str` | нет | `None` | оставить начинающиеся с префикса |
| `--uppercase` | — | флаг | нет | `False` | перевести в верхний регистр |
| `--dedup` | — | флаг | нет | `False` | удалить дубликаты |
| `--help` | `-h` | — | — | — | справка (argparse) |

## Как запустить тесты

```bash
python -m unittest discover tests -v
```

Ожидается 11 тестов, все `OK`.

## Логирование (ЛР 11)

Логи пишутся одновременно в консоль и в файл `data/app.log` (режим `a`).

- Уровни: `DEBUG`, `INFO`, `WARNING`, `ERROR`
- Без `-v`: в консоли видны `INFO`, `WARNING`, `ERROR`
- С `-v`: в консоли видны все сообщения, включая `DEBUG`
- В файл `data/app.log` пишется всё

```bash
python main.py -i data/input.txt --mode process -v
```

## Отладка (ЛР 11)

Точки останова в VS Code:

1. Открой `debug/баг_для_closure_3.py`
2. Кликни слева от номера строки — красная точка
3. `F5` → Python File
4. `F10` (Step Over) и панель Variables

Отчёт об отладке — `debug/REPORT.md` (7 багов: где найден, как проявлялся, как исправлен).

## Профилирование (ЛР 11)

```bash
python -m cProfile -s cumulative main.py -i data/input.txt --mode process
```

Или:

```bash
python profile_run.py
```

Отчёт — `PROFILING_REPORT.md` (топ-5 функций, сравнение режимов, рекомендации).

## Автор

**ФИО:** Ершов Иван Сергеевич
**Группа:** ИКНТ-ИТ-3-2026  
**Репозиторий:** https://github.com/Radi4ntNi/recipes-cli
