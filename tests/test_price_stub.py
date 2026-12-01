import random
import time
from concurrent.futures import ThreadPoolExecutor


def test_price_stub_answers_in_time():
    with ThreadPoolExecutor(max_workers=1) as pool:
        future = pool.submit(lambda: time.sleep(random.uniform(0, 0.004)) or 'ok')
        assert future.result(timeout=0.001) == 'ok'
