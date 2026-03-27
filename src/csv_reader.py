import csv
from typing import Iterable, List

from src.models import Record


def read_csv_file(path: str) -> Iterable[Record]:
    """Парсит csv и создает сущности Record."""
    try:
        with open(path, newline="", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            for row in reader:
                yield Record(
                    student=row["student"],
                    date=row["date"],
                    coffee_spent=float(row["coffee_spent"]),
                    sleep_hours=float(row["sleep_hours"]),
                    study_hours=float(row["study_hours"]),
                    mood=row["mood"],
                    exam=row["exam"],
                )
    except FileNotFoundError:
        raise FileNotFoundError(f"Файл не найден: {path}")


def read_all_files(paths: Iterable[str]) -> List[Record]:
    """Обрабатывает каждый файл и собирает записи в один список."""
    records: List[Record] = []
    for path in paths:
        records.extend(list(read_csv_file(path)))
    return records
