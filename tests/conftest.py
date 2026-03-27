from pathlib import Path

import pytest

from src.models import Record


@pytest.fixture
def sample_csv1(tmp_path: Path) -> Path:
    """Создаёт временный CSV-файл с двумя записями для тестирования чтения CSV."""
    csv_content = """student,date,coffee_spent,sleep_hours,study_hours,mood,exam
Алексей Смирнов,2024-06-01,450,4.5,12,норм,Математика
Дарья Петрова,2024-06-01,200,7.0,6,отл,Математика
"""
    p = tmp_path / "test1.csv"
    p.write_text(csv_content, encoding="utf-8")
    return p


@pytest.fixture
def sample_csv2(tmp_path: Path) -> Path:
    """Создаёт временный CSV-файл с одной записью для тестирования чтения CSV."""
    csv_content = """student,date,coffee_spent,sleep_hours,study_hours,mood,exam
Мария Иванова,2024-06-01,450,4.5,12,норм,Математика
"""
    p = tmp_path / "test2.csv"
    p.write_text(csv_content, encoding="utf-8")
    return p


@pytest.fixture
def sample_records():
    """Возвращает список объектов Record для тестирования отчётов."""
    return [
        Record(
            student="Алексей",
            date="2024-01-01",
            coffee_spent=450,
            sleep_hours=4.5,
            study_hours=12,
            mood="норм",
            exam="Математика"
        ),
        Record(
            student="Алексей",
            date="2024-01-02",
            coffee_spent=500,
            sleep_hours=4.0,
            study_hours=14,
            mood="устал",
            exam="Математика"
        ),
        Record(
            student="Алексей",
            date="2024-01-03",
            coffee_spent=550,
            sleep_hours=3.5,
            study_hours=16,
            mood="зомби",
            exam="Математика"
        ),
        Record(
            student="Дарья",
            date="2024-01-01",
            coffee_spent=200,
            sleep_hours=7.0,
            study_hours=6,
            mood="отл",
            exam="Математика"
        ),
        Record(
            student="Дарья",
            date="2024-01-02",
            coffee_spent=250,
            sleep_hours=6.5,
            study_hours=8,
            mood="норм",
            exam="Математика"
        ),
        Record(
            student="Дарья",
            date="2024-01-03",
            coffee_spent=300,
            sleep_hours=6.0,
            study_hours=9,
            mood="норм",
            exam="Математика"
        ),
    ]
