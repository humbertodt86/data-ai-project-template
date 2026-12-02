## Summary

<!-- What changed and why? -->

## Architecture & Docs-as-Code Checklist

- [ ] Updated Mermaid architecture diagram in `README.md` / `docs/architecture.md` (if data flow or components changed)
- [ ] Added or updated ADR in `docs/adr/` (if an architectural or tooling decision was made)

## Quality & Security Checklist

- [ ] Tests written/updated first (TDD) and passing locally (`uv run pytest`)
- [ ] Linting, formatting, and typing pass (`uv run ruff check .`, `uv run ruff format --check .`, `uv run mypy src tests`)
- [ ] No secrets, tokens, or `.env` files included
