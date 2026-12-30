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

---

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

---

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

---

## Day 4 — Type Hints, Pydantic and Data Contracts

**Date:** December 24, 2026  
**Status:** Completed

### Learning completed

- Understood Python type hints for function parameters and return values.
- Learned Python collection type annotations:
  - `list[str]`
  - `tuple[str, float]`
  - `dict[str, float]`
  - `set[str]`
- Understood generics and reusable type definitions using `TypeVar`.
- Learned the difference between static type hints and runtime validation.
- Understood Pydantic and the purpose of `BaseModel`.
- Learned Pydantic field validation using `Field`.
- Understood normal validation versus strict validation.
- Learned Pydantic type coercion and its behaviour with numeric strings, integers and booleans.
- Understood nested Pydantic models and collection-level constraints.
- Learned how data contracts protect application boundaries from invalid input.

### Dependency setup

1. Added Pydantic as a runtime project dependency in `pyproject.toml`.
2. Installed the project in editable mode using:

   `python -m pip install -e .`

3. Verified Pydantic installation:
   - Pydantic version: 2.14.4
   - Import verification: Successful

### Implementation completed

1. Created `backend/src/aredvi/schemas.py`.
2. Implemented the `StockInput` Pydantic model:
   - Defines the required `symbol` field as a string.
   - Defines the `price` field as a float.
   - Enforces a non-negative price using `Field(ge=0, strict=True)`.
   - Rejects boolean and string prices under strict validation.
   - Accepts integer prices and converts them to floats.
3. Implemented the `StockBatch` Pydantic model:
   - Contains a collection of `StockInput` objects using `list[StockInput]`.
   - Enforces a minimum collection size of one using `Field(min_length=1)`.
   - Validates individual stock records through the nested `StockInput` model.
4. Created `tests/unit/test_stock_schemas.py`.
5. Created `tests/unit/test_stock_batch.py`.

### TDD exercises

Implemented and tested Pydantic data contracts using RED → GREEN → REFACTOR.

**StockInput tests:**

- Valid stock data is accepted.
- Negative prices are rejected.
- Missing symbols are rejected.
- Invalid numeric strings are rejected.
- Boolean prices are rejected.
- Integer prices are accepted and converted to floats.

Result: **6 tests passed.**

**StockBatch tests:**

- Multiple valid stock records are accepted.
- A batch containing a negative stock price is rejected.
- An empty stock collection is rejected.

Result: **3 tests passed.**

### Verification results

- Python: 3.13.1
- Pytest: 9.1.1
- Pydantic: 2.14.4
- Editable project installation: Successful
- Focused StockInput tests: 6 passed
- Focused StockBatch tests: 3 passed
- Full project test suite: **15 passed in 0.26s**
- Final formatting refactor: Successful
- Regression verification after refactoring: Successful

### Key learning

Established the distinction between Python type annotations and runtime data validation. Applied Pydantic to create reusable, validated data contracts and nested collections. Practised field-level and collection-level constraints using `Field`, and verified validation behaviour through automated tests.

### Outstanding issues

No issues identified within the verified Day 4 implementation scope.

---

## Day 5 — Exception Handling, Context Managers, Configuration and Logging

**Date:** December 28, 2026  
**Status:** Completed

### Learning completed

- Understood Python exception handling using `try`, `except`, `else`, `finally` and `raise`.
- Learned exception propagation and how exceptions move through the call stack.
- Understood why specific exceptions are preferable to generic exception handling.
- Distinguished domain errors from external dependency failures.
- Learned how to create custom exception classes by inheriting from `Exception`.
- Understood the context manager protocol through `__enter__()` and `__exit__()`.
- Learned how context managers perform cleanup during normal and exceptional execution.
- Understood exception suppression behaviour in `__exit__()`.
- Learned environment variables and how `os.getenv()` reads configuration.
- Practised setting environment variables in Windows Command Prompt.
- Learned configuration defaults and validation using allowed environment values.
- Understood logging levels: DEBUG, INFO, WARNING, ERROR and CRITICAL.
- Learned module-level logging using `logging.getLogger(__name__)`.
- Understood the difference between exceptions, structured errors and log records.
- Learned machine-readable error codes and structured exception attributes.
- Learned pytest fixtures and their default function scope.
- Practised pytest's `monkeypatch`, `caplog` and `capsys` fixtures.

### Implementation completed

1. Created `backend/src/aredvi/exceptions.py`.
2. Implemented the `StockNotFoundError` custom exception:
   - Inherits from Python's `Exception`.
   - Defines the error code `STOCK_NOT_FOUND`.
   - Stores the requested stock symbol.
   - Provides a descriptive exception message.
3. Created `backend/src/aredvi/context_managers.py`.
4. Implemented the illustrative `StockResource` context manager:
   - Implements `__enter__()` and `__exit__()`.
   - Demonstrates resource opening and cleanup.
   - Returns `False` from `__exit__()` so exceptions are not suppressed.
5. Created `backend/src/aredvi/config.py`.
6. Implemented `get_environment()`:
   - Reads `AREDVI_ENV` using `os.getenv()`.
   - Defaults to `development`.
   - Accepts only `development`, `test` and `production`.
   - Logs invalid configuration using a module-level logger.
   - Raises `ValueError` for invalid environment values.
7. Created the following test files:
   - `tests/unit/test_exceptions.py`
   - `tests/unit/test_context_managers.py`
   - `tests/unit/test_config.py`

### TDD exercises

Implemented and tested custom exceptions, context managers and configuration using RED → GREEN.

**Custom exception tests:**

- Verified that `StockNotFoundError` can be raised.
- Verified its descriptive message.
- Verified its structured `code` and `symbol` attributes.

Result: **3 tests passed.**

**Context manager tests:**

- Verified resource opening and closing during normal execution.
- Verified cleanup when an exception occurs inside the context manager.
- Verified that exceptions propagate instead of being suppressed.

Result: **2 tests passed.**

**Configuration and logging tests:**

- Verified the default environment is `development`.
- Verified that a configured environment is returned.
- Verified that invalid environment values raise `ValueError`.
- Verified that invalid configuration is logged at ERROR level.

Result: **4 tests passed.**

### Verification results

- Python: 3.13.1
- Pytest: 9.1.1
- Pydantic: 2.14.4
- Focused exception tests: 3 passed
- Focused context manager tests: 2 passed
- Focused configuration tests: 4 passed
- Full project test suite: **24 passed in 1.01s**

Executed:

`python -m pytest -v`

All 24 tests passed successfully.

### Key learning

Established a foundation for handling application exceptions, managing resource cleanup, validating runtime configuration and recording application events through logging.

Understood the distinction between exceptions, structured errors and log records.

Applied pytest fixtures and built-in testing utilities to isolate environment variables, capture logs and verify output.

### Outstanding issues

No issues identified within the verified Day 5 implementation scope.

The `StockResource` context manager is an educational implementation and is not yet a production database or network resource manager.

### Next session

Day 7 — REST Resource Design, URI Structure, HTTP Method Semantics, Status-Code Selection, API Contracts and Review of the Frozen 41-Operation API Inventory.

---

## Day 6 — HTTP Client/Server Model, Request/Response Lifecycle, Methods, Status Codes, Headers, Cookies, Request/Response Bodies and Content Types

**Date:** December 29, 2026  
**Status:** Completed

### Learning completed

- Understood HTTP as a communication protocol between clients and servers.
- Identified HTTP clients, including browsers, React applications, Postman and other applications.
- Understood that HTTP communication is independent of the programming language or backend framework.
- Learned the HTTP request/response lifecycle:
  - Client creates and sends a request.
  - Server receives and processes the request.
  - Backend executes the required application logic.
  - Server creates and sends an HTTP response.
  - Client processes the response.
- Understood that HTTP is stateless by default and each request is independent.
- Learned the purpose and semantics of HTTP methods: GET, POST, PUT, PATCH and DELETE.
- Learned HTTP status-code classes and common status codes: 200, 201, 204, 400, 401, 403, 404, 409, 422, 500, 502, 503 and 504.
- Understood HTTP headers as request/response metadata.
- Learned the purpose of Accept, Content-Type, Authorization, Cache-Control and User-Agent.
- Learned how browser cookies can carry session information between requests.
- Understood the HttpOnly, Secure and SameSite cookie attributes.
- Learned the difference between request bodies and response bodies.
- Learned common content types, including application/json, text/plain, text/html, image/png and application/pdf.
- Understood the distinction between Accept (the response format the client can accept) and Content-Type (the format of the body being sent).

### Implementation completed

No application code changes were required during Day 6. The session focused on HTTP fundamentals, request/response examples and conceptual exercises before REST API design and FastAPI implementation.

### TDD exercises

No TDD implementation exercise was required during Day 6 because no application code was changed.

### Verification results

- HTTP headers knowledge check: **4/4 correct**
- HTTP request-body exercise: Correctly identified the request body as the location of the stock symbol.
- HTTP content-type and request/response concepts: Covered.
- Final Day 6 assessment: **5/5 correct**
- AREDVI watchlist request/response exercise:
  - HTTP method: POST
  - Request body: JSON containing the stock symbol
  - Content-Type: application/json
  - Successful creation status: 201 Created
  - Response body: JSON confirmation

No automated test run was required because no application code changed.

### Key learning

Established the HTTP communication foundation needed before designing REST resources and implementing FastAPI endpoints. Understood how clients and servers exchange requests and responses, how methods and status codes express operation semantics and outcomes, and how headers, cookies and bodies carry metadata, session information and data.

### Outstanding issues

No issues identified within the verified Day 6 learning scope.

---

## Day 7 — REST Resource Design, URI Structure, HTTP Method Semantics, Status Codes and API Contracts

**Date:** December 30, 2026  
**Status:** Completed

### Learning completed

- Understood REST resource-oriented API design.
- Learned how URIs identify resources and HTTP methods express operations on those resources.
- Understood collection and individual resource endpoints.
- Learned nested resource design and resource relationships.
- Understood why REST endpoints should use resource-oriented nouns rather than action-oriented verbs.
- Learned the difference between path parameters and query parameters.
- Reviewed HTTP method semantics: GET, POST, PUT, PATCH and DELETE.
- Understood safe and idempotent HTTP methods.
- Learned appropriate HTTP status-code selection for successful operations and common errors.
- Understood API request and response contracts.
- Reviewed the responsibilities of authentication and user-profile endpoints.
- Reviewed stock, company and market-data endpoints.
- Reviewed research and evidence endpoints.
- Reviewed AI assistant and conversation endpoints.
- Reviewed watchlist endpoints.
- Reviewed administration and ingestion endpoints.
- Understood the distinction between application liveness and readiness checks.
- Reviewed the approved public API inventory and confirmed its 41-operation scope.

### Implementation completed

1. Created the API documentation directory:
   - `docs/api/`
2. Created `docs/api/API_CONTRACT_INVENTORY.md`.
3. Documented all 41 approved API operations across the 10 API domains.
4. Recorded each operation's HTTP method, URI and purpose.
5. Maintained the approved API scope without introducing additional public operations.

### TDD exercises

No TDD implementation exercise was required during Day 7 because no application code was changed.

The session focused on REST API design, HTTP semantics and documentation of the approved API inventory.

### Verification results

- Number of documented API operations: **41**
- Number of approved API operations in `ROADMAP.md`: **41**
- First operation: `GET /health`
- Last operation: `GET /admin/ingestion/jobs/{job_id}`
- Exact HTTP method and URI comparison against `ROADMAP.md`: **Successful**
- Operation ordering comparison: **Successful**
- First mismatch: None
- Additional public API operations introduced: **None**

No automated application test run was required because no application code changed.

### Key learning

Established the REST API design foundation for AREDVI Phase 2. Understood how resources, URI structures, HTTP methods, status codes and request/response contracts work together to define a consistent API.

Reviewed and documented the approved 41-operation API inventory, maintaining the existing product scope before beginning FastAPI implementation.

### Outstanding issues

No issues identified within the verified Day 7 learning and API inventory scope.

The detailed request and response schemas, validation rules and error contracts will be defined during the subsequent API contract and implementation work.

### Next session

Day 8 — FastAPI application lifecycle, application entry point, router organisation, path parameters, query parameters and request bodies.