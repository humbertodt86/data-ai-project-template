# Data & AI Project Template

[![CI / CD](https://github.com/humbertodt86/data-ai-project-template/actions/workflows/ci.yml/badge.svg)](https://github.com/humbertodt86/data-ai-project-template/actions/workflows/ci.yml)
![Python 3.12+](https://img.shields.io/badge/python-3.12%2B-3776AB?logo=python&logoColor=white)
![uv](https://img.shields.io/badge/uv-managed-DE5FE9)
![Ruff](https://img.shields.io/badge/ruff-lint%20%26%20format-D7FF64)
![Mypy](https://img.shields.io/badge/mypy-strict-2A6DB2)

Production-ready template repository for Data Engineering and Applied AI projects, configured for **uv**, **Ruff**, **Mypy**, **Pytest**, **Gitleaks**, **Docker / GHCR**, and **Docs-as-Code**.

---

## Architecture

```mermaid
flowchart LR
    Dev["Developer / Antigravity"] -->|PR & Push| CI["GitHub Actions (uv + Ruff + Mypy + Pytest + Gitleaks)"]
    CI -->|Build & Push| GHCR["GitHub Container Registry (GHCR)"]
    App["Python Service / Pipeline (src/app)"] -->|Analytical Queries| DuckDB[("DuckDB Local")]
    App -->|OLTP & Vectors| Postgres[("PostgreSQL + pgvector")]
```

- Detailed architecture notes: [docs/architecture.md](docs/architecture.md)
- Architecture Decision Records: [ADR-001: Template Stack](docs/adr/ADR-001-template-stack.md)

---

## Project Structure

```text
├── .github/
│   ├── workflows/ci.yml           # Ruff + Mypy + Pytest + Gitleaks + GHCR Docker
│   └── PULL_REQUEST_TEMPLATE.md
├── docs/
│   ├── adr/                       # Architecture Decision Records
│   └── architecture.md            # System architecture & ADR index
├── infra/
│   └── docker-compose.yml         # Local PostgreSQL + pgvector
├── src/app/                       # Application & pipeline code
├── tests/                         # Pytest unit & contract/eval tests
├── AGENTS.md                      # Project-level AI harness rules
├── Dockerfile                     # Multi-stage non-root build with uv
├── pyproject.toml                 # Unified config: uv, Ruff, Mypy, Pytest
└── .env.example                   # Safe environment variable template
```

---

## Quickstart

```bash
# 1. Install dependencies
uv sync --dev

# 2. Run quality & test checks
uv run ruff check .
uv run ruff format --check .
uv run mypy src tests
uv run pytest --cov=src --cov-report=term-missing

# 3. Start local PostgreSQL + pgvector (optional)
docker compose -f infra/docker-compose.yml up -d
```

> Repository configured as a GitHub Template (`Settings -> Template repository`) for `humbertodt86/data-ai-project-template`.
