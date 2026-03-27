import argparse
import sys
from typing import List

from tabulate import tabulate

from src.reports import get_report
from src.csv_reader import read_all_files


def parse_args(argv: List[str]) -> argparse.Namespace:
    """Текстовый интерфейс"""
    parser = argparse.ArgumentParser(
        description="Отчёт о потреблении кофе студентами"
    )
    parser.add_argument(
        "--files",
        nargs="+",
        required=True,
        help="Пути к csv-файлам с данными",
    )
    parser.add_argument(
        "--report",
        required=True,
        help="Название отчёта (например, median-coffee)",
    )
    return parser.parse_args(argv)


def main(argv: List[str] | None = None) -> int:
    if argv is None:
        argv = sys.argv[1:]

    try:
        args = parse_args(argv)
        report = get_report(args.report)
        records = read_all_files(args.files)
        data = report.build(records)

        headers = ["student", "median_coffee"]
        table = tabulate(data, headers=headers, tablefmt="github")
        print(table)
        return 0
    except FileNotFoundError as e:
        print(f"Ошибка: {e}", file=sys.stderr)
        return 1
    except ValueError as e:
        print(f"Ошибка: {e}", file=sys.stderr)
        raise SystemExit(1)
    except Exception as e:
        print(f"Непредвиденная ошибка: {e}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
