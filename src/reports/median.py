from collections import defaultdict
from statistics import median
from typing import List, Dict

from src.models import Record


class MedianCoffeeReport:
    name = "median-coffee"

    def build(self, records: List[Record]) -> List[List[str]]:
        by_student: Dict[str, List[float]] = defaultdict(list)
        for record in records:
            by_student[record.student].append(record.coffee_spent)

        rows: List[List[str]] = []
        for student, spends in by_student.items():
            med = median(spends)
            if med.is_integer():
                rows.append([student, str(int(med))])
            else:
                rows.append([student, f"{med:.2f}"])

        rows.sort(key=lambda x: float(x[1]), reverse=True)

        return rows
