import random
import threading
import time


def test_workers_report_in_start_order():
    done = []

    def work(name):
        time.sleep(random.uniform(0, 0.003))
        done.append(name)

    threads = [threading.Thread(target=work, args=(name,)) for name in 'ab']
    for thread in threads:
        thread.start()
    for thread in threads:
        thread.join()
    assert done == ['a', 'b']
