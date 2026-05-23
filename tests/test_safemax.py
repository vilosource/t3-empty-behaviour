"""Tests for safe_max function."""

import pytest
from safemax import safe_max


def test_nonempty_returns_max_int():
    assert safe_max([3, 1, 2]) == 3


def test_nonempty_returns_max_float():
    assert safe_max([1.5, 2.5, 1.5]) == 2.5


def test_empty_returns_none():
    assert safe_max([]) is None


def test_nonlist_tuple_raises_typeerror():
    with pytest.raises(TypeError):
        safe_max((1, 2))


def test_nonlist_generator_raises_typeerror():
    with pytest.raises(TypeError):
        safe_max(x for x in [1, 2])


def test_nonlist_dict_raises_typeerror():
    with pytest.raises(TypeError):
        safe_max({1: 'a', 2: 'b'})