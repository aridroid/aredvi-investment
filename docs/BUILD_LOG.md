## Day 1 — Project Foundation and TDD Setup

**Date:** December 21, 2026  
**Status:** Completed

### Objectives

- Configure Python project packaging.
- Establish the backend source layout.
- Configure pytest.
- Install the project in editable mode.
- Complete the first Test-Driven Development exercise.

### Implementation completed

1. Created the backend source package:
   - `backend/src/aredvi/__init__.py`
2. Created test directories:
   - `tests/unit/`
   - `tests/integration/`
3. Configured `pyproject.toml`:
   - Setuptools build backend.
   - Project metadata.
   - Package discovery.
   - Pytest configuration.
4. Installed the project using `python -m pip install -e .`.
5. Verified that Python imports the package from `backend/src/aredvi/`.
6. Created `backend/src/aredvi/symbols.py`.
7. Implemented `normalize_symbol()` to trim whitespace and convert stock symbols to uppercase.
8. Created `tests/unit/test_symbols.py`.

### TDD exercise

Implemented stock symbol normalization using RED → GREEN → REFACTOR.

- RED: Confirmed that tests failed because `aredvi.symbols` did not exist.
- GREEN: Implemented `normalize_symbol()` and made all three tests pass.
- REFACTOR: Added a function docstring without changing behaviour.

### Verification results

- Python: 3.13.1
- Pytest: 9.1.1
- Editable installation: Successful
- Package import verification: Successful
- Pytest discovery: Successful
- Final test suite: **3 passed**

### Key learning

Established the Python package structure, editable installation workflow, pytest discovery configuration, and practical RED → GREEN → REFACTOR development cycle.

### Outstanding issues

None identified during Day 1 verification.



## Day 2 — Python Modules, Packages and Imports

**Date:** December 22, 2026
**Status:** Completed

### Learning completed

- Understood Python modules and packages.
- Understood the purpose of `__init__.py`.
- Learned absolute and relative imports.
- Understood `sys.path` and Python import resolution.
- Practised relative import navigation using `.` and `..`.
- Understood circular dependencies and why they should be avoided.
- Learned the importance of one-directional dependencies between application layers.

### Practical verification

Verified package and module imports using:

`python -c "from aredvi.symbols import normalize_symbol; print(normalize_symbol(' msft '))"`

Expected and actual output: `MSFT`

### Test verification

Executed:

`python -m pytest -v`

Result: **3 passed in 0.10s**

No application code changes were required during this session.

### Key learning

Python packages organize modules. Absolute imports use the full package path, while relative imports navigate from the current package. Clear package boundaries and one-directional dependencies help prevent circular dependencies and improve maintainability.

## Day 3 — Object-Oriented Programming and Design Fundamentals

**Date:** December 23, 2026  
**Status:** Completed

### Learning completed

- Understood classes and objects.
- Learned encapsulation and business-rule validation.
- Understood composition and the HAS-A relationship.
- Compared inheritance and composition.
- Learned Python Protocol and structural typing.
- Understood dependency inversion.
- Learned dependency injection through constructor parameters.
- Understood the importance of depending on abstractions rather than concrete implementations.

### Implementation completed

1. Created `backend/src/aredvi/stocks.py`.
2. Implemented the `Stock` class:
   - Stores stock symbol and price.
   - Rejects negative prices using `ValueError`.
3. Implemented the `PriceProvider` Protocol:
   - Defines the `get_price(symbol: str) -> float` contract.
4. Implemented the `StockPriceService` class:
   - Receives a provider through constructor dependency injection.
   - Retrieves stock prices through the provider.
   - Creates and returns a `Stock` object.
5. Created `tests/unit/test_stocks.py`.
6. Implemented `FakePriceProvider` for testing provider interaction without an external API.

### TDD exercise

Implemented stock object validation and provider-based price retrieval using RED → GREEN.

- RED: Confirmed that negative stock prices were not rejected.
- GREEN: Added validation to the `Stock` class and verified that negative prices raise `ValueError`.
- Added a test to verify that valid stock prices are accepted.
- RED: Confirmed that `StockPriceService` did not have the `get_stock()` method.
- GREEN: Implemented `get_stock()` to retrieve the price through the injected provider and create a `Stock` object.
- Added verification that the requested stock symbol is correctly passed to the provider.
- Verified that all Day 3 tests pass.

### Verification results

- Python: 3.13.1
- Pytest: 9.1.1
- Focused Day 3 tests: 3 passed
- Full project test suite: 6 passed
- Negative-price validation: Successful
- Provider interaction verification: Successful

### Key learning

Applied OOP through a small stock-price service. `Stock` encapsulates business validation, `StockPriceService` demonstrates composition and constructor dependency injection, and `PriceProvider` provides an abstraction that allows different provider implementations.

### Outstanding issues

No issues identified within the verified Day 3 scope.

### Next session

Day 4 — Type Hints, Collections and Generics Fundamentals, Pydantic Models, Validation and Data Contracts.
