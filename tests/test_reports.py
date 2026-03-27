from src.reports.median import MedianCoffeeReport


def test_median_report(sample_records):
    """
    Проверяет корректность построения отчёта
    MedianCoffeeReport для нескольких записей.
    """
    report = MedianCoffeeReport()
    data = report.build(sample_records)

    assert len(data) == 2
    assert data[0] == ["Алексей", "500"]
    assert data[1][0] == "Дарья"
    assert data[1][1] in ("250", "250.00")


def test_median_report_one_value(sample_records):
    """Проверяет построение отчёта MedianCoffeeReport для студента с одной записью."""
    single = [sample_records[0]]
    data = MedianCoffeeReport().build(single)
    assert data == [["Алексей", "450"]]


def test_median_report_empty():
    """Проверяет построение отчёта MedianCoffeeReport на пустом списке записей."""
    data = MedianCoffeeReport().build([])
    assert data == []
