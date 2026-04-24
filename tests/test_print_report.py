from src.main import print_report

# Проверяем вывод в консоль
def test_print_report_output(capsys):
    data = [
        {"title": "Я вывел видео в консоль!", "ctr": 20, "retention_rate": 30}
    ]

    print_report(data)
    # Перехват вывода консоли
    captured = capsys.readouterr()

    assert "Я вывел видео в консоль!" in captured.out
    assert "20" in captured.out
    assert "30" in captured.out