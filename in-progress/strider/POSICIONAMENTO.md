# POSICIONAMENTO — Strider "Software Engineer Claude + AI Agents" (Programathor 33948)
Rascunho 2026-12-14. Fonte da vaga: texto lido em 2026-12-14. Tags: [M] medido, [L] li, [P] declarado por Patrick, [H] vem do handoff 2026-12-13 (não re-medido), [I] inferido.

## Requisito -> prova -> lacuna

| Requisito da vaga | Prova | Lacuna (1 linha) |
|---|---|---|
| 6+ anos de desenvolvimento | Clojure no Moleque 2020-01..2024-11 [H]; total declarado 7 anos [P] | Soma de anos não reconciliada; perfil Strider mostra "0 years" até preencher experiências. |
| Stack mainstream forte | Clojure 6 anos [P], Go desde 2026-02-18 [H], TS ~1 ano [P] | Clojure/Go não são "mainstream" e TS tem ~1 ano: risco de filtro. |
| Claude/agentes no dia a dia | Chat Claude desde 2025-03 (export claude.ai) [H]; trailers Claude no git desde 2026-03-04 [H]; Claude Code local desde 2026-03-04 [H, data informada por Patrick 2026-12-16] | Agentes < 1 ano; "diário desde 2025" NÃO é sustentado. |
| Dono de sistema do design à operação | small-router (2026-08), swe-dispatcher (2026-11), ark-streams executor com shadow mode e Gate 4, TechSentry rodando 3x/dia por timer systemd [L] | Sem usuários externos nem SLA; ark-streams não comprovado em produção real. |
| Depurar incidentes de produção | Git: 13d69d20 (watchdog OWUI, 502 >1h), a49a55d0+31c3a3e (27 loops órfãos, load 17,6->0,82), f62c94dc (relay wg2), postmortem a8ad31f [H] | Logs/métricas/traces como ferramenta não medidos; dev-machine é majoritariamente do Ian (1790:435): dizer "co-construí e operei". |
| Quebrar problema em tarefas para agentes, com critério de aceitação | SPECs do swe-dispatcher com arquivos permitidos/proibidos fail-closed, ex.: `docs/plans/lar-fontes.md` LAR01..03 [L] | Sem contagem de tarefas/MRs entregues (passo 1 do handoff). |
| Verificar código de IA com testes e review, assumindo a responsabilidade | Locked-Test (`git diff test/` vazio), bundle [AUDIT], auditor externo, rodadas de audit r1..r4 em `swe-dispatcher/test/fixtures/replan/` [L] | Sem números: MRs auditados, taxa de FAIL, defeitos pegos pelo gate. |
| Explicar trade-offs e escrever design docs/ADRs | `ark-streams/docs/adr/ADR-001`, `docs/RISK_GUARD_SPEC.md` (flatten vs bloquear, `:132`), `TechSentry/docs/scaling-datahike.md` [L] | Docs-chave têm trailer Claude; autoria do raciocínio não provada por git. ADRs do dev-machine: 56 Ian : 2 Patrick. Precisa defesa oral. |
| System design profundo (filas, caches, domínios de falha) | NATS JetStream + KV, dedup de SignalID, matriz de perda de conexão fail-closed (RISK_GUARD_SPEC §5) [L] | Cache e API sob carga não medidos. |
| Produtivo em stack nova em semanas | Go desde 2026-02-18 já com small-router em 2026-08 [H] | Não inflar Go: ~10 meses, "<1 ano" no form. |
| Desenvolver sozinho lendo código e reproduzindo bugs | Incidentes acima com diagnóstico com controles (spark02) [H] | Evidência indireta; nenhuma tarefa em código de terceiros medida. |
| CI/CD, observabilidade, checagens automáticas | `build.yml`, `worker-local.sh` com `flock`, `deploy-gh-pages-manual.sh` com recusa de relatório vazio (TechSentry) [L]; `make test` + `repo-index verify` [L] | Observabilidade (métricas/traces) não demonstrada. |
| Compartilhar workflows de IA | claude-config, skills, handoffs, CLAUDE.md [L] | Sem time para quem compartilhar. |
| Inglês forte, falado e escrito | CV em inglês | English check da Strider pendente; falado não medido. |
| Parceria com PM / não técnicos | NADA medido | Perguntar a Patrick (Moleque, consultoria). |
| Liderar design reviews | Auditor externo revisa seus specs [L] | Review de time não comprovada. |
| On-call, mentoria, contratar/onboard | Nenhuma | NÃO afirmar. Dizer: operei incidentes, sem on-call formal nem mentoria. |

## Headline sugerida
Engenheiro que opera agentes de IA com gates determinísticos e fail-closed: spec com escopo rígido, testes travados, auditoria externa e postmortem, em Clojure/Go.

## 3 provas fortes (hoje)
1. Verificação de código de agente: Locked-Test + bundle [AUDIT] + auditor externo (falta número, passo 1).
2. ADR-001 + RISK_GUARD_SPEC: decisões com porquê (BarCloseTime vs Timestamp, KV vs subject, feed parado bloqueia entrada e nunca saída, flatten). Só se Patrick defender de cabeça.
3. Incidentes com diagnóstico e controle: loops órfãos (load 17,6->0,82), watchdog OWUI, relay wg2.

## Não afirmar
On-call, mentoria, hiring, "107 GiB", TTFT 0,02s, Node, ranking de commits, "Senior" em Octopus Pay, "construí a infra", "diário desde 2025".
