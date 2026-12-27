---
type: "Claim"
title: "Since its revision of 2026-07-28, the Model Context Protocol has no beginning handshake and no sessions"
tags: ["mcp", "formats"]
status: "stable"
generated: {"by": "process:first-reader", "at": "2026-12-27T14:16:00Z"}
verified: [{"by": "process:second-reader", "at": "2026-12-27T14:25:00Z"}]
stale_after: "2027-06-11"
sources: [{"resource": "https://modelcontextprotocol.io/specification/2026-07-28/changelog", "title": "Key changes, Model Context Protocol 2026-07-28", "x-agent-knowledge-where": "Major changes 1, 2, 3, 5 and 8, Minor changes 5; the compatibility matrix is on the page Versioning", "x-agent-knowledge-read": "2026-12-27"}]
x-agent-knowledge-kind: "read"
x-agent-knowledge-pace: "medium"
x-agent-knowledge-limits: "What the specification says, not which programs have followed it."
x-agent-knowledge-asked: ["Is MCP stateless now?", "Why does my MCP server no longer get an initialize request?"]
---

Each request names the revision and what the client can do in its `_meta`, and a server has to answer `server/discover`. `initialize`, `ping` and the header `Mcp-Session-Id` are gone. Each result carries a `resultType`, and lists of tools carry `ttlMs` and `cacheScope`. A client that knows only the new way can't talk to a server that knows only the old way, nor the other way round, but a client or a server may know both.
