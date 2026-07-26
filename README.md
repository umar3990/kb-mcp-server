# kb-mcp-server

A standalone Python [MCP](https://modelcontextprotocol.io) server that exposes a Retrieval-Augmented Generation knowledge base to any MCP-compatible AI client (Claude Desktop, Claude Code, etc.) as callable tools.

## What it does

The sibling Rails app, [`rag-mvp`](https://github.com/umar3990/rag-mvp), lets a business upload documents (policies, FAQs, product docs). Rails chunks the text, embeds each chunk locally via Ollama (`nomic-embed-text`), and stores the embeddings in Postgres using the `pgvector` extension.

This project reads that **same Postgres database** — with its own read-only credentials, never the Rails app's — and exposes it as two MCP tools:

| Tool | Purpose |
|---|---|
| `search_knowledge_base` | Vector-similarity search over document chunks for a given query |
| `list_documents` | Enumerate what documents exist in the knowledge base |

It does **not** generate answers itself. It hands back raw matching chunks with source info, and lets whichever LLM is calling it (via MCP) do the reasoning — the same retrieval step `rag-mvp` does internally, just made callable by any MCP client instead of only the Rails app.

## Why two repos

Together, `rag-mvp` and `kb-mcp-server` tell one story: build a knowledge base with a full-stack Rails + AI pipeline, then expose that same knowledge base as MCP tools any AI client can query — cross-stack systems thinking, not just a single-language demo.

## Status

Both tools are implemented, tested, and working end to end against a real Postgres/pgvector database and a real local Ollama embedding call. A small eval harness (`evals/`) checks retrieval quality against real data - current results and honest limitations in `evals/README.md`. See `CONTRIBUTING.md` for how this is being built, and `docs/adr/` for design decisions made so far.

## Stack

Python 3.10+, MCP Python SDK, Postgres + `pgvector`, stdio transport for local dev.

## Setup

```
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
cp .env.example .env   # fill in read-only DB credentials, ORGANIZATION_ID, Ollama config
python3 server.py
```

For development (tests, lint): `pip install -r requirements-dev.txt` instead, then `pytest` / `ruff check .`. See `CONTRIBUTING.md`.
