"""Custom exception hierarchy for the application.

Using a dedicated hierarchy (instead of raising bare ``ValueError`` or
``KeyError`` everywhere) lets callers catch application-specific errors
precisely, and keeps error semantics explicit and self-documented.
"""

from __future__ import annotations


class ApplicationError(Exception):
    """Base class for every exception raised by this application."""


class InvalidRangeError(ApplicationError):
    """Raised when a ``NumberRange`` is built with ``start`` > ``end``."""


class OperationNotFoundError(ApplicationError):
    """Raised when the factory is asked for an unregistered operation name."""


class InvalidOperationParameterError(ApplicationError):
    """Raised when an operation receives an invalid constructor parameter.

    Example: a ``MultipleOperation`` built with a divisor equal to zero.
    """
