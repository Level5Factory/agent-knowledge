---
type: "Claim"
title: "An ontology put in order by hand helped models to answer questions about data files, and one that agents built by themselves didn't"
tags: ["knowledge", "agents"]
status: "stable"
generated: {"by": "process:first-reader", "at": "2026-12-27T16:45:00Z"}
verified: [{"by": "process:second-reader", "at": "2026-12-27T16:47:00Z"}]
stale_after: "2027-05-21"
sources: [{"resource": "https://arxiv.org/pdf/2612.10226", "title": "OntologyBench", "x-agent-knowledge-where": "Section 6, with Table 8, and Section 7", "x-agent-knowledge-read": "2026-12-27"}]
x-agent-knowledge-kind: "read"
x-agent-knowledge-pace: "medium"
x-agent-knowledge-limits: "Tables, not texts: 311 questions about 94 sets of data files, four models. The ontologies said how files are read and joined, and not only which kinds of things there are. The ordered ones began as drafts of a model."
x-agent-knowledge-asked: ["Should a model generate the ontology for a knowledge base?", "Do LLMs answer better with a hand-curated schema?"]
---

Against the raw files alone, ontologies put in order by hand raised the scores by 8.2 to 13.2 points, in five set-ups with four models. Those that each agent had built for itself changed them by -2.4 to +3.0 points, which chance alone can explain. Weak ones turned answers wrong that were right without them. Letting agents repair them helped on the questions used for the repair, and not on new ones.
