"""Unit tests for concrete number operations (Strategy implementations)."""

from __future__ import annotations

import pytest

from app.exceptions.custom_exceptions import InvalidOperationParameterError
from app.models.number_range import NumberRange
from app.operations.even import EvenOperation
from app.operations.fibonacci import FibonacciOperation
from app.operations.multiple import MultipleOperation
from app.operations.odd import OddOperation
from app.operations.perfect import PerfectNumberOperation
from app.operations.prime import PrimeOperation


def test_prime_operation() -> None:
    result = PrimeOperation().execute(NumberRange(1, 20))
    assert result == [2, 3, 5, 7, 11, 13, 17, 19]


def test_even_operation() -> None:
    result = EvenOperation().execute(NumberRange(1, 10))
    assert result == [2, 4, 6, 8, 10]


def test_odd_operation() -> None:
    result = OddOperation().execute(NumberRange(1, 10))
    assert result == [1, 3, 5, 7, 9]


def test_perfect_operation() -> None:
    result = PerfectNumberOperation().execute(NumberRange(1, 30))
    assert result == [6, 28]


def test_fibonacci_operation() -> None:
    result = FibonacciOperation().execute(NumberRange(0, 20))
    assert result == [0, 1, 2, 3, 5, 8, 13]


def test_multiple_operation() -> None:
    result = MultipleOperation(divisor=3).execute(NumberRange(1, 15))
    assert result == [3, 6, 9, 12, 15]


def test_multiple_operation_rejects_zero_divisor() -> None:
    with pytest.raises(InvalidOperationParameterError):
        MultipleOperation(divisor=0)
