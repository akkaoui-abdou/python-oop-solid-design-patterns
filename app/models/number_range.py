"""Domain model representing an inclusive range of integers."""

from __future__ import annotations

from dataclasses import dataclass

from app.exceptions.custom_exceptions import InvalidRangeError


@dataclass(frozen=True, slots=True)
class NumberRange:
    """An immutable, self-validating inclusive range of integers.

    Being frozen and slotted, instances are hashable, memory-efficient and
    cannot be mutated after creation, which makes them safe to share across
    operations without defensive copying.

    Attributes:
        start: Lower bound of the range (inclusive).
        end: Upper bound of the range (inclusive).
    """

    start: int
    end: int

    def __post_init__(self) -> None:
        """Validate range consistency right after construction.

        Raises:
            InvalidRangeError: If ``start`` is greater than ``end``.
        """
        if self.start > self.end:
            raise InvalidRangeError(
                f"Invalid range: start ({self.start}) must be <= end ({self.end})."
            )

    def __len__(self) -> int:
        """Return the number of integers contained in the range."""
        return self.end - self.start + 1
