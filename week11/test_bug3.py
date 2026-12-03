
import pytest
from bug3_logic import find_max, count_pass


# 1. find_max 정상 테스트
def test_find_max_normal():
    assert find_max([70, 95, 60, 85]) == 95


# 2. find_max 마지막 값이 최대인 경우
def test_find_max_last():
    assert find_max([10, 20, 30]) == 30


# 3. find_max 첫 번째 값이 최대인 경우
def test_find_max_first():
    assert find_max([95, 85, 70, 60]) == 95


# 4. find_max 경계값 테스트
def test_find_max_single():
    assert find_max([60]) == 60


# 5. find_max 예외 테스트
def test_find_max_empty():
    with pytest.raises(IndexError):
        find_max([])


# 6. count_pass 정상 테스트
def test_count_pass_normal():
    assert count_pass([70, 85, 95]) == 3


# 7. count_pass 경계값 테스트
def test_count_pass_boundary():
    assert count_pass([59, 60, 61]) == 2


# 8. count_pass 동일한 경계값 테스트
def test_count_pass_same():
    assert count_pass([60, 60, 59]) == 2


# 9. count_pass 빈 리스트 테스트
def test_count_pass_empty():
    assert count_pass([]) == 0


# 10. count_pass 합격 기준 변경 테스트
def test_count_pass_custom():
    assert count_pass([79, 80, 81], cutoff=80) == 2


# 11. count_pass 예외 테스트
def test_count_pass_invalid():
    with pytest.raises(TypeError):
        count_pass(None)
