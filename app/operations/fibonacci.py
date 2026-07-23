"""Fibonacci number operation."""

from __future__ import annotations

import math

from app.factories.operation_factory import OperationFactory
from app.operations.base import PredicateOperation


@OperationFactory.register("fibonacci")
class FibonacciOperation(PredicateOperation):
    """Selects numbers that belong to the Fibonacci sequence.

    A non-negative integer ``n`` is a Fibonacci number if and only if
    ``5*n^2 + 4`` or ``5*n^2 - 4`` is a perfect square. This closed-form
    check avoids generating the whole sequence up-front and keeps the
    implementation consistent with the predicate-based Template Method
    used by the other operations.
    """

    @property
    def name(self) -> str:
        return "fibonacci"

    def is_valid(self, number: int) -> bool:
        if number < 0:
            return False
        return self._is_perfect_square(5 * number * number + 4) or (
            self._is_perfect_square(5 * number * number - 4)
        )

    @staticmethod
    def _is_perfect_square(value: int) -> bool:
        """Return True if ``value`` is a perfect square."""
        if value < 0:
            return False
        root = math.isqrt(value)
        return root * root == value
