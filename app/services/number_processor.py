"""Application service orchestrating operation execution."""

from __future__ import annotations

from app.models.number_range import NumberRange
from app.models.operation_result import OperationResult
from app.operations.base import NumberOperation


class NumberProcessor:
    """Executes a ``NumberOperation`` strategy against a ``NumberRange``.

    The operation is injected through the constructor (Dependency
    Injection / Dependency Inversion Principle): ``NumberProcessor``
    depends only on the ``NumberOperation`` abstraction, never on a
    concrete operation class. This keeps it trivially unit-testable
    (see ``tests/test_processor.py``) and open to any future operation
    without modification.
    """

    def __init__(self, operation: NumberOperation) -> None:
        """Initialize the processor with the strategy to execute.

        Args:
            operation: The concrete operation to run on a range.
        """
        self._operation = operation

    def process(self, number_range: NumberRange) -> OperationResult:
        """Run the injected operation on ``number_range``.

        Args:
            number_range: The range to process.

        Returns:
            An ``OperationResult`` wrapping the matched numbers.
        """
        numbers = self._operation.execute(number_range)
        return OperationResult(operation_name=self._operation.name, numbers=numbers)
