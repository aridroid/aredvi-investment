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

### Next session

Day 3 — Object-Oriented Programming and Design Fundamentals.