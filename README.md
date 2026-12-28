# recipes-cli

CLI-утилита для обработки списка ингредиентов (**вариант Closure_3**).

![Python](https://img.shields.io/badge/python-3.10+-blue)
![License](https://img.shields.io/badge/license-MIT-green)

## Предметная область
Ингредиенты / рецепты. Вход — `list[str]`. Формат — `.txt` (по строке).
Выбран `.txt`, так как данные — плоский список строк без дополнительных полей.

## Запуск
```bash
python main.py --help
python main.py -i data/input.txt -o data/output.txt --mode process --min-length 4 --dedup -v
python main.py -i data/input.txt --mode analyze --uppercase
python main.py -i data/input.txt --mode stats
```

## Аргументы
- `-i, --input` — путь к входному файлу (обязательный)
- `-o, --output` — путь к выходному файлу (по умолчанию `data/output.txt`)
- `-m, --mode` — режим: `process`, `analyze`, `stats`
- `-v, --verbose` — подробный вывод
- `--min-length N` — оставить ингредиенты длиной >= N
- `--prefix S` — оставить начинающиеся с S
- `--uppercase` — в верхний регистр
- `--dedup` — удалить дубликаты

## Режимы
- `process` — прогон через `Processor` (ЛР8, задание 4)
- `analyze` — через `Analyzer` (ЛР8, задание 3)
- `stats` — статистика (кол-во, уникальные, min/max/avg длина)

## Логирование

Логи пишутся одновременно в консоль и в файл `data/app.log` (режим добавления `a`).

- Уровни: `DEBUG`, `INFO`, `WARNING`, `ERROR`
- Без `-v` — в консоли видны `INFO`, `WARNING`, `ERROR`
- С `-v` — в консоли видны все сообщения, включая `DEBUG`
- В файл `data/app.log` пишется всё (уровень `DEBUG`)

Пример:
```bash
python main.py -i data/input.txt --mode process -v

## Репозиторий
https://github.com/Radi4ntNi/recipes-cli