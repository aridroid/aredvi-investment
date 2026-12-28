## Latest Session: Day 5 — December 28, 2026

### Completed

- Learned Python exception handling using `try`, `except`, `else`, `finally` and `raise`.
- Understood exception propagation and how exceptions move through the call stack.
- Learned why specific exceptions are preferable to generic exception handling.
- Distinguished domain errors from external dependency failures.
- Implemented a custom `StockNotFoundError` exception.
- Added a structured error code and symbol attribute to the custom exception.
- Learned the context manager protocol using `__enter__()` and `__exit__()`.
- Implemented an illustrative `StockResource` context manager.
- Verified resource cleanup during normal and exceptional execution.
- Learned environment variables and how `os.getenv()` reads configuration.
- Implemented environment configuration with a default value.
- Added validation for allowed environments: `development`, `test` and `production`.
- Learned logging levels and module-level loggers.
- Implemented logging for invalid environment configuration.
- Understood the difference between exceptions, structured errors and log records.
- Learned pytest fixtures and their default function scope.
- Practised pytest's `monkeypatch`, `caplog` and `capsys` fixtures.
- Implemented and tested the new functionality using TDD.
- Full project test suite verified: **24 passed**.

### Current project structure

```text
aredvi-investment/
├── backend/
│   └── src/
│       └── aredvi/
│           ├── __init__.py
│           ├── symbols.py
│           ├── stocks.py
│           ├── schemas.py
│           ├── exceptions.py
│           ├── context_managers.py
│           └── config.py
├── tests/
│   ├── unit/
│   │   ├── test_symbols.py
│   │   ├── test_stocks.py
│   │   ├── test_stock_schemas.py
│   │   ├── test_stock_batch.py
│   │   ├── test_exceptions.py
│   │   ├── test_context_managers.py
│   │   └── test_config.py
│   └── integration/
├── pyproject.toml
├── requirements-dev.txt
└── .gitignore
```

### Environment

- Windows 11
- Python 3.13.1
- Virtual environment: `.venv`
- Pytest: 9.1.1
- Pydantic: 2.14.4

### Current test status

```text
24 passed in 1.01s
```

### Important implementation

`aredvi.exceptions.StockNotFoundError`

A custom exception representing a stock that cannot be found.

- Inherits from Python's `Exception`.
- Defines the error code `STOCK_NOT_FOUND`.
- Stores the requested stock symbol.
- Provides a descriptive exception message.

`aredvi.context_managers.StockResource`

An illustrative context manager demonstrating resource management.

- Implements `__enter__()` and `__exit__()`.
- Demonstrates resource opening and cleanup.
- Returns `False` from `__exit__()` so exceptions are not suppressed.
- Used as a learning exercise, not a production database or network resource manager.

`aredvi.config.get_environment()`

A configuration function that reads the application environment.

- Reads `AREDVI_ENV` using `os.getenv()`.
- Defaults to `development`.
- Accepts only `development`, `test` and `production`.
- Logs invalid environment configuration.
- Raises `ValueError` for invalid environment values.

### TDD verification

Implemented and verified:

**StockNotFoundError:**

- Custom exception can be raised.
- Exception message is verified.
- Structured error code is verified.
- Stock symbol attribute is verified.

**StockResource:**

- Resource opens and closes during normal execution.
- Resource cleanup occurs when an exception is raised.
- Exceptions propagate instead of being suppressed.

**Configuration and logging:**

- Default environment is `development`.
- Configured environment is returned correctly.
- Invalid environment values are rejected.
- Invalid configuration is logged at ERROR level.

**Final full project test suite: 24 passed in 1.01s.**

### Dependency setup

- Pydantic remains configured as a runtime dependency in `pyproject.toml`.
- Project remains installed in editable mode.
- Verified Python, pytest and Pydantic environment.

### Git status

- Current branch: `master`.
- Local branch is up to date with `origin/master`.
- Latest commit: `d2fa88b Complete Day 4 Pydantic validation and data contracts`.
- Day 5 implementation and tests verified locally.
- Six Day 5 implementation and test files are currently untracked.
- Day 5 commit and remote push: Pending.
- Documentation updates must be reviewed and staged together with the Day 5 implementation and tests.

### Next session

Start Day 6 — HTTP Client/Server Model, HTTP Request/Response Lifecycle, Methods, Status Codes, Headers, Cookies, Request/Response Bodies and Content Types using the approved `EXECUTION_PLAN.md`.

Do not repeat Day 1–5 topics unnecessarily. Build on the existing Python, Pydantic, exception handling, configuration and testing foundations.

### Development rules

- Follow the 100-session execution plan.
- Use TDD for implementation.
- Explain architecture, responsibilities, inputs, outputs, state, contracts and failure behaviour.
- Verify changes through automated tests.
- Update `BUILD_LOG.md` and `HANDOFF.md` after each session.
- Maintain the approved architecture and API scope.
- Distinguish implemented, tested, committed, pushed and deployed work.
- Do not mark a session complete until its deliverables are verified.