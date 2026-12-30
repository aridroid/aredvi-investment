
# AREDVI Phase 2 — API Contract Inventory

## 1. Purpose

This document records the approved public REST API operations for AREDVI Phase 2.

The API inventory is derived from `ROADMAP.md` and must remain within the approved scope of exactly 41 operations.

## 2. Scope and rules

- Total approved public REST operations: 41.
- Do not add or change endpoints without explicit approval.
- Internal Python functions, services, database queries, provider adapters and worker operations are not public REST endpoints.
- Document request schemas, response schemas, authentication requirements and error cases as they are formally defined.
- Do not invent or assume undocumented contract details.

## 3. API inventory

### 3.1 Health and System — 2 operations

| # | Method | Endpoint | Purpose |
|---:|---|---|---|
| 1 | GET | `/health` | Check whether the application process is running. |
| 2 | GET | `/ready` | Check whether the application is ready to serve requests. |

**Contract details:** Request parameters, response schemas, authentication requirements and error cases will be specified during API contract development.


### 3.2 Authentication — 8 operations

| # | Method | Endpoint | Purpose |
|---:|---|---|---|
| 3 | POST | `/auth/register` | Register a new user. |
| 4 | POST | `/auth/login` | Authenticate a user. |
| 5 | POST | `/auth/refresh` | Refresh an access token. |
| 6 | POST | `/auth/logout` | Log out the current session. |
| 7 | POST | `/auth/logout-all` | Log out all user sessions. |
| 8 | POST | `/auth/forgot-password` | Request a password reset. |
| 9 | POST | `/auth/reset-password` | Reset the user's password. |
| 10 | POST | `/auth/verify-email` | Verify the user's email address. |

**Contract details:** Request and response schemas, token lifecycle, authentication requirements and error cases will be defined during API contract development.

### 3.3 User Profile — 2 operations

| # | Method | Endpoint | Purpose |
|---:|---|---|---|
| 11 | GET | `/users/me` | Retrieve the authenticated user's profile. |
| 12 | PATCH | `/users/me` | Partially update the authenticated user's profile. |

**Contract details:** Profile fields, validation rules, response schemas and authorization requirements will be defined during API contract development.

### 3.4 Stocks and Companies — 3 operations

| # | Method | Endpoint | Purpose |
|---:|---|---|---|
| 13 | GET | `/stocks` | Retrieve the stock catalogue. |
| 14 | GET | `/stocks/search` | Search for stocks and companies. |
| 15 | GET | `/stocks/{symbol}` | Retrieve details of a specific stock. |

**Contract details:** Search parameters, pagination, response schemas, validation and error cases will be defined during API contract development.

### 3.5 Market Data — 4 operations

| # | Method | Endpoint | Purpose |
|---:|---|---|---|
| 16 | GET | `/stocks/{symbol}/prices` | Retrieve historical stock price data. |
| 17 | GET | `/stocks/{symbol}/fundamentals` | Retrieve company financial fundamentals. |
| 18 | GET | `/stocks/{symbol}/filings` | Retrieve company filings. |
| 19 | GET | `/stocks/{symbol}/events` | Retrieve stock-related events. |

**Contract details:** Supported query parameters, date ranges, response schemas, data freshness and error cases will be defined during API contract development.

### 3.6 Research — 5 operations

| # | Method | Endpoint | Purpose |
|---:|---|---|---|
| 20 | POST | `/research` | Start a new research run. |
| 21 | GET | `/research` | List research runs. |
| 22 | GET | `/research/{run_id}` | Retrieve a specific research run. |
| 23 | GET | `/research/{run_id}/result` | Retrieve the research result. |
| 24 | POST | `/research/{run_id}/cancel` | Request cancellation of a research run. |

**Contract details:** Research input, execution states, result schemas, cancellation behaviour and error cases will be defined during API contract development.

### 3.7 Evidence — 2 operations

| # | Method | Endpoint | Purpose |
|---:|---|---|---|
| 25 | GET | `/research/{run_id}/evidence` | Retrieve evidence associated with a research run. |
| 26 | GET | `/evidence/{evidence_id}` | Retrieve a specific evidence record. |

**Contract details:** Evidence metadata, source references, provenance, response schemas and error cases will be defined during API contract development.

### 3.8 AI Assistant — 6 operations

| # | Method | Endpoint | Purpose |
|---:|---|---|---|
| 27 | POST | `/assistant/conversations` | Create a new assistant conversation. |
| 28 | GET | `/assistant/conversations` | List assistant conversations. |
| 29 | GET | `/assistant/conversations/{id}` | Retrieve a specific conversation. |
| 30 | DELETE | `/assistant/conversations/{id}` | Delete a conversation. |
| 31 | POST | `/assistant/conversations/{id}/messages` | Submit a message to a conversation. |
| 32 | GET | `/assistant/conversations/{id}/stream` | Stream assistant responses using Server-Sent Events (SSE). |

**Contract details:** Conversation ownership, message schemas, streaming event format, lifecycle and error cases will be defined during API contract development.

### 3.9 Watchlists — 6 operations

| # | Method | Endpoint | Purpose |
|---:|---|---|---|
| 33 | POST | `/watchlists` | Create a new watchlist. |
| 34 | GET | `/watchlists` | List watchlists. |
| 35 | GET | `/watchlists/{id}` | Retrieve a specific watchlist. |
| 36 | DELETE | `/watchlists/{id}` | Delete a watchlist. |
| 37 | POST | `/watchlists/{id}/stocks` | Add a stock to a watchlist. |
| 38 | DELETE | `/watchlists/{id}/stocks/{symbol}` | Remove a stock from a watchlist. |

**Contract details:** Watchlist ownership, stock membership, request/response schemas, duplicate handling and error cases will be defined during API contract development.

### 3.10 Admin and Ingestion — 3 operations

| # | Method | Endpoint | Purpose |
|---:|---|---|---|
| 39 | POST | `/admin/ingestion/jobs` | Create an ingestion job. |
| 40 | GET | `/admin/ingestion/jobs` | List ingestion jobs. |
| 41 | GET | `/admin/ingestion/jobs/{job_id}` | Retrieve a specific ingestion job. |

**Contract details:** Admin authorization, job input, job lifecycle, status responses and error cases will be defined during API contract development.
## 4. Inventory Verification

| API Domain | Approved Operations |
|---|---:|
| Health and System | 2 |
| Authentication | 8 |
| User Profile | 2 |
| Stocks and Companies | 3 |
| Market Data | 4 |
| Research | 5 |
| Evidence | 2 |
| AI Assistant | 6 |
| Watchlists | 6 |
| Admin and Ingestion | 3 |
| **Total** | **41** |

**Verification status:** All 41 approved operations have been recorded from the ROADMAP.md inventory.

**Scope status:** No additional public REST operations have been introduced.