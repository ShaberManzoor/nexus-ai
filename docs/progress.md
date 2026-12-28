# NexusAI — Engineering Progress Log

## Day 1 — Backend Engineering Foundation

### Objective

Establish a reproducible Python backend foundation using FastAPI and professional software engineering practices.

### Implementation

- Initialized the Python project using uv.
- Configured Python 3.12 and project dependencies.
- Established the initial backend directory structure.
- Configured FastAPI and Uvicorn.
- Implemented a modular API router.
- Created the GET /health endpoint.
- Successfully started the local development server.

### Technical Decisions

| Decision         | Reason                                                               |
| ---------------- | -------------------------------------------------------------------- |
| Python           | Strong backend and AI development ecosystem                          |
| FastAPI          | Type hints, request validation and automatic API documentation       |
| uv               | Dependency management and reproducible environments                  |
| Modular monolith | Reduces initial complexity while maintaining clear module boundaries |
| APIRouter        | Separates endpoint responsibilities from application initialization  |

### Bug Encountered

**Issue:** GET /health returned HTTP 500 Internal Server Error.

**Root cause:** The endpoint returned a Python set instead of a dictionary, resulting in a FastAPI ResponseValidationError.

**Resolution:** Corrected the return value to a dictionary.

**Learning:** Python type hints are not generally enforced by the interpreter at runtime. FastAPI performs response validation, while static analysis tools such as mypy can detect incompatible return types before execution.

### Concepts Covered

- Python virtual environments
- Dependency management and lockfiles
- Python sets versus dictionaries
- Type hints and response validation
- ASGI and Uvicorn
- API routing
- Separation of concerns
- Stack trace debugging

### Verification

- [x] Application startup
- [x] Health endpoint bug corrected
- [x] HTTP 200 response verified
- [x] Pytest checks passed
- [x] Ruff checks passed
- [x] mypy checks passed

### Next Steps

- Introduce centralized application configuration.
- Implement a versioned application information endpoint.
- Establish a feature-branch development workflow.
- Prepare the foundation for database integration.

### Dependency Maintenance

**Issue:** Starlette TestClient generated a deprecation warning when using httpx.

**Resolution:** Replaced the deprecated testing dependency with httpx2.

**Learning:** Transitive dependencies can introduce compatibility issues. Deprecation warnings should be investigated proactively to reduce technical debt and prevent future dependency upgrades from breaking the application.

**Verification:** All automated tests and code quality checks passed after the dependency change, with warnings treated as errors.


## Day 2 — Centralized Configuration and API Versioning

### Objective

Introduce validated application configuration, dependency injection, isolated application initialization and versioned API contracts.

### Implementation

- Introduced Pydantic Settings for centralized configuration.
- Added environment variable and dotenv support.
- Implemented the application factory pattern.
- Stored validated configuration in application state.
- Created a reusable configuration dependency provider.
- Implemented the GET /api/v1/info endpoint.
- Introduced a typed Pydantic response model.
- Added configuration and API tests.

### Technical Decisions

| Decision                         | Reason                                                   |
| -------------------------------- | -------------------------------------------------------- |
| Pydantic Settings                | Typed and validated external configuration               |
| Application factory              | Isolated application instances and improved testability  |
| Environment variable prefix      | Avoid naming collisions                                  |
| Application-scoped configuration | Reuse validated settings without repeated initialization |
| Dependency injection             | Reduce coupling and improve testability                  |
| URL-based API versioning         | Support evolving API contracts                           |
| Pydantic response model          | Establish an explicit response contract                  |

### Concepts Learned

- Environment variables and configuration precedence
- Fail-fast validation
- Application factory pattern
- Dependency injection
- Python Literal, Annotated and union types
- Static type casting
- Test isolation using monkeypatch
- API versioning and backward compatibility

### Verification

- [x] Environment configuration loads correctly
- [x] Invalid configuration is rejected
- [x] Application factory tests pass
- [x] Existing health endpoint works
- [x] Versioned information endpoint works
- [x] Pytest passes without warnings
- [x] Ruff and mypy checks pass
- [x] Local secrets are excluded from Git

### Bugs Encountered

**Issue:** Application information endpoint test failed.

**Root cause:** Compared response.json method reference
with a dictionary instead of calling response.json().

**Resolution:** Invoked the method to retrieve parsed JSON.

**Learning:** Python methods are callable objects.
Referencing a method does not execute it.

### Next Steps

- Introduce application lifecycle management.
- Design our document management domain.
- Prepare PostgreSQL integration.
