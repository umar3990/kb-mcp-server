# Working Agreement

Engineering standards this repo is held to.

## Ground rules

1. **Rationale over silent decisions.** Non-trivial design choices get an ADR (`docs/adr/`, template at `docs/adr/template.md`), not just an implicit choice buried in code. "Non-trivial" means: it would be a reasonable interview question ("why stdio and not HTTP?", "why pgvector and not a dedicated vector DB?").
2. **Ship over theorize.** Depth over breadth — a working, evaluated, deployed tool beats a broad but shallow feature set. No speculative abstractions for requirements that don't exist yet.
3. **Honesty about what doesn't work.** If retrieval quality is weak for some query types, or a tool fails on certain inputs, that gets written down (in the README or an eval writeup), not smoothed over.
4. **Read-only, isolated credentials.** This server never touches `rag-mvp`'s application database credentials — it gets its own read-only role, scoped to exactly the tables it needs.

## Why this exists as a file

A committed working agreement + ADR trail is evidence of engineering process, visible to anyone reading the repo — not something that has to be asserted verbally in an interview.
