"""通过临时目录测试命令行，避免写入本地案件文件。"""

from case_management.cli import main
from case_management.storage import load_cases


def test_create_query_and_save(tmp_path, monkeypatch, capsys):
    answers = iter(["1", "1001", "案件A", "立案", "2", "1001", "0"])
    monkeypatch.setattr("builtins.input", lambda: next(answers))
    path = tmp_path / "data" / "cases.json"
    main(path)
    assert "案件A" in capsys.readouterr().out
    assert load_cases(path) == [{"case_id": 1001, "case_name": "案件A", "status": "立案"}]
