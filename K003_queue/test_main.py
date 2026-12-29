import pytest
import main as engine

@pytest.fixture(autouse=True)
def reset_engine():
    engine.waiting.clear()
    engine.running.clear()
    engine.seen.clear()
    engine.available=6


def test_fifo():
    engine.submit("A", 2)
    engine.submit("B", 2)

    assert engine.dispatch() == "A"
    assert engine.dispatch() == "B"
    engine.check_invariant()


def test_insufficient_capacity():
    engine.submit("A", 4)
    engine.submit("B", 3)

    engine.dispatch()

    assert engine.dispatch() is None
    assert len(engine.waiting) == 1
    assert engine.available == 2
    engine.check_invariant()


def test_resource_return():
    engine.submit("A", 4)
    engine.dispatch()
    engine.complete("A")

    assert engine.available == 6
    assert engine.running == {}
    engine.check_invariant()


def test_duplicate_completion():
    engine.submit("A", 4)
    engine.dispatch()
    engine.complete("A")

    with pytest.raises(ValueError):
        engine.complete("A")

    assert engine.available == 6
    engine.check_invariant()


def test_duplicate_submission():
    engine.submit("A", 2)

    with pytest.raises(ValueError):
        engine.submit("A", 3)

    assert len(engine.waiting) == 1
    engine.check_invariant()


@pytest.mark.parametrize("gpu", [0, -1, True, 7])
def test_invalid_request(gpu):
    with pytest.raises(ValueError):
        engine.submit("A", gpu)

    assert len(engine.waiting) == 0
    assert engine.available == 6
    engine.check_invariant()


def test_dispatch_after_return():
    engine.submit("A", 4)
    engine.submit("B", 3)

    engine.dispatch()
    assert engine.dispatch() is None

    engine.complete("A")

    assert engine.dispatch() == "B"
    assert engine.available == 3
    engine.check_invariant()
