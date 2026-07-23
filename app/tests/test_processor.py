"""Unit tests for NumberProcessor, demonstrating Dependency Injection."""

from __future__ import annotations

from app.models.number_range import NumberRange
from app.operations.base import NumberOperation
from app.services.number_processor import NumberProcessor


class _FakeOperation(NumberOperation):
    """Test double proving NumberProcessor is decoupled from concretes."""

    @property
    def name(self) -> str:
        return "fake"

    def execute(self, number_range: NumberRange) -> list[int]:
        return [number_range.start, number_range.end]


def test_processor_delegates_to_injected_operation() -> None:
    processor = NumberProcessor(_FakeOperation())
    result = processor.process(NumberRange(1, 10))
    assert result.operation_name == "fake"
    assert result.numbers == [1, 10]
    assert result.count == 2
