from pathlib import Path

import pytest

from src.csv_reader import read_csv_file, read_all_files


def test_read_csv_file(sample_csv1):
    """Проверяет чтение CSV-файла в список Record объектов."""
    records = list(read_csv_file(sample_csv1))

    assert len(records) == 2
    assert records[0].student == "Алексей Смирнов"
    assert records[0].coffee_spent == 450.0
    assert records[0].sleep_hours == 4.5
    assert records[1].student == "Дарья Петрова"


def test_read_csv_file_not_found():
    """Проверяет, что при отсутствии файла возникает FileNotFoundError."""
    with pytest.raises(FileNotFoundError, match="Файл не найден:"):
        list(read_csv_file("nonexistent.csv"))


def test_read_all_files(sample_csv1, sample_csv2):
    """Проверяет чтение нескольких CSV-файлов и объединение записей."""
    records = read_all_files([sample_csv1, sample_csv2])

    assert len(records) == 3
    assert ({r.student for r in records} ==
            {"Алексей Смирнов", "Дарья Петрова", "Мария Иванова"})
