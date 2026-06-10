# Architectural Pattern Catalog
*SWEBOK Chapter 2.2: Architecture Patterns, Styles, and Reference Architectures*

This catalog documents the architectural styles and design patterns utilized in this codebase, explaining when and why they are applied.

---

## 1. Primary Architectural Styles

### 1.1 Layered (N-Tier) Architecture
* **Description:** Organizes the system into hierarchical layers where each layer provides services to the layer above it and uses services from the layer below it.
* **Layers:**
  1. Presentation Layer (UI / API Router)
  2. Business Logic Layer (Services)
  3. Data Access Layer (Repositories / Databases)
* **Rationale:** Decouples business logic from external frameworks, improving maintainability and testability.
* **Reference:** Applied in our base API routers.

### 1.2 Publish-Subscribe (Event-Driven)
* **Description:** Decouples message producers (publishers) from message consumers (subscribers) using a central event message broker.
* **Rationale:** Asynchronously dispatches slow background operations (e.g. notifications, logging).
* **Reference:** Mapped in [ADR_TEMPLATE.md](file:///Ubuntu/home/sensei/ecosystem-project/project-structure-1/architecture/adrs/ADR_TEMPLATE.md).

---

## 2. Core Design Patterns

### 2.1 Repository Pattern
* **Intent:** Decouples domain logic from database access operations.
* **Benefits:**
  - Allows swapping database backends (e.g. SQLite for testing, PostgreSQL for production).
  - Centralizes query structures for easier performance monitoring.

### 2.2 Dependency Injection (DI)
* **Intent:** Injects dependent services at runtime rather than hardcoding component creation.
* **Benefits:**
  - Facilitates writing mocks and unit tests (e.g., mocking database connections in tests).
