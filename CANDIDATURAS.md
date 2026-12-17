# Candidaturas — Panorama

Status consolidado em **2026-12-17**. Atualize conforme cada processo andar.

## Em andamento — `in-progress/`

| Empresa | Vaga | Status | Rastro na pasta |
|---|---|---|---|
| [tecla](in-progress/tecla/) | Applied AI Engineer ($3,500/mo · Remoto LATAM) | Pronto para envio — CV customizado, cover letter e fit analysis ✅ | JD, fit analysis, cover letter, currículo `.tex` ✅ |
| [arcoeducacao](in-progress/arcoeducacao/) (Isaac) | Software Engineer II · Backend (Go) — Identidade & Plataforma | Inscrito (2026-06-03), aguardando retorno | JD, prep de entrevista, stack, currículo ✅ |
| [buzzlabs](in-progress/buzzlabs/) | (ver carta de apresentação) | **Respondeu (2026-10-08)** — convite para call de ~30 min; resposta preparada | email, carta, prep, resposta ✅ |
| [stone](in-progress/stone/) | Sênior Software Engineer · Golang (remoto) | Inscrito (2026-06-03), aguardando retorno | JD, análise de fit, processo, currículo ✅ |
| [strider](in-progress/strider/) | AI/Agent Engineer (CV EN v4 por sistema/contribuição) | CV v4 pronto (2026-12-16); envio não registrado | Posicionamento, geração, auditoria agy, revisão, `.tex` v1-v4 ✅ |
| [onfly](in-progress/onfly/) | Fullstack Sênior | A confirmar — sem notas de processo | Currículo apenas ⚠️ (ver `PROCESSO_SELETIVO.md`) |

## Próximas — `todo/`

| Empresa | Vaga | Observação |
|---|---|---|
| [brasilparalelo](todo/brasilparalelo/) | (ver `jd.md`) | Análise de fit, cover letter e currículo prontos ✅ |
| [EY](todo/EY/) | Engenheiro(a) de IA — Pleno (FSO) | Só a JD — currículo por empresa ainda não gerado |
| [clicksign](todo/clicksign/) | Backend Sr (Rails ou Go), remoto, 2 vagas | **Prioridade 1** · postada 14/12 (Gupy) · só `jd.md` | JD/fit rápido; falta texto de candidatura |
| [benzinga](todo/benzinga/) | AI Engineer Data APIs (Go+Python), worldwide, US$90-100k | Melhor fit técnico · vaga de 30/08 **não confirmada aberta** · exige Loom+repo | JD, ideia do Loom |
| [sigalei](todo/sigalei/) | Eng. Software Sênior, remoto CLT, ~14-17k (não confirmado) | Reabrir anúncio e confirmar faixa/regime | JD |
| [petlove](todo/petlove/) | Especialista Backend Go (post 16/12) | Encaixe fraco (Go alto volume + financeiro regulado); regime/local/salário desconhecidos | JD |
| [sysmanager](todo/sysmanager/) | Engenheiro(a) de Software (Clojure e React) — Remoto | JD, análise de fit, cover letter e currículo `.tex` prontos ⚠️ PDF pendente |

## Encerradas — `archived/candidaturas/`

| Empresa | Motivo |
|---|---|
| [boticario](archived/candidaturas/boticario/) | Inscrições encerradas (publicada 2026-04-15) |
| [globo](archived/candidaturas/globo/) | Prazo vencido em 2026-07-10 |
| [olx](archived/candidaturas/olx/) | Prazo vencido em 2026-07-18 |

## Descartadas na triagem de 2026-12-17 (sem pasta)

| Vaga | Motivo |
|---|---|
| CDL Caxias Backend Sr AI Eng | Escopo encaixa, mas regime/remoto não constam; só serve se remoto CLT |
| Jobgether Tech Lead Payroll (Clojure) | Liderança/on-call: gap |
| Salesforge Sr Backend AI Agents | "Anywhere in Europe", fuso europeu; só se aceitarem fuso BR |
| Clera, OX Security | 8+a Java/Kotlin; só Argentina/TS obrigatório |
| Java/.NET/PHP, Cognyte, Virtasant, Perforce, micro1 | Stack fora |
| Pathbit, Kognit, Fmx, Wellhub, iFood, EPAM | Fechadas |
| LinkedIn 4496123476, 4498599222 | Não verificadas (HTTP 429) |

## CV vigente

- Conteúdo mais atual: `in-progress/strider/Patrick_Serrano_CV_EN_STRIDER_v4-20261216.tex` (Ping Hai, Ark, Unico no Moleque; infra atribuída ao que o git mostra).
- Bases genéricas: `_base/Patrick_Serrano_CV_2026.tex` (PT), `_base/Patrick_Serrano_CV_EN_2026.tex` (EN) — **ainda não refletem o v4**.

## Fluxo de trabalho

- **Nova candidatura:** criar pasta em `todo/<empresa>/` com `jd.md`; gerar `.tex`
  por empresa a partir de `_base/` (ver seção *How to Compile PDFs* no [README.md](README.md)).
- **Aplicada:** mover a pasta para `in-progress/<empresa>/` e adicionar
  `PROCESSO_SELETIVO.md` + `fit_analysis.md`.
- **Encerrada:** mover para `archived/candidaturas/<empresa>/` e registrar o motivo
  no índice de lá.
