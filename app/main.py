"""Composition root / CLI entry point.

This module is the only place where concrete dependencies are wired
together (manual Dependency Injection, without any framework), and
exposes a small command-line interface to run an operation on a range
of numbers.
"""

from __future__ import annotations

import argparse
import sys

import app.operations  # noqa: F401  (side effect: registers all built-in operations)
from app.exceptions.custom_exceptions import ApplicationError
from app.factories.operation_factory import OperationFactory
from app.models.number_range import NumberRange
from app.services.number_processor import NumberProcessor


def build_arg_parser() -> argparse.ArgumentParser:
    """Build and return the CLI argument parser."""
    parser = argparse.ArgumentParser(
        description="Run an operation on a range of numbers."
    )
    parser.add_argument("start", type=int, help="Start of the range (inclusive).")
    parser.add_argument("end", type=int, help="End of the range (inclusive).")
    parser.add_argument(
        "operation",
        type=str,
        help=(
            "Operation to run. Available: "
            f"{', '.join(OperationFactory.available_operations())}"
        ),
    )
    parser.add_argument(
        "--divisor",
        type=int,
        default=None,
        help="Required divisor, only used by the 'multiple' operation.",
    )
    return parser


def main(argv: list[str] | None = None) -> int:
    """Parse arguments, run the requested operation, and print the result.

    Args:
        argv: Optional argument list (mainly useful for testing);
            defaults to ``sys.argv[1:]`` when None.

    Returns:
        Process exit code: 0 on success, 1 on a handled application error.
    """
    parser = build_arg_parser()
    args = parser.parse_args(argv)

    operation_kwargs: dict[str, object] = (
        {"divisor": args.divisor} if args.operation == "multiple" else {}
    )

    try:
        number_range = NumberRange(start=args.start, end=args.end)
        operation = OperationFactory.create(args.operation, **operation_kwargs)
        processor = NumberProcessor(operation)
        result = processor.process(number_range)
    except ApplicationError as error:
        print(f"Error: {error}", file=sys.stderr)
        return 1

    print(result)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
