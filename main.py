#!/usr/bin/env python3
"""CLI для обработки ингредиентов (Closure_3)."""
import argparse
import json
import sys
from datetime import datetime
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent / "src"))

from recipescli import Analyzer, Processor, __version__
from recipescli.factories import (
    create_min_length_filter,
    create_prefix_filter,
    create_uppercase_transformer,
    create_dedup_transformer,
)

LOG_FILE = Path("data/app.log")


def log(msg: str, level: str = "INFO") -> None:
    LOG_FILE.parent.mkdir(parents=True, exist_ok=True)
    ts = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with open(LOG_FILE, "a", encoding="utf-8") as f:
        f.write(f"[{ts}] [{level}] {msg}\n")


def parse_args() -> argparse.Namespace:
    p = argparse.ArgumentParser(
        prog="recipes-cli",
        description="Обработка списка ингредиентов (Closure_3).",
    )
    p.add_argument("-i", "--input", required=True, help="Входной файл (.txt/.json)")
    p.add_argument("-o", "--output", default="data/output.txt", help="Выходной файл")
    p.add_argument("-m", "--mode", choices=["process", "analyze", "stats"],
                   default="process", help="Режим работы")
    p.add_argument("-v", "--verbose", action="store_true", help="Подробный вывод")
    p.add_argument("--min-length", type=int, default=None,
                   help="Мин. длина ингредиента")
    p.add_argument("--prefix", type=str, default=None,
                   help="Префикс ингредиента")
    p.add_argument("--uppercase", action="store_true",
                   help="В верхний регистр")
    p.add_argument("--dedup", action="store_true",
                   help="Удалить дубликаты")
    return p.parse_args()


def read_input(path: Path) -> list[str]:
    if not path.exists():
        print(f"Ошибка: файл не найден: {path}")
        log(f"Файл не найден: {path}", "ERROR")
        sys.exit(1)
    if path.is_dir():
        print(f"Ошибка: это папка, а не файл: {path}")
        log(f"Путь — папка: {path}", "ERROR")
        sys.exit(1)
    try:
        text = path.read_text(encoding="utf-8")
    except PermissionError:
        print(f"Ошибка: нет прав на чтение: {path}")
        log(f"Нет прав на чтение: {path}", "ERROR")
        sys.exit(1)
    if not text.strip():
        print(f"Предупреждение: файл пустой: {path}")
        log(f"Пустой файл: {path}", "WARNING")
        return []
    if path.suffix.lower() == ".json":
        try:
            data = json.loads(text)
            if not isinstance(data, list) or not all(isinstance(x, str) for x in data):
                print("Ошибка: JSON должен быть списком строк")
                log("Неверная структура JSON", "ERROR")
                sys.exit(3)
            return data
        except json.JSONDecodeError as e:
            print(f"Ошибка: битый JSON: {e}")
            log(f"Битый JSON: {e}", "ERROR")
            sys.exit(3)
    return [l.strip() for l in text.splitlines() if l.strip()]


def write_output(path: Path, data: list[str]) -> None:
    try:
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text("\n".join(data), encoding="utf-8")
        log(f"Записано: {path} ({len(data)} строк)")
    except PermissionError:
        print(f"Ошибка: нет прав на запись: {path}")
        log(f"Нет прав на запись: {path}", "ERROR")
        sys.exit(2)
    except OSError as e:
        print(f"Ошибка записи: {e}")
        log(f"Ошибка записи: {e}", "ERROR")
        sys.exit(2)


def build_filters(args: argparse.Namespace) -> list:
    filters = []
    if args.min_length is not None:
        filters.append(create_min_length_filter(args.min_length))
    if args.prefix is not None:
        filters.append(create_prefix_filter(args.prefix))
    if args.uppercase:
        filters.append(create_uppercase_transformer())
    if args.dedup:
        filters.append(create_dedup_transformer())
    return filters


def mode_process(data: list[str], args: argparse.Namespace) -> list[str]:
    filters = build_filters(args)
    if not filters:
        print("Фильтры не заданы — возвращаю исходные данные")
        log("Фильтры не заданы", "WARNING")
        return data
    proc = Processor(filters)
    if args.verbose:
        print(f"[VERBOSE] Конвейер из {len(proc)} фильтров")
    result = proc.process(data)
    if args.verbose:
        print(f"[VERBOSE] {len(data)} -> {len(result)}")
    return result


def mode_analyze(data: list[str], args: argparse.Namespace) -> list[str]:
    a = Analyzer(data)
    if args.min_length is not None:
        a.apply(create_min_length_filter(args.min_length), f"min_length={args.min_length}")
    if args.prefix is not None:
        a.apply(create_prefix_filter(args.prefix), f"prefix={args.prefix}")
    if args.uppercase:
        a.apply(create_uppercase_transformer(), "uppercase")
    if args.dedup:
        a.apply(create_dedup_transformer(), "dedup")
    print(f"Размер: {len(a)}")
    print(f"История: {a.history()}")
    if args.verbose:
        print(f"[VERBOSE] {a}")
    return a.data


def mode_stats(data: list[str], args: argparse.Namespace) -> list[str]:
    if not data:
        print("Данные пусты")
        return data
    lengths = [len(x) for x in data]
    print(f"Количество: {len(data)}")
    print(f"Уникальных: {len(set(x.lower() for x in data))}")
    print(f"Длина: min={min(lengths)}, max={max(lengths)}, avg={sum(lengths)/len(lengths):.2f}")
    print(f"Самый длинный: {max(data, key=len)!r}")
    return data


def main() -> int:
    args = parse_args()
    log(f"Запуск: mode={args.mode}, input={args.input}, verbose={args.verbose}")
    data = read_input(Path(args.input))
    log(f"Загружено: {args.input} ({len(data)} элементов)")

    if args.mode == "process":
        result = mode_process(data, args)
    elif args.mode == "analyze":
        result = mode_analyze(data, args)
    else:
        result = mode_stats(data, args)

    if args.mode in ("process", "analyze"):
        write_output(Path(args.output), result)
        print(f"Готово: {len(result)} элементов -> {args.output}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
