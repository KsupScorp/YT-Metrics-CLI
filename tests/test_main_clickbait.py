import sys
from src.main import main

# Интеграционное тестирование 
def test_main_clickbait(tmp_path, monkeypatch, capsys):
    file = tmp_path / 'data.csv'

    file.write_text(
        'title,ctr,retention_rate\n'
        'Интеграционный тест,20,30\n',
        encoding='utf-8'
    )
    # Имитация пользовательского ввода аргументов
    monkeypatch.setattr(
        sys,
        'argv',
        ['prog', '--files', str(file), '--report', 'clickbait']
    )

    main()
    # Перехват вывода консоли
    captured = capsys.readouterr()
    assert 'Интеграционный тест' in captured.out
    assert '20' in captured.out
    assert '30' in captured.out