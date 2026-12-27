---
type: "Claim"
title: "Gemini caches the start of a prompt by itself from 2,048 or 4,096 tokens on, depending on the model"
tags: ["prompt-caching", "cost"]
status: "stable"
generated: {"by": "process:first-reader", "at": "2026-12-27T14:16:00Z"}
verified: [{"by": "process:second-reader", "at": "2026-12-27T14:25:00Z"}]
stale_after: "2027-03-27"
sources: [{"resource": "https://ai.google.dev/gemini-api/docs/caching", "title": "Context caching, Gemini API", "x-agent-knowledge-where": "Implicit caching, the table of limits", "x-agent-knowledge-read": "2026-12-27"}]
x-agent-knowledge-kind: "read"
x-agent-knowledge-pace: "fast"
x-agent-knowledge-limits: "The copy that was read says that the page was last updated on 23 October 2026, so later models are not in it. This entry leaves out caches that one makes oneself."
x-agent-knowledge-asked: ["What is the minimum prompt size for Google implicit caching?"]
---

It takes 2,048 tokens on Gemini 2.5 Flash and 2.5 Pro, and 4,096 on Gemini 3.1 Pro Preview, 3.6 Flash, 3.8 Flash and Gemini 4 Argon. This implicit caching is on for all models from 2.5 on.
