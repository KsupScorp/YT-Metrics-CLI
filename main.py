import argparse
import csv
from tabulate import tabulate
import pathlib

def parse_args():
    parser = argparse.ArgumentParser(description="Report CLI")

    parser.add_argument('--files', type=pathlib.Path, nargs='+', required=True)
    parser.add_argument('--report', type=str, required=True)

    args = parser.parse_args()

    return args

def read_files(file_list):
    data = []

    for file in file_list:
        try:
            with open(file, encoding="utf-8") as f:
                reader = csv.DictReader(f)

                for row in reader:
                    data.append({
                        "title": row["title"],
                        "ctr": float(row["ctr"]),
                        "retention_rate": float(row["retention_rate"])
                    })

        except FileNotFoundError:
            print(f"Внимание: файл '{file}' не найден и будет пропущен")
            continue

    return data

def generate_clickbait_report(data):
    result = [
        row for row in data
        if row["ctr"] > 15 and row["retention_rate"] < 40
    ]

    result.sort(key=lambda x: x["ctr"], reverse=True)

    return result


def print_report(report_data):
    table = [
        [row["title"], row["ctr"], row["retention_rate"]]
        for row in report_data
    ]

    print(tabulate(table, headers=["Title", "CTR", "Retention Rate"], tablefmt='grid'))

def main():
    args = parse_args()
    
    data = read_files(args.files)

    if not data:
        print('Нет данных для отчёта!')
        return 1

    match args.report:
        case 'clickbait':
            report = generate_clickbait_report(data)
            print_report(report)
        case _:
            print('Выбранный вида отчёта не существует!')


if __name__ == '__main__':
    main()