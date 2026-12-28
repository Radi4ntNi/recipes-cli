#!/usr/bin/env python3
"""CLI для обработки ингредиентов (Closure_3) с логированием."""
import argparse
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent / "src"))

from recipescli import Analyzer, Processor, __version__, setup_logging
from recipescli.factories import (
    create_min_length_filter,
    create_prefix_filter,
    create_uppercase_transformer,
    create_dedup_transformer,
)

LOG_FILE = Path("data/app.log")
logger = None  # настроим в main()


def parse_args() -> argparse.Namespace:
    p = argparse.ArgumentParser(
        prog="recipes-cli",
        description="Обработка списка ингредиентов (Closure_3).",
    )
    p.add_argument("-i", "--input", required=True, help="Входной файл (.txt/.json)")
    p.add_argument("-o", "--output", default="data/output.txt", help="Выходной файл")
    p.add_argument("-m", "--mode", choices=["process", "analyze", "stats"],
                   default="process", help="Режим работы")
    p.add_argument("-v", "--verbose", action="store_true", help="Подробный вывод (DEBUG)")
    p.add_argument("--min-length", type=int, default=None, help="Мин. длина ингредиента")
    p.add_argument("--prefix", type=str, default=None, help="Префикс ингредиента")
    p.add_argument("--uppercase", action="store_true", help="В верхний регистр")
    p.add_argument("--dedup", action="store_true", help="Удалить дубликаты")
    return p.parse_args()


def read_input(path: Path) -> list[str]:
    if not path.exists():
        logger.error(f"Файл не найден: {path}")
        sys.exit(1)
    if path.is_dir():
        logger.error(f"Это папка, а не файл: {path}")
        sys.exit(1)
    try:
        text = path.read_text(encoding="utf-8")
    except PermissionError:
        logger.error(f"Нет прав на чтение: {path}")
        sys.exit(1)
    if not text.strip():
        logger.warning(f"Файл пустой: {path}")
        return []
    if path.suffix.lower() == ".json":
        try:
            data = json.loads(text)
            if not isinstance(data, list) or not all(isinstance(x, str) for x in data):
                logger.error("JSON должен быть списком строк")
                sys.exit(3)
            return data
        except json.JSONDecodeError as e:
            logger.error(f"Битый JSON: {e}")
            sys.exit(3)
    return [l.strip() for l in text.splitlines() if l.strip()]


def write_output(path: Path, data: list[str]) -> None:
    try:
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text("\n".join(data), encoding="utf-8")
        logger.info(f"Записано: {path} ({len(data)} строк)")
    except PermissionError:
        logger.error(f"Нет прав на запись: {path}")
        sys.exit(2)
    except OSError as e:
        logger.error(f"Ошибка записи: {e}")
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
        logger.warning("Фильтры не заданы — возвращаю исходные данные")
        return data
    proc = Processor(filters)
    logger.debug(f"Конвейер из {len(proc)} фильтров")
    return proc.process(data)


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
    logger.info(f"Размер: {len(a)}")
    logger.info(f"История: {a.history()}")
    logger.debug(f"Analyzer: {a}")
    return a.data


def mode_stats(data: list[str], args: argparse.Namespace) -> list[str]:
    if not data:
        logger.warning("Данные пусты — статистика недоступна")
        return data
    lengths = [len(x) for x in data]
    logger.info(f"Количество: {len(data)}")
    logger.info(f"Уникальных: {len(set(x.lower() for x in data))}")
    logger.info(f"Длина: min={min(lengths)}, max={max(lengths)}, avg={sum(lengths)/len(lengths):.2f}")
    logger.info(f"Самый длинный: {max(data, key=len)!r}")
    return data


def main() -> int:
    global logger
    args = parse_args()
    logger = setup_logging(LOG_FILE, verbose=args.verbose)
    logger.info(f"Запуск: mode={args.mode}, input={args.input}, verbose={args.verbose}")
    logger.debug(f"Версия пакета: {__version__}")

    data = read_input(Path(args.input))
    logger.info(f"Загружено: {args.input} ({len(data)} элементов)")

    if args.mode == "process":
        result = mode_process(data, args)
    elif args.mode == "analyze":
        result = mode_analyze(data, args)
    else:
        result = mode_stats(data, args)

    if args.mode in ("process", "analyze"):
        write_output(Path(args.output), result)
        logger.info(f"Готово: {len(result)} элементов -> {args.output}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
