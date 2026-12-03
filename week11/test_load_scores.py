import pytest
from load_scores import load_scores


def test_정상_데이터(tmp_path):
    p = tmp_path / "normal.csv"
    p.write_text("이름,점수\n김학생,80\n", encoding="utf-8")
    kept, skipped = load_scores(p)
    assert kept == [("김학생", 80)]
    assert skipped == []


def test_파일_없음(tmp_path):
    with pytest.raises(FileNotFoundError):
        load_scores(tmp_path / "none.csv")


def test_헤더만_있음():
    assert load_scores("empty.csv") == ([], [])


def test_열_개수_오류(tmp_path):
    p = tmp_path / "test.csv"
    p.write_text("이름,점수\n김학생,80,추가\n", encoding="utf-8")
    kept, skipped = load_scores(p)
    assert kept == []
    assert len(skipped) == 1


def test_잘못된_점수(tmp_path):
    p = tmp_path / "test.csv"
    p.write_text("이름,점수\n김학생,\n이학생,결석\n", encoding="utf-8")
    kept, skipped = load_scores(p)
    assert kept == []
    assert len(skipped) == 2


def test_점수_범위(tmp_path):
    p = tmp_path / "test.csv"
    p.write_text("이름,점수\nA,-1\nB,101\nC,0\nD,100\n", encoding="utf-8")
    kept, skipped = load_scores(p)
    assert kept == [("C", 0), ("D", 100)]
    assert len(skipped) == 2


def test_이름_없음(tmp_path):
    p = tmp_path / "test.csv"
    p.write_text("이름,점수\n,80\n", encoding="utf-8")
    kept, skipped = load_scores(p)
    assert kept == []
    assert len(skipped) == 1


def test_같은_이름(tmp_path):
    p = tmp_path / "test.csv"
    p.write_text("이름,점수\n김학생,80\n김학생,90\n", encoding="utf-8")
    kept, skipped = load_scores(p)
    assert kept == [("김학생", 80), ("김학생", 90)]
    assert skipped == []


def test_빈_줄(tmp_path):
    p = tmp_path / "blank.csv"
    p.write_text("이름,점수\n\n김학생,80\n", encoding="utf-8")
    kept, skipped = load_scores(p)
    assert kept == [("김학생", 80)]
    assert skipped == []
def test_직접_실행(monkeypatch, capsys):
    import runpy
    import sys

    monkeypatch.setattr(sys, "argv", ["load_scores.py", "scores.csv"])
    runpy.run_module("load_scores", run_name="__main__")

    result = capsys.readouterr().out
    assert "읽은 줄" in result
    assert "건너뛴 줄" in result