"""Multiple-of-a-given-number operation."""

from __future__ import annotations

from app.exceptions.custom_exceptions import InvalidOperationParameterError
from app.factories.operation_factory import OperationFactory
from app.operations.base import PredicateOperation


@OperationFactory.register("multiple")
class MultipleOperation(PredicateOperation):
    """Selects multiples of a given divisor within a range.

    Unlike stateless operations (even, odd, prime...), this operation
    requires a parameter, which is provided through the constructor and
    forwarded by the factory via ``**kwargs``.
    """

    def __init__(self, divisor: int) -> None:
        """Initialize the operation with the divisor to check against.

        Args:
            divisor: The number whose multiples must be selected.

        Raises:
            InvalidOperationParameterError: If ``divisor`` is zero.
        """
        if divisor == 0:
            raise InvalidOperationParameterError("divisor must not be zero.")
        self._divisor = divisor

    @property
    def name(self) -> str:
        return "multiple"

    def is_valid(self, number: int) -> bool:
        return number % self._divisor == 0
