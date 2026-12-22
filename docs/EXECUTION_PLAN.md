# AREDVI Phase 2 — Master Execution Plan

**Document status:** Approved execution baseline — approved December 21, 2026
**Programme start:** December 21, 2026  
**Target completion:** May 31, 2027  
**Curriculum:** 100 sequential development sessions  
**Planning cadence:** Approximately five sessions per week; actual workdays are flexible  
**Project:** AREDVI Picks  
**Repository:** `aredvi-investment`

---

## 1. Purpose and authority

This document is the single authoritative control document for the daily learning and development sequence of AREDVI Phase 2.

It translates the approved `ROADMAP.md` into 100 sequential development sessions. It exists to prevent scope creep, unplanned technology additions, repeated redesign of the curriculum, forgotten work between ChatGPT conversations, and open-ended learning without completion.

Document authority:

- `ROADMAP.md` controls product scope, architecture direction, technology choices, constraints and programme outcomes.
- `EXECUTION_PLAN.md` controls the approved daily learning sequence, session objectives, completion rules and execution procedure.
- `HANDOFF.md` records the exact current position and next task.
- `BUILD_LOG.md` records completed work, learning, commands, test results and evidence.
- `ARCHITECTURE.md` records the actual architecture and approved design changes.
- `DECISIONS/` records significant decisions and approved deviations.

If a daily task appears to conflict with the roadmap, stop and resolve the conflict before implementation. This document must not silently override the roadmap.

## 2. Programme commitment and calendar rules

### Fixed programme parameters

| Item | Agreed value |
|---|---|
| Programme start | December 21, 2026 |
| First session | Day 1 |
| Total planned sessions | 100 |
| Planning cadence | Approximately five sessions per week; flexible by availability |
| Working days | Any day the user chooses, including weekends |
| Weekends | Optional working days; no special session-count restriction |
| Target completion | May 31, 2027 |
| Extension | Only after explicit user approval |

The 100 sessions represent 20 planning blocks of five sessions. They are not tied to Monday–Friday calendar weeks. The programme is session-based, not a requirement to work on 100 consecutive calendar days.

### Session counting

1. A session number advances only when that session's mandatory objectives and completion criteria are satisfied.
2. A holiday, illness, personal engagement or other non-working day does not advance the session counter.
3. An unfinished session remains the current session until its required work is completed.
4. The user may work on any calendar day, including Saturday and Sunday. A weekend session is simply the next numbered session in sequence; it is not an extra curriculum session.
5. If a session is completed early (for example, on the fourth day of a calendar week), the next numbered session may begin immediately, even if that means the next session starts mid-week.
6. If the user is unavailable, the sequence pauses. The next available workday resumes the same unfinished session; the session number does not advance.
7. Optional extra practice does not create a new numbered session or expand the curriculum.
8. Five sessions per week is a planning estimate used to assess the deadline, not a weekday restriction or a cap. The user may complete more or fewer sessions in a calendar week.
9. Calendar progress and session progress must be recorded separately in `HANDOFF.md` and `BUILD_LOG.md`.

### Deadline policy

May 31, 2027 is the target for completing the full approved programme and its mandatory deliverables.

The deadline is not permission to omit unfinished mandatory lessons, tests, or project requirements. If completion is at risk:

1. Identify the unfinished mandatory work and the reason for delay.
2. Protect the core application, quality and testing requirements.
3. Reduce optional exposure or non-essential polish only where the roadmap permits.
4. Propose a recovery plan using the remaining calendar buffer.
5. If the full mandatory programme still cannot be completed by May 31, stop and present the remaining work and impact.
6. Do not extend the deadline automatically. An extension requires the user's explicit approval after reviewing the status.

No mandatory task is silently marked complete or dropped to preserve the date.

## 3. Non-negotiable project constraints

- The public REST API inventory is exactly 41 planned operations. Do not add a 42nd operation without explicit user approval.
- Do not expand the product scope beyond the approved roadmap.
- Keep the programme focused on approximately 10–20 US stocks.
- Do not introduce paid market-data subscriptions.
- Use the roadmap's technology choices: Python, FastAPI, PostgreSQL, SQLAlchemy, Alembic, Redis where justified, LangChain, LangGraph and React with TypeScript.
- Phase 2 must be completely independent of the Phase 1 custom runtime. No imports, runtime dependency, wrapper dependency or deployment dependency on Phase 1.
- Build and verify locally before AWS deployment.
- May is dedicated to Linux, networking, DevOps and AWS deployment.
- Frontend learning remains limited; backend, database, agentic AI, reliability and cloud engineering take priority.
- Do not add frameworks, services, modules, endpoints or infrastructure without a clear roadmap requirement and approval where scope changes.
- Do not confuse internal functions, modules, worker jobs, LangGraph nodes or database operations with public REST operations. The public API inventory remains frozen at 41.

## 4. Mandatory learning and implementation method

For each new engineering concept, teach and apply the following sequence:

1. Why the engineering problem exists.
2. How the technology addresses it.
3. Architecture and component responsibilities.
4. Inputs, outputs, state and contracts.
5. Failure behaviour and recovery.
6. Alternatives and trade-offs.
7. Smallest practical implementation.
8. Tests and verification.
9. Customer or commercial value.
10. The user's ability to explain and defend the decision.

### Mandatory TDD workflow

For every substantial implementation task:

1. Requirement and acceptance criteria.
2. Design and component contracts.
3. Write a failing test.
4. Run it and confirm the expected failure.
5. Implement the smallest solution.
6. Make the test pass.
7. Refactor.
8. Run focused tests.
9. Run relevant integration, API, contract, database, security or AI evaluation tests.
10. Run regression tests.
11. Document the result and learning.

A failure caused by an import error, broken environment or incorrectly configured test does not count as a valid RED stage. AI-generated code must be reviewed and tested like manually written code. A feature is not complete because it worked once.

### Testing coverage across the programme

Use the appropriate forms of testing as the system develops:

- Unit tests.
- Integration tests with real test infrastructure where appropriate.
- API tests.
- Contract tests.
- PostgreSQL and migration tests.
- Authentication and authorization tests.
- Worker and queue integration tests.
- LangGraph state, persistence, interruption and recovery tests.
- Dataset-based AI evaluation and regression tests.
- Security and failure-injection tests.
- End-to-end tests.
- Load and performance tests.
- Deployment and infrastructure verification.

Do not mock every dependency. In particular, exercise real PostgreSQL, Redis, workers and LangGraph persistence in integration tests when those components are part of the behaviour under test.

## 5. Fixed 100-session learning and development map

The following is the approved baseline sequence. Daily task breakdowns may be made more precise within the day's scope, but the sequence and mandatory objectives must not be casually changed.

# January — Python backend engineering and FastAPI

**Days 1–20 | Four weeks | Primary outcome:** independent Python backend foundation, API contracts, authentication and authorization.

## Week 1 — Python production engineering

| Day | Learning and development objectives | Expected evidence |
|---|---|---|
| 1 | Python environment; virtual environments; dependency manifests; `src` layout; repository structure; package configuration; initial test setup | Reproducible local Python environment and documented setup |
| 2 | Python modules and packages; `__init__.py`; absolute and relative imports; import resolution; package boundaries | Correctly importable AREDVI package and import tests |
| 3 | OOP; classes; encapsulation; composition; inheritance trade-offs; protocols; dependency inversion | Small tested examples demonstrating appropriate object design |
| 4 | Type hints; collections and generics fundamentals; Pydantic models; validation; data contracts | Typed, validated models with positive and negative tests |
| 5 | Exceptions; context managers; configuration; environment variables; logging; structured errors; pytest fixtures and TDD practice | Tested configuration/error foundations and working test workflow |

**Week 1 exit:** The user can explain Python packaging, imports, typing, validation, configuration and testing. The independent package and test infrastructure work locally.

## Week 2 — HTTP, REST and FastAPI

| Day | Learning and development objectives | Expected evidence |
|---|---|---|
| 6 | HTTP client/server model; request/response lifecycle; methods; status codes; headers; cookies; body; content types | HTTP request/response exercises and notes |
| 7 | REST resource design; URI structure; methods and semantics; status-code selection; API contracts; review of frozen 41-operation inventory | Reviewed API contract inventory with no added operations |
| 8 | FastAPI application lifecycle; application entry point; routers; path and query parameters; request bodies | Initial FastAPI application and tested initial operations |
| 9 | Pydantic request/response validation; FastAPI dependency injection; dependencies; middleware and request lifecycle | Tested validation and dependency behaviour |
| 10 | Exception handlers; consistent error responses; OpenAPI; HTTPX; API and contract testing | API tests for success, invalid input and error responses |

**Week 2 exit:** FastAPI foundation, health/readiness operations and initial stock/research API contracts using controlled data.

## Week 3 — Backend architecture and application services

| Day | Learning and development objectives | Expected evidence |
|---|---|---|
| 11 | Modular monolith; API, application, domain and infrastructure responsibilities; dependency boundaries | Initial documented component boundaries |
| 12 | Dependency injection; service responsibilities; repository pattern; when not to use a repository | Small tested service/repository boundary |
| 13 | Business logic separation from HTTP handlers; application services; contracts; error propagation | Initial application service and unit tests |
| 14 | Synchronous versus asynchronous execution; `async`/`await`; event loop concepts; cancellation and blocking risks | Tested async behaviour and documented trade-offs |
| 15 | Background-task concepts; idempotency fundamentals; request IDs; structured logging; API-to-application integration | Initial controlled research flow and integration tests |

**Week 3 exit:** Initial research flow with controlled data, separated business logic, structured logs and verified API/application interactions.

## Week 4 — Authentication, authorization and admin security

| Day | Learning and development objectives | Expected evidence |
|---|---|---|
| 16 | Authentication versus authorization; password hashing; registration flow; password storage safety | Registration foundation and password-hashing tests |
| 17 | JWT structure; signing and verification; claims; access tokens; expiration; login flow | Login/access-token flow with valid and invalid token tests |
| 18 | Refresh tokens; rotation; storage and hashing; revocation; logout; logout-all; reuse detection concepts | Refresh/logout behaviour and lifecycle tests |
| 19 | FastAPI security dependencies; RBAC; protected routes; resource ownership; authorization failure behaviour | Protected operations and permission tests |
| 20 | Admin authorization; tenant isolation; browser security concepts; authentication integration and regression tests | Tested user/admin access boundaries |

**January exit:** Independent FastAPI backend foundation, API contracts, authentication and authorization foundations, controlled mock-data operations and relevant unit/API/integration tests.

# February — Database engineering, PostgreSQL and real data integration

**Days 21–40 | Four weeks | Primary outcome:** requirements-derived relational model, PostgreSQL persistence, migrations and external data ingestion.

## Week 5 — Database architecture and ER diagrams

| Day | Learning and development objectives | Expected evidence |
|---|---|---|
| 21 | Database architecture; requirements-driven modelling; conceptual, logical and physical models | Initial requirements-to-data-model notes |
| 22 | Entity identification; attributes; relationships; cardinality; optionality and relationship rules | Entity and relationship inventory |
| 23 | Primary, foreign, candidate and composite keys; junction tables; referential integrity | Key and relationship design |
| 24 | ER diagrams; one-to-one, one-to-many and many-to-many; deletion behaviour | User-drawn AREDVI ER diagram |
| 25 | Normalization: 1NF, 2NF and 3NF; constraints; logical schema review | Defended ER diagram and logical model |

**Mandatory discipline:** The user must derive, draw and explain the ER diagram before SQLAlchemy models are generated.

## Week 6 — SQL and PostgreSQL

| Day | Learning and development objectives | Expected evidence |
|---|---|---|
| 26 | PostgreSQL fundamentals; server/database/schema/table; data types and constraints | Local PostgreSQL environment and schema exercises |
| 27 | SQL SELECT, INSERT, UPDATE, DELETE; filtering; sorting; NULL semantics | Manually written and tested SQL queries |
| 28 | Joins; aggregation; GROUP BY; subqueries; CTEs | Queries answering defined AREDVI data questions |
| 29 | Transactions; ACID; isolation levels; MVCC; locks; deadlocks | Transaction and concurrency exercises |
| 30 | Indexes; EXPLAIN and query plans; connection pooling; backup and restore fundamentals | Query-plan analysis and database verification |

## Week 7 — SQLAlchemy, Alembic and external data integration

| Day | Learning and development objectives | Expected evidence |
|---|---|---|
| 31 | SQLAlchemy engine; connections; sessions; lifecycle and transaction boundaries | Tested database connection/session foundation |
| 32 | ORM models; mapping; relationships; loading behaviour; mapping approved ER design | ORM mapping with database tests |
| 33 | Repository and Unit of Work concepts; transaction ownership; service/data-access boundaries | Tested persistence boundary |
| 34 | Alembic revisions; migration history; upgrade/downgrade; migration testing | Reproducible schema migrations |
| 35 | HTTP client integration; Yahoo Finance adapter; parsing; normalization; timeouts; retries; provider errors | Tested market-data adapter and persistence path |

## Week 8 — SEC EDGAR, ingestion, Redis and Docker

| Day | Learning and development objectives | Expected evidence |
|---|---|---|
| 36 | SEC EDGAR interfaces; CIK; company filings; XBRL fundamentals | Small validated SEC data retrieval exercise |
| 37 | Data provenance; source metadata; freshness; deduplication; idempotent ingestion | Ingestion rules and integrity tests |
| 38 | Batch/incremental ingestion; rate limits; failure handling; provider integration testing | Tested ingestion workflow |
| 39 | Redis fundamentals; cache-aside; TTL; invalidation; use-case justification | Redis implementation only for a defined use case |
| 40 | Docker images/containers; Dockerfile fundamentals; volumes; networks; Docker Compose | Local API/database/Redis environment as justified |

**February exit:** Approved ER model, PostgreSQL schema and migrations, SQL understanding, Yahoo Finance and SEC EDGAR integrations within their limitations, validated persisted data, repeatable ingestion and integration tests.

# March — Agentic AI engineering, LangChain and LangGraph

**Days 41–60 | Four weeks | Primary outcome:** bounded, persistent, evaluated, evidence-grounded research workflow.

## Week 9 — LLM engineering and LangChain

| Day | Learning and development objectives | Expected evidence |
|---|---|---|
| 41 | LLM API lifecycle; tokens; tokenization; context windows; model request/response behaviour | Model interaction exercise and token observations |
| 42 | Prompt engineering; context engineering; structured output; output validation | Versioned prompt and validated output |
| 43 | Pydantic output schemas; tool/function calling; input/output contracts | Tested structured output and tool contracts |
| 44 | LangChain chat models; prompts; messages; tools; provider integration and abstraction trade-offs | LLM provider adapter and controlled tool execution |
| 45 | Streaming; rate limits; retries; provider errors; token/cost management; evaluation dataset | Cost/latency observations and initial evaluation dataset |

## Week 10 — LangGraph fundamentals

| Day | Learning and development objectives | Expected evidence |
|---|---|---|
| 46 | StateGraph; typed state; graph architecture; state ownership | Defined graph state schema |
| 47 | Nodes; edges; START; END; node contracts and state updates | Small executable graph with node tests |
| 48 | Conditional edges; routing; reducers; state merge behaviour | Tested conditional workflow |
| 49 | Command; Send; cycles; termination; recursion limits and bounded execution | Tested routing/termination behaviour |
| 50 | Graph compilation/execution; deterministic versus LLM responsibilities; graph integration testing | First complete research graph |

## Week 11 — Durable execution and multi-agent orchestration

| Day | Learning and development objectives | Expected evidence |
|---|---|---|
| 51 | Checkpointers; thread IDs; checkpoint persistence and lifecycle | Persistent graph state exercise |
| 52 | Resume; interrupts; human-in-the-loop; approval boundaries | Tested interrupt/resume flow |
| 53 | Retry and timeout boundaries; failure propagation; recovery | Failure-path and recovery tests |
| 54 | Subgraphs; parallel execution; fan-out/fan-in; state isolation | Tested parallel workflow |
| 55 | Single versus multi-agent; supervisor; handoff; delegation; permissions; stopping conditions | Justified bounded orchestration pattern |

## Week 12 — RAG, memory, MCP and AI quality

| Day | Learning and development objectives | Expected evidence |
|---|---|---|
| 56 | Embeddings; chunking; vector representations; embedding limitations | Embedding and chunking exercise |
| 57 | pgvector; similarity search; metadata filtering and retrieval | Tested vector retrieval |
| 58 | Keyword/hybrid retrieval; reranking; provenance; citation preservation | Evidence retrieval and citation checks |
| 59 | RAG; conversation memory versus checkpoints; MCP integration; tool boundaries | Grounded retrieval workflow and one justified MCP exercise |
| 60 | AI evaluation; hallucination checks; insufficient-evidence behaviour; regression evaluation | Versioned evaluation dataset and evaluation report |

**March exit:** LangChain integration, LangGraph research workflow, durable state and recovery, evidence retrieval, citations, bounded tool execution and measurable AI evaluation.

# April — Production integration, reliability and limited React

**Days 61–80 | Four weeks | Primary outcome:** complete, tested local application.

## Week 13 — React fundamentals and application integration

| Day | Learning and development objectives | Expected evidence |
|---|---|---|
| 61 | React components; JSX; props; component composition | Small understandable UI components |
| 62 | State; `useState`; `useEffect`; events; forms; basic TypeScript | Tested basic interaction and state behaviour |
| 63 | API integration; authentication; loading, error and empty states | Frontend/backend integration |
| 64 | Research workspace; stock selection; research results; evidence/freshness display | Basic research UI |
| 65 | Small admin interface; reuse existing admin operations; authorization and UI integration tests | Secured admin UI without additional public API operations |

Frontend learning is deliberately limited. AI may help generate UI code, but the user remains responsible for reviewing, understanding, testing and debugging it.

## Week 14 — Background processing and reliability

| Day | Learning and development objectives | Expected evidence |
|---|---|---|
| 66 | Producer/consumer architecture; worker responsibilities; job lifecycle | Documented worker/job design |
| 67 | Queue semantics; at-least-once delivery; duplicate processing; idempotency | Tested duplicate protection |
| 68 | Retry classification; exponential backoff; DLQ; poison messages | Tested retry and failure handling |
| 69 | Worker concurrency; backpressure; graceful shutdown; cancellation | Worker lifecycle and concurrency tests |
| 70 | API-to-worker-to-database integration; durable job state; failure injection | End-to-end worker integration tests |

## Week 15 — Observability, AI evaluation and security

| Day | Learning and development objectives | Expected evidence |
|---|---|---|
| 71 | Structured JSON logs; correlation/request IDs; log context | Consistent structured logs |
| 72 | Metrics; traces; OpenTelemetry; request-to-worker tracing | Traceable application workflow |
| 73 | LangSmith or Langfuse; AI evaluation; token/cost/latency tracking | Evaluation and cost/latency report |
| 74 | Threat modelling; prompt injection; tool authorization; tenant isolation | Threat model and security controls |
| 75 | Security tests; audit logs; PII handling; failure injection | Security test evidence |

## Week 16 — Integration, testing and local completion

| Day | Learning and development objectives | Expected evidence |
|---|---|---|
| 76 | Unit, integration, API and contract testing consolidation | Test coverage review and integration suite |
| 77 | Database migration tests; authentication/authorization regression; ownership tests | Verified security/data-integrity paths |
| 78 | Complete user research journey and admin journey | End-to-end journey tests |
| 79 | Load testing fundamentals; performance analysis; bottleneck investigation | Measured baseline and justified improvements |
| 80 | Full regression; fresh-clone verification; Docker Compose; local release documentation | Reproducible local application release |

**April exit:** Complete local application with FastAPI, PostgreSQL, required worker/Redis components, LangGraph workflow, React UI, secured admin interface, Docker Compose, critical automated tests and operational documentation.

# May — Linux, networking, DevOps and AWS

**Days 81–100 | Four weeks | Primary outcome:** deployed, monitored and operational AREDVI.

## Week 17 — Linux, networking and Docker engineering

| Day | Learning and development objectives | Expected evidence |
|---|---|---|
| 81 | Linux filesystem; directories; users/groups; permissions and ownership | Practical Linux command exercises |
| 82 | Processes; signals; systemd; journald; SSH; environment variables; shell scripting; diagnostics | Service/process/log troubleshooting exercises |
| 83 | IP addressing; CIDR; subnets; routing; DNS; TCP/UDP; ports | Network diagnosis exercises |
| 84 | HTTP; TLS; certificates; reverse proxies; load balancers; firewalls/security groups | Connectivity and TLS troubleshooting exercises |
| 85 | Dockerfiles; layers; multi-stage builds; volumes; networks; health checks; resource limits; shutdown | Production-oriented container build and verification |

## Week 18 — AWS infrastructure and deployment

| Day | Learning and development objectives | Expected evidence |
|---|---|---|
| 86 | AWS account/security foundations; IAM; VPC; subnets; route tables; IGW; NAT; security groups | Reviewed AWS network and access design |
| 87 | ECR; ECS; Fargate; clusters; task definitions; services; container health checks | Container deployment foundation |
| 88 | ALB; listeners; target groups; TLS termination; health-check routing; scaling | Working ingress/load-balancing configuration |
| 89 | RDS PostgreSQL; database networking; backups; S3; secrets; encryption; ElastiCache concepts | Secure data/storage configuration |
| 90 | Deploy API and worker containers; connect services; CloudWatch logs; health and connectivity verification | Working AWS deployment and verification evidence |

## Week 19 — Terraform, CloudFormation and CI/CD

| Day | Learning and development objectives | Expected evidence |
|---|---|---|
| 91 | Terraform providers; resources; variables; outputs; locals; data sources; dependencies | Small reviewed Terraform configuration |
| 92 | Terraform state; locking; remote state; modules; plan/apply/destroy; drift | Controlled state and change workflow |
| 93 | Provision core AREDVI infrastructure with Terraform | Terraform-managed core infrastructure |
| 94 | CloudFormation templates; resources; parameters; outputs; intrinsic functions; change sets; rollback | Separate CloudFormation practice stack |
| 95 | GitHub Actions; jobs/steps; secrets; tests; security scans; Docker build/publish; deployment gates | Automated CI/CD pipeline |

**Ownership rule:** Terraform manages the core AREDVI infrastructure. CloudFormation is a separate practice stack. Never have both tools manage the same resources.

## Week 20 — Production operations, security and recovery

| Day | Learning and development objectives | Expected evidence |
|---|---|---|
| 96 | CloudWatch logs, metrics, dashboards, alarms and operational monitoring | Operational monitoring and alarm verification |
| 97 | ECS/worker scaling; queue depth; SQS retries; DLQ redrive; recovery | Tested processing recovery |
| 98 | IAM least privilege; KMS; secrets rotation; network segmentation; audit logging; security review | Security review and remediation evidence |
| 99 | Backup/restore; rollback; load testing; incident response; RTO/RPO concepts; runbooks | Executed recovery exercise and incident record |
| 100 | Final deployment verification; cost review; architecture walkthrough; FDE demonstration; operational handover | Final portfolio evidence and handover |

Advanced exposure includes AgentCore, EKS/Kubernetes, Lambda/API Gateway, Kinesis, multi-region and other advanced AWS topics only as time and core completion permit. They must not displace mandatory application and deployment outcomes.

**May exit:** Deployed application, Terraform-managed core infrastructure, separate CloudFormation exercise, CI/CD, monitoring, security review, backup/restore and recovery evidence.

## 6. Daily session completion contract

A session is complete only when its applicable mandatory criteria are satisfied.

For each session, record:

- Session number and date.
- Exact planned topic and task.
- Requirement and acceptance criteria.
- Architecture/design decisions.
- Concepts explained and demonstrated.
- Files/modules changed.
- Tests written and executed.
- Expected RED result and observed result, where TDD applies.
- GREEN result and refactoring.
- Integration/regression/security/evaluation tests applicable to the task.
- Actual command output or test summary.
- Remaining issues.
- Documentation and Git commit references.
- User's ability to explain the important decisions.
- Exact next session and task.

If a task is incomplete, record it as incomplete. Do not mark the session complete and do not advance the session counter.

## 7. One development session = one ChatGPT conversation

A new ChatGPT conversation is created for every numbered development session. This is a context-management practice; the repository and committed documents remain the durable source of truth.

### Start-of-session procedure

At the beginning of each new conversation:

1. Read the latest `EXECUTION_PLAN.md`.
2. Read the latest `HANDOFF.md`.
3. Read the current `ROADMAP.md`.
4. Read `ARCHITECTURE.md` when relevant to the task.
5. Read relevant `BUILD_LOG.md` entries and decision records as needed.
6. Verify the actual repository state and Git status when implementation depends on it.
7. Confirm the current session number against the handoff and execution plan.
8. State that session's exact objective and acceptance criteria.
9. Work only on that session's scope unless a dependency or defect must be resolved.

Do not rely on recollection of a previous ChatGPT thread when the repository documents or actual code can verify the state.

### End-of-session procedure

Before closing the conversation:

1. Review acceptance criteria.
2. Run and record relevant tests.
3. Record actual results, not assumed results.
4. Update `BUILD_LOG.md`.
5. Update `HANDOFF.md` with the exact next task.
6. Update `ARCHITECTURE.md` only when actual architecture changes.
7. Update `ROADMAP.md` only for genuine milestone/status changes or approved scope decisions.
8. Update `SECURITY.md` or `RUNBOOK.md` when relevant.
9. Add an ADR for significant decisions.
10. Check Git status, commit verified changes and push when appropriate.
11. Confirm whether the session is complete or remains in progress.

### Handoff minimum contents

`HANDOFF.md` must always state:

- Current session number and status.
- Actual date of the latest work.
- Current month/week in the 100-session plan.
- Completed objectives.
- Incomplete objectives.
- Current repository branch and latest commit, where known.
- Tests executed and results.
- Known issues and blockers.
- Exact next task copied from this execution plan.
- Files the next session should inspect.

## 8. Documentation ownership and update frequency

| Document | Update rule |
|---|---|
| `README.md` | Setup/usage changes; link to this execution plan |
| `ROADMAP.md` | Product scope, architecture direction, technology decisions and milestone status |
| `EXECUTION_PLAN.md` | Fixed daily curriculum; progress/status fields only; curriculum changes require explicit approval |
| `ARCHITECTURE.md` | Actual architecture and approved design changes |
| `BUILD_LOG.md` | Every development session |
| `HANDOFF.md` | Every development session |
| `SECURITY.md` | Security assumptions, controls and verification as they evolve |
| `RUNBOOK.md` | Operational procedures as they are implemented and tested |
| `DECISIONS/` | Significant architectural decisions and approved deviations |

Do not rewrite the full execution plan at the end of every day. Update the current progress/status record and handoff. Preserve the approved curriculum.

## 9. Scope and change control

The daily plan is not an invitation to add features.

A proposed new task must be classified as one of:

1. **Required dependency:** Necessary to complete an already approved task. Include it within the existing day's scope where practical.
2. **Defect or quality requirement:** Necessary to make the existing deliverable correct, secure or testable. Fix it and record it.
3. **Optional learning:** Interesting but not required. Defer it; do not expand the programme.
4. **Scope change:** Adds a product capability, public API operation, technology, infrastructure component or material learning commitment. Stop and request explicit user approval before proceeding.

The 41-operation public REST inventory, Phase 1 independence, approved stack, local-first approach and May AWS allocation remain protected.

## 10. Delay, catch-up and extension policy

- Five sessions per week is the planning baseline, not a hard weekly cap or weekday schedule.
- The user may work on weekdays, weekends, or both, according to availability.
- Sessions may be completed back-to-back; the next session can start immediately after the prior session passes its completion criteria.
- A calendar week may contain fewer or more than five completed sessions. The numbered curriculum remains exactly 100 sessions.
- Missed days pause the sequence; they do not disappear.
- Do not compress several substantial sessions into one merely to make the tracker look current.
- Use the available calendar buffer before proposing an extension.
- If the target is at risk, report the exact unfinished mandatory work, dependencies, estimated effort and recovery options.
- The user decides whether to approve an extension after May 31, 2027 or at the appropriate review point.
- No extension is automatic.
- No mandatory lesson or deliverable is silently cut to claim completion.

## 11. Completion definition

The programme is complete only when:

1. All 100 planned sessions have been completed or any formally approved revised plan has been followed.
2. The independent AREDVI application works locally.
3. The public API inventory remains at exactly 41 planned operations, unless an explicit approved change exists.
4. The approved relational model and ER diagram are documented and understood.
5. PostgreSQL persistence and migrations work.
6. External data integrations work within their documented limitations.
7. LangChain and LangGraph workflows are implemented and tested.
8. Evidence retrieval, provenance and AI evaluation are documented.
9. Authentication, authorization and admin controls are verified.
10. Background processing and reliability behaviour are tested where implemented.
11. Critical unit, integration, API, contract, database, security, AI evaluation and end-to-end tests pass.
12. The local application runs from documented setup instructions.
13. AWS deployment and infrastructure evidence are available.
14. Terraform manages the core infrastructure and the separate CloudFormation exercise is documented.
15. CI/CD, monitoring, backup/restore and operational recovery are verified.
16. `README.md`, `ROADMAP.md`, `EXECUTION_PLAN.md`, `ARCHITECTURE.md`, `BUILD_LOG.md`, `HANDOFF.md`, `SECURITY.md`, `RUNBOOK.md` and relevant ADRs accurately reflect the project.
17. The user can explain and defend the important architecture, database, security, AI, reliability, cost and deployment decisions.

A calendar date alone does not define completion. Verified deliverables do.

## 12. Current programme register

Update this section as work progresses.

| Field | Current value |
|---|---|
| Programme start | December 21, 2026 |
| Target completion | May 31, 2027 |
| Total planned sessions | 100 |
| Completed sessions | 0 — update only after verified completion |
| Current session | Day 1 |
| Current session status | In progress |
| Current month/week | January curriculum — Week 1 |
| Public REST operation limit | Exactly 41 |
| Phase 1 runtime dependency | Prohibited |
| Planning cadence | Approximately five sessions per week; flexible by availability |
| Extension | Requires explicit user approval |

**Important date note:** December 21, 2026 is the actual preparation/programme start selected by the user. The original roadmap's January–May monthly learning sequence remains the curriculum order. Day 1 is the first session in that sequence; it is not a reason to skip or reorder January's foundations.

---

## 13. Final operating commitment

The objective is not to have 100 ChatGPT conversations. The objective is to complete 100 focused, verified engineering sessions and deliver the application with the required quality.

- One numbered session per new ChatGPT conversation.
- One fixed daily objective at a time.
- Approximately five planned sessions per week for deadline planning, with fully flexible workdays.
- Weekends may be used as normal development days when the user chooses; they do not create extra curriculum sessions.
- TDD and appropriate integration testing throughout.
- Documentation and Git handoff at the end of every completed session.
- No silent scope expansion or skipped mandatory work.
- May 31, 2027 is the target completion date.
- Any extension requires explicit user approval.

**This document is the execution baseline. Follow it consistently. Do not redesign the programme during ordinary daily implementation.**

---

## 14. Detailed implementation traceability — APIs, data lifecycle and agent workflows

This section makes the 100-session curriculum operationally specific. It does not add product scope. It maps the already approved 41 public REST operations to the session in which their contract, mock implementation, persistence or real-data integration is addressed.

### 14.1 Required API implementation lifecycle

The API work follows four deliberate stages. Do not skip ahead.

| Stage | Sessions | What happens | Completion condition |
|---|---:|---|---|
| A. Inventory and contracts | 7–10 | Review all 41 approved operations; define request/response schemas, status codes, validation and error contracts. Begin with a small set of routes. | Contracts and API tests exist for the planned slice. |
| B. Mock-first application | 8–20 | Implement initial routes using deterministic in-memory/mock repositories. Learn FastAPI, routing, Pydantic, services, dependency injection, auth and tests without needing PostgreSQL. | Routes behave correctly against controlled data; tests prove success and failure cases. |
| C. Database-backed APIs | 21–34 | Design the database from product requirements, draw and defend the ERD, implement PostgreSQL schema/migrations and SQLAlchemy persistence, then replace mock repositories behind the same application contracts. | Relevant APIs read/write PostgreSQL; integration tests verify persistence and transaction behaviour. |
| D. Real provider data and AI integration | 35–60 | Ingest Yahoo Finance and SEC EDGAR data through adapters, normalize and persist it, expose persisted data through existing APIs, add evidence and assistant/research workflow integration. | API responses are derived from persisted provider data with provenance/freshness; no hard-coded mock data in the real-data path. |

**Important distinction:** Mock-first is a learning and contract-development technique, not the final data architecture. The mock repository must sit behind the same service/repository contract that the PostgreSQL implementation later fulfils. Do not build a second API or change endpoint paths when replacing mock data with PostgreSQL.

**Source-of-truth rule:** PostgreSQL is the durable source of truth. Yahoo Finance and SEC EDGAR are upstream sources. API requests must read validated persisted records; do not call Yahoo Finance or SEC EDGAR afresh for every ordinary screen/API read. Record source, retrieval time, symbol/company identity and relevant provider metadata.

### 14.2 Frozen 41-operation API inventory mapped to sessions

The paths and HTTP methods below are copied from `ROADMAP.md`. The session mapping is an implementation sequence, not a change to the API contract. A route may be specified earlier than its full production implementation.

| # | Approved operation | Planned session(s) | Implementation sequence |
|---:|---|---:|---|
| 1 | `GET /health` | 8 | First FastAPI route; mock/local process health response and route test. |
| 2 | `GET /ready` | 8, 10, 30–34 | Initially controlled readiness response; later readiness checks for configured dependencies, tested without leaking secrets. |
| 3 | `POST /auth/register` | 16 | Mock/in-memory user flow for contract learning, then PostgreSQL-backed registration after schema/persistence work. |
| 4 | `POST /auth/login` | 17 | Credential verification and access-token contract; database-backed when identity persistence is introduced. |
| 5 | `POST /auth/refresh` | 18 | Refresh-token lifecycle, rotation and reuse/revocation tests. |
| 6 | `POST /auth/logout` | 18 | Revoke the current refresh-token/session as defined by the approved contract. |
| 7 | `POST /auth/logout-all` | 18 | Revoke all sessions/tokens for the authenticated user. |
| 8 | `POST /auth/forgot-password` | 16–18 | Request/response and safe response behaviour; delivery integration only if already in approved scope. |
| 9 | `POST /auth/reset-password` | 16–18 | Reset-token validation, expiry and password update; persistence tests follow DB integration. |
| 10 | `POST /auth/verify-email` | 16–18 | Verification-token contract and lifecycle; no extra verification endpoints. |
| 11 | `GET /users/me` | 19 | Authenticated profile read; initially controlled repository, later PostgreSQL. |
| 12 | `PATCH /users/me` | 19 | Validated profile update; ownership and persistence tests. |
| 13 | `GET /stocks` | 9–10 mock; 32–35 persisted | Initially list controlled symbols; later read the supported stock/company catalogue from PostgreSQL. |
| 14 | `GET /stocks/search` | 9–10 mock; 32–35 persisted | Initially deterministic search fixtures; later query persisted stock/company records. |
| 15 | `GET /stocks/{symbol}` | 9–10 mock; 32–35 persisted | Initially fixture detail; later persisted company/stock detail. |
| 16 | `GET /stocks/{symbol}/prices` | 10 mock; 35–38 real | Initially fixture series; after ingestion, read normalized persisted price history. |
| 17 | `GET /stocks/{symbol}/fundamentals` | 10 mock; 35–38 real | Initially fixture response; later read persisted normalized fundamentals. |
| 18 | `GET /stocks/{symbol}/filings` | 10 mock; 36–38 real | Initially fixture filings; later read SEC EDGAR-derived persisted filing metadata. |
| 19 | `GET /stocks/{symbol}/events` | 10 mock; 35–38 persisted | Define event contract and controlled fixtures; later expose only supported, sourced event data. |
| 20 | `POST /research` | 15 mock; 50+ graph-backed | Initially create a controlled research-run record/response without a live agent; later start the approved LangGraph research workflow. |
| 21 | `GET /research` | 15 mock; 32–35 persisted | Initially list controlled runs; later list persisted research-run records with user scoping. |
| 22 | `GET /research/{run_id}` | 15 mock; 32–35 persisted | Initially retrieve fixture run status; later retrieve persisted execution metadata/status. |
| 23 | `GET /research/{run_id}/result` | 15 mock; 50+ graph-backed | Initially return a controlled result shape; later return the persisted completed research result. |
| 24 | `POST /research/{run_id}/cancel` | 15 contract/mock; 53–55 graph-backed | Define cancellation semantics early; later connect to actual execution cancellation where supported. |
| 25 | `GET /research/{run_id}/evidence` | 37–38 | Read evidence records associated with a persisted research run. |
| 26 | `GET /evidence/{evidence_id}` | 37–38 | Read one persisted evidence record with source/provenance metadata. |
| 27 | `POST /assistant/conversations` | 46–47 contract; 51+ persisted | Define conversation creation contract; persist conversation/thread identity with graph checkpoint integration. |
| 28 | `GET /assistant/conversations` | 46–47 contract; 51+ persisted | List the authenticated user's persisted conversations. |
| 29 | `GET /assistant/conversations/{id}` | 46–47 contract; 51+ persisted | Retrieve conversation metadata/history under ownership checks. |
| 30 | `DELETE /assistant/conversations/{id}` | 46–47 contract; 51+ persisted | Delete/archive according to the approved data lifecycle; test ownership. |
| 31 | `POST /assistant/conversations/{id}/messages` | 47–50; 51+ persisted | Submit a message to the graph workflow; later persist messages and graph thread state. |
| 32 | `GET /assistant/conversations/{id}/stream` | 45, 50; 51+ integrated | SSE contract and streaming tests; stream graph/model events without adding another endpoint. |
| 33 | `POST /watchlists` | 32–34 | Implement using the approved user/watchlist/stock relationships and PostgreSQL. |
| 34 | `GET /watchlists` | 32–34 | Read the authenticated user's persisted watchlists. |
| 35 | `GET /watchlists/{id}` | 32–34 | Read one owned watchlist and its stocks. |
| 36 | `DELETE /watchlists/{id}` | 32–34 | Delete an owned watchlist under the approved referential-integrity rules. |
| 37 | `POST /watchlists/{id}/stocks` | 32–34 | Add a supported stock to an owned watchlist; test duplicate and invalid references. |
| 38 | `DELETE /watchlists/{id}/stocks/{symbol}` | 32–34 | Remove the stock/watchlist association; test missing association and ownership. |
| 39 | `POST /admin/ingestion/jobs` | 38–40 | Define and implement the approved ingestion-job trigger contract; admin-only. |
| 40 | `GET /admin/ingestion/jobs` | 38–40 | List persisted ingestion jobs with status/filter contract; admin-only. |
| 41 | `GET /admin/ingestion/jobs/{job_id}` | 38–40 | Retrieve persisted job detail/status/failure information; admin-only. |

**Inventory control:** The API paths above are the complete public REST inventory. Do not add endpoints for convenience. If a required behaviour appears to need a new public route, stop and ask for approval before changing the inventory. Prefer the existing route, an internal service, a graph tool, or a worker operation where appropriate.

### 14.3 Backend and data work — day-by-day implementation gates

| Session | Concrete engineering task | Data/API mode | Required verification or gate |
|---:|---|---|---|
| 6 | Understand HTTP request/response lifecycle, methods, status codes, headers, JSON and error responses. | No persistence | Explain a request from client to route and back. |
| 7 | Walk through and freeze all 41 operations from `ROADMAP.md`; document method, path, purpose, auth requirement, request/response and error cases. | Contract only | Confirm exactly 41; no new path or method. |
| 8 | Create FastAPI app and router structure; implement `/health` and `/ready`. | Mock/local | HTTPX tests for success and readiness failure. |
| 9 | Implement stock catalogue routes `/stocks`, `/stocks/search`, `/stocks/{symbol}` using deterministic fixture data. | Mock | Tests for known symbol, unknown symbol, search and validation. |
| 10 | Define and test market-data response schemas for prices, fundamentals, filings and events; implement controlled fixture responses. | Mock | API contract tests; fixtures clearly labelled as test data. |
| 11 | Establish modular-monolith boundaries: API/router, application service, domain concepts and infrastructure adapters. | Mock | Routes do not contain business logic or provider calls. |
| 12 | Introduce dependency injection and service/repository contracts; inject a mock repository. | Mock | Unit tests can replace repository without changing route contracts. |
| 13 | Move stock/company and market-data behaviour into application services; map domain results to response schemas. | Mock | Service unit tests plus route tests; verify errors are translated consistently. |
| 14 | Learn sync/async and blocking I/O; implement the approved async boundaries without adding background infrastructure prematurely. | Mock | Async route/service tests; explain what must not block the event loop. |
| 15 | Define the research-run lifecycle and implement mock `/research` create/list/get/result/cancel operations. | Mock | Tests for queued/running/completed/failed/cancelled contract states as agreed; no real agent yet. |
| 16 | Implement registration and password-storage foundations; define safe forgot/reset/verify token contracts. | Initially mock, then DB-backed | Never store plaintext passwords; tests cover invalid input and duplicate identity behaviour. |
| 17 | Implement login and access-token creation/verification. | Identity persistence introduced in DB stage if not yet ready | Tests for valid/invalid credentials, invalid signature and expiry. |
| 18 | Implement refresh, logout and logout-all token lifecycle. | Persistence-backed when schema exists | Tests for rotation, revocation, reuse and expired tokens. |
| 19 | Implement GET/PATCH `/users/me` with validation and authenticated ownership. | Mock repository initially; PostgreSQL later | Tests prevent reading/updating another user's profile. |
| 20 | Complete security integration: protected routes, RBAC, admin-only boundaries and regression. | Mock or current persistence adapter | Tests for unauthenticated, authenticated user and admin access. |
| 21 | Translate product requirements and API payloads into data requirements; identify entities and ownership. | Database design | Entity list with purpose and attributes; no ORM generation. |
| 22 | Define relationships, cardinality, optionality and lifecycle for user, stock/company, price/fundamental/filing/event, research, evidence, watchlist and ingestion concepts as supported by requirements. | Database design | Relationship inventory with reasons. |
| 23 | Choose primary/foreign/candidate/composite keys and junction tables; specify uniqueness and referential integrity. | Database design | Key matrix and duplicate/ownership cases. |
| 24 | Draw the AREDVI ERD manually; explain each relationship and deletion behaviour. | Database design | User can defend the ERD before implementation. |
| 25 | Normalize and review the logical model; resolve duplication and update anomalies; approve physical-design direction. | Database design | ERD and logical schema reviewed and signed off before ORM work. |
| 26 | Create PostgreSQL database/schema; learn data types, constraints and schema inspection. | Real database, initially learning schema | SQL exercises; no mass ORM generation. |
| 27 | Write SQL CRUD/filter/sort/NULL queries for the approved entities. | Real PostgreSQL | Queries run against local PostgreSQL and results are understood. |
| 28 | Write joins, aggregation, grouping, subqueries and CTEs for AREDVI use cases. | Real PostgreSQL | Explain result cardinality and query behaviour. |
| 29 | Exercise transactions, ACID, isolation, MVCC, locks and rollback. | Real PostgreSQL | Demonstrate commit, rollback and a concurrency case. |
| 30 | Add indexes where justified; inspect EXPLAIN plans; practise backup/restore and connection pooling concepts. | Real PostgreSQL | Capture query-plan evidence and verify a restore exercise. |
| 31 | Learn SQLAlchemy engine, connection, session lifecycle and transaction ownership. | PostgreSQL | Session tests and clear explanation of session scope. |
| 32 | Map approved entities/relationships to ORM models; implement stock/company, user, watchlist and research persistence slices. | PostgreSQL | ORM mapping and integration tests against a real test database. |
| 33 | Implement repository/unit-of-work boundaries and migrate watchlist and user-profile APIs from mock to PostgreSQL. | PostgreSQL-backed API | API tests prove create/read/update/delete persistence across sessions. |
| 34 | Add Alembic migrations and migrate remaining applicable mock-backed API slices, including research-run/evidence/job records as their approved model is ready. | PostgreSQL-backed API | Fresh database upgrade and supported downgrade/rollback tests. |
| 35 | Build Yahoo Finance adapter; retrieve a small approved symbol set; parse, validate, normalize and persist price/fundamental data. | Real provider → PostgreSQL | Adapter tests, provider error tests, provenance/freshness checks and persisted API response tests. |
| 36 | Integrate SEC EDGAR CIK/filing/XBRL retrieval and normalize supported filing/fundamental data. | Real provider → PostgreSQL | Validated SEC data, fair-access headers/rate limits and source metadata. |
| 37 | Implement ingestion deduplication/idempotency and evidence/provenance records; expose existing evidence and stock data routes from PostgreSQL. | Persisted real data | Re-running ingestion does not create unintended duplicates; evidence links to source records. |
| 38 | Implement batch/incremental ingestion and the three existing admin ingestion-job operations. | Real provider + PostgreSQL | Admin authorization, job status lifecycle and failure tests. |
| 39 | Add Redis only for a demonstrated cache/temporary-state use case; define TTL and invalidation. | Real infrastructure locally | Tests prove cache behaviour and database remains source of truth. |
| 40 | Containerize API/database/Redis/worker components as justified; verify clean startup, readiness and migrations. | Local integrated system | Fresh local environment starts reproducibly; no hidden dependency on developer machine. |

**Important sequencing note:** Days 16–20 teach authentication and authorization before the full database module. Use a deliberately replaceable test repository if the final identity schema is not yet available. Do not compromise the Day 21–25 database-first requirement by quietly creating a production schema early. The database-backed identity implementation is finalized when the approved model and migrations are ready.

### 14.4 LangChain and LangGraph — explicit workflow sequence

The LangGraph work is not an open-ended agent experiment. It implements a bounded research workflow using the persisted AREDVI data and approved tools.

| Session | Workflow concept | AREDVI exercise and expected behaviour |
|---:|---|---|
| 41 | LLM request lifecycle, tokens and context | Call the selected model with a small controlled research question; inspect token/context behaviour. |
| 42 | Prompt/context engineering and structured output | Define the research task instructions and a validated output shape; distinguish evidence from inference. |
| 43 | Pydantic schemas and tool contracts | Define typed inputs/outputs for research steps and tools; reject malformed tool arguments. |
| 44 | LangChain models, prompts and tools | Connect the approved model provider and expose narrowly scoped read-only AREDVI data tools. |
| 45 | Streaming, rate limits, retries and cost/evaluation data | Test provider failure handling, streaming and token/cost observations. |
| 46 | StateGraph and typed state | Define the shared research state: symbol, question, collected evidence, intermediate findings, errors and final result. |
| 47 | Nodes, edges, START/END; sequential execution | Build the first simple sequential graph: validate request → load persisted stock data → gather evidence → produce a structured draft → validate result. Each node has a clear input/output/state-update contract. |
| 48 | Conditional edges and reducers | Route based on missing data, evidence sufficiency or validation result; test each branch and state merge. |
| 49 | Command, Send, cycles and termination | Add bounded retry/clarification routing where justified; prove termination and recursion limits. |
| 50 | First complete research graph | Integrate the sequential workflow end-to-end using persisted AREDVI data; test successful and insufficient-evidence outcomes. This is the first complete graph, not the final multi-agent design. |
| 51 | Checkpointing and thread IDs | Persist graph state and associate it with a stable execution/thread identifier; verify state survives process restart using the selected checkpointer. |
| 52 | Human-in-the-loop interrupt and resume | Pause before a consequential or approval-required step; persist the interrupt/checkpoint, accept an authorized human decision, resume the same thread and test invalid/duplicate/stale decisions. |
| 53 | Retry, timeout and recovery boundaries | Define which nodes may retry, timeout behaviour, cancellation boundaries and failure propagation; avoid retrying non-idempotent actions blindly. |
| 54 | Parallel execution and fan-out/fan-in | Run independent evidence-gathering branches concurrently (for example, market data and filing/fundamental evidence); isolate branch state, aggregate results deterministically and handle partial branch failure. |
| 55 | Supervisor, delegation and multi-agent boundaries | Only now introduce specialist roles and supervisor/handoff if a measured need exists; define permissions, shared-state contracts, stopping conditions and agent limits. |
| 56 | Embeddings and chunking | Prepare supported filing/research text for retrieval; record chunk/source identity. |
| 57 | pgvector and similarity retrieval | Store/query embeddings with metadata filters and tests; do not replace relational truth with vectors. |
| 58 | Hybrid retrieval, reranking and provenance | Combine keyword/vector retrieval where useful; preserve evidence identifiers and citations through every transformation. |
| 59 | RAG, memory and MCP/tool integration | Ground answers in retrieved persisted evidence; distinguish conversation memory, graph checkpoints and durable business records. Add only justified tool integration. |
| 60 | AI evaluation and regression | Evaluate factual grounding, citation correctness, unsupported claims, insufficient evidence, consistency, latency and cost using a versioned dataset. |

**Graph pattern order is fixed for this baseline:**
- Sequential graph: Day 47, completed and integrated by Day 50.
- Conditional routing: Day 48.
- Bounded cycles/retry routing: Day 49.
- Durable checkpointing: Day 51.
- Human interrupt/approval/resume: Day 52.
- Parallel fan-out/fan-in: Day 54.
- Supervisor/multi-agent orchestration: Day 55.

Do not move parallel execution or human interrupts earlier simply because they are familiar from Phase 1. Phase 1 knowledge may accelerate understanding, but Phase 2 must implement and test these capabilities with LangGraph itself. Do not import or depend on the Phase 1 runtime.

### 14.5 How we will prevent drift in every new ChatGPT session

At the beginning of each session, the assistant must:

1. Read `EXECUTION_PLAN.md` and identify the current numbered session.
2. Read `HANDOFF.md` and verify the previous session's actual completion evidence.
3. Check the relevant `ROADMAP.md` API operation(s), data model or graph requirement.
4. State the session's exact scope, including API paths or graph behaviour where applicable.
5. Identify prerequisites and explicitly state what is out of scope for the day.
6. Work test-first for implementation tasks.
7. Stop at the session's acceptance criteria; do not add adjacent endpoints or technologies.

At the end of each session, update `BUILD_LOG.md` and `HANDOFF.md` with:
- numbered session and actual calendar date;
- API operation(s), data entities or graph nodes touched;
- mock versus PostgreSQL versus external-provider data mode;
- tests and observed results;
- incomplete work and blockers;
- exact next session objective.

**No session is complete because its topic was discussed.** It is complete only when its agreed implementation/evidence and tests are verified. If the session remains incomplete, the next conversation continues that same session number.

### 14.6 Flexible session calendar — no weekday lock

The session sequence is strictly numbered, but the calendar is flexible.

Examples:
- If Day 1 is completed on Monday and Day 2 on Tuesday, Day 3 may begin Wednesday.
- If the user completes five sessions by Thursday, Day 6 may begin Friday; it does not have to wait until the following Monday.
- The user may complete Day 6 and Day 7 on a weekend if available.
- If the user is unavailable for several days, the current unfinished session simply waits. The next available day resumes it.
- A session completed on a weekend counts exactly once, like any other session.
- No calendar day automatically advances the session number.

The target date remains May 31, 2027. The planning assumption of roughly five sessions per week is used to monitor deadline risk. If actual completion pace threatens the deadline, report the gap and remaining work; do not silently omit required deliverables or extend the deadline.

