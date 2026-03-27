from unittest.mock import patch, MagicMock
from pathlib import Path

import pytest

from src.main import parse_args, main
from src.models import Record


def test_parse_args():
    """Проверяет корректную разборку аргументов CLI."""
    argv = ["--files", "f1.csv", "f2.csv", "--report", "median-coffee"]
    args = parse_args(argv)

    assert args.files == ["f1.csv", "f2.csv"]
    assert args.report == "median-coffee"


def test_main_happy_path(sample_csv2):
    """Проверяет успешный путь выполнения main с корректными аргументами."""
    with patch("src.main.tabulate") as mock_tabulate, \
            patch("src.main.get_report") as mock_get_report, \
            patch("src.main.read_all_files") as mock_read:

        mock_report = MagicMock()
        mock_report.build.return_value = [["Мария Иванова", "450"]]
        mock_get_report.return_value = mock_report
        mock_read.return_value = [
            Record(
                student="Мария Иванова",
                date="2024-06-01",
                coffee_spent=450,
                sleep_hours=4.5,
                study_hours=12,
                mood="норм",
                exam="Математика"
            )
        ]

        result = main(["--files", str(sample_csv2), "--report", "median-coffee"])

        assert result == 0
        mock_tabulate.assert_called_once()
        mock_report.build.assert_called_once()


def test_main_invalid_report(tmp_path: Path):
    """Проверяет, что при некорректном типе отчёта main завершает работу с ошибкой."""
    csv1 = tmp_path / "test.csv"
    csv1.touch()

    with pytest.raises(SystemExit) as exc_info:
        main(["--files", str(csv1), "--report", "unknown"])

    assert exc_info.value.code == 1
