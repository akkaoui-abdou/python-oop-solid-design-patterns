"""Factory responsible for instantiating number operations by name.

A registry-based Factory Method is used instead of a large ``if/elif``
chain. New operations register themselves via the
``@OperationFactory.register`` class decorator, so extending the
application with a new operation only requires adding a new module -
this file never needs to change (Open/Closed Principle).
"""

from __future__ import annotations

from typing import Callable

from app.exceptions.custom_exceptions import OperationNotFoundError
from app.operations.base import NumberOperation

_OperationBuilder = Callable[..., NumberOperation]


class OperationFactory:
    """Registry-based factory for ``NumberOperation`` instances.

    The registry is a class-level dictionary populated by the
    ``register`` decorator at import time, avoiding any global mutable
    variable at module scope.
    """

    _registry: dict[str, _OperationBuilder] = {}

    @classmethod
    def register(cls, name: str) -> Callable[[_OperationBuilder], _OperationBuilder]:
        """Return a class decorator that registers an operation under ``name``.

        Args:
            name: Public identifier used later to request the operation.

        Example:
            >>> @OperationFactory.register("even")
            ... class EvenOperation(PredicateOperation):
            ...     ...
        """

        def decorator(operation_cls: _OperationBuilder) -> _OperationBuilder:
            cls._registry[name] = operation_cls
            return operation_cls

        return decorator

    @classmethod
    def create(cls, name: str, **kwargs: object) -> NumberOperation:
        """Instantiate the operation registered under ``name``.

        Args:
            name: Identifier of the operation to create.
            **kwargs: Constructor arguments forwarded to the operation
                (e.g. ``divisor`` for the "multiple" operation).

        Returns:
            A ready-to-use ``NumberOperation`` instance.

        Raises:
            OperationNotFoundError: If no operation is registered under
                ``name``.
        """
        try:
            operation_cls = cls._registry[name]
        except KeyError as exc:
            available = ", ".join(sorted(cls._registry)) or "none"
            raise OperationNotFoundError(
                f"Unknown operation '{name}'. Available operations: {available}."
            ) from exc
        return operation_cls(**kwargs)

    @classmethod
    def available_operations(cls) -> list[str]:
        """Return the sorted list of currently registered operation names."""
        return sorted(cls._registry)
