# CLAUDE.md

Instructions for any Claude Code session working in this repo.

## What this project is

`kb-mcp-server` is a standalone Python MCP (Model Context Protocol) server. It reads the same Postgres + pgvector database that the sibling Rails app [`rag-mvp`](https://github.com/umar3990/rag-mvp) fills with document chunks and embeddings, and exposes that knowledge base to any MCP-compatible client (Claude Desktop, Claude Code) as tools.

It connects to Postgres with its **own read-only credentials** — never the Rails app's. It does not generate answers itself; it returns raw matching chunks and lets the calling LLM reason over them.

Two tools, deliberately kept small:
- `search_knowledge_base` — vector-similarity search over document chunks, given a query string
- `list_documents` — enumerate what documents exist in the knowledge base

Transport: **stdio** (local dev, no network/auth needed — see `docs/adr/0001-stdio-transport.md`).

## Engineering conventions (read before writing code)

- Explain the rationale for non-obvious design choices — as an ADR in `docs/adr/` for anything non-trivial (template at `docs/adr/template.md`), not just an inline comment that rots.
- Keep implementation and design decisions owned by Umar; use this file for shared project context, not as a substitute for code review.
- Plumbing (project scaffolding, config files, dependency installs) can be handled directly without ceremony.
- Ship over theorize — depth over breadth, no speculative abstractions for requirements that don't exist yet.
- Be honest in docs/READMEs about what doesn't work well yet (e.g. weak retrieval on certain query types) rather than smoothing it over.

## Status

Scaffolding phase. No working server yet. Python environment not yet set up (blocked on `sudo apt install python3.10-venv` on this machine).

## Stack (planned)

- Python 3.10+
- MCP Python SDK
- `psycopg2` (or `asyncpg`) for Postgres access
- `pgvector` for similarity search (same extension `rag-mvp` uses)
- `python-dotenv` for local config

## Conventions

Not yet established — this section gets filled in as real decisions get made (and logged as ADRs where non-trivial), not speculated in advance.
