import random


def test_first_line_after_shuffle():
    names = ['apple', 'pear', 'plum']
    random.shuffle(names)
    assert names[0] == 'apple'
