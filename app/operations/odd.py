"""Odd number operation."""

from __future__ import annotations

from app.factories.operation_factory import OperationFactory
from app.operations.base import PredicateOperation


@OperationFactory.register("odd")
class OddOperation(PredicateOperation):
    """Selects odd numbers within a range."""

    @property
    def name(self) -> str:
        return "odd"

    def is_valid(self, number: int) -> bool:
        return number % 2 != 0
