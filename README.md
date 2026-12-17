> Web version: [patrickcmserrano.github.io/resume/](https://patrickcmserrano.github.io/resume/)

<div align="center">

# Patrick Serrano

**Software Engineer (Backend · AI Infrastructure · LLM Agents)**

[![LinkedIn](https://img.shields.io/badge/LinkedIn-patrickcmserrano-0A66C2?style=flat&logo=linkedin&logoColor=white)](https://linkedin.com/in/patrickcmserrano)
[![GitHub](https://img.shields.io/badge/GitHub-patrickcmserrano-181717?style=flat&logo=github&logoColor=white)](https://github.com/patrickcmserrano)
[![Email](https://img.shields.io/badge/Email-patrickcmserrano%40gmail.com-EA4335?style=flat&logo=gmail&logoColor=white)](mailto:patrickcmserrano@gmail.com)

</div>

---

> Software engineer since 2018, based in Niterói (Brazil), working remotely. Almost seven years at a software house building Clojure/ClojureScript systems, most of it on a payment engine with adapters for external gateway, anti-fraud and e-commerce providers. Since Jul 2026, in a two-person company, I worked on private AI infrastructure that ran in production for a corporate client until the contract ended in Nov 2026: a permission-scoped RAG backend and GPU model serving under Slurm. I use Claude Code daily and build the harness around it: a headless pipeline where every task is gated by locked tests and linters, and a human approves every merge. I treat AI-generated code as untrusted until a test, a type check or a linter backs it.

---

## Technical Profile

| Area | Technologies |
|---|---|
| **AI agents** | Claude Code (daily; interactive and headless claude -p), multi-agent orchestration, git-worktree isolation, test-first with locked tests, fail-closed gates, human approval before merge, OTLP cost telemetry |
| **Verification** | clojure.test, test.check (generative), Go testing, E2E against real servers, clj-kondo, go vet, Svelte/TS type-check, Gitleaks, GitHub Actions CI |
| **LLM infra** | OpenAI-compatible routing (fallback chains, retry with backoff+jitter, circuit breaker), vLLM under Slurm, RAG, Presidio PII scrubbing, Claude API |
| **Languages** | Clojure, ClojureScript, Go, TypeScript (Svelte front ends), SQL, Python (scripting) |
| **Backend / data** | Pathom 3 (EQL), Datomic (Datalog), Reitit, Pedestal, Malli, PostgreSQL, Qdrant, XTDB, NATS JetStream |
| **Frontend** | Svelte 5, Fulcro/RAD, Reagent, React Native, Wails v2 |
| **Ops** | Linux, Slurm, Docker, Prometheus metrics, AWS (SSM, Cognito) |
| **Payments** | Adyen, Cielo, Rede, Getnet, Pagar.me, Mercado Pago; anti-fraud: ClearSale, Konduto, Unico; e-commerce: VTEX, Loja Integrada; Pix |

---

## Professional Experience

### Ping Hai — Private AI Platform
**Co-founder & Software Engineer (two-person engineering team) · client: CTNI** &nbsp;·&nbsp; Jul 2026 – Present

A private LLM platform contracted by CTNI and run in production until the contract ended in Nov 2026; the partnership continues, with no active clients now. Self-hosted, with no third-party LLM API for client data: a corporate chat portal (Open WebUI fork) with role-scoped RAG on Qdrant and a two-node GPU cluster serving models with vLLM under Slurm. My partner led the infrastructure; my share: the RAG backend, co-owned inference serving (model placement, sweeper fixes, rollback) and production incident response.

- **RAG backend (co-developed with my partner), on Qdrant:** role-gated /rag/query, grounding that refuses to answer from memory when retrieval returns no context, and the integration tests behind both. Fixed a production bug where a config flag never reached retrieval, with a regression test
- **Inference serving on Slurm:** model catalog and vLLM launch arguments; three fixes to the orphan-job sweeper, each with unit tests, and a stall-sweeper exemption for slow-starting models (ADR-0032). Wrote ADR-0037, which places the chat model on a dedicated node and small models on a shared one to end eviction thrash (config-only; not measured under load)
- **Production incident (vLLM 0.30):** after an upgrade, a 120B model stopped starting and five Slurm jobs were killed by the 30-minute start timeout. I compared the failing jobs against a healthy 0.28 run, pinned 0.28 again and raised the start budget to 45 min
- **Gateway and cost:** fixes in the OpenAI-compatible inference proxy (embeddings for the RAG upload, audio bodies as bytes, SSE keepalive), each with tests, and a per-month cost-facts endpoint for the operations dashboard
- **Own tooling ("AI Factory"), private repositories, used daily; I am the primary author:** small-router, a Go LLM gateway (OpenAI-compatible, fallback chains, retry with backoff+jitter, per-provider circuit breaker, per-session cost); swe-dispatcher, a Clojure/Babashka orchestrator that runs a written spec as a headless agent task in its own git worktree, with existing tests locked read-only, fail-closed gates, an optional second-model audit and delivery to a review branch for a human (46 task branches merged, Nov–Dec 2026); and context-graph-engine, a deterministic Go indexer (no LLM) that packs a task's code subgraph into context for an agent

`Clojure` `Babashka` `Go` `Claude Code` `vLLM` `Slurm` `Qdrant` `Open WebUI`

---

### Moleque de Ideias
**Software Developer (Fullstack)** &nbsp;·&nbsp; Oct 2018 – Jul 2025

A software house building payment, e-commerce, real-estate and catalog systems in Clojure/ClojureScript. Intern on frontend (ClojureScript, a payment-gateway dashboard), then junior, working on both frontend and backend (2019–2021), then mid-level with growing emphasis on backend (2021–2025).

- **Payment engine (Octopus Pay, the company's own product), Feb 2022–Nov 2024:** backend developer on a multi-acquirer payment engine. I built or extended adapters for gateway, anti-fraud and e-commerce providers, including Adyen, Cielo, Rede, Konduto, Unico and Mercado Pago, all behind a canonical EQL/Pathom model
- Delivered Pix end to end (provider adapter, public status/confirm/cancel routes, Adyen Pix certification in 2023) and the Cielo credit-card flow (authorize, capture, cancel, refund) through certification
- Migrated the Fulcro RAD admin and its resolvers to Pathom 3 (2022) within the team's Pathom 2→3 migration, built out the public API module (Reitit + Pedestal, OpenAPI, JWT interceptors) and added about 90 test namespaces, including integration tests against a real Pedestal server and circuit-breaker contingency tests
- **Marketplace system (Zougue MPMS), Jan 2020–Feb 2022:** as a junior, implemented features of a Clojure/ClojureScript marketplace management system on Datomic and Fulcro RAD (catalog, SKU and stock, spreadsheet imports with Malli validation, VTEX marketplace integration, public API routes on Pedestal)
- **Payment intelligence (UBLE), Jan–Nov 2024:** on a payment-recovery product for e-commerce built on Octopus Pay, built Clojure/Oz report apps (with Cognito login) and data pipelines for VTEX, Loja Integrada and acquirer and anti-fraud returns

`Clojure` `ClojureScript` `Datomic` `Pathom 3` `Fulcro RAD` `Reitit` `Pedestal` `Malli` `VTEX`

---

### Rohana — Multi-Tenant Conversational Agent Engine
**Independent project** &nbsp;·&nbsp; Jun 2026 – Present

Clojure engine for per-tenant WhatsApp/Telegram agents, with RAG grounded on each client's own documents, schedule guardrails and per-tenant isolation.

- Each capability (tenant → intent → guardrail → RAG → LLM → response) is a separate Pathom 3 resolver, and each tenant is a single .edn file (persona, schedule guardrails, RAG collection, channels)
- Per-tenant vector index with the tenant id validated fail-closed on every search, a Presidio PII gate before LLM calls, and "grounded" set only when the answer cites a retrieved source. CI and deploy run on GitHub Actions

`Clojure` `Pathom 3` `Qdrant` `Presidio` `GitHub Actions`

---

### Ark — Event-Driven Trading Platform
**Independent project** &nbsp;·&nbsp; Nov 2025 – Present

Event-driven trading platform: risk engine, multi-venue market data and an order executor in paper mode.

- The risk engine is written as pure Clojure components: hard stops for drawdown, leverage, position size and stale data, verified with generative tests (test.check), with a bitemporal history in XTDB
- Re-architected the platform from Clojure/Polylith to a Go service on NATS JetStream. It ingests aggressor (taker-side) trade flow from seven venues (Binance, Bitget, Bybit, Deribit, Gate, Hyperliquid, OKX) and liquidations from four (Binance, Bitget, Gate, OKX) onto one event log, and runs an order executor with kill-switch, journal and reconciliation in paper mode (235 Go test files)
- Desktop terminal in Wails v2 + Svelte 5/TypeScript with real-time market streaming. CI runs Gitleaks, go vet and the test suites; released through v1.3.1

`Go` `Clojure` `NATS JetStream` `XTDB` `Wails v2` `Svelte 5` `test.check`

---

<details>
<summary><strong>Earlier Experience (2018 – 2019)</strong></summary>

<br>

**Real Estate Platform** — Full-stack mobile (React Native) and web application in ClojureScript/Fulcro for a real estate platform.

`ClojureScript` `Fulcro` `React Native`

**Payment Gateway Dashboard** — Intern, then junior: front-end development (ClojureScript) and financial system integrations for a payment gateway.

`ClojureScript` `Fulcro` `REST APIs`

</details>

---

## Education

**Bachelor's in Software Engineering** — Descomplica Faculdade Digital &nbsp;·&nbsp; 2024 – Present

**Bachelor's in Physics (incomplete)** — Universidade Federal Fluminense &nbsp;·&nbsp; 2015 – 2018

---

## Languages

| Language | Level |
|---|---|
| Portuguese | Native |
| English | Advanced — full professional proficiency |
| Spanish, German | Basic |

---

## Project Structure & PDF Generation

This repository uses a structured directory layout for managing resume versions tailored to different companies and roles.

### Project Layout
- [_base/](_base/) — Baseline LaTeX CVs in Portuguese ([Patrick_Serrano_CV_2026.tex](_base/Patrick_Serrano_CV_2026.tex)) and English ([Patrick_Serrano_CV_EN_2026.tex](_base/Patrick_Serrano_CV_EN_2026.tex)).
- [in-progress/](in-progress/) — Active applications and interview preparation materials (e.g. Arco Educação, Stone, Buzzlabs, Onfly).
- [todo/](todo/) — Drafts, JD analyses, and target CV files for potential/upcoming candidacies (e.g. Brasil Paralelo, EY).
- [archived/](archived/) — Older, unmaintained resume versions, plus closed/expired applications under [archived/candidaturas/](archived/candidaturas/).

See [CANDIDATURAS.md](CANDIDATURAS.md) for the consolidated status of every application.

### Source of Truth
- [resume.yaml](resume.yaml) is the single source of truth for the web version ([index.html](index.html)) and [README.md](README.md).
- Regenerate them with:
  ```bash
  python3 build.py
  ```
- Check that the web source (`resume.yaml`) and the LaTeX sources (`_base/*.tex`) list the same experience entries:
  ```bash
  python3 consistency.py
  ```
  Both checks run in CI (job `check-generated`) and fail the build if the sources drift.

### How to Compile PDFs Locally
Because compiling LaTeX requires a large set of TeX packages and engines, you can compile any `.tex` file locally using Docker without needing to install TeX Live on your host system:

1. **Navigate** to the directory containing the `.tex` file you want to compile:
   ```bash
   cd todo/brasilparalelo
   ```
2. **Run the compiler** inside the `ghcr.io/xu-cheng/texlive-full` Docker container:
   ```bash
   docker run --rm -v "$(pwd)":/workdir -w /workdir ghcr.io/xu-cheng/texlive-full pdflatex Patrick_Serrano_CV_BrasilParalelo_2026.tex
   ```
   This compiles the `.tex` file and produces the output `.pdf` file in the same directory.

### Automation with GitHub Actions
When you push changes on the `master` branch to GitHub, the configured Actions workflow (defined in [.github/workflows/build-cv.yml](.github/workflows/build-cv.yml)) automatically compiles the configured `.tex` resume files and uploads them as workflow build artifacts.

