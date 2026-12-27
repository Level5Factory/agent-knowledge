---
type: "Claim"
title: "A fixed start of 4,096 tokens or more is long enough for the prompt caches of Claude, OpenAI and Gemini on the models for which their pages give a length"
tags: ["prompt-caching", "cost"]
status: "stable"
generated: {"by": "process:first-reader", "at": "2026-12-27T14:31:00Z"}
verified: [{"by": "process:second-reader", "at": "2026-12-27T14:32:00Z"}]
stale_after: "2027-03-27"
x-agent-knowledge-kind: "inferred"
x-agent-knowledge-pace: "fast"
x-agent-knowledge-rests-on: ["/claims/claude-cache-minimum.md", "/claims/openai-cache-minimum.md", "/claims/gemini-cache-minimum.md"]
x-agent-knowledge-limits: "Length only. How long an entry is kept and what writing it costs differ, and OpenAI's page gives no number for models before GPT-5.6. The Gemini page is from 23 October 2026, so later models are not covered."
x-agent-knowledge-asked: ["How big should a shared system prompt be so every vendor caches it?", "One prompt layout for caching across vendors?"]
---

The longest length that the three pages give for any model is 4,096 tokens. A shorter start works on some: 512 tokens are enough for the newest Claude models and 1,024 for GPT-5.6 and later.
