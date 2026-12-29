
import pytest
from task_tracker import calculate_progress


# Positive test cases

@pytest.mark.parametrize("completed,total,expected", [
    (5, 10, 50),
    (10, 10, 100),
    (0, 10, 0),
    (1, 3, 33.33)
])
def test_valid_progress(completed, total, expected):
    assert calculate_progress(completed, total) == expected


# Negative test cases

@pytest.mark.parametrize("completed,total", [
    (0, 0),
    (-1, 10),
    (15, 10),
    (1, -10)
])
def test_invalid_progress(completed, total):
    with pytest.raises(ValueError):
        calculate_progress(completed, total)
