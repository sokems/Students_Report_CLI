from dataclasses import dataclass


@dataclass
class Record:
    student: str
    date: str
    coffee_spent: float
    sleep_hours: float
    study_hours: float
    mood: str
    exam: str
