# ADR 0001: Use stdio transport for local MCP server

**Status**: Accepted

## Context

MCP servers can communicate with their host client over different transports. The two in common use are stdio (host launches the server as a subprocess, talks over stdin/stdout) and HTTP/SSE (server runs independently, client connects over a network port).

This server runs on the same machine as the MCP clients that will use it during development (Claude Desktop, Claude Code), talking to a local Postgres instance.

## Decision

Use stdio transport.

## Alternatives considered

**HTTP/SSE** — needed if the server has to run somewhere other than the client's machine (a teammate's machine, a shared cloud host), or needs to serve multiple clients at once. Adds a port, and a need for auth since the server would be network-reachable. None of that applies yet: single local user, single local client, local Postgres.

## Consequences

No network exposure, no auth to build for v1 — the client process owns the server's lifecycle. If this server ever needs to be shared (e.g. a teammate or a hosted demo), this decision gets revisited and superseded by a new ADR at that point, rather than over-building HTTP support now for a need that doesn't exist yet.
