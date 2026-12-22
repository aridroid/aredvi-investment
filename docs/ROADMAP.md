# AREDVI — Agentic AI Engineering & Forward Deployed Engineer Learning Roadmap

## Master learning and engineering plan | January 1 – May 31, 2027

**Project:** AREDVI Picks  
**Duration:** 5 months | 20 weeks  
**Primary career objectives:** Agentic AI Engineer, AI Backend Engineer and Forward Deployed Engineer (FDE).

**Primary outcome:** Build a real, production-style AI research application while developing the practical skills required to design, implement, integrate, test, deploy and operate AI-enabled systems.

---

# 1. Programme objectives and fixed constraints

This programme has two connected objectives.

## Objective A — Develop practical engineering capability

Develop the ability to:

- Design and build production-oriented Python backends.
- Design relational databases and explain database architecture.
- Build and integrate REST APIs.
- Implement secure authentication and authorization.
- Integrate external data providers and enterprise APIs.
- Build LLM-powered applications and agentic workflows.
- Orchestrate agents using LangChain and LangGraph.
- Implement RAG, tool calling, memory and evaluation.
- Build reliable background processing systems.
- Deploy and operate containerized applications on AWS.
- Diagnose application, database, networking and infrastructure failures.
- Work with customers to understand problems and deliver integrated solutions.

## Objective B — Build AREDVI as a serious engineering demonstration

AREDVI Picks will be a small, evidence-first US stock research application.

It is primarily a practical engineering and portfolio project. The purpose is to demonstrate professional engineering capability in interviews, client discussions and technical architecture reviews.

**AREDVI is not being developed with the intention of selling the application or selling market data.**

The project must nevertheless use real external integrations, real persistence, security, testing, observability and deployment practices. It must not become a toy application consisting only of mocked responses.

## Non-negotiable project constraints
1. The main programme runs from January through May 2027. Initial preparation started December 21, 2026. Do not extend the deadline.
2. The public REST API inventory has a maximum of **41 operations**. Do not add endpoints or expand the API scope.
3. The project focuses on approximately 10–20 US stocks.
4. Do not purchase a paid market-data API subscription for this learning project.
5. Use PostgreSQL as the durable source of truth.
6. Learn database design and ER diagrams before implementing the physical schema.
7. Use FastAPI for the backend.
8. Use LangChain and LangGraph for the AI engineering stage.
9. Use React for the frontend, but spend limited time learning frontend development.
10. Use AI to help generate frontend components; personally understand, review, integrate and debug the generated code.
11. Build and verify the complete application locally before deploying it to AWS.
12. May is a dedicated DevOps and AWS engineering month.
13. Phase 1 custom runtime must never become a dependency of Phase 2.
14. TDD, unit testing and integration testing are mandatory throughout the entire programme.
15. Do not add features, endpoints, frameworks or infrastructure merely to make the project look more complicated.

If time becomes tight, simplify optional implementation details or defer advanced topics. Do not expand the API inventory or extend the five-month deadline.

---

# 2. Phase 1 and Phase 2 independence

## Phase 1 — Custom workflow runtime

Phase 1 is a standalone learning exercise.

It teaches:

- Python engineering.
- Graphs, nodes, edges and state.
- Runtime execution and control flow.
- Conditional routing and state transitions.
- Validation and exception handling.
- Retry policies, backoff and jitter.
- Parallel execution and fan-out/fan-in.
- Timeouts and cancellation.
- Dead Letter Queues.
- Saga and compensation.
- Checkpointing, recovery and interrupts.
- Testing, debugging and architecture documentation.

**Phase 1 is not the foundation of the AREDVI application.**

The Phase 1 runtime must not be imported, extended, wrapped or required by Phase 2 or later.

## Phase 2 — Independent production-oriented application

At the beginning of Phase 2:

1. Create a clean repository.
2. Establish a new application architecture.
3. Use Python, FastAPI, Pydantic, PostgreSQL and SQLAlchemy.
4. Use LangChain and LangGraph for the AI engineering stage.
5. Define independent application contracts and persistence boundaries.
6. Use established libraries rather than rebuilding infrastructure already provided by mature frameworks.
7. Ensure the application can run without the Phase 1 repository.

**Independence acceptance test:** A fresh clone of the Phase 2 repository must be installable, testable and runnable without cloning or installing Phase 1.

---

# 3. Product scope — AREDVI Picks

## Product direction

AREDVI Picks is a small US equities research and intelligence application.

It should help users understand:

- What is happening with a selected company or stock?
- What financial and market evidence is available?
- Which signals are positive, negative or conflicting?
- What evidence supports a research conclusion?
- How recent is the information?
- What uncertainties and data limitations exist?
- How has the research changed over time?

The application should distinguish deterministic calculations from LLM-generated explanations.

The LLM must not invent financial facts or present unsupported conclusions as verified information.

## Supported market and data scope

- US stocks only.
- Approximately 10–20 supported stock symbols.
- Limited initial company coverage.
- Historical market prices and available company information.
- SEC company filings and available XBRL financial information.
- Research snapshots and evidence records.

Examples of supported symbols may include AAPL, MSFT, NVDA, GOOGL, AMZN, AMD and JPM.

## External data sources

### Yahoo Finance through yfinance

Use `yfinance` as a development and learning integration for available market data.

Important limitations:

- `yfinance` is an unofficial library, not an official Yahoo Finance API.
- Yahoo's terms restrict automated collection without permission.
- Do not claim unrestricted or commercially authorised data access.
- Expect throttling, missing data, changed responses and provider failures.
- Treat the integration as an educational adapter with clear limitations.

### SEC EDGAR

Use SEC EDGAR's official public data interfaces for available company filings and XBRL information.

Learn:

- Company identifiers and CIK.
- Filing retrieval.
- XBRL concepts.
- JSON parsing and validation.
- SEC fair-access requirements.
- Appropriate User-Agent identification and request throttling.

No paid market-data subscription is required.

## Data architecture

External data must not be fetched from Yahoo Finance every time a user opens an application screen.

The intended flow is:

1. An ingestion process requests data from an external provider.
2. The provider adapter retrieves the response.
3. The application validates and normalizes it.
4. The application records source and retrieval metadata.
5. Validated data is persisted in PostgreSQL.
6. Application APIs read persisted data.
7. Redis is used for caching only when a clear use case exists.

This gives us practical experience with real provider integration, data freshness, persistence, retries, rate limits and caching.

---

# 4. Frozen REST API inventory — maximum 41 operations

This inventory is a hard scope boundary.

**The maximum is 41 public REST operations. Do not introduce additional public endpoints, endpoint modules or alternative API versions that increase this count.**

Internal Python functions, database queries, provider adapters, LangGraph tools and worker operations are not additional public REST endpoints.

## 4.1 Health and system — 2

1. `GET /health`
2. `GET /ready`

## 4.2 Authentication — 8

3. `POST /auth/register`
4. `POST /auth/login`
5. `POST /auth/refresh`
6. `POST /auth/logout`
7. `POST /auth/logout-all`
8. `POST /auth/forgot-password`
9. `POST /auth/reset-password`
10. `POST /auth/verify-email`

## 4.3 User profile — 2

11. `GET /users/me`
12. `PATCH /users/me`

## 4.4 Stocks and companies — 3

13. `GET /stocks`
14. `GET /stocks/search`
15. `GET /stocks/{symbol}`

## 4.5 Market data — 4

16. `GET /stocks/{symbol}/prices`
17. `GET /stocks/{symbol}/fundamentals`
18. `GET /stocks/{symbol}/filings`
19. `GET /stocks/{symbol}/events`

## 4.6 Research — 5

20. `POST /research`
21. `GET /research`
22. `GET /research/{run_id}`
23. `GET /research/{run_id}/result`
24. `POST /research/{run_id}/cancel`

## 4.7 Evidence — 2

25. `GET /research/{run_id}/evidence`
26. `GET /evidence/{evidence_id}`

## 4.8 AI assistant — 6

27. `POST /assistant/conversations`
28. `GET /assistant/conversations`
29. `GET /assistant/conversations/{id}`
30. `DELETE /assistant/conversations/{id}`
31. `POST /assistant/conversations/{id}/messages`
32. `GET /assistant/conversations/{id}/stream`

The streaming operation uses Server-Sent Events (SSE).

## 4.9 Watchlists — 6

33. `POST /watchlists`
34. `GET /watchlists`
35. `GET /watchlists/{id}`
36. `DELETE /watchlists/{id}`
37. `POST /watchlists/{id}/stocks`
38. `DELETE /watchlists/{id}/stocks/{symbol}`

## 4.10 Admin and ingestion — 3

39. `POST /admin/ingestion/jobs`
40. `GET /admin/ingestion/jobs`
41. `GET /admin/ingestion/jobs/{job_id}`

**Total: exactly 41 operations.**

No additional endpoint is authorised by this roadmap.

## Admin functionality

Admin functionality is included in the project.

The admin experience should support:

- Inspecting ingestion jobs.
- Triggering permitted ingestion operations.
- Viewing job status and failures.
- Inspecting relevant operational information exposed by the existing APIs.
- Restricting administrative actions to authorised administrators.
- Recording sensitive administrative activity.

The admin interface must reuse the application's authentication and authorization controls.

### Admin technology decision

The primary backend remains FastAPI.

Evaluate SQLAdmin or a small React-based admin interface.

Django Admin is useful to understand, but do not introduce Django as a second backend framework merely to obtain an admin interface. That would add another framework and persistence integration without a sufficient learning benefit.

Do not create additional admin REST operations beyond the three already listed.

---

# 5. Architecture and technology decisions

## Initial architecture: modular monolith

Start with a modular monolith.

Introduce a separate worker process when long-running tasks, independent scaling, retries or failure isolation justify it.

```text
                  React Application
                         |
                         v
                  FastAPI Backend
                         |
          +--------------+--------------+
          |              |              |
       Identity       Research         Admin
       & RBAC         Services        Operations
                         |
                +--------+--------+
                |                 |
          Deterministic       LangGraph
           Analysis           Workflows
                |                 |
                +--------+--------+
                         |
                  Data Access Layer
                         |
                +--------+--------+
                |                 |
             PostgreSQL          Redis
                |
        +-------+---------+
        |                 |
   Data Provider       Research
     Adapters           Evidence
        |
   Yahoo Finance
   SEC EDGAR

                  Background Worker
                         |
                  Long-running jobs
```

This is a logical architecture. It does not mean every component must be deployed as a separate service.

## Technology choices

| Area | Technology | Purpose |
|---|---|---|
| Backend language | Python | Main application and AI ecosystem |
| API | FastAPI | REST APIs and OpenAPI |
| Validation | Pydantic | API and structured AI contracts |
| Database | PostgreSQL | Durable source of truth |
| ORM | SQLAlchemy | Database access |
| Migrations | Alembic | Controlled schema evolution |
| Cache | Redis | Caching and short-lived coordination |
| AI integration | LangChain | Model, prompt and tool integration |
| Agent orchestration | LangGraph | Stateful agent/workflow execution |
| Vector retrieval | pgvector | Vector search when justified |
| Frontend | React + TypeScript | User and admin interfaces |
| Testing | pytest, HTTPX | Unit, integration and API testing |
| AI evaluation | Dataset-based evaluation | Measure quality and regressions |
| Observability | Structured logs + OpenTelemetry | Production diagnosis |
| Local environment | Docker + Docker Compose | Reproducible development |
| Cloud | AWS | Deployment and operations |
| Infrastructure as code | Terraform + CloudFormation | Infrastructure provisioning practice |
| CI/CD | GitHub Actions | Automated delivery |

Use direct provider SDKs when they are simpler than framework abstractions.

Every technology must have a clear responsibility and a reason for inclusion.

---

# 6. Database engineering — a major learning objective

Database design is a core learning objective, not simply an implementation task.

The user must learn to design and explain the database rather than relying on AI to generate ORM models.

## Required database design sequence

Before implementing PostgreSQL tables:

1. Understand the business requirements.
2. Identify the entities.
3. Identify entity attributes.
4. Identify relationships.
5. Determine relationship cardinality.
6. Identify primary and foreign keys.
7. Draw the ER diagram.
8. Review constraints and deletion behaviour.
9. Normalize the design.
10. Review indexes and query patterns.
11. Produce the logical schema.
12. Implement the physical PostgreSQL schema.

## Topics to learn

### Data modelling

- Conceptual, logical and physical data models.
- Entities and attributes.
- One-to-one relationships.
- One-to-many relationships.
- Many-to-many relationships.
- Junction tables.
- Primary keys and foreign keys.
- Candidate and composite keys.
- Unique and check constraints.
- Referential integrity.
- Nullable versus non-nullable attributes.
- Deletion and retention behaviour.

### Normalization

- First Normal Form (1NF).
- Second Normal Form (2NF).
- Third Normal Form (3NF).
- Functional dependencies.
- Update, insertion and deletion anomalies.
- Denormalization trade-offs.

### SQL and PostgreSQL

- PostgreSQL architecture fundamentals.
- Tables, schemas and data types.
- Constraints and indexes.
- SELECT, INSERT, UPDATE and DELETE.
- Joins and aggregates.
- GROUP BY and HAVING.
- Subqueries and CTEs.
- Window functions.
- EXPLAIN and EXPLAIN ANALYZE.
- Transactions and ACID.
- Isolation levels.
- MVCC.
- Locks and deadlocks.
- Connection pooling.
- JSONB and full-text search.
- Backup and recovery.

### SQLAlchemy and Alembic

- Engines and sessions.
- ORM models and relationships.
- Repository boundaries.
- Transaction ownership.
- Sync versus async sessions.
- Migration generation and review.
- Safe schema changes.
- Upgrade and downgrade behaviour.

## Initial conceptual entities

These are starting concepts, not a final schema:

- User
- Watchlist
- WatchlistStock
- Company
- StockPrice
- ResearchRun
- ResearchResult
- Evidence
- FinancialStatement
- DataSource
- IngestionJob

The final model must be derived from requirements, relationships and query patterns.

**Required exercise:** Draw the ER diagram yourself, explain each relationship and justify the keys, constraints and cardinality before implementing the database.

---

# 7. Authentication, authorization and admin security

Authentication and authorization are important backend engineering topics.

## Required concepts

- Authentication versus authorization.
- Password hashing using a maintained secure library, such as Argon2id.
- JWT structure and validation.
- Access token and refresh token.
- Short-lived access tokens.
- Refresh-token rotation.
- Refresh-token storage and hashing.
- Token expiration and revocation.
- Logout and logout-all.
- Refresh-token reuse detection.
- Role-Based Access Control (RBAC).
- Resource ownership.
- Tenant isolation.
- Audit logging.
- OAuth 2.0 and OpenID Connect concepts.

## Browser security

Understand:

- HttpOnly cookies.
- Secure cookies.
- SameSite settings.
- CSRF protection.
- Safe session handling.
- Avoiding long-lived refresh-token storage in localStorage.

## Required security tests

- Invalid token signature.
- Expired access token.
- Revoked refresh token.
- Refresh-token reuse.
- Accessing another user's research.
- Accessing another user's watchlist.
- Non-admin attempting an admin operation.
- Unauthorized ingestion requests.
- Cross-user data isolation.

Admin access must be enforced by the backend, not merely hidden in the frontend.

---

# 8. Agentic AI engineering curriculum

March is dedicated to Agentic AI engineering and orchestration.

## LLM engineering

- LLM API lifecycle.
- Tokens and tokenization.
- Context windows.
- Prompt and context engineering.
- Structured output.
- Pydantic validation.
- Tool/function calling.
- Provider abstraction.
- Model routing.
- Streaming.
- Rate limits.
- Retries and provider errors.
- Token and cost management.
- Prompt injection.
- Untrusted input handling.

## LangChain

- Chat model integrations.
- Prompt templates and messages.
- Structured output.
- Pydantic output schemas.
- Tool definitions.
- Tool execution.
- Model configuration.
- Provider abstraction.
- Streaming.
- Middleware and routing where useful.
- Tool errors and execution boundaries.
- Model fallback and bounded agent loops.
- Direct SDK versus LangChain trade-offs.

## LangGraph — core orchestration

- StateGraph.
- Typed state.
- Nodes and edges.
- START and END.
- Conditional edges.
- State updates and reducers.
- Command and Send.
- Cycles and termination.
- Recursion limits.
- Checkpointers.
- Thread IDs.
- Persistence and resume.
- Interrupts.
- Human-in-the-loop.
- Retry and timeout boundaries.
- Subgraphs.
- Parallel execution.
- Fan-out/fan-in.
- Shared state and state isolation.
- Failure propagation and recovery.

## Multi-agent orchestration

- Single-agent versus multi-agent architecture.
- Supervisor pattern.
- Handoff pattern.
- Hierarchical orchestration.
- Agent delegation.
- Tool ownership and permissions.
- Agent state boundaries.
- Parallel agents and result aggregation.
- Agent termination and stopping conditions.
- Failure handling and recovery.
- Avoiding unnecessary agent complexity.

Do not introduce multiple agents merely to make the application look advanced. Use a multi-agent design only when separate responsibilities and orchestration provide a real benefit.

## RAG and knowledge systems

- Document ingestion.
- Parsing and cleaning.
- Metadata extraction.
- Chunking.
- Embeddings.
- Vector dimensions.
- pgvector.
- Similarity search.
- Keyword search.
- Hybrid retrieval.
- Metadata filtering.
- Reranking.
- Query rewriting.
- Context selection.
- Citation and provenance preservation.
- Grounded generation.
- Insufficient-evidence behaviour.
- Retrieval evaluation.

## Memory and state

Distinguish:

- Workflow checkpoint state.
- Conversation history.
- Short-term working memory.
- Long-term memory.
- User preferences.
- RAG knowledge retrieval.

Learn memory extraction, retrieval, update, expiration, deletion and tenant isolation.

These are different mechanisms and must not be treated as interchangeable.

## MCP and A2A

- MCP client and server concepts.
- Tools, resources and prompts.
- Discovery and transports.
- Tool security and authorization.
- One practical MCP integration.
- A2A agent discovery and task delegation concepts.
- Interoperability and trust boundaries.

A2A is conceptual exposure in this programme, not a separate protocol platform to build.

## AI evaluation

- Evaluation datasets.
- Expected answers and expected tool behaviour.
- Structured-output validation.
- Tool selection evaluation.
- Tool-argument evaluation.
- Agent trajectory evaluation.
- RAG retrieval evaluation.
- Citation correctness.
- Unsupported-claim checks.
- LLM-as-judge limitations.
- Human review.
- Prompt and model version tracking.
- Regression testing.
- Cost, latency and quality trade-offs.

Start recording evaluation examples as soon as the first useful agent is built.

---

# 9. Mandatory TDD and testing policy

**TDD, unit testing and integration testing are mandatory from the first implementation task in January until the final AWS deployment in May.**

Testing is not a separate phase and must not be postponed until the application is almost complete.

Every implementation task must include appropriate tests.

## 9.1 Required development cycle — Red, Green, Refactor

For every meaningful coding task, follow this workflow:

### Step 1 — Understand the requirement

- Identify the problem.
- Define expected behaviour.
- Define acceptance criteria.
- Identify valid and invalid inputs.
- Identify expected outputs.
- Identify error and failure scenarios.

### Step 2 — Design before coding

- Understand the component architecture.
- Identify responsibilities and dependencies.
- Define contracts.
- Understand state changes.
- Identify external interactions.
- Consider security and failure behaviour.

### Step 3 — Write the test first (RED)

- Write a focused test for the expected behaviour.
- Include important edge cases.
- Include failure scenarios where relevant.
- Run the test.
- Confirm that it fails for the expected reason.

A test that fails because of an unrelated import or environment problem is not a valid demonstration of the expected RED stage.

### Step 4 — Implement the smallest solution (GREEN)

- Implement only what is required.
- Avoid unnecessary abstractions.
- Run the focused test.
- Confirm it passes.

### Step 5 — Refactor

- Improve readability and maintainability.
- Preserve existing behaviour.
- Keep responsibilities clear.
- Avoid unnecessary complexity.

### Step 6 — Run regression tests

- Run the relevant module tests.
- Run related integration tests.
- Run the broader regression suite when appropriate.
- Verify that existing functionality still works.

### Step 7 — Document and explain

- Update documentation.
- Explain why the implementation exists.
- Explain alternatives and trade-offs.
- Record important decisions.
- Update the build log and handoff.

**The expected coding sequence is: test first → observe failure → implement → pass → refactor → regression test.**

Do not routinely write the implementation first and add tests afterwards.

## 9.2 Unit testing

Unit tests verify small units of behaviour in isolation.

Use pytest and related tools to test:

- Python functions.
- Domain rules.
- Validation logic.
- Application services.
- Data transformations.
- Business calculations.
- Permission checks.
- State reducers.
- Individual LangGraph nodes.
- Retry and error-classification logic.

Unit tests should be:

- Focused.
- Deterministic.
- Fast.
- Independent where practical.
- Clear about expected behaviour.

Use mocks and fakes when isolation is appropriate.

Do not mock everything. Unit tests and integration tests serve different purposes.

## 9.3 Integration testing — high priority

Integration testing receives particular emphasis because production failures frequently occur at component boundaries.

Test the actual interactions between components.

Examples:

**Backend and database**
- FastAPI with PostgreSQL.
- SQLAlchemy sessions and transactions.
- Repository queries.
- Database constraints.
- Alembic migrations.
- Rollback behaviour.
- Concurrent database operations where relevant.

**Caching**
- Redis connection and operations.
- Cache hit and miss.
- TTL expiration.
- Cache invalidation.
- Database and cache consistency.

**External providers**
- Yahoo Finance adapter.
- SEC EDGAR adapter.
- HTTP response parsing.
- Invalid and missing fields.
- Provider timeouts.
- Rate limits.
- Retry behaviour.
- Malformed responses.
- Provider unavailability.

**Authentication and authorization**
- API authentication with database-backed users.
- Access-token and refresh-token lifecycle.
- Token revocation.
- Admin authorization.
- Resource ownership.
- Tenant isolation.

**Background processing**
- API-to-worker communication.
- Durable job creation.
- Worker execution.
- Job status persistence.
- Retry and duplicate delivery.
- Failure handling.
- DLQ behaviour where implemented.

**Agent workflows**
- LangGraph with real test persistence.
- Checkpoint creation and retrieval.
- Interrupt and resume.
- Tool execution.
- Database integration.
- Retrieval integration.
- Workflow failure and recovery.

Use isolated test infrastructure where appropriate, including a test PostgreSQL database and Redis instance.

Do not replace every integration test with mocks. The purpose is to verify that real components communicate correctly.

## 9.4 API and contract testing

Test all 41 public REST operations.

For every applicable operation, verify:

- Correct HTTP method and path.
- Valid request.
- Invalid request.
- Request validation.
- Response schema.
- HTTP status code.
- Authentication requirements.
- Authorization requirements.
- Ownership and tenant boundaries.
- Expected error response.
- Relevant database side effects.

Maintain API contract tests as the implementation evolves.

The 41-operation inventory remains frozen.

## 9.5 Database testing

Test:

- Primary-key constraints.
- Foreign-key constraints.
- Unique constraints.
- Check constraints.
- Required versus nullable values.
- Relationship cardinality.
- Deletion behaviour.
- Transaction commit.
- Transaction rollback.
- Migration upgrade.
- Migration downgrade where supported.
- Query correctness.
- Index behaviour where relevant.
- Data integrity under concurrent access.

Database tests must use an appropriately isolated test database.

Never run destructive test cleanup against a production database.

## 9.6 Agent and AI testing

Test:

- LangGraph state transitions.
- Node inputs and outputs.
- Conditional routing.
- Reducer behaviour.
- Tool selection.
- Tool arguments.
- Tool authorization.
- Agent termination.
- Recursion limits.
- Interrupts.
- Checkpointing.
- Resume.
- Failure recovery.
- Structured output validation.
- Citation correctness.
- Evidence grounding.
- Insufficient-evidence responses.
- Unsupported claims.

Use deterministic test doubles for unit tests and controlled integration tests for actual framework and provider interactions.

AI evaluation is additional to ordinary software testing. A workflow passing unit tests does not prove that its generated answers are factually reliable.

## 9.7 Security testing

Test:

- Invalid credentials.
- Invalid JWT signatures.
- Expired tokens.
- Revoked refresh tokens.
- Refresh-token reuse.
- Unauthorized user access.
- Cross-user resource access.
- Admin privilege boundaries.
- Tenant isolation.
- Malicious input.
- Injection risks.
- Prompt injection.
- Unauthorized tool execution.
- Sensitive data leakage.

## 9.8 End-to-end testing

Verify complete application journeys.

Example:

1. User registers and authenticates.
2. User selects a supported stock.
3. User requests research.
4. Backend validates the request.
5. Research execution is persisted.
6. Worker executes the workflow.
7. External data is retrieved or read from persistence.
8. LangGraph performs the research process.
9. Evidence and result are persisted.
10. User retrieves the result.
11. Frontend displays the result and evidence.
12. Unauthorized users cannot access another user's data.

Also test relevant admin journeys:

- Administrator authenticates.
- Administrator views ingestion jobs.
- Administrator triggers permitted ingestion.
- Job status and failures are visible.
- A normal user cannot perform admin operations.

## 9.9 Load and performance testing

Introduce practical performance testing after the application has a working end-to-end flow.

Learn and practise:

- API throughput.
- Concurrent requests.
- p50, p95 and p99 latency.
- Database query performance.
- Connection pool behaviour.
- Worker concurrency.
- Queue wait time.
- Cache effectiveness.
- LLM latency and cost.
- Resource consumption.
- Bottleneck identification.

Use Locust or k6 where appropriate.

## 9.10 CI testing policy

GitHub Actions must eventually run relevant automated checks, including:

- Formatting.
- Linting.
- Type checks.
- Unit tests.
- Integration tests.
- API and contract tests.
- Migration validation.
- Security and dependency scans.
- Container build checks.
- AI evaluation gates where appropriate.

Deployment must not proceed when mandatory quality gates fail, except through a documented and authorised exception process.

## 9.11 Testing requirements for AI-generated code

AI-generated code follows exactly the same engineering standards as manually written code.

- Do not accept generated code without review.
- Define expected behaviour first.
- Write or review the tests.
- Run the tests.
- Inspect the implementation.
- Run relevant integration tests.
- Run regression tests.
- Understand the final implementation.

AI-generated code is not exempt from TDD, security review or testing.

---

# 10. Five-month execution plan

The programme is divided into five months, with approximately four weeks per month.

## MONTH 1 — JANUARY 2027
## Python backend engineering and FastAPI

**Primary objective:** Establish the independent backend application and learn to design and implement secure REST APIs.

### Week 1 — Python production engineering

Learn:

- Python project structure.
- Packages and modules.
- Imports and dependency boundaries.
- OOP and composition.
- Protocols and dependency inversion.
- Type hints.
- Pydantic models.
- Exceptions and context managers.
- Configuration management.
- Virtual environments and dependency management.
- Logging and structured errors.
- pytest fundamentals.
- Unit testing and test fixtures.

Build:

- Create the independent AREDVI repository.
- Establish the backend project structure.
- Create configuration and environment handling.
- Define initial application boundaries.
- Add tests before implementing meaningful functions.
- Establish the test-running workflow.
- Document the setup.

### Week 2 — HTTP, REST and FastAPI

Learn:

- HTTP request/response lifecycle.
- HTTP methods.
- Status codes.
- Headers and cookies.
- Request and response bodies.
- REST resource design.
- FastAPI routers.
- Dependencies.
- Middleware.
- Pydantic validation.
- Exception handlers.
- OpenAPI documentation.
- API testing with HTTPX.
- API contract testing.

Build:

- FastAPI application.
- Health and readiness operations.
- Initial stock and research API contracts.
- Controlled in-memory mock data.
- API validation and error handling.
- Unit tests for application logic.
- API tests for HTTP behaviour.
- Tests for invalid requests and error responses.

### Week 3 — Backend architecture and application services

Learn:

- Modular monolith architecture.
- API, application, domain and infrastructure boundaries.
- Dependency injection.
- Repository pattern.
- Service responsibilities.
- Sync versus async.
- Async/await and cancellation.
- Background task concepts.
- API contracts and idempotency.

Build:

- Implement the backend application structure.
- Separate business logic from HTTP handlers.
- Implement the initial research flow using controlled mock data.
- Add request IDs and structured logging.
- Write unit tests for services.
- Write integration tests for API-to-application interactions.
- Verify error propagation.

### Week 4 — Authentication, authorization and admin security

Learn:

- Password hashing.
- JWT access and refresh tokens.
- Token expiry and validation.
- Refresh-token rotation.
- Revocation and logout.
- RBAC.
- Resource ownership.
- Admin authorization.
- Tenant isolation.
- Browser session security.
- Security testing.

Build:

- Registration and login.
- Access and refresh token handling.
- Logout and logout-all.
- Protected user operations.
- Admin authorization foundations.
- Unit tests for token and permission logic.
- Integration tests for authentication and protected APIs.
- Tests for unauthorized access and ownership.

### January exit criteria

By the end of January:

- A new independent FastAPI repository exists.
- Backend architecture is documented.
- API contracts are defined.
- Authentication and authorization foundations work.
- Initial API operations use controlled mock data.
- Admin access is protected.
- Unit and API tests pass.
- Relevant integration tests pass.
- The user can explain HTTP, FastAPI, API contracts, authentication and backend architecture.

**January outcome:** A functioning backend foundation with authentication, API contracts, mock-data operations and an established TDD/testing workflow.

---

## MONTH 2 — FEBRUARY 2027
## Database engineering, PostgreSQL and real data integration

**Primary objective:** Learn database design properly and convert the backend into a real data-driven application.

### Week 5 — Database architecture and ER diagrams

Learn:

- Requirements-driven data modelling.
- Conceptual, logical and physical models.
- Entities and attributes.
- Relationships and cardinality.
- Primary and foreign keys.
- Candidate and composite keys.
- One-to-one, one-to-many and many-to-many.
- Junction tables.
- ER diagrams.
- Referential integrity.
- Deletion behaviour.
- 1NF, 2NF and 3NF.

Build:

- Identify the initial AREDVI entities.
- Define entity attributes.
- Draw the first ER diagram.
- Review cardinality and relationship rules.
- Create the logical data model.
- Document important design decisions.
- Write tests for important data integrity rules before implementing the schema.

**Important:** Do not start by asking AI to generate SQLAlchemy models. First derive and explain the ER diagram yourself.

### Week 6 — SQL and PostgreSQL

Learn:

- PostgreSQL architecture fundamentals.
- Tables, schemas and data types.
- Constraints and indexes.
- SELECT, INSERT, UPDATE and DELETE.
- Joins.
- GROUP BY and aggregates.
- Subqueries and CTEs.
- Transactions and ACID.
- Isolation levels.
- MVCC.
- Locks and deadlocks.
- EXPLAIN and query plans.
- Connection pooling.
- Backup and restore fundamentals.

Build:

- Implement the approved relational schema.
- Create tables and constraints.
- Write SQL queries manually.
- Test relationships and referential integrity.
- Examine query plans.
- Add indexes based on actual query patterns.
- Write database integration tests.
- Test transaction commit and rollback behaviour.

### Week 7 — SQLAlchemy, Alembic and external data integration

Learn:

- SQLAlchemy engines and sessions.
- ORM models and relationships.
- Repository and Unit of Work concepts.
- Transaction ownership.
- Alembic migrations.
- HTTP client integration.
- JSON parsing and validation.
- Timeouts, retries and exponential backoff.
- Rate limits and provider errors.

Build:

- Integrate SQLAlchemy with PostgreSQL.
- Create Alembic migrations.
- Implement the Yahoo Finance adapter.
- Retrieve a small set of supported stock data.
- Validate and normalize provider responses.
- Persist data in PostgreSQL.
- Write unit tests for parsing and normalization.
- Write integration tests for provider adapter and database persistence.
- Test timeout, malformed-response and rate-limit scenarios.

### Week 8 — SEC EDGAR, ingestion, Redis and Docker

Learn:

- SEC EDGAR data interfaces.
- Company identifiers and filings.
- XBRL fundamentals.
- Source provenance and data lineage.
- Data freshness.
- Idempotent ingestion.
- Deduplication.
- Batch and incremental ingestion.
- Redis fundamentals.
- Cache-aside.
- TTL and invalidation.
- Docker images and containers.
- Docker Compose.
- Volumes and networks.

Build:

- Integrate SEC EDGAR.
- Persist supported company and filing data.
- Add source and retrieval metadata.
- Implement ingestion safeguards.
- Add Redis only for a defined use case.
- Create Docker Compose for the API, PostgreSQL and Redis.
- Verify a clean local setup.
- Write integration tests for ingestion and persistence.
- Test repeat ingestion and duplicate prevention.
- Test Redis cache behaviour where implemented.

### February exit criteria

- ER diagrams and database documentation exist.
- The user can explain the database relationships and design choices.
- PostgreSQL schema is implemented through migrations.
- SQL queries are understood, not merely generated by an ORM.
- Yahoo Finance and SEC EDGAR integrations work within their limitations.
- Data is validated and persisted.
- API reads come from PostgreSQL.
- Ingestion is repeatable and idempotent.
- Database and provider integration tests pass.
- Docker Compose starts the local backend environment.

**February outcome:** A functioning backend with database architecture, real external data integration, persistent storage and verified integration behaviour.

---

## MONTH 3 — MARCH 2027
## Agentic AI engineering, LangChain and LangGraph

**Primary objective:** Learn and implement agentic AI workflows, tool integration, RAG and multi-agent orchestration.

This month is deliberately dedicated to the AI engineering portion. It should not become a frontend or infrastructure month.

### Week 9 — LLM engineering and LangChain

Learn:

- LLM API lifecycle.
- Tokens and context windows.
- Prompt engineering.
- Context engineering.
- Structured output.
- Pydantic validation.
- Tool/function calling.
- Provider abstraction.
- Streaming.
- Model errors and retries.
- Token and cost management.
- LangChain models, prompts and tools.

Build:

- LLM provider adapter.
- Structured research output.
- A first evidence-grounded research explanation.
- Explicit tool execution boundaries.
- Token and cost tracking.
- A small evaluation dataset.
- Unit tests for prompt preparation, output validation and deterministic logic.
- Integration tests for model-provider interaction using controlled test configurations.

### Week 10 — LangGraph fundamentals

Learn:

- StateGraph.
- State schemas.
- Nodes and edges.
- Conditional edges.
- START and END.
- State updates.
- Reducers.
- Command and Send.
- Cycles and termination.
- Recursion limits.
- Graph compilation and execution.

Build:

- A research workflow using LangGraph.
- Separate deterministic calculations from LLM reasoning.
- Add explicit workflow state.
- Validate state transitions.
- Write unit tests for individual nodes and reducers.
- Write integration tests for graph execution and persistence boundaries.
- Test failure paths.

### Week 11 — Durable execution and multi-agent orchestration

Learn:

- Checkpointers.
- Thread IDs.
- Persistence and resume.
- Interrupts.
- Human-in-the-loop.
- Retry and timeout boundaries.
- Subgraphs.
- Parallel execution.
- Fan-out/fan-in.
- Supervisor patterns.
- Handoff patterns.
- Hierarchical multi-agent workflows.
- State isolation.
- Failure recovery.

Build:

- A bounded research workflow.
- Persistent workflow state.
- Resume behaviour.
- A human-review step where useful.
- A multi-agent pattern only where separate responsibilities justify it.
- Unit tests for nodes and state transitions.
- Integration tests for checkpointing, interruption and resume.
- Tests for failure recovery and termination.

### Week 12 — RAG, memory, MCP and AI quality

Learn:

- Embeddings.
- Chunking.
- pgvector.
- Vector similarity.
- Keyword and hybrid retrieval.
- Metadata filtering.
- Reranking.
- Citation and provenance preservation.
- Memory versus conversation history versus checkpoints.
- MCP integration.
- A2A concepts.
- AI evaluation and hallucination checks.

Build:

- Evidence retrieval pipeline.
- Grounded research assistant.
- Citation-aware responses.
- Insufficient-evidence behaviour.
- One practical MCP integration.
- Versioned evaluation dataset.
- Unit tests for retrieval and validation logic.
- Integration tests for retrieval, database and agent interactions.
- Regression tests for critical AI behaviours.

### March exit criteria

- A LangChain-based LLM integration works.
- A LangGraph research workflow works.
- State transitions are tested.
- Checkpointing and resume behaviour are verified.
- Tool permissions are explicit.
- Workflow execution is bounded.
- RAG retrieves relevant evidence.
- Responses preserve source citations.
- Unsupported claims and insufficient evidence are tested.
- A small AI evaluation dataset exists.
- Unit and integration tests cover critical agent workflows.

**March outcome:** A functioning agentic research workflow integrated with the backend, using LangChain and LangGraph appropriately.

---

## MONTH 4 — APRIL 2027
## Production application engineering and limited React integration

**Primary objective:** Integrate the backend, database, agents and frontend into a complete local application. Improve reliability, security, observability and test coverage.

### Week 13 — React fundamentals and AI-assisted frontend development

Frontend is deliberately a limited learning area.

The objective is not to become a React specialist. The objective is to understand enough React to work effectively with AI-generated frontend code.

Learn:

- React components and JSX.
- Props.
- `useState`.
- `useEffect`.
- Basic React hooks.
- Events and forms.
- Basic TypeScript.
- API integration using fetch or an appropriate client.
- Loading, error and empty states.
- React Router basics.
- Authentication integration.
- Browser debugging.

Use AI to help generate:

- Dashboard layouts.
- Forms.
- Data tables.
- Charts.
- Research result components.
- Admin screens.

Personally review the generated code, understand state changes, verify API contracts and debug integration issues.

Do not spend this week learning advanced CSS, animations, complex state-management libraries or frontend architecture in depth.

Build:

- A basic React research workspace.
- Stock selection and research display.
- Evidence and freshness display.
- Authentication integration.
- Basic loading and error handling.
- Basic frontend tests and API integration checks.

### Admin interface

Build a small administrative interface for the existing three admin operations.

Evaluate SQLAdmin or a small React admin screen.

Do not introduce Django as a second backend framework just for its admin interface.

The admin interface must:

- Require administrator authorization.
- Use existing API operations.
- Display ingestion job status and failures.
- Allow authorised ingestion actions.
- Avoid exposing unrestricted database access.

Test admin access through backend authorization tests and admin journey integration tests.

### Week 14 — Background processing and reliability

Learn:

- Producer/consumer architecture.
- Background workers.
- Queue semantics.
- At-least-once delivery.
- Idempotency.
- Duplicate processing.
- Visibility timeout.
- Retry and DLQ.
- Poison messages.
- Backpressure.
- Worker concurrency.
- Graceful shutdown.
- Circuit breakers.
- Timeouts and cancellation.

Build:

- Background research or ingestion worker.
- Durable job lifecycle.
- Safe retries.
- Duplicate protection.
- Failure handling.
- Local queue implementation appropriate to the application's needs.
- SQS concepts for later AWS deployment.
- Unit tests for retry and idempotency logic.
- Integration tests for API-to-worker execution and job persistence.
- Failure injection tests.

### Week 15 — Observability, AI evaluation and security

Learn:

- Structured JSON logs.
- Metrics and traces.
- OpenTelemetry.
- Correlation IDs.
- Request-to-worker tracing.
- LangSmith or Langfuse.
- Token and cost tracking.
- Prompt injection.
- Tool authorization.
- Tenant isolation.
- PII handling.
- Audit logs.
- Threat modelling.

Build:

- End-to-end tracing.
- Research execution logs.
- Basic operational dashboards.
- AI evaluation report.
- Security tests.
- Failure injection tests.
- Cost and latency measurements.
- Integration tests for observability and security-critical boundaries.

### Week 16 — Integration, testing and local product completion

Learn:

- Unit and integration testing.
- API and contract testing.
- Database migration testing.
- End-to-end testing.
- Security testing.
- Load testing fundamentals.
- Regression testing.
- Release and rollback concepts.

Build:

- Complete user research journey.
- Connect React to the real FastAPI backend.
- Verify database persistence.
- Verify LangGraph execution.
- Verify admin access.
- Verify ingestion.
- Run the full regression suite.
- Finalize Docker Compose.
- Update architecture and operational documentation.

### April exit criteria

The local application must:

- Run from a fresh clone.
- Start using documented Docker Compose commands.
- Include FastAPI, PostgreSQL, the required worker and Redis where justified.
- Include the React application.
- Include the small admin interface.
- Use real persisted data.
- Run the LangGraph research workflow.
- Have authentication and authorization.
- Have observable background processing.
- Have critical unit, integration, API and end-to-end tests.
- Have AI evaluations.
- Have documented security and operational assumptions.

**April outcome:** A complete, tested, production-oriented local application ready for the dedicated AWS deployment month.

---

## MONTH 5 — MAY 2027
## Dedicated DevOps, Linux, AWS and production engineering

**Primary objective:** Learn to deploy, secure, monitor, scale and operate the actual AREDVI application.

May is a full month dedicated to infrastructure and operations. Do not move AWS deployment work into earlier months at the expense of the local application.

### Week 17 — Linux, networking and Docker engineering

#### Linux

Learn and practise:

- Filesystem and directory structure.
- Users and groups.
- Permissions and ownership.
- Processes and signals.
- Services and systemd.
- Journald and logs.
- SSH.
- Environment variables.
- Shell scripting.
- CPU, memory and disk diagnostics.
- Network troubleshooting.

#### Networking

Learn:

- IP addressing and CIDR.
- Subnets.
- Routing.
- DNS.
- TCP and UDP.
- Ports.
- TLS and certificates.
- HTTP.
- Reverse proxies.
- Load balancers.
- Firewalls and security groups.

#### Docker

Learn:

- Dockerfile.
- Images and layers.
- Containers.
- Build context.
- Multi-stage builds.
- Volumes.
- Networks.
- Health checks.
- Resource limits.
- Graceful shutdown.
- Container logging.
- Image scanning.

#### Docker Compose

Build:

- API service.
- Worker service.
- PostgreSQL.
- Redis.
- Frontend.
- Networks and volumes.
- Environment configuration.
- Health checks and dependencies.

Test the containerized environment, service readiness, persistence and recovery behaviour.

**Week 17 outcome:** Confidently build, run, inspect, debug and operate the local containerized application.

### Week 18 — AWS infrastructure and first deployment

#### AWS identity and security

Learn:

- IAM users, groups, roles and policies.
- Trust policies.
- STS.
- Least privilege.
- KMS.
- Secrets Manager.
- Systems Manager Parameter Store.
- Encryption at rest and in transit.

#### Networking

Learn:

- VPC.
- Public and private subnets.
- Route tables.
- Internet Gateway.
- NAT Gateway.
- Security groups.
- Network ACL concepts.
- VPC endpoints.
- DNS.
- TLS.

#### Compute and containers

Learn:

- ECR.
- ECS.
- Fargate.
- Clusters.
- Task definitions.
- Services.
- Container health checks.
- Application Load Balancer.
- Listeners and target groups.
- TLS termination.
- Health-check routing.
- Auto Scaling.

#### Data and storage

Learn:

- RDS PostgreSQL.
- Database networking.
- Backups and snapshots.
- Connection pooling.
- S3.
- Bucket policies.
- Lifecycle policies.
- Encryption.
- ElastiCache concepts.

#### Build and deploy

- Create an appropriate VPC.
- Create ECR repositories.
- Build and publish container images.
- Deploy API and worker containers to ECS/Fargate.
- Configure ALB.
- Deploy RDS PostgreSQL.
- Configure secrets.
- Configure S3 where needed.
- Configure CloudWatch logging.
- Verify application health.
- Run deployment and connectivity integration tests.

**Week 18 outcome:** A working AWS deployment of AREDVI using container-based infrastructure.

### Week 19 — Terraform, CloudFormation and CI/CD

#### Terraform

Learn:

- Providers.
- Resources.
- Variables.
- Outputs.
- Locals.
- Data sources.
- Dependencies.
- State.
- State locking.
- Remote state.
- Modules.
- Plan, apply and destroy.
- Import.
- Drift detection.
- Environment separation.
- Secrets and sensitive values.

Build:

- Provision core AREDVI infrastructure using Terraform.
- Review plans before applying.
- Use controlled state management.
- Document infrastructure modules.
- Test infrastructure changes safely.

#### CloudFormation

Learn through a separate practice stack:

- YAML and JSON templates.
- Resources.
- Parameters.
- Outputs.
- Intrinsic functions.
- Conditions.
- Change sets.
- Stack updates.
- Rollback.
- Stack events.
- Nested stacks.
- StackSets concepts.
- Drift detection.

**Important:** Terraform and CloudFormation must not manage the same resources simultaneously. Terraform owns the core AREDVI infrastructure. CloudFormation is a separate learning exercise.

#### GitHub Actions and CI/CD

Learn:

- Workflow files.
- Triggers.
- Jobs and steps.
- Runners.
- Secrets.
- Environment protection.
- Linting and type checks.
- Automated tests.
- Security scans.
- Docker build.
- ECR publishing.
- Terraform plan.
- Approval gates.
- Deployment.
- Database migration coordination.
- Rollback and release verification.

Build a pipeline that:

1. Runs code quality checks.
2. Runs unit tests.
3. Runs integration tests where appropriate.
4. Runs API and contract tests.
5. Runs security and dependency checks.
6. Builds container images.
7. Publishes images to ECR.
8. Plans infrastructure changes where appropriate.
9. Deploys to the selected AWS environment.
10. Verifies deployment health.

**Week 19 outcome:** Repeatable infrastructure provisioning and an automated delivery pipeline with test and quality gates.

### Week 20 — Production operations, security and advanced AWS exposure

Learn and practise:

#### Monitoring and observability

- CloudWatch Logs.
- Metrics.
- Dashboards.
- Alarms.
- Log Insights.
- ECS monitoring.
- Worker monitoring.
- ALB health checks.
- RDS monitoring.
- OpenTelemetry integration.

#### Reliability and recovery

- ECS service scaling.
- Worker scaling.
- Queue depth.
- SQS retries.
- DLQ redrive.
- Database backup and restore.
- S3 lifecycle and recovery.
- Incident response.
- Runbooks.
- Rollback.
- RTO and RPO concepts.
- Load and stress testing.

#### Security

- IAM least privilege.
- KMS and encryption.
- Secrets rotation.
- WAF concepts.
- Security groups.
- Network segmentation.
- Audit logging.
- Vulnerability scanning.
- Incident response.

#### AWS services to understand

- SQS.
- SNS.
- EventBridge.
- Route 53.
- CloudFront.
- AWS Budgets.
- Cost Explorer.
- ElastiCache.
- Systems Manager.

#### Amazon Bedrock AgentCore

Understand and evaluate:

- AgentCore Runtime.
- AgentCore Gateway.
- AgentCore Memory.
- AgentCore Identity.
- AgentCore Observability.
- AgentCore Browser and Code Interpreter concepts where relevant.

Compare hosting a LangGraph workflow on ECS/Fargate with using AgentCore Runtime. Understand the operational, integration, security and cost trade-offs.

AgentCore is an additional learning and architecture evaluation topic. It does not automatically replace LangGraph or require a redesign of AREDVI.

#### Advanced AWS exposure

Understand the purpose and trade-offs of:

- EKS and Kubernetes.
- Lambda and API Gateway.
- Kinesis.
- Multi-region architecture.
- AWS Organizations and Control Tower.
- Advanced networking.
- Advanced security services.

These are advanced exposure topics, not prerequisites for completing the core application.

### Week 20 testing and operational exercises

- Test deployment health and readiness.
- Test API-to-database connectivity.
- Test worker-to-queue connectivity.
- Simulate application failure.
- Simulate worker failure.
- Verify retry and DLQ behaviour.
- Perform a database backup and restore.
- Verify application recovery after restart.
- Perform a basic load test.
- Review alarms and logs.
- Verify rollback procedures.
- Document the incident and root cause.

### May exit criteria

- AREDVI is deployed to AWS.
- Containers run through ECS/Fargate.
- Infrastructure is provisioned through Terraform.
- A separate CloudFormation practice stack has been completed.
- GitHub Actions runs automated checks and deployment steps.
- IAM and network access are reviewed.
- Logs, metrics and alarms are configured.
- Backup and restore are tested.
- A failure and recovery exercise is documented.
- Cost and scaling considerations are understood.
- Deployment and operational checks pass.
- The user can explain the deployment architecture and troubleshoot common production problems.

**May outcome:** A deployed application with practical DevOps, AWS, infrastructure-as-code and production-operations experience.

---

# 11. Frontend learning policy

Frontend is deliberately not a major specialization in this programme.

The primary learning priorities are:

1. Backend engineering.
2. Database architecture and SQL.
3. Agentic AI engineering.
4. Distributed systems and reliability.
5. DevOps and AWS.
6. FDE integration and customer delivery.

React is required as working knowledge, not expert-level proficiency.

## Required React knowledge

- Components and JSX.
- Props.
- `useState`.
- `useEffect`.
- Basic hooks.
- Events and forms.
- Basic TypeScript.
- API integration.
- Authentication integration.
- Loading and error states.
- Basic routing.
- Browser debugging.

The user should be able to read, review, integrate and debug AI-generated React code.

## Frontend work delegated to AI

AI may help generate:

- Page layouts.
- Reusable components.
- Forms.
- Tables.
- Charts.
- Dashboard screens.
- Admin screens.
- Styling and responsive layouts.

The user remains responsible for:

- Reviewing generated code.
- Checking API contracts.
- Understanding state and hooks.
- Verifying authentication and authorization integration.
- Testing the UI.
- Debugging frontend/backend integration.

Do not spend unnecessary time studying advanced frontend frameworks, CSS systems or complex frontend architecture.

---

# 12. FDE skills alongside technical development

FDE capability is not limited to programming or frameworks.

Practise the following throughout the five months.

## Customer discovery

- Stakeholder interviews.
- Technical discovery.
- Business workflow analysis.
- Problem framing.
- Requirements and constraints.
- Functional and non-functional requirements.
- Acceptance criteria.
- Success metrics.
- Scope management.

## Solution architecture

- System context and component diagrams.
- Data-flow diagrams.
- Sequence diagrams.
- API contracts.
- Integration boundaries.
- Architecture decision records.
- Trade-off analysis.
- Reliability, security and cost.

## Enterprise integration

- REST and GraphQL concepts.
- OAuth and OIDC.
- Webhooks.
- External APIs.
- SSO concepts.
- MCP.
- A2A concepts.
- Integration failure handling.

## Customer communication

- Technical workshops.
- Architecture walkthroughs.
- Demonstrations.
- Technical proposals.
- Implementation plans.
- Risk and cost explanations.
- Runbooks.
- Handover documentation.
- Incident communication.

## Three simulated client engagements

Use AREDVI and its architecture to practise three FDE scenarios:

1. **AI research automation:** Understand a research workflow and design an evidence-grounded AI solution.
2. **Enterprise API integration:** Integrate external systems, manage authentication, handle failures and explain data boundaries.
3. **Production deployment:** Deploy the application, troubleshoot infrastructure and prepare an operational handover.

---

# 13. AWS and DevOps scope

The goal is practical exposure and the ability to implement and explain a real deployment, not to claim mastery of every AWS service.

## Core AWS services

| Area | Services and concepts |
|---|---|
| Identity | IAM, roles, policies, STS |
| Networking | VPC, subnets, route tables, NAT, IGW, security groups |
| Compute | ECS, Fargate, EC2 fundamentals |
| Containers | ECR, Docker, ECS task definitions |
| Load balancing | ALB, listeners, target groups, TLS |
| Database | RDS PostgreSQL, backups, connection management |
| Storage | S3, policies, lifecycle and encryption |
| Cache | ElastiCache |
| Messaging | SQS, SNS, EventBridge, DLQ |
| Secrets | Secrets Manager, SSM Parameter Store |
| Encryption | KMS |
| Monitoring | CloudWatch logs, metrics, alarms and dashboards |
| DNS and delivery | Route 53, CloudFront |
| Security | IAM least privilege, WAF concepts, network controls |
| Cost | Budgets, Cost Explorer, tagging and right-sizing |
| Deployment | GitHub Actions, ECR and ECS |
| IaC | Terraform and CloudFormation |

## Infrastructure responsibilities

Learn to:

- Provision infrastructure.
- Configure networking.
- Manage IAM roles and policies.
- Deploy containers.
- Configure load balancing.
- Secure databases.
- Manage secrets.
- Configure logging and monitoring.
- Perform backup and restore.
- Diagnose deployment failures.
- Scale application and worker services.
- Estimate operational costs.
- Write incident runbooks.

## Terraform and CloudFormation ownership

- Terraform manages the main AREDVI infrastructure.
- CloudFormation is used for a separate practice stack.
- Never allow both tools to manage the same resource.
- Review infrastructure plans and change sets before execution.
- Document state, dependencies and rollback procedures.

## Advanced services

EKS, Kubernetes, Kinesis, Lambda, API Gateway, multi-region architecture, Organizations and advanced security services are exposure topics. They must not delay the main deployment.

---

# 14. Background processing and distributed systems

Do not introduce distributed components just to make the architecture look more enterprise-grade.

Use background processing when work:

- Takes too long for a normal HTTP request.
- Needs independent scaling.
- Must survive API process restarts.
- Requires controlled retries.
- Needs a durable execution lifecycle.

## Expected flow

1. FastAPI receives a request.
2. The backend validates identity and permissions.
3. The application creates a durable job or research record.
4. The API returns an execution identifier for long-running work.
5. A worker claims the job.
6. The worker executes the research workflow.
7. Results and progress are persisted.
8. The application exposes the existing status and result operations.
9. Failures are retried safely or moved to a DLQ.

Learn:

- Producer/consumer.
- At-least-once delivery.
- Idempotency.
- Duplicate processing.
- Visibility timeout.
- Message ordering.
- Poison messages.
- Retry and DLQ.
- Redrive and replay.
- Worker concurrency.
- Backpressure.
- Graceful shutdown.
- Transactional outbox concepts.

Test both individual processing logic and the actual API-to-worker-to-database integration.

---

# 15. Security, reliability and quality requirements

Security and reliability are not optional final-month features. They must be considered during implementation and verified throughout the project.

## Application security

- Secure password hashing.
- JWT validation.
- Refresh-token rotation.
- RBAC.
- Admin authorization.
- User ownership checks.
- Tenant isolation.
- Input validation.
- SQL injection prevention.
- SSRF awareness.
- CSRF and XSS awareness.
- Secure secrets handling.
- Audit logs.
- Dependency scanning.
- Prompt injection defence.
- Tool authorization.
- PII minimization.

## Reliability

- Timeouts.
- Retry classification.
- Exponential backoff and jitter.
- Idempotency.
- Circuit breakers.
- Rate limits.
- Backpressure.
- DLQ.
- Graceful shutdown.
- Recovery and replay.
- Partial failure handling.
- Database transaction safety.

## Quality requirements

Every substantial feature should have:

- Defined acceptance criteria.
- Relevant unit tests.
- Relevant integration tests.
- API or contract tests when applicable.
- Failure-path tests where appropriate.
- Regression verification.
- Documentation.

A feature is not complete simply because the code runs once.

---

# 16. Project documentation and repository structure

Create a new repository independent of Phase 1.

Recommended structure:

```text
aredvi/
  README.md
  ROADMAP.md
  ARCHITECTURE.md
  BUILD_LOG.md
  HANDOFF.md
  SECURITY.md
  RUNBOOK.md

  DECISIONS/
    ADR-001.md

  backend/
  frontend/
  workers/

  tests/
    unit/
    integration/
    api/
    contract/
    e2e/
    security/
    ai_evaluations/

  infrastructure/
    docker/
    terraform/
    cloudformation/
    aws/

  docs/
    api/
    database/
    security/
    evaluations/
    runbooks/
```

Maintain the following:

| File | Responsibility |
|---|---|
| README.md | Setup and usage |
| ROADMAP.md | Agreed milestones and progress |
| ARCHITECTURE.md | Current system architecture |
| BUILD_LOG.md | What was learned, implemented and tested |
| HANDOFF.md | Exact progress and next task |
| DECISIONS/ | Architecture decision records |
| SECURITY.md | Security assumptions and controls |
| RUNBOOK.md | Operational procedures |
| docs/database/ | ER diagrams, schema and database decisions |
| docs/evaluations/ | AI datasets and evaluation reports |

At the end of every development session:

- Update BUILD_LOG.md.
- Update ARCHITECTURE.md when architecture changes.
- Update HANDOFF.md with exact next steps.
- Update ROADMAP.md only when progress or priorities genuinely change.
- Record important decisions in ADRs.
- Record the tests executed and their results.

The 41-operation API limit and five-month deadline must remain visible in the roadmap and handoff.

---

# 17. Portfolio evidence by May 31, 2027

The project should produce evidence that can be demonstrated in interviews and customer-facing technical discussions.

## Working application

- Independent AREDVI application.
- FastAPI backend.
- PostgreSQL database.
- Real external data integrations.
- LangGraph research workflow.
- Evidence-grounded research assistant.
- Limited React frontend.
- Small secured admin interface.
- Background processing where justified.

## Architecture evidence

- System context diagram.
- Component diagram.
- Data-flow diagram.
- Sequence diagrams.
- ER diagram.
- Database schema.
- Architecture decision records.
- API documentation.

## Engineering quality

- TDD implementation examples.
- Unit test suite.
- Integration test suite.
- API and contract tests.
- End-to-end tests.
- Security test evidence.
- AI evaluation dataset and report.
- Regression checks.
- CI/CD pipeline.

## DevOps and production evidence

- Docker Compose environment.
- Terraform infrastructure.
- Separate CloudFormation practice stack.
- AWS deployment.
- ECR and ECS/Fargate.
- RDS PostgreSQL.
- CloudWatch monitoring.
- Backup and restore exercise.
- Deployment and rollback procedures.
- Incident runbook.

## Security evidence

- Threat model.
- IAM review.
- Authentication and authorization tests.
- Admin access-control tests.
- Tenant isolation tests.
- Secrets handling.
- Prompt and tool security controls.

## FDE evidence

- Discovery brief.
- Requirements and acceptance criteria.
- Technical proposal.
- Recorded application demo.
- Architecture walkthrough.
- Integration guide.
- Deployment guide.
- Operational handover.

---

# 18. Definition of success — May 31, 2027

The programme is successful if:

1. AREDVI Phase 2 is an independent application.
2. Phase 1 custom runtime is not a production dependency.
3. The public REST API inventory remains within 41 operations.
4. The application supports a small, defined set of US stocks.
5. Real external data is retrieved, validated and persisted.
6. PostgreSQL schema design is documented with ER diagrams.
7. The user can explain relational modelling, cardinality and normalization.
8. FastAPI authentication and authorization work.
9. Admin operations are protected.
10. LangChain and LangGraph are used appropriately.
11. The research workflow has bounded execution and tested state transitions.
12. Evidence and citations are preserved.
13. AI outputs are evaluated.
14. The React frontend works and can be reviewed and maintained.
15. The application runs locally through Docker Compose.
16. The application is deployed to AWS.
17. Terraform manages the core infrastructure.
18. A separate CloudFormation exercise is complete.
19. CI/CD performs automated quality checks and deployment steps.
20. Logs, metrics and operational monitoring support troubleshooting.
21. Backup, restore and recovery have been exercised.
22. Unit, integration, API, security and end-to-end tests cover the critical application paths.
23. The user can explain architecture, security, cost, reliability and deployment decisions.
24. The user can demonstrate the project and communicate its engineering trade-offs.

This is a five-month practical foundation, not a claim of mastery of every technology or AWS service.

---

# 19. Final operating rules

1. Phase 1 is a learning/reference project only.
2. Phase 2 starts in a clean, independent repository.
3. Keep the programme within January–May 2027.
4. Never exceed the 41-operation REST API inventory.
5. Do not add unnecessary modules, endpoints or features.
6. January is backend engineering and FastAPI.
7. February is database engineering, PostgreSQL and real data integration.
8. March is dedicated to LLM engineering, LangChain, LangGraph, RAG and agent orchestration.
9. April is production application integration, reliability, testing, security and limited React work.
10. May is dedicated to Linux, networking, Docker, AWS, Terraform, CloudFormation, CI/CD and production operations.
11. Backend and database engineering receive significantly more learning attention than frontend development.
12. Use React as the frontend technology; use AI to generate much of the UI.
13. Include a secured admin experience without introducing an unnecessary second backend framework.
14. Learn ER diagrams and database design before implementing ORM models.
15. Use real external data within the stated limitations and small market scope.
16. Use deterministic code for deterministic calculations.
17. Use LLMs for language, synthesis and flexible reasoning where justified.
18. Evaluate agent quality instead of trusting attractive outputs.
19. Build locally before deploying to AWS.
20. **Apply TDD to every substantial coding task.**
21. **Write and run unit tests before implementation wherever practical.**
22. **Prioritize real integration testing between application components.**
23. **Test all 41 REST operations and their relevant security boundaries.**
24. **Run regression tests after meaningful changes.**
25. **Include automated tests in CI/CD and deployment quality gates.**
26. **Test failure scenarios, not only successful execution paths.**
27. Simplify optional topics if time is tight; never expand the deadline or API scope.

---

**The intended result is not simply: "I learned FastAPI, LangChain, LangGraph and AWS."**

The intended result is:

"I can understand a real engineering problem, design a relational database, build a secure backend, integrate external systems, create and evaluate agentic AI workflows, test the application at unit and integration levels, deploy it to AWS, troubleshoot production failures and explain my architecture and engineering decisions to a customer or technical team."