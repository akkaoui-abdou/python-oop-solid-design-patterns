"""Operations package.

Importing this package triggers the import of every built-in operation
module below. Each module registers its operation class into
``OperationFactory`` via the ``@OperationFactory.register`` decorator as
a side effect of being imported.

Adding a brand new operation only requires:
    1. Creating a new module in this package implementing ``NumberOperation``
       (or ``PredicateOperation``) and decorating it with
       ``@OperationFactory.register("your_name")``.
    2. Adding one import line below.

No other existing file needs to change (Open/Closed Principle).
"""

from app.operations import (  # noqa: F401
    even,
    fibonacci,
    multiple,
    odd,
    perfect,
    prime,
)
