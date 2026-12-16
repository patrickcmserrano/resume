# Geração do CV STRIDER (2026-12-13)

Arquivos: `Patrick_Serrano_CV_EN_STRIDER.tex` (final), `Patrick_Serrano_CV_EN_STRIDER.rascunho.tex` (cópia do rascunho). Não compilado (sem LaTeX local). Checagem mecânica: chaves balanceadas, 5/5 `itemize`, sem `& _ #` sem escape, sem caractere não-ASCII.

## (a) O que mudou vs. rascunho
- Ordem: Ping Hai/CTNI → pipeline de agentes (novo, entrada própria) → Moleque (agora uma entrada só, com Octopus Pay, Zougue e projetos iniciais dentro) → Rohana → Ark (ambos cortados para 3 bullets).
- Summary reescrito para a vaga: Claude Code diário, worktree isolado, locked-test, gates fail-closed, aprovação humana, ADRs e debug com evidência.
- Bullet novo de **incidente de produção** (rollback vLLM 0.30→0.28), que atende ao requisito "debug production incidents".
- Infra (OpenTofu, WireGuard, pf, jails VNET, trilha SHA-256, egress allowlist) **saiu dos bullets do Patrick**: o git mostra que quem fez foi majoritariamente o sócio (ver tabela). A plataforma é apresentada como "two-person engineering team" e a parte do Patrick vem explícita.
- 815 tests / 3104 assertions foi **reatribuído**: no rascunho estava no pipeline de agentes, mas é a suíte do backend do portal (small-pine).
- Octopus Pay: datas 2022–Jul 2025 → **2020–2024**; "25+ integrations" → **14 provedores externos**. Saíram "Architected Summon", "millions of events/month", Pulumi e Onyx; Clara Rules perdeu destaque.
- Skills: saíram Node (já não constava), Kafka, Kubernetes, Pulumi, OpenTofu, Terraform, SQS/Lambda/ECS, Redis, CQRS, Microservices e a seção Additional Training. TypeScript ficou só como "(Svelte front ends)".
- Headline: "Senior Software Engineer (AI Agents · Backend · LLM Infrastructure)". Nenhuma entrada de experiência traz "Senior". Não aparecem Ian Fernandez, NeoTek, valor do CTNI nem Zimbra.

## (b) Afirmação → verificação → resultado
| Afirmação | Como | Resultado |
|---|---|---|
| Moleque 2018–2025, intern/junior/mid | `companies.json` (moleque.excerpt) | OK |
| Octopus Pay 2020–2024, ~1.350 commits | `git -C motor-de-pagamentos log --author=atrick`: 2020-01-07..2024-11-06; `motor-de-pagamentos-docs/03-retrato-patrick.md`: 1.349 no develop, último 2024-09-30 | OK (rascunho dizia 2022–Jul 2025: errado) |
| 14 provedores externos | `git ls-files` com `/adaptors/<x>/` + commits do Patrick por adaptador: adyen, cielo, clearsale, getnet, konduto, loja_integrada, mercadopago, pagali, pagarme, rede, tuna, unico, vtex, whatsapp | 14 com commits dele (21 diretórios, alguns internos). "25+" não sustentado por provedores; o doc 04 diz que passa de 25 só contando suboperações |
| Pix ponta a ponta, Adyen Pix 2023, Cielo inteiro | `03-retrato-patrick.md`; `git log --grep=pix` 2022-08..2023-10, `--grep=cielo` 2023-11 | OK |
| Iniciou migração Pathom 2→3 (2022) | `git log -i --grep=pathom3`: primeiros commits do Patrick em 2022-02-04 | OK ("started and drove"; "Led" suavizado) |
| Módulo de API pública, Reitit/Pedestal/Swagger, JWT com testes | `git log -- projects/octopus-pay-http`: 15 Patrick / 1 Nilton; authentication.clj(+_test) só Patrick; 9 commits swagger/openapi | OK |
| Testes de contingência de circuit breaker | commit `cbbfd24d7` | OK |
| ~90 namespaces de teste adicionados | `git log --author=atrick --diff-filter=A --name-only` com `_test.clj` = 90 | OK |
| Summon "arquitetado" por ele | `git log` dos arquivos summon: primeiro commit de Nilton; doc 04 #9: Enzzo 2020 | FALSO → removido |
| Pulumi/IaC na AWS | 1 commit dele em `infra/pulumi` | Removido |
| Ping Hai, Founder & Software Architect, Jul 2026– | `companies.json` (ping-hai); `dev-machine` primeiro commit 2026-07-08 | OK |
| CTNI contratado e em produção | `pinha/docs/CASE-CTNI.md` §3 | OK |
| Divisão de autoria (time de 2) | `git log` por autor: dev-machine Ian 1779 / Patrick 431; small-pine Ian 331 / Patrick 166; small-router Patrick 225 / Ian 32 | Plataforma = time de 2. Router é do Patrick |
| Router: fallback, retry backoff+jitter, circuit breaker, SSE/tools, /metrics, custo por sessão, live-tested | `small-router/README.md` (Status); `internal/breaker/breaker.go`, `internal/retry/retry.go` | OK |
| 117 arquivos de teste Go no router | `git ls-files \| grep -c _test.go$` | 117 (601 `func Test`) |
| Incidente vLLM 0.30 (5 jobs mortos, volta para 0.28) | `dev-machine` commit `4a152b8b` (Patrick, 2026-09-29) | OK |
| TTFT 0.43→≤0.02 s, mesmo throughput | `pinha/ai-factory-task-pack/M5-medicoes-spark02-2026-09.md:382,398` (autor: Patrick) | OK |
| ADR-0037 (nó dedicado do âncora, nó compartilhado dos pequenos, fim do thrash) | `pinha/apps/small-pine/docs/adr/0037-…md`, autor Patrick, 2026-09-28 | OK. No rascunho ficou ambíguo: em `dev-machine`, ADR-0037 é outra (CI jails) |
| 815 tests / 3104 assertions / 0 failures | `pinha/docs/reports/2026-09-08-relatorio-sessao-orphan-sweep.md:10` | OK, mas é suíte do small-pine (rascunho atribuía ao pipeline) |
| 403 em /rag/query e /rag/ingest; template reescrito após prompt injection; PII antes do embedding; admin sem acesso aos chats | `CASE-CTNI.md` §2–3 | OK (autoria dividida: rag P=40/I=40 commits) |
| Pipeline: worktrees, locked-test, gates, review/PR via GitHub App, OTLP, autoresume | `swe-dispatcher/README.md`; `git grep -il` locked/worktree/otlp em `src/` | OK |
| 46 branches de tarefa mergeadas (nov–dez 2026) | `git log --grep='^Merge feat/' \| wc -l` = 46 (2026-11-19..12-12) | OK |
| 90 namespaces de teste no swe-dispatcher | `git ls-files \| grep -c _test.clj$` | OK |
| CGE: só stdlib, sem LLM; tool calls 184→5, custo −82% | `context-graph-engine/README.md`; `docs/architecture-context.txt:332,336` | OK, mas é **uma** rodada de benchmark (escrito "recorded benchmark run") |
| Rohana: Pathom, tenant .edn, Presidio, grounding, GitHub Actions, 88 leads | `rohana/README.md:30,265`, `git ls-files src`, `.github/workflows/{clojure,deploy}.yml` | OK |
| Ark: risk-guard com test.check, XTDB, Polylith | `ark-engine`: `components/risk-guard/test/.../generative_test.clj`, `workspace.edn` | OK |
| Ark Go: Bitget/OKX/Bybit, executor com kill-switch/journal/reconciliação, modo paper, 235 testes Go | `git -C ark-streams grep -il` em `internal/`; `git ls-files \| grep -c _test.go$` | OK |
| Terminal: CI com Gitleaks, go vet/build/test, type-check; v1.3.1 | `ark-terminal/.github/workflows/ci.yml`; tag v1.3.1 (2026-11-20) | OK (rascunho dizia v1.2.1) |
| Benchmark de 66 µs / 100 candles | `ark-streams/docs/BENCHMARK_REPORT.md:49` (Go bench) | Verdadeiro, mas cortado por espaço |

## (c) Removido ou suavizado por falta de verificação
- "~100× streaming latency" e "70–78% memory" (Ark): no `BENCHMARK_REPORT.md` são estimativas (TCP loopback "~100–200 µs" contra "~1 µs" em memória; RAM do Chrome "~400–600 MB"), não medição → removidos.
- "millions of financial events per month", "high-availability", "test for every bug fixed", "disseminated practices via code reviews and pair programming", "technical leadership in architecture": sem fonte → removidos.
- "Architected Summon" (falso), Pulumi (1 commit), Onyx (nunca foi para produção, doc 04 #1), Clara Rules no MPMS (2 commits) → removidos.
- Infra (OpenTofu, WireGuard, pf, jails, trilha SHA-256, egress allowlist, Grafana/OTel): majoritariamente do sócio (ex.: wireguard P=9/I=76, freebsd P=6/I=141, prometheus P=0/I=10) → tirados dos bullets; FreeBSD/Ansible/Slurm ficaram só em Skills.
- Rohana: "migrated NATS→Aeron" (commit do sócio, 2026-07-23) e TurboVec (arquivo do sócio) → removidos. Presidio virou característica do sistema, não autoria.
- Two-node tensor-parallel/NVFP4 (tensor-parallel P=0/I=4), telemetria de energia via nvidia-smi e "GPU-hours" (0 ocorrências) → removidos.
- Formação (Descomplica, UFF) e idiomas: não há arquivo para conferir; mantidos como estavam (fato pessoal).

## (d) Dúvidas que só o Patrick resolve
1. "two-person engineering team" na entrada Ping Hai: ok declarar assim (sem nome) ou prefere outra forma? Pelo git, a infra é sobretudo do sócio.
2. Octopus Pay: produto da própria Moleque ou projeto de cliente? `companies.json` diz "Moleque's payments core"; CONTEXT.md diz consultoria. O CV não qualifica.
3. Octopus Pay estava em produção com tráfego real? As homologações Cielo/Adyen sugerem que sim, mas o CV evita afirmar volume.
4. Mentoria (requisito da vaga): existe caso concreto (estagiário, par, review) que dê para citar? Hoje o CV não fala de mentoria.
5. On-call: houve plantão formal no CTNI ou na Moleque? O CV só mostra o incidente resolvido.
6. "English: Advanced — full professional proficiency": ainda é a autoavaliação certa? Há certificado?
7. Período do contrato CTNI: o CV usa Jul 2026 (primeiro commit), não a data do contrato.
8. Compilar localmente (Overleaf ou outra máquina) e conferir se cabe em 2 páginas. Se passar, o primeiro corte é o bullet "Privacy by architecture" ou a entrada Rohana.
