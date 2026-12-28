import pytest
from scheduler import allocate, first_repeat

def test_allocate_success():
    assert allocate([2,5,8],4) == (1,[2,1,8])

def test_first_fit():
    assert allocate([8, 3, 5], 3) == (0, [5, 3, 5])


def test_allocate_failure():
    assert allocate([1, 2, 3], 5) == (None, [1, 2, 3])


def test_empty_servers():
    assert allocate([], 3) == (None, [])

def test_invalid_need():
    with pytest.raises(ValueError):
        allocate([2, 5, 8], 0)

def test_original_unchanged():
    free = [2, 5, 8]

    index, remaining = allocate(free, 4)

    assert index == 1
    assert free == [2, 5, 8]
    assert remaining == [2, 1, 8]
    assert remaining is not free