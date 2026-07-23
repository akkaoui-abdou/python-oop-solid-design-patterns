"""Domain model representing the outcome of a number operation."""

from __future__ import annotations

from dataclasses import dataclass, field


@dataclass(frozen=True, slots=True)
class OperationResult:
    """Immutable result produced by applying an operation on a range.

    Attributes:
        operation_name: Name of the operation that produced this result.
        numbers: Numbers from the range that matched the operation.
    """

    operation_name: str
    numbers: list[int] = field(default_factory=list)

    @property
    def count(self) -> int:
        """Return how many numbers matched the operation."""
        return len(self.numbers)

    def __str__(self) -> str:
        """Return a human friendly representation, used by the CLI."""
        return f"[{self.operation_name}] {self.count} result(s): {self.numbers}"
