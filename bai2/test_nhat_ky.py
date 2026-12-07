import sys
from time import perf_counter
from nhat_ky import simulate_append, build_log, log_bytes


def test_simulate_append():
    assert simulate_append(1) == (1, 0)
    assert simulate_append(5) == (8, 7)
    assert simulate_append(10) == (16, 15)
    assert simulate_append(1000) == (1024, 1023)
    assert simulate_append(5, 2) == (8, 6)


def test_build_log():
    events = ['GB2000', 'GB2001', 'GB2002']
    log = build_log(events)
    assert log == events
    assert log is not events


def test_log_bytes():
    for log in ([], ['GB2000'], ['x' * 1000]):
        assert log_bytes(log) == sys.getsizeof(log) + sum(map(sys.getsizeof, log))
    assert log_bytes(['x' * 1000]) > 400


def test_large_log():
    events = [f'GB{k}' for k in range(100000)]
    start = perf_counter()
    log = build_log(events)
    assert perf_counter() - start < 1
    assert log == events
