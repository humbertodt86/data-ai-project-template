# ADR-001: Standardized Python Quality, Security & Container Stack

- **Status:** Accepted
- **Date:** 2026-12-01

## Context

New Data & AI portfolio repositories need consistent dependency resolution, static checks, secret scanning, and container packaging without repeating boilerplate setup per project.

## Decision

Standardize the repository template on:

1. **Package management:** `uv` (`pyproject.toml` + `uv.lock`) for fast deterministic installs locally and in CI.
2. **Code quality:** `ruff` (lint + formatting) and `mypy --strict` (static typing), enforced in GitHub Actions.
3. **Testing:** `pytest` + `pytest-cov` separating `unit`, `contract`, and `integration` markers with an 80% coverage floor.
4. **Secret scanning:** `gitleaks` running on full git history in CI.
5. **Container delivery:** Multi-stage `Dockerfile` running as non-root `appuser`, published to GitHub Container Registry (`ghcr.io`) on merges to `main` and version tags.

## Alternatives Considered

- **Poetry + Flake8 + Black + Isort:** Slower CI cold starts and fragmented tool configuration.
- **Managed vector database in template:** Unnecessary fixed cost and operational overhead for a base template; local Docker Compose uses `pgvector/pgvector:pg16`.

## Consequences

- Every project created from this template starts with automated CI/CD, strict typing, and secret governance in seconds.
- Contributors and AI agents must keep `uv run ruff`, `uv run mypy`, `uv run pytest`, `README.md` Mermaid diagrams, and `docs/adr/` synchronized.
