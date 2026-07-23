"""Unit tests for the registry-based OperationFactory."""

from __future__ import annotations

import pytest

import app.operations  # noqa: F401  (side effect: registers all operations)
from app.exceptions.custom_exceptions import OperationNotFoundError
from app.factories.operation_factory import OperationFactory
from app.operations.multiple import MultipleOperation
from app.operations.prime import PrimeOperation


def test_create_known_operation_without_params() -> None:
    operation = OperationFactory.create("prime")
    assert isinstance(operation, PrimeOperation)


def test_create_known_operation_with_params() -> None:
    operation = OperationFactory.create("multiple", divisor=4)
    assert isinstance(operation, MultipleOperation)


def test_create_unknown_operation_raises() -> None:
    with pytest.raises(OperationNotFoundError):
        OperationFactory.create("unknown")


def test_available_operations_contains_all_builtin() -> None:
    available = OperationFactory.available_operations()
    for expected in ("prime", "even", "odd", "multiple", "perfect", "fibonacci"):
        assert expected in available
