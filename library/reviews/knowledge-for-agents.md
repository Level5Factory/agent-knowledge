---
type: "Review"
title: "Written knowledge helps an agent when it fits the task, is right and can't be seen otherwise; else it often brings nothing clear, costs more or, once outdated, harms"
tags: ["knowledge", "skills", "context-files", "freshness", "citations", "retrieval"]
status: "stable"
generated: {"by": "process:first-reader", "at": "2026-12-27T15:18:00Z"}
verified: [{"by": "process:second-reader", "at": "2026-12-27T15:19:00Z"}]
stale_after: "2027-05-28"
x-agent-knowledge-kind: "inferred"
x-agent-knowledge-pace: "medium"
x-agent-knowledge-rests-on: ["/claims/skills-fitted-gain.md", "/claims/docs-help-when-unseen.md", "/claims/context-files-solve-rate.md", "/claims/skills-found-gain.md", "/claims/outdated-document-flips.md", "/claims/outdated-page-misleads.md", "/claims/observed-code-rule.md", "/claims/cited-links-support.md", "/claims/quotes-partly-support.md", "/claims/boundary-in-words.md", "/claims/derived-memories.md", "/claims/keyword-search-cheaper.md", "/claims/keyword-search-outsiders.md", "/claims/gaps-filled-silently.md"]
x-agent-knowledge-limits: "Our reading of 14 claims, nearly all from single preprints of 2026, several of them on coding tasks or small models. We found nobody who measured these effects together, and no study of a checked library that several projects share."
x-agent-knowledge-asked: ["Is a knowledge base for AI agents worth building?", "What does research say about giving agents documentation?"]
---

**When it helps.** Skills that were [chosen for the task](../claims/skills-fitted-gain.md) raised the pass rate by about 17 points on average. A description helped clearly when it held [what the agent could not see](../claims/docs-help-when-unseen.md).

**When it doesn't.** Instruction files in a repository [cost about a fifth more](../claims/context-files-solve-rate.md) without a clear gain. Much of the gain from skills goes [when the agent has to find them](../claims/skills-found-gain.md), and nearly all of it when no fitting one is there.

**What harms.** One [outdated document](../claims/outdated-document-flips.md) can overturn answers that a model had right, and an outdated page [can cost tokens even when the work succeeds](../claims/outdated-page-misleads.md). An outdated instruction file mostly [overrides the code](../claims/observed-code-rule.md) in front of the agent, unless it is told to go by what it sees.

**How to keep it right.** Checking that a link opens is not enough, because [the page often doesn't support the statement](../claims/cited-links-support.md), and neither does [an exact quote](../claims/quotes-partly-support.md) always. Say in words until when something holds, because [dates alone hardly helped large models](../claims/boundary-in-words.md), and small ones gained less from the words too. Write down what follows from what, so that [a change reaches it](../claims/derived-memories.md).

**How to find it.** Over about 1,100 documents, keyword search does [about as well as an agent that searches by itself, for far fewer tokens](../claims/keyword-search-cheaper.md), and over far more documents better. Judge it by [questions from others](../claims/keyword-search-outsiders.md), and tell the model [to say what the material leaves open](../claims/gaps-filled-silently.md).
