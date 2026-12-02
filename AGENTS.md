# Project Engineering Rules

1. **Plan First:** Draft or update `docs/architecture.md` before implementing non-trivial changes in `src/`.
2. **TDD Required:** Write failing tests in `tests/` (`unit` or `contract`) before production code, and verify with `uv run pytest`.
3. **Quality Gate:** Run `uv run ruff check .`, `uv run ruff format --check .`, and `uv run mypy src tests` before finishing.
4. **Security:** Never hardcode credentials or commit `.env`. Document new environment variables in `.env.example`.
5. **Docs-as-Code:** No task is complete until the Mermaid diagram in `README.md` / `docs/architecture.md` and relevant ADRs in `docs/adr/` are updated.
