#!/usr/bin/env python3
import subprocess
from pathlib import Path

TECLA_DIR = Path("/home/pace/dev/resume/in-progress/tecla")

html_content = """<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>Patrick Serrano — Applied AI Engineer</title>
  <link rel="preconnect" href="https://fonts.googleapis.com" />
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
  <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=JetBrains+Mono:wght@400;500&display=swap" rel="stylesheet" />
  <style>
    :root {
      --bg: #ffffff;
      --text: #1a1f2c;
      --text-muted: #4a5568;
      --border: #e2e8f0;
      --accent: #1e40af;
      --tag-bg: #f1f5f9;
      --tag-border: #cbd5e1;
      --tag-text: #1e3a8a;
    }

    @page {
      size: A4;
      margin: 9mm 12mm 9mm 12mm;
    }

    * { box-sizing: border-box; margin: 0; padding: 0; }

    body {
      background-color: var(--bg);
      color: var(--text);
      font-family: 'Inter', system-ui, -apple-system, sans-serif;
      font-size: 8.8pt;
      line-height: 1.35;
      -webkit-font-smoothing: antialiased;
    }

    header {
      padding-bottom: 7px;
      border-bottom: 2px solid var(--accent);
      margin-bottom: 9px;
    }

    .header-top {
      display: flex;
      justify-content: space-between;
      align-items: baseline;
      margin-bottom: 2px;
    }

    h1 {
      font-size: 18pt;
      font-weight: 700;
      letter-spacing: -0.02em;
      color: #0f172a;
    }

    .title-sub {
      font-size: 10.5pt;
      font-weight: 600;
      color: var(--accent);
      margin-bottom: 4px;
    }

    .contact-bar {
      display: flex;
      flex-wrap: wrap;
      gap: 12px;
      font-size: 8.2pt;
      color: var(--text-muted);
    }

    .contact-bar a {
      color: var(--text-muted);
      text-decoration: none;
    }

    .contact-bar span {
      display: inline-flex;
      align-items: center;
      gap: 3px;
    }

    section {
      margin-bottom: 8px;
    }

    h2 {
      font-size: 9.6pt;
      text-transform: uppercase;
      letter-spacing: 0.05em;
      color: var(--accent);
      border-bottom: 1px solid var(--border);
      padding-bottom: 2px;
      margin-bottom: 5px;
      font-weight: 700;
    }

    .summary-text {
      color: #334155;
      font-size: 8.6pt;
      line-height: 1.34;
      text-align: justify;
    }

    /* Skills Table */
    .skills-grid {
      display: grid;
      grid-template-columns: 130px 1fr;
      gap: 2px 8px;
      font-size: 8.4pt;
      margin-bottom: 1px;
    }

    .skills-grid .label {
      font-weight: 600;
      color: #0f172a;
    }

    .skills-grid .value {
      color: #334155;
    }

    /* Experience */
    .exp-entry {
      margin-bottom: 7px;
      page-break-inside: avoid;
    }

    .exp-header {
      display: flex;
      justify-content: space-between;
      align-items: baseline;
      margin-bottom: 1px;
    }

    .exp-title {
      font-size: 9.3pt;
      font-weight: 700;
      color: #0f172a;
    }

    .exp-title span.role {
      font-weight: 500;
      color: var(--text-muted);
      font-size: 8.5pt;
    }

    .exp-date {
      font-size: 8.3pt;
      font-weight: 600;
      color: var(--accent);
      white-space: nowrap;
    }

    .exp-desc {
      font-size: 8.3pt;
      color: #475569;
      margin-bottom: 2px;
      font-style: italic;
    }

    ul.bullets {
      list-style-type: none;
      padding-left: 0;
    }

    ul.bullets li {
      position: relative;
      padding-left: 11px;
      margin-bottom: 2px;
      font-size: 8.3pt;
      color: #334155;
      line-height: 1.32;
    }

    ul.bullets li::before {
      content: "▪";
      position: absolute;
      left: 1px;
      color: var(--accent);
      font-size: 8pt;
      top: -1px;
    }

    ul.bullets li strong {
      color: #0f172a;
    }

    .tech-tags {
      margin-top: 2px;
      font-size: 7.6pt;
      color: #64748b;
      font-family: 'JetBrains Mono', monospace;
    }

    .tech-tags strong {
      color: #475569;
    }

    .edu-grid {
      display: grid;
      grid-template-columns: 1fr 1fr;
      gap: 4px;
      font-size: 8.4pt;
    }

    .edu-item strong {
      color: #0f172a;
    }

    .edu-item span {
      color: var(--text-muted);
      font-size: 8pt;
      display: block;
    }
  </style>
</head>
<body>

  <header>
    <div class="header-top">
      <h1>Patrick Serrano</h1>
      <div class="title-sub">Applied AI Engineer · Senior Software Engineer</div>
    </div>
    <div class="contact-bar">
      <span>📍 Niterói, RJ, Brazil (Open to Remote LATAM)</span>
      <span>✉️ <a href="mailto:patrickcmserrano@gmail.com">patrickcmserrano@gmail.com</a></span>
      <span>🔗 <a href="https://linkedin.com/in/patrickcmserrano">linkedin.com/in/patrickcmserrano</a></span>
      <span>💻 <a href="https://github.com/patrickcmserrano">github.com/patrickcmserrano</a></span>
      <span>🌐 <a href="https://patrickcmserrano.github.io">patrickcmserrano.github.io</a></span>
    </div>
  </header>

  <section>
    <h2>Summary</h2>
    <p class="summary-text">
      Senior Software Engineer and Applied AI Systems Architect with 7+ years of experience engineering high-throughput financial platforms, payment orchestration engines, and production-grade AI infrastructure. Background in Physics at UFF, focusing on systems rigor, boundary conditions, and invariant-driven design. Recently focused on generative and agentic AI systems: multi-provider LLM routing and on-demand GPU serving (Go, Python, Slurm, vLLM), deterministic agent pipelines validated by 3,100+ assertions, grounded multi-tenant RAG with strict tenant isolation (LGPD/privacy by design), and hyper-local SMB digital presence intelligence pipelines. Proven track record of operating in mission-critical environments where data integrity, reliability, and automated evaluations are non-negotiable.
    </p>
  </section>

  <section>
    <h2>Technical Skills</h2>
    <div class="skills-grid">
      <div class="label">AI &amp; Agent Systems</div>
      <div class="value">Agentic pipelines (observe/plan/act/verify), multi-provider LLM routing, fallback &amp; circuit breaking, on-demand GPU serving (vLLM/Slurm, tensor-parallelism), hybrid RAG (dense + BM25 + RRF), context management, cross-encoder rerank, guardrails &amp; evaluation frameworks, Claude API, OpenAI API, Ollama</div>

      <div class="label">Languages</div>
      <div class="value"><strong>Python</strong> (FastAPI, libpython, async, typed), <strong>Go</strong> (Chi, IPC), <strong>Clojure</strong>, <strong>TypeScript</strong>, ClojureScript, SQL</div>

      <div class="label">Vector &amp; Data Stores</div>
      <div class="value">Qdrant, ChromaDB/TurboVec, PostgreSQL, Datomic, Redis, Datahike, XTDB</div>

      <div class="label">Architecture &amp; Backend</div>
      <div class="value">Distributed Systems, Microservices, Event-Driven Architecture (EDA), REST APIs, CQRS, ETL Data Pipelines, Polylith</div>

      <div class="label">Domain Expertise</div>
      <div class="value">Fintech &amp; Banking Integrations (25+ payment gateways, anti-fraud engines), Financial Traceability, Hyper-Local SMB Analytics, Quantitative Trading Systems</div>

      <div class="label">Infra, Cloud &amp; DevOps</div>
      <div class="value">AWS (ECS, Lambda, SQS), Docker, FreeBSD (VNET jails, ZFS, pf), Terraform/OpenTofu, Ansible, WireGuard, CI/CD (GitHub Actions), Prometheus, OpenTelemetry</div>
    </div>
  </section>

  <section>
    <h2>Professional Experience</h2>

    <div class="exp-entry">
      <div class="exp-header">
        <div class="exp-title">Corporate AI Platform &amp; Agent Infrastructure — NeoTek / AI Factory <span class="role">· Technical Partnership</span></div>
        <div class="exp-date">Jul 2026 – Present</div>
      </div>
      <div class="exp-desc">Agent-assisted engineering infrastructure and corporate AI platform built in technical partnership with NeoTek MaaS Industries: closed-loop context indexing, model routing, and execution in isolated, auditable workspaces. Sustains in production a corporate LLM chat portal (RAG, SSO, per-user isolation).</div>
      <ul class="bullets">
        <li><strong>Multi-provider inference router (Go):</strong> Architected a zero-overhead OpenAI-compatible inference router with declarative routing policies, SLA fallback chains, adaptive backoff retry, and per-provider circuit breaking across local GPU fleets and serverless APIs.</li>
        <li><strong>On-demand LLM serving on GPU (Slurm + vLLM):</strong> Designed model serving catalog activating models only upon real request; two-node tensor-parallel serving on DGX Spark with fixed placement to eliminate eviction thrash and optimize Time-To-First-Token (TTFT).</li>
        <li><strong>Observe/plan/act/verify agent pipeline (Clojure/Python):</strong> Built multi-role autonomous agent orchestrator (planner → implementer → tests → reviewer → gate) with strict workspace boundaries, supported by an exhaustive test suite of <strong>815 tests / 3,104 assertions</strong>.</li>
        <li><strong>Security, compliance &amp; auditability:</strong> Implemented immutable audit trails (SHA-256 chained hash, integrity-verification endpoint), fail-closed stop chain, network egress allowlists, and automated PII redaction (Presidio + OpenMed).</li>
        <li><strong>Context indexing &amp; cost telemetry:</strong> Engineered <em>context-graph-engine</em> in Go to precompute task-scoped repository context graphs for coding agents; implemented GPU power and Slurm compute cost telemetry via Prometheus.</li>
      </ul>
      <div class="tech-tags"><strong>Tech:</strong> Python, Go, Clojure, Slurm, vLLM, Open WebUI, Qdrant, Keycloak/OIDC, Prometheus, Docker, FreeBSD, WireGuard, Terraform</div>
    </div>

    <div class="exp-entry">
      <div class="exp-header">
        <div class="exp-title">Multi-Tenant AI Agent Engine &amp; SMB Intelligence — Rohana / Daelaam <span class="role">· Technical Lead</span></div>
        <div class="exp-date">Jun 2026 – Present</div>
      </div>
      <div class="exp-desc">Conversational AI engine for multi-tenant agents (WhatsApp/Telegram), with RAG grounded exclusively on tenant documents, schedule guardrails, LGPD-by-design physical isolation, and hyper-local SMB intelligence pipelines.</div>
      <ul class="bullets">
        <li><strong>Hyper-local SMB intelligence pipeline (OSM Lead Probe):</strong> Built an OpenStreetMap automated data scraper and scoring pipeline calculating a 5-signal digital presence metric across 88 SMB leads in Niterói, generating actionable prospect intelligence at zero API cost.</li>
        <li><strong>Deterministic resolver-graph orchestration:</strong> Implemented capability-based resolution (tenant → intent → guardrails → RAG → LLM → verified answer) over an in-memory high-throughput message bus (Aeron IPC / Datahike).</li>
        <li><strong>Physical multi-tenant vector isolation:</strong> Dedicated vector index per tenant (TurboVec in-process via Python/FastAPI and Qdrant) with tenant IDs stamped by the datastore and validated fail-closed on every retrieval to eliminate cross-tenant data leakage.</li>
        <li><strong>Fail-closed privacy &amp; grounding verification:</strong> Integrated Presidio pt-BR NLP anonymizer scrubbing prompts pre-inference; responses require verified source citation matching before emission to eliminate hallucinations.</li>
      </ul>
      <div class="tech-tags"><strong>Tech:</strong> Python (FastAPI, libpython-clj), Clojure, Pathom 3, Qdrant, TurboVec, Presidio, Aeron IPC, Datahike, Claude API, Ollama</div>
    </div>

    <div class="exp-entry">
      <div class="exp-header">
        <div class="exp-title">Algorithmic Trading Platform &amp; Execution Engine — Ark <span class="role">· Lead Architect &amp; Developer</span></div>
        <div class="exp-date">2025 – 2026</div>
      </div>
      <div class="exp-desc">Proprietary event-driven quantitative trading and market analytics platform spanning live order execution, research, and microstructure data processing under strict latency and risk constraints.</div>
      <ul class="bullets">
        <li><strong>Risk engine as code ("constitution"):</strong> Formulated hard stops in pure BigDecimal for drawdown, leverage, position size, and data staleness, verified with generative tests; bitemporal transaction logging in XTDB for point-in-time auditability without lookahead bias.</li>
        <li><strong>Clojure → Go high-throughput migration:</strong> Re-engineered streaming and collection layer to a standalone Go binary over NATS JetStream, eliminating JVM footprint and running 24/7 WebSocket feeds from multiple exchanges.</li>
        <li><strong>Operational RiskGuard &amp; execution:</strong> Built REST order adapter (place/close, SL/TP, leverage) behind a multi-stage RiskGuard with automated reconciliation and instant kill-switch.</li>
        <li><strong>Cockpit terminal:</strong> Developed native desktop trading terminal in Go + Wails v2 + Svelte 5 over ~1µs local IPC, cutting memory usage by 70% while streaming real-time market aggression and order books.</li>
      </ul>
      <div class="tech-tags"><strong>Tech:</strong> Go, Clojure, Polylith, XTDB, NATS JetStream, Redis Streams, Wails v2, Svelte 5, Prometheus, Docker</div>
    </div>

    <div class="exp-entry">
      <div class="exp-header">
        <div class="exp-title">Multi-Acquirer Payment Orchestration Platform — Octopus Pay <span class="role">· Senior Software Engineer</span></div>
        <div class="exp-date">2022 – Jul 2025</div>
      </div>
      <div class="exp-desc">High-availability financial orchestration platform managing 25+ live integrations for e-commerce and payment gateways, processing millions of transactions per month with 99.99% uptime.</div>
      <ul class="bullets">
        <li><strong>Financial gateway adapters:</strong> Architected and maintained 25+ canonical adapters for major payment gateways (Adyen, Cielo, eRede, Pagar.me, Mercado Pago, Getnet) and anti-fraud engines (ClearSale, Konduto).</li>
        <li><strong>High-throughput ETL processing (Summon):</strong> Built resilient financial event ETL pipeline with strict idempotency, at-least-once delivery guarantees, and automated circuit breaking.</li>
        <li><strong>Transactional-analytical architecture:</strong> Implemented immutable financial event store in Datomic and EQL/Pathom, enabling real-time computation and derivation of complex transactional attributes.</li>
        <li><strong>Engineering quality &amp; automated testing:</strong> Authored comprehensive unit, integration, and contract test suites, establishing rigorous bug-prevention discipline across the engineering team.</li>
      </ul>
      <div class="tech-tags"><strong>Tech:</strong> Clojure, ClojureScript, Datomic, Pathom 3, PostgreSQL, Clara Rules, AWS (ECS, Lambda, SQS), Pulumi, CI/CD</div>
    </div>

    <div class="exp-entry">
      <div class="exp-header">
        <div class="exp-title">B2B Marketplace Platform — Zougue MPMS <span class="role">· Backend Engineer</span></div>
        <div class="exp-date">2020 – 2022</div>
      </div>
      <div class="exp-desc">Enterprise marketplace management and catalog platform integrated with major e-commerce ecosystems (VTEX).</div>
      <ul class="bullets">
        <li>Developed high-throughput VTEX integration endpoints for catalog, SKU, pricing, dynamic inventory, and order fulfillment.</li>
        <li>Designed multi-tenant Datomic schemas and resolver graphs for multi-seller marketplace queries with real-time computed margins and rule-based commission routing (Clara Rules).</li>
      </ul>
      <div class="tech-tags"><strong>Tech:</strong> Clojure, ClojureScript, Datomic, Pathom 3, Clara Rules, VTEX, Metabase, PostgreSQL</div>
    </div>
  </section>

  <section>
    <h2>Education &amp; Training</h2>
    <div class="edu-grid">
      <div class="edu-item">
        <strong>Bachelor's in Software Engineering</strong>
        <span>Descomplica Faculdade Digital (2024 – Present)</span>
      </div>
      <div class="edu-item">
        <strong>Bachelor's in Physics (incomplete)</strong>
        <span>Universidade Federal Fluminense — UFF (2015 – 2018)</span>
      </div>
      <div class="edu-item" style="grid-column: span 2; margin-top: 2px;">
        <strong>Full Cycle 3.0 (Specialized Certification)</strong>
        <span>OAuth 2.0, OpenID Connect, Keycloak, Apache Kafka, EDA, Microservices, Hexagonal Architecture, DDD, Kubernetes, Terraform, Observability</span>
      </div>
    </div>
  </section>

  <section>
    <h2>Languages</h2>
    <div style="font-size: 8.4pt; color: #334155;">
      <strong>English:</strong> Advanced — Full Professional Fluency (spoken &amp; written) &nbsp;·&nbsp; 
      <strong>Portuguese:</strong> Native &nbsp;·&nbsp; 
      <strong>German:</strong> Basic &nbsp;·&nbsp; 
      <strong>Spanish:</strong> Basic
    </div>
  </section>

</body>
</html>
"""

html_path = TECLA_DIR / "Patrick_Serrano_Applied_AI_Engineer_Tecla_2026.html"
pdf_path = TECLA_DIR / "Patrick_Serrano_Applied_AI_Engineer_Tecla_2026.pdf"

html_path.write_text(html_content, encoding="utf-8")

cmd = [
    "/usr/bin/chromium",
    "--headless",
    "--disable-gpu",
    "--no-sandbox",
    "--run-all-compositor-stages-before-draw",
    "--no-pdf-header-footer",
    f"--print-to-pdf={pdf_path}",
    f"file://{html_path}"
]

res = subprocess.run(cmd, capture_output=True, text=True)
