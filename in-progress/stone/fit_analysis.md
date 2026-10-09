# Análise de Fit — Stone (Sênior Software Engineer · Golang)

**Vaga:** Sênior Software Engineer — Golang (Remoto, #Li-Remote)
**Fonte:** LinkedIn / Stone Tech
**Inscrição:** 2026-06-03 (ver timeline em `PROCESSO_SELETIVO.md`)
**Status:** Inscrito — aguardando retorno

---

## Resumo da vaga

Time de engenharia da Stone Tech (Stone Co., Pagar.me, Ton, Vitta). Foco em:

- Desenvolvimento e manutenção de funcionalidades em **sistemas críticos** da companhia
- Requisitos não-funcionais de primeira ordem: **desempenho, escalabilidade, segurança,
  disponibilidade, confiabilidade, resiliência, integrabilidade**
- **Go** como linguagem de desenvolvimento
- **Banco relacional** (PostgreSQL, MySQL)
- **Arquitetura de microsserviços**
- Testes automatizados, code review, questionar gaps de arquitetura
- Colaboração em code reviews com foco em boas práticas

**Processo:** Inscrição → Entrevista People → Avaliação Técnica (1–2 conversas e/ou
desafio) → Check de Cultura → Feedback.

---

## Fit — pontos fortes

| Requisito da vaga | Evidência no currículo |
|---|---|
| Go em produção | NeoTek (roteador de inferência em Go), Ark (re-arquitetura Clojure→Go, binário único em NATS JetStream) |
| Sistemas críticos / financeiro | Octopus Pay (25+ integrações, 99.99% uptime, milhões de eventos/mês); domínio de pagamentos e antifraude |
| RNFs (disponibilidade, resiliência) | Circuit breakers, fallback chains, retry com backoff+jitter; RiskGuard com kill-switch no Ark |
| Microsserviços / EDA | Summon (ETL de alta vazão), arquitetura event-driven, CQRS, Polylith |
| Testes automatizados | Suíte do Octopus Pay (unit/integration/contract); 815 testes / 3104 assertions na pipeline de agentes |
| Code review / mentoria | Liderança técnica via code reviews rigorosos, pair programming e mentoria (Octopus Pay) |
| Postgres / relacional | PostgreSQL (skill); modelo mental ACID consolidado via Datomic |

**Sinergia cultural:** os pilares da Stone (Own It, Live the Ride, No Bullshit, Team Play,
The Reason) casam com o perfil de quem constrói produto próprio e reescreve arquitetura
orientado a resultado — narrativa já usada em processos anteriores (Arco/Isaac).

## Gaps honestos e como apresentar

| Gap | Como apresentar |
|---|---|
| Go recente (vs. Clojure histórico) | "Go é o que mais escrevo hoje — roteador de inferência e binário de trading em produção. Clojure é o histórico profundo; Go é a ferramenta atual." |
| PostgreSQL sem produção pesada | "Conceitos ACID via Datomic (log imutável). Drivers Go (pgx) solidificando." |
| MySQL | "Postgres é o modelo; SQL portável entre dialetos." |

---

## Próximo passo sugerido

- Usar a `ENTREVISTA_ISAAC_PREP` (Arco) como base de STARs — o vocabulário de
  RNFs e sistemas críticos é praticamente idêntico ao da Stone.
- Preparar 2–3 STARs específicos: Summon (throughput + entrega), RiskGuard
  (segurança por design), re-arquitetura Clojure→Go (resiliência + decisão técnica).
