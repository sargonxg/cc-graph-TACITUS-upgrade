> **Historical only — not the current TACITUS product path.** Kept public for provenance. Supported check: [docs/GOLDEN_PATH.md](docs/GOLDEN_PATH.md) (`python3 scripts/check_docs_links.py`). Current portfolio entry: [inspectable advantage](https://github.com/sargonxg/sargonxg/blob/main/docs/INSPECTABLE_ADVANTAGE.md).

# NEXUS — historical TACITUS prototype


**Verify in ~10 minutes:** [docs/GOLDEN_PATH.md](docs/GOLDEN_PATH.md)
[Why this repo](docs/ADVANTAGE.md)

[Engineer tour](docs/TOUR.md)

<!-- tacitus-practical-entry -->
## Purpose, code and a playable introduction

Inspect a graph-application generator and its conflict-analysis vocabulary before adapting a scaffold to a concrete research workflow.

**Historical generator experiment.** Historical NEXUS generator experiment. Generated applications require independent configuration, source provenance and runtime tests.

[Setup, code walkthrough, research & verification](TACITUS_GUIDE.md) · [Play the original 8-bit teaching adventure](tacitus-demo/index.html) · [Demo credits](tacitus-demo/CREDITS.md)

![The original House of Evidence teaching adventure; synthetic case, separate from this project’s runtime](tacitus-demo/mansion.png)

Research: [RAG](https://arxiv.org/abs/2005.11401), [long-context evidence use](https://arxiv.org/abs/2307.03172), [GraphRAG](https://arxiv.org/abs/2404.16130). [What TACITUS borrows, adds and still needs to measure](https://github.com/sargonxg/sargonxg/blob/main/docs/RESEARCH_AND_DESIGN.md).
<!-- /tacitus-practical-entry -->

## Quickstart (verified locally)

Credential-free install and checks. Do **not** publish packages from this historical fork.

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -e '.[dev]'
python -m pytest -q tests/test_cli.py tests/test_config.py tests/test_ontology.py
nexus-conflict-graph --help
python3 scripts/check_docs_links.py
```

Tutorial markdown entry points that should stay linked: `docs/docs/intro.md`, `docs/docs/tutorials/first-context-graph-app.md`, `docs/docs/tutorials/customizing-domain-ontology.md`.

[![TACITUS](https://img.shields.io/badge/TACITUS-historical%20prototype-6B7280)](https://tacitus.me)
[![License](https://img.shields.io/badge/license-Apache--2.0-blue)](LICENSE)

> **Status: superseded and no longer maintained.** This repository is retained as an architectural experiment and attribution record. It is not part of the current TACITUS product surface.

NEXUS explored whether a conflict-analysis application generator could combine a FastAPI backend, Next.js interface, Neo4j graph, agent framework, and a typed conflict ontology. It was built on Neo4j Labs' `create-context-graph` work and adapted for policy, mediation, workplace, commercial, community, and interpersonal conflict scenarios.

The experiment helped clarify several requirements that now sit elsewhere in the TACITUS architecture: source-level provenance, review gates, portable context objects, temporal state, and a stable contract between analytical engines and the user-facing workbench.

## Why this repository remains public

- It preserves the experimental implementation and its commit history.
- It records the upstream dependency and TACITUS-specific adaptations.
- It shows an earlier design path that has since been consolidated into newer projects.

## Current successors

- [DIALECTICA](https://github.com/sargonxg/A3_DIALECTICAbyTACITUS_v3) — the active context-capsule and review engine.
- [Tacitus Policy Workbench](https://github.com/sargonxg/tacitus-political-policy-second-brain) — the active local-first policy-workbench integration lab.
- [AGON](https://github.com/sargonxg/AGON) — experimental evidence and conflict-perception engine.
- [KAIROS](https://github.com/sargonxg/KAIROS-temporal-vision-TACITUS) — experimental temporal-analysis engine.

No support, release cadence, hosted service, or compatibility guarantee is provided for NEXUS.

## Attribution and license

Built upon [Neo4j Labs' create-context-graph](https://github.com/neo4j-labs/create-context-graph). See [ATTRIBUTION.md](ATTRIBUTION.md) and [LICENSE](LICENSE). The repository is retained under the Apache License 2.0 terms recorded in the project.
