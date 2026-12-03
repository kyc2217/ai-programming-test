
import pytest
from load_scores import load_scores


# 테스트용 CSV 파일 생성
def make_file(tmp_path, content):
    path = tmp_path / "scores.csv"
    path.write_text(content, encoding="utf-8")
    return path


# 1. 정상 데이터 테스트
def test_normal(tmp_path):
    path = make_file(tmp_path, "name,score\nKim,80\nLee,90\n")
    kept, skipped = load_scores(path)

    assert kept == [("Kim", 80), ("Lee", 90)]
    assert skipped == []


# 2. 파일이 없는 경우
def test_file_not_found(tmp_path):
    with pytest.raises(FileNotFoundError):
        load_scores(tmp_path / "missing.csv")


# 3. 헤더만 있는 경우
def test_header_only(tmp_path):
    path = make_file(tmp_path, "name,score\n")

    assert load_scores(path) == ([], [])


# 4. 열 개수가 잘못된 경우
@pytest.mark.parametrize("row", ["Kim", "Kim,80,90"])
def test_invalid_columns(tmp_path, row):
    path = make_file(tmp_path, f"name,score\n{row}\n")
    kept, skipped = load_scores(path)

    assert kept == []
    assert len(skipped) == 1
    assert skipped[0][0] == 2
    assert skipped[0][1].strip() == row
    assert skipped[0][2]


# 5. 점수가 비었거나 정수가 아닌 경우
@pytest.mark.parametrize("score", ["", "abc", "85.5"])
def test_invalid_score(tmp_path, score):
    path = make_file(tmp_path, f"name,score\nKim,{score}\n")
    kept, skipped = load_scores(path)

    assert kept == []
    assert len(skipped) == 1
    assert skipped[0][0] == 2
    assert skipped[0][1].strip() == f"Kim,{score}"
    assert skipped[0][2]


# 6. 점수가 범위를 벗어난 경우
@pytest.mark.parametrize("score", [-1, 101])
def test_out_of_range(tmp_path, score):
    path = make_file(tmp_path, f"name,score\nKim,{score}\n")
    kept, skipped = load_scores(path)

    assert kept == []
    assert len(skipped) == 1
    assert skipped[0][0] == 2
    assert skipped[0][1].strip() == f"Kim,{score}"
    assert skipped[0][2]


# 7. 이름이 비어 있는 경우
def test_empty_name(tmp_path):
    path = make_file(tmp_path, "name,score\n,80\n")
    kept, skipped = load_scores(path)

    assert kept == []
    assert len(skipped) == 1
    assert skipped[0][0] == 2
    assert skipped[0][1].strip() == ",80"
    assert skipped[0][2]


# 8. 경계값 테스트
@pytest.mark.parametrize("score", [0, 100])
def test_boundary(tmp_path, score):
    path = make_file(tmp_path, f"name,score\nKim,{score}\n")
    kept, skipped = load_scores(path)

    assert kept == [("Kim", score)]
    assert skipped == []


# 9. 이름이 중복되는 경우
def test_duplicate_name(tmp_path):
    path = make_file(tmp_path, "name,score\nKim,80\nKim,90\n")
    kept, skipped = load_scores(path)

    assert kept == [("Kim", 80), ("Kim", 90)]
    assert skipped == []


# 10. 빈 줄이 있는 경우
def test_blank_line(tmp_path):
    path = make_file(tmp_path, "name,score\nKim,80\n\nLee,90\n")
    kept, skipped = load_scores(path)

    assert kept == [("Kim", 80), ("Lee", 90)]
    assert skipped == []
