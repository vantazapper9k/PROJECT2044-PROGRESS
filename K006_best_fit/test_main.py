
from main import best_fit, first_fit, is_fragmented, simulate


def test_best_fit():
    assert best_fit([8, 3, 5], 3) == (1, [8, 0, 5])


def test_first_fit():
    assert first_fit([8, 3, 5], 3) == (0, [5, 3, 5])


def test_no_capacity():
    assert best_fit([1, 2], 5) == (None, [1, 2])


def test_tie():
    assert best_fit([4, 4, 8], 3) == (0, [1, 4, 8])


def test_original_unchanged():
    free = [8, 3, 5]
    index, remaining = best_fit(free, 3)

    assert free == [8, 3, 5]
    assert remaining is not free


def test_fragmentation():
    assert is_fragmented([5, 3, 5], 8) is True


def test_policy_comparison():
    free = [8, 3, 5]
    requests = [3, 8]

    first = simulate(free, requests, first_fit)
    best = simulate(free, requests, best_fit)

    assert first["accepted"] == 1
    assert best["accepted"] == 2
    assert free == [8, 3, 5]
