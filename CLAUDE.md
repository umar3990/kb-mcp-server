# CLAUDE.md

Instructions for any Claude Code session working in this repo.

## What this project is

`kb-mcp-server` is a standalone Python MCP (Model Context Protocol) server. It reads the same Postgres + pgvector database that the sibling Rails app [`rag-mvp`](https://github.com/umar3990/rag-mvp) fills with document chunks and embeddings, and exposes that knowledge base to any MCP-compatible client (Claude Desktop, Claude Code) as tools.

It connects to Postgres with its **own read-only credentials** — never the Rails app's. It does not generate answers itself; it returns raw matching chunks and lets the calling LLM reason over them.

Two tools, deliberately kept small:
- `search_knowledge_base` — vector-similarity search over document chunks, given a query string
- `list_documents` — enumerate what documents exist in the knowledge base

Transport: **stdio** (local dev, no network/auth needed — see `docs/adr/0001-stdio-transport.md`).

## Workflow

Branching, commit style, PR process, testing/lint, ADR discipline, and secrets handling all live in `CONTRIBUTING.md` — read that before making changes. Don't duplicate those rules here; if a rule needs updating, update it there.

## Status

`search_knowledge_base` implemented and tested end to end (`server.py`). `list_documents` not started. No automated tests yet - see `.github/workflows/ci.yml` for the current bootstrap allowance.

## Stack

- Python 3.10+
- MCP Python SDK (`FastMCP`)
- `psycopg2` + `pgvector.psycopg2.register_vector` for Postgres access
- `python-dotenv` for local config
- stdlib `urllib` for the Ollama embeddings call (no HTTP client dependency)
