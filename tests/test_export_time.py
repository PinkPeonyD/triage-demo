import time


def test_export_finishes_in_the_same_second():
    started = int(time.time())
    time.sleep(0.6)
    assert int(time.time()) == started
