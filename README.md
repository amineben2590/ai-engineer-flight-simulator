<div align="center">

# ✈️ AI Engineer Flight Simulator

**Train for production incidents in AI systems — without taking production down.**

A Docker-based simulator that injects realistic failures into a running AI stack so you can
practice diagnosis, mitigation and recovery. Built for engineers who ship LLM systems and
inherit their pager.

[![CI](https://github.com/amineben2590/ai-engineer-flight-simulator/actions/workflows/ci.yml/badge.svg)](https://github.com/amineben2590/ai-engineer-flight-simulator/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Status: Alpha](https://img.shields.io/badge/Status-Alpha-orange.svg)](#project-status)
[![PRs Welcome](https://img.shields.io/badge/PRs-welcome-brightgreen.svg)](CONTRIBUTING.md)

[Why](#why-this-project) · [Features](#features) · [Quick start](#quick-start) · [Layout](#repository-layout) · [Roadmap](#roadmap) · [Contributing](#contributing)

</div>

---

## Why this project?

Shipping an AI feature is the easy part. Speech-quality demos, a model endpoint and a prompt
are enough to get something into production — and that is where the real job starts:

- **The model provider silently changes behaviour** after a version bump, and quality drops in
  a way no unit test catches.
- **Prompt or retrieval regressions** reach users because evaluation is a one-off notebook, not
  a gate.
- **Token spend and latency drift** creep up until an invoice or a P99 alert explains it.
- **Nobody knows what "rolled back" means** for a RAG pipeline at 03:00, on call for the first
  time, with no runbook.

Aviation solved this decades ago: pilots do not learn emergency procedures by crashing real
aircraft. They fly simulators, fail systems on purpose, and get scored on the debrief. AI
operations needs the same deliberate practice loop.

**AI Engineer Flight Simulator** gives you a disposable, reproducible AI stack, a library of
failure scenarios, and a pedagogical agent that guides you through diagnosis instead of
handing you the answer. You leave with muscle memory: how to localise a fault, which signal to
trust, what to roll back first, and how to write the postmortem afterwards.

> Goal: turn "I've built an LLM app" into "I can keep an LLM app alive."

## Features

| Capability | What it does | Status |
| --- | --- | --- |
| 🧪 **Fault injection scenarios** | Declarative `scenario.yaml` files that break one part of the stack (retrieval, timeouts, schema drift, quota limits, stale cache, provider outage). | `planned` |
| 🧑‍✈️ **Pedagogical Codex agent** | An AI instructor with a Socratic prompt contract: hints before answers, no spoilers, feedback tied to the observability signals you actually checked. | `planned` |
| 🩺 **Diagnostic drill packs** | Guided exercises: symptom → hypothesis → evidence → mitigation → postmortem, with a scoring rubric. | `planned` |
| 🐳 **Docker Compose environment** | One command to bring up app, vector store, mock model gateway, observability stack and the injector. | `planned` |
| 📉 **Deterministic chaos** | Seeded, replayable incidents so a drill can be compared across runs and shared with teammates. | `planned` |
| 📝 **Versioned agent prompts** | Prompt assets live in `prompts/`, are versioned, and are evaluated like code. | `planned` |

Scenarios and the agent are the core of the project; everything is designed to be forkable and
runnable offline with a mock model provider.

## Quick start

> The stack ships with `v0.1.0-alpha`. The commands below are the supported interface from day
> one — they are what CI and the documentation target.

**Prerequisites:** Docker Engine 24+ with Compose v2, and 4 GB of free RAM.

```bash
# 1. Clone
git clone https://github.com/amineben2590/ai-engineer-flight-simulator.git
cd ai-engineer-flight-simulator

# 2. Configure your environment
cp .env.example .env
# edit .env — no real API key is required for the default mock provider

# 3. Bring the simulator up
docker compose -f docker/compose.yaml up --build

# 4. Open the instructor console
#    http://localhost:8080

# 5. List available drills
docker compose -f docker/compose.yaml exec simulator scenario list

# 6. Start a drill (example)
docker compose -f docker/compose.yaml exec simulator scenario start retrieval-latency-spike

# 7. Tear everything down (including volumes)
docker compose -f docker/compose.yaml down -v
```

Run the Python checks locally without Docker:

```bash
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\Activate.ps1
pip install -r requirements-dev.txt
flake8 .
pytest -ra
```

## Repository layout

```
.
├── .github/            # Issue/PR templates, CI, CODEOWNERS, funding
├── docker/             # Docker Compose stack and service images
├── docs/               # Architecture, runbooks, drill authoring guides
├── prompts/            # Versioned, reviewable prompts for the Codex instructor
├── scenarios/          # Simulation scenarios (one directory per drill)
├── scripts/            # Local automation (bootstrap, seeding, release helpers)
├── tests/              # pytest suite
├── AGENTS.md           # Canonical instructions for AI coding agents
├── GOVERNANCE.md       # Decision-making model and maintainer path
└── README.md
```

## Roadmap

| Milestone | Scope |
| --- | --- |
| `v0.1.0` | Compose stack (app + mock model gateway + vector store), scenario loader, 3 drills, CLI. |
| `v0.2.0` | Observability stack (metrics/traces/logs), deterministic seeding, first scoring rubric. |
| `v0.3.0` | Codex instructor agent with hint ladder and debrief generation. |
| `v0.5.0` | Scenario authoring SDK, community drill index, GitHub Pages docs. |
| `v1.0.0` | Stable scenario format, published container images, instructor certification track. |

Milestones are indicative and tracked in
[Issues](https://github.com/amineben2590/ai-engineer-flight-simulator/issues) and
[Projects](https://github.com/amineben2590/ai-engineer-flight-simulator/projects).

## Contributing

Contributions of every size are welcome — new drills, broken-stack ideas, docs, tests, prompt
improvements, or a bug report from a drill you ran.

- Read [CONTRIBUTING.md](CONTRIBUTING.md) for the workflow, coding standards and review process.
- New simulation scenario? Follow
  [CONTRIBUTING.md#adding-a-new-simulation-scenario](CONTRIBUTING.md#adding-a-new-simulation-scenario).
- Using an AI coding agent (Codex, Copilot, Cursor, Claude…)? Start with [AGENTS.md](AGENTS.md).
- By participating you agree to our [Code of Conduct](CODE_OF_CONDUCT.md).

Good first contributions are labelled
[`good first issue`](https://github.com/amineben2590/ai-engineer-flight-simulator/labels/good%20first%20issue).

## Community and support

| Need | Where |
| --- | --- |
| Question, idea, "how do I…" | [SUPPORT.md](SUPPORT.md) · [GitHub Discussions](https://github.com/amineben2590/ai-engineer-flight-simulator/discussions) |
| Reproducible bug | [Bug report](.github/ISSUE_TEMPLATE/bug_report.md) |
| Feature proposal | [Feature request](.github/ISSUE_TEMPLATE/feature_request.md) |
| Vulnerability | [SECURITY.md](SECURITY.md) — private report, never a public issue |
| How decisions are made | [GOVERNANCE.md](GOVERNANCE.md) |
| Code of conduct concern | [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md) |

## Project status

**Alpha (`0.x`).** The scenario format, CLI flags and Compose service names are not yet stable
and may change between minor releases. Drills are being added incrementally; the instructor
agent is designed but not implemented. Feedback on the scenario contract is especially valuable
right now — that is the part hardest to change later.

## License

Released under the [MIT License](LICENSE) © 2026 Amine Ben.
