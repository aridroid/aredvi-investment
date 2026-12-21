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

### Next session

Day 2 — Continue backend foundation according to `EXECUTION_PLAN.md`.