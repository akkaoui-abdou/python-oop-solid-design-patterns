"""Base abstractions for number operations.

This module defines:

* ``NumberOperation``: the Strategy interface every operation must
  implement. It lets ``NumberProcessor`` treat all operations
  uniformly and remain closed for modification when new operations
  are added (Open/Closed Principle).
* ``PredicateOperation``: a Template Method base class that factorizes
  the algorithm shared by most concrete operations ("iterate the range
  and keep numbers matching a condition"), so each subclass only has to
  provide the varying part (``is_valid``), eliminating duplication (DRY).
"""

from __future__ import annotations

from abc import ABC, abstractmethod

from app.models.number_range import NumberRange


class NumberOperation(ABC):
    """Strategy interface for any operation applied on a range of numbers.

    Concrete strategies (``PrimeOperation``, ``EvenOperation``, ...) are
    interchangeable at runtime, allowing ``NumberProcessor`` to remain
    completely decoupled from concrete algorithms.
    """

    @property
    @abstractmethod
    def name(self) -> str:
        """Return the unique, human-readable identifier of the operation."""
        raise NotImplementedError

    @abstractmethod
    def execute(self, number_range: NumberRange) -> list[int]:
        """Apply the operation to ``number_range`` and return matches.

        Args:
            number_range: The inclusive range of numbers to process.

        Returns:
            The numbers from the range that satisfy the operation, in
            ascending order.
        """
        raise NotImplementedError


class PredicateOperation(NumberOperation, ABC):
    """Template Method base class for predicate-based operations.

    Most operations (prime, even, odd, perfect, multiple, fibonacci) share
    the exact same algorithm: iterate over the range and keep the numbers
    that satisfy a condition. This class implements that algorithm once
    (``execute``) and delegates the varying step (``is_valid``) to
    subclasses.
    """

    def execute(self, number_range: NumberRange) -> list[int]:
        """Iterate the range and keep numbers accepted by ``is_valid``.

        This is the invariant part of the Template Method: subclasses
        never need to re-implement the iteration logic.
        """
        return [
            number
            for number in range(number_range.start, number_range.end + 1)
            if self.is_valid(number)
        ]

    @abstractmethod
    def is_valid(self, number: int) -> bool:
        """Return True if ``number`` satisfies this operation's condition.

        This is the "hook" step of the Template Method, implemented by
        each concrete operation.
        """
        raise NotImplementedError
