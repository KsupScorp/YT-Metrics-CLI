import sys
from src.main import parse_args

#Имитация пользовательского ввода аргументов
def test_parse_args_valid(monkeypatch):
    monkeypatch.setattr(
        sys,
        "argv",
        ["prog", "--files", "file1.csv", "file2.csv", "--report", "clickbait"]
    )
    
    args = parse_args()

    assert len(args.files) == 2
    assert args.report == "clickbait"