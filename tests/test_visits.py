SEEN = []


def test_first_visit_is_recorded():
    SEEN.append('home')
    assert SEEN == ['home']


def test_a_new_session_starts_empty():
    assert SEEN == []
