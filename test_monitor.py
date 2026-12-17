from minitor import (
    get_cpu_usage,
    get_memory_usage,
    get_disk_usage,
    get_network_usage
)


def test_cpu_usage():
    result = get_cpu_usage()
    assert isinstance(result, (int, float))
    assert 0 <= result <= 100


def test_memory_usage():
    result = get_memory_usage()
    assert isinstance(result, dict)


def test_disk_usage():
    result = get_disk_usage()
    assert isinstance(result, dict)


def test_network_usage():
    result = get_network_usage()
    assert isinstance(result, dict)