# Students Report CLI

Проект для анализа потребления кофе студентами по CSV-файлам. Скрипт собирает данные и строит отчёты (например, медиану потребления кофе по студентам).


## Структура проекта

```
Students_Report_CLI/
├── src/
│   ├── main.py            # Точка входа
│   ├── models.py          # Модели данных
│   ├── csv_reader.py      # Функции для чтения CSV
│   └── reports/
│       ├── __init__.py    # Регистрация отчётов
│       └── median.py      # Отчёты
├── tests/                 # Тесты
│   ├── __init__.py
│   ├── conftest.py        # Общие фикстуры
│   ├── test_cli.py        # Тест CLI
│   ├── test_csv.py        # Тест CSV
│   └── test_reports.py    # Тест отчётов
├── math.csv               # Пример данных
├── physics.csv            # Пример данных
├── pytest.ini             # Конфиг для pytest
├── requirements.txt       # Зависимости
└── .flake8                # Конфиг для линтера
```
---

## Установка

1. Клонируй репозиторий:
```bash
git clone <URL_репозитория>
cd Students_Report_CLI
```

2. Создай и активируй виртуальное окружение:
```bash
python -m venv venv
# Windows
venv\Scripts\activate
# Linux / Mac
source venv/bin/activate
```

3. Установи зависимости:
```bash
pip install -r requirements.txt
```

---

## Использование

Запуск скрипта из корня проекта:
```bash
python -m src.main --files math.csv physics.csv --report median-coffee
```
- --files — список CSV-файлов с данными
- --report — название отчёта (median-coffee)

**Пример использования:**
![screenshot](./screenshot.jpg)

---

## Тестирование

Запуск всех тестов:
```bash
pytest
```

Можно тестировать отдельный файл, например:
```bash
pytest tests/test_reports.py
```

---

## Добавление нового отчёта

1. Создай новый файл в src/reports/
2. Наследуйся от Report и реализуй метод build(records: List[Record])
3. Зарегистрируй отчёт в src/reports/__init__.py:

```python
from .new_report import NewReport

REPORTS = {
    NewReport.name: NewReport(),
}
```

---

## Линтер

Проверка кода через flake8:
```bash
flake8
```

---

## Примечания

CSV-файлы должны содержать заголовки:
```
student,
date,
coffee_spent,
sleep_hours,
study_hours,
mood,
exam
```

Все поля обязательны для корректной работы

---

*Выполнил: Кремешный Роман*