---
type: "Claim"
title: "From GPT-5.6 on, OpenAI caches the start of a prompt by itself from 1,024 tokens on"
tags: ["prompt-caching", "cost"]
status: "stable"
generated: {"by": "process:first-reader", "at": "2026-12-27T14:26:00Z"}
verified: [{"by": "process:second-reader", "at": "2026-12-27T14:31:00Z"}]
stale_after: "2027-03-20"
sources: [{"resource": "https://developers.openai.com/api/docs/guides/prompt-caching", "title": "Prompt caching, OpenAI API", "x-agent-knowledge-where": "The parts on requirements, retention and pricing", "x-agent-knowledge-read": "2026-12-27"}]
x-agent-knowledge-kind: "read"
x-agent-knowledge-pace: "fast"
x-agent-knowledge-limits: "Only what the page says for OpenAI's own API. Other hosts of the same models have rules of their own."
x-agent-knowledge-asked: ["How many tokens before GPT prompt caching starts?", "How long do OpenAI cached prefixes live?"]
---

For earlier models the least length varies with the settings of the request, and the page gives no number. The start has to be the same to the letter, tools and format of the answer included. From GPT-5.6 on an entry is kept for at least 30 minutes, and writing it costs 1.25 times the normal price of input. In the Responses API at least 12 hours can be asked for, and writing then costs 2.5 times.
