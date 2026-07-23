"""Even number operation."""

from __future__ import annotations

from app.factories.operation_factory import OperationFactory
from app.operations.base import PredicateOperation


@OperationFactory.register("even")
class EvenOperation(PredicateOperation):
    """Selects even numbers within a range."""

    @property
    def name(self) -> str:
        return "even"

    def is_valid(self, number: int) -> bool:
        return number % 2 == 0
