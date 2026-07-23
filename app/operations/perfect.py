"""Perfect number operation."""

from __future__ import annotations

from app.factories.operation_factory import OperationFactory
from app.operations.base import PredicateOperation


@OperationFactory.register("perfect")
class PerfectNumberOperation(PredicateOperation):
    """Selects perfect numbers (sum of proper divisors equals the number)."""

    @property
    def name(self) -> str:
        return "perfect"

    def is_valid(self, number: int) -> bool:
        """Return True if ``number`` equals the sum of its proper divisors."""
        if number < 2:
            return False
        divisors_sum = 1
        divisor = 2
        while divisor * divisor <= number:
            if number % divisor == 0:
                divisors_sum += divisor
                complement = number // divisor
                if complement != divisor:
                    divisors_sum += complement
            divisor += 1
        return divisors_sum == number
