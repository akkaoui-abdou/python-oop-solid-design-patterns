# Number Operations

Application extensible pour effectuer des opérations sur une plage de nombres
(nombres premiers, pairs, impairs, multiples, parfaits, Fibonacci...), conçue
en Clean Architecture / POO / SOLID.

## Structure

```
app/
├── models/                 # Value objects (dataclasses) : NumberRange, OperationResult
├── exceptions/              # Hiérarchie d'exceptions applicatives
├── operations/               # Strategy + Template Method : une classe par opération
│   ├── base.py               # NumberOperation (interface) / PredicateOperation (template method)
│   ├── prime.py / even.py / odd.py / perfect.py / multiple.py / fibonacci.py
│   └── __init__.py           # Point d'agrégation des imports (déclenche l'auto-enregistrement)
├── factories/
│   └── operation_factory.py  # Factory Method basée sur un registre (pas de if/elif)
├── services/
│   └── number_processor.py   # Service applicatif, dépendance injectée (DIP)
├── main.py                   # Composition root + CLI (argparse)
└── tests/                    # Tests unitaires pytest (16 tests)
```

## Design Patterns utilisés (et pourquoi)

| Pattern | Où | Justification |
|---|---|---|
| **Strategy** | `operations/base.py` (`NumberOperation`) | Chaque opération (prime, even, ...) est interchangeable. `NumberProcessor` ne connaît que l'abstraction, jamais les classes concrètes. Ajouter une opération n'impacte aucun code existant (OCP). |
| **Template Method** | `PredicateOperation.execute()` | 5 des 6 opérations partagent le même algorithme (« filtrer la plage selon une condition »). Ce code est écrit une seule fois ; seule la condition (`is_valid`) varie par sous-classe → élimine la duplication (DRY). |
| **Factory Method (registre auto-enregistré)** | `factories/operation_factory.py` | Évite tout `if/elif` géant. Chaque opération s'enregistre elle-même via le décorateur `@OperationFactory.register("nom")`. Ajouter une opération = ajouter un fichier + une ligne d'import, jamais toucher la factory (OCP strict). |
| **Dependency Injection** | `NumberProcessor.__init__(operation)` | Le service reçoit sa stratégie plutôt que de l'instancier lui-même → dépend de l'abstraction `NumberOperation` (DIP), facilement testable avec un double de test (`_FakeOperation`). |

**Command** a été volontairement écarté : il n'apporterait pas de valeur ici
(pas de besoin d'undo/redo, de file d'attente de commandes ou d'historique
d'actions) — l'ajouter aurait été une violation du principe KISS.

## Ajouter une nouvelle opération (sans toucher au code existant)

1. Créer `app/operations/mon_operation.py` :

```python
from app.factories.operation_factory import OperationFactory
from app.operations.base import PredicateOperation

@OperationFactory.register("ma_operation")
class MonOperation(PredicateOperation):
    @property
    def name(self) -> str:
        return "ma_operation"

    def is_valid(self, number: int) -> bool:
        return ...  # ma condition
```

2. Ajouter une ligne d'import dans `app/operations/__init__.py`.

C'est tout : la factory, le service et le CLI la reconnaissent automatiquement.

## Utilisation (CLI)

```bash
python -m app.main 1 30 prime
python -m app.main 1 20 multiple --divisor 4
```

## Tests

```bash
python -m pytest app/tests -v
```

## Principes SOLID appliqués

- **S**ingle Responsibility : chaque classe a une seule raison de changer
  (une opération = un algorithme ; le processor = orchestrer ; la factory =
  instancier).
- **O**pen/Closed : nouvelles opérations sans modifier factory/service/main.
- **L**iskov Substitution : toute `NumberOperation` est substituable partout
  où l'interface est attendue.
- **I**nterface Segregation : `NumberOperation` expose seulement `name` et
  `execute`, rien de superflu.
- **D**ependency Inversion : `NumberProcessor` dépend de l'abstraction
  `NumberOperation`, jamais d'une implémentation concrète.
