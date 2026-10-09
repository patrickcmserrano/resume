# Processo Seletivo — Onfly

## Fullstack Sênior

**Data de inscrição:** desconhecida (pasta criada até 2026-06-23)
**Status:** a confirmar — pasta sem notas de processo
**Canal:** a confirmar

---

## Arquivos desta pasta

| Arquivo | Descrição |
|---|---|
| `Patrick_Serrano_Onfly_FullStack_Senior_2026.tex` | Currículo fonte LaTeX |
| `Patrick_Serrano_Onfly_FullStack_Senior_2026.pdf` | Currículo PDF enviado |

> **Faltando (reconstrução pendente em 2026-10-09):**
> - `jd.md` — a job description original não está no repo
> - `fit_analysis.md` — não foi produzida
> - `PROCESSO_SELETIVO.md` — este arquivo é a única nota de status
> - O `PLANO_DE_ESTUDOS_ONFLY.md` foi perdido na limpeza (ver `archived/README.md`)

---

## ⚠️ Divergências do `.tex` em relação à base atual

O `Patrick_Serrano_Onfly_FullStack_Senior_2026.tex` é **anterior** à consolidação
da fonte única (`resume.yaml` + `_base/`) e ficou dessincronizado. Ao revisitar
esta candidatura, corrigir:

1. **Posicionamento:** o título é "Engenheiro de Software Fullstack Sênior" com
   narrativa Node/NestJS/TypeScript. O posicionamento atual é
   **"Senior Software Engineer (Backend · AI Infrastructure)"**.
2. **Entradas inexistentes na base:** inclui **BDL Assetto** como experiência
   profissional e datas próprias para Ark ("Jul 2025 – Atual") e Octopus
   ("2022 – 2025" / "2020 – 2021") que não casam com `resume.yaml`.
3. **Sem entradas recentes:** faltam NeoTek / AI Factory e Rohana.
4. **Skills divergentes:** lista Kafka, RabbitMQ, DynamoDB, MongoDB, NestJS — a
   base atual não os reivindica. Verificar se algum foi adquirido de fato antes
   de reintroduzir.

**Recomendação:** regenerar este `.tex` a partir de `_base/Patrick_Serrano_CV_2026.tex`
com enfoque fullstack, em vez de manter a versão divergente.

---

## Notas

- Confirmar se o processo segue vivo. Se encerrado, mover a pasta para
  `archived/candidaturas/onfly/`.
