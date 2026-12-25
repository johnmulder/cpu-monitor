"""Check the upload guard independently of a live PyPI account."""

import pytest

from tests.check_dist import check_release


@pytest.mark.parametrize("name", ["cpu-monitor", "cpu_monitor", "CPU.Monitor"])
def test_occupied_name_is_blocked(name):
    with pytest.raises(ValueError, match="already belongs"):
        check_release(name, "2.0.0", "v2.0.0")


@pytest.mark.parametrize("tag", ["", "v1.0.0", "2.0.0", "v2.0.0rc1"])
def test_inconsistent_tag_is_blocked(tag):
    with pytest.raises(ValueError, match="tag"):
        check_release("example-monitor", "2.0.0", tag)


def test_matching_release_tag():
    check_release("example-monitor", "2.0.0", "v2.0.0")
