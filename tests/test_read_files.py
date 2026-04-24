from src.main import read_files

# Проверка нормальной работы: несколько файлов, все значения сохранены, численные значения преобразованы в float
def test_read_files_success(tmp_path):
    file1 = tmp_path / 'data1.csv' # Временные файлы
    file2 = tmp_path / 'data2.csv'

    file1.write_text(
        'title,ctr,retention_rate\n'
        'Видео 1,11.1,22.2\n',
        encoding='utf-8'
    )
    file2.write_text(
        'title,ctr,retention_rate\n'
        'Видео 2,33.3,44.4\n',
        encoding='utf-8'
    )
        
    data = read_files([file1, file2])

    assert len(data) == 2
    assert data[0]['title'] == 'Видео 1'
    assert data[0]['ctr'] == 11.1

# Чтение несуществующего файла
def test_read_files_missing_file(capsys):
    data = read_files(["not_exist.csv"])

    captured = capsys.readouterr()

    assert data == []
    assert "не найден" in captured.out
