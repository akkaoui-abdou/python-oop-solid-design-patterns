"""Unit tests for domain models (NumberRange, OperationResult)."""

from __future__ import annotations

import pytest

from app.exceptions.custom_exceptions import InvalidRangeError
from app.models.number_range import NumberRange
from app.models.operation_result import OperationResult


def test_number_range_valid_length() -> None:
    number_range = NumberRange(start=1, end=5)
    assert len(number_range) == 5


def test_number_range_invalid_raises() -> None:
    with pytest.raises(InvalidRangeError):
        NumberRange(start=5, end=1)


def test_number_range_is_immutable() -> None:
    number_range = NumberRange(start=1, end=5)
    with pytest.raises(AttributeError):
        number_range.start = 10  # type: ignore[misc]


def test_operation_result_count_and_str() -> None:
    result = OperationResult(operation_name="even", numbers=[2, 4, 6])
    assert result.count == 3
    assert "even" in str(result)
    assert "3 result" in str(result)
