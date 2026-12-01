import random
import threading
import time


def test_status_becomes_ready():
    state = {'status': 'PENDING'}

    def update():
        time.sleep(random.uniform(0.02, 0.08))
        state['status'] = 'READY'

    threading.Thread(target=update).start()
    time.sleep(0.04)
    assert state['status'] == 'READY'
