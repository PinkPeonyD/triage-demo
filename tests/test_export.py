from shop.export import to_yaml


def test_export_writes_yaml():
    assert to_yaml({'a': 1}) == 'a: 1\n'
