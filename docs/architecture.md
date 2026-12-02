# Architecture Overview

## System Diagram

```mermaid
flowchart LR
    Dev["Developer / Antigravity"] -->|PR & Push| CI["GitHub Actions (uv + Ruff + Mypy + Pytest + Gitleaks)"]
    CI -->|Build & Push| GHCR["GitHub Container Registry (GHCR)"]
    App["Python Service / Pipeline (src/app)"] -->|Analytical Queries| DuckDB[("DuckDB Local")]
    App -->|OLTP & Vectors| Postgres[("PostgreSQL + pgvector")]
```

## Architecture Decision Records (ADRs)

| ID | Title | Status |
| --- | --- | --- |
| [ADR-001](./adr/ADR-001-template-stack.md) | Standardized Python Quality, Security & Container Stack | Accepted |
