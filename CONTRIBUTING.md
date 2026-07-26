# Contributing

The single source of truth for how this repo is worked on — branching, commits, PRs, testing, and design-decision records. `CLAUDE.md` points here instead of repeating any of it; keep it that way when either file changes.

## Workflow

[GitHub Flow](https://docs.github.com/en/get-started/using-github/github-flow): `main` is always in a working state. All changes land via pull request — branch protection blocks direct pushes to `main`, including for the repo owner.

1. Branch off `main`.
2. Commit as you go.
3. Open a PR (template fills in automatically).
4. Merge once CI is green (see below).
5. Delete the branch after merge.

## Branch naming

`<type>/<short-description>`, e.g. `feat/search-tool-schema`, `fix/embedding-dimension-mismatch`, `chore/ci-setup`.

Types: `feat`, `fix`, `chore`, `docs`, `refactor`, `test`, `ci`.

## Commit messages — Conventional Commits

`<type>(<scope>): <summary>`, imperative mood, e.g. `feat(tools): add search_knowledge_base schema`. Same type list as branch naming. Body explains *why*, not what — the diff already shows what changed.

## Pull requests

One logical change per PR. Squash merge, so `main` history stays one commit per PR — that history should read as a changelog, not a session transcript.

## Code review

Solo project — branch protection requires a PR but not another human's approval (0 required reviews). The PR step still forces a second look at your own diff via the GitHub UI before it lands, rather than trusting the first draft. Reviews from others are welcome if this repo ever gets contributors.

## Testing & CI

- `pip install -r requirements-dev.txt` for `pytest`/`ruff` on top of runtime deps (`requirements.txt` stays deployment-only).
- Tests: `pytest`, run locally before opening a PR. External calls (Postgres, Ollama) are mocked — see `tests/test_search_knowledge_base.py` for the pattern.
- Lint: `ruff check .`, run locally before opening a PR.
- Both run automatically on every PR via `.github/workflows/ci.yml`.

## Design decisions

Any non-trivial technical decision gets a numbered ADR in `docs/adr/` (template: `docs/adr/template.md`) — not just a PR description or a conversation that disappears. "Non-trivial" means: a reasonable interview question about this project would ask "why did you choose X."

## Secrets

Read-only Postgres credentials go in `.env` (gitignored, never committed). `.env.example` documents the shape only, no real values. This server only ever holds read-only credentials scoped to the tables it needs — never the application database's write credentials.

## Engineering principles

- Ship over theorize: depth over breadth, no speculative abstractions for requirements that don't exist yet.
- Be honest in docs about what doesn't work well (e.g. weak retrieval on certain query types) rather than smoothing it over.
