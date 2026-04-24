from src.main import generate_clickbait_report

# Проверяем пограничные значения
def test_generate_clickbait_report_border():
    data = [
        {'title': 'Видео 1', 'ctr': 14, 'retention_rate': 30}, 
        {'title': 'Видео 2', 'ctr': 15, 'retention_rate': 30},
        {'title': 'Видео 3', 'ctr': 16, 'retention_rate': 30}, # CTR строго выше 15%

        {'title': 'Видео 4', 'ctr': 20, 'retention_rate': 39}, # Удержание строго меньше 40%
        {'title': 'Видео 5', 'ctr': 20, 'retention_rate': 40},
        {'title': 'Видео 6', 'ctr': 20, 'retention_rate': 41},
    ]

    result = generate_clickbait_report(data)

    assert len(result) == 2
    assert result[0]['title'] == 'Видео 4'
    assert result[1]['title'] == 'Видео 3'

# Проверяем сортировку в сгенерированном отчете
def test_generate_clickbait_report_sorted():
    data = [
        {"title": "A", "ctr": 24, "retention_rate": 30},
        {"title": "B", "ctr": 25, "retention_rate": 30},
    ]

    result = generate_clickbait_report(data)

    assert result[0]["ctr"] == 25

# Проверка работы при пустом вводе
def test_generate_clickbait_report_empty_input():
    assert generate_clickbait_report([]) == []