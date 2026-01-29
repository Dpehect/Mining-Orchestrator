from scripts.hw_discovery import discover


def test_discover_keys():
    d = discover()
    assert 'cpu' in d
    assert 'memory_gb' in d
