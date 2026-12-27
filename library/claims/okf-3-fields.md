---
type: "Claim"
title: "OKF 0.3 has fields for sources, checks, freshness and replacement, but none for contradiction or for how a statement is known"
tags: ["formats"]
status: "stable"
generated: {"by": "process:first-reader", "at": "2026-12-27T14:16:00Z"}
verified: [{"by": "process:second-reader", "at": "2026-12-27T14:25:00Z"}]
stale_after: "2027-06-04"
sources: [{"resource": "https://github.com/open-knowledge-format/open-knowledge-format/blob/main/SPEC.md", "title": "Open Knowledge Format 0.3, the specification", "x-agent-knowledge-where": "Sections 4.1, 5, 12 and 12.2", "x-agent-knowledge-read": "2026-12-27"}]
x-agent-knowledge-kind: "read"
x-agent-knowledge-pace: "medium"
x-agent-knowledge-limits: "It is before version 1.0, where a new version may break what an older one allowed."
x-agent-knowledge-asked: ["What metadata does the Open Knowledge Format support?", "Can OKF express that two facts conflict?"]
---

A concept can carry `sources`, `generated`, `verified`, `status`, `superseded_by` and `stale_after`. Only checks from after the last change of the content count. Typed relations between concepts, a time span in which a statement is valid, and a check that refutes one are put off to a later version. Until then the specification points to keys of one's own, which start with `x-`.
