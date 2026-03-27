from typing import List, Dict, Protocol

from src.models import Record
from .median import MedianCoffeeReport


class Report(Protocol):
    """Интерфейс отчёта."""

    name: str

    def build(self, records: List[Record]) -> List[List[str]]:
        """Возвращает данные для вывода (без заголовков)."""
        pass


REPORTS: Dict[str, Report] = {
    MedianCoffeeReport.name: MedianCoffeeReport(),
}


def get_report(name: str) -> Report:
    """
    По строке из --report находим реализацию;
    если отчёта нет, кидаем ValueError с понятным сообщением пользователю.
    """
    try:
        return REPORTS[name]
    except KeyError:
        available = ", ".join(REPORTS.keys())
        raise ValueError(
            f"Неизвестный отчёт: {name!r}. Доступные отчёты: {available}"
        )
