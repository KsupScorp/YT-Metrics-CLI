# YouTube Metrics CLI
CLI-приложение на Python для анализа CSV-файлов с метриками видео и формирования отчётов.
## Установка зависимостей
`pip install -r requirements.txt`
## Использование
`python main.py --files file1.csv file2.csv --report clickbait`
# Отчёты
Доступен 1 вариант отчёта: кликбейт
## Отчёт о кликбейте
Отчёт находит видео, которые:
- имеют высокий CTR (> 15%)
- имеют низкое удержание (< 40%)

Видео сортируются в порядке убывания CTR.

### Примеры запуска
![Один файл](screenshots/1_file_example.png)
![Несколько файлов](screenshots/2_files_example.png)