"""Prime number operation."""

from __future__ import annotations

from app.factories.operation_factory import OperationFactory
from app.operations.base import PredicateOperation


@OperationFactory.register("prime")
class PrimeOperation(PredicateOperation):
    """Selects prime numbers within a range."""

    @property
    def name(self) -> str:
        return "prime"

    def is_valid(self, number: int) -> bool:
        """Return True if ``number`` is prime, using trial division by odds."""
        if number < 2:
            return False
        if number in (2, 3):
            return True
        if number % 2 == 0:
            return False
        divisor = 3
        while divisor * divisor <= number:
            if number % divisor == 0:
                return False
            divisor += 2
        return True
