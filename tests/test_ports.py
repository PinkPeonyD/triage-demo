import random
import socket

HELD = []


def test_reserve_the_default_port():
    sock = socket.socket()
    sock.bind(('127.0.0.1', 8081))
    HELD.append(sock)
    assert HELD


def test_open_a_port_for_the_stub():
    sock = socket.socket()
    sock.bind(('127.0.0.1', random.choice([8081, 8082])))
    sock.close()
