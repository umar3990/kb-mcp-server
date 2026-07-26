# ADR 0002: Scope knowledge-base search by server configuration, not by an LLM-supplied argument

**Status**: Accepted

## Context

`rag-mvp`'s database is multi-tenant: one Postgres instance holds document chunks for every `Organization` that has signed up. `search_knowledge_base` needs to search only one organization's documents per deployment of this server — otherwise a query could return another business's private content.

## Decision

Organization scoping is fixed by how the server is configured at startup (an environment variable read once, at process start), not passed as a tool argument the calling LLM supplies per call.

## Alternatives considered

**`organization_id` as a tool argument** — lets a single server instance serve multiple organizations, but hands a trust/security boundary to the LLM to fill in correctly on every call. An LLM's inputs are influenced by whatever text it's processing (a document, a user message) — trusting it to always supply the correct tenant boundary is not a safe assumption. This is the same class of mistake as trusting a client-supplied `user_id` in a web API instead of deriving it from an authenticated session.

## Consequences

One server process serves exactly one organization. Multi-organization support means running multiple server instances (or processes), each with its own configuration and its own read-only DB role — more deployment overhead, but the security boundary is enforced by infrastructure/config, not by hoping the model behaves. If multi-tenant serving from one process is ever needed, that requires a real authenticated-session concept per call, which this server does not have (stdio has no per-call identity) — a bigger change than this ADR covers, and would need its own decision record.
