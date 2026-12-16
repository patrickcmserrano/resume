# Resposta ao Marcelo Nomoto — Buzzlabs

**Contexto:** retorno em 2026-10-08 (16:42) do Marcelo Yuji Nomoto
(`marcelo@buzzlabs.com.br`) sobre o e-mail enviado ao Leandro
(`leandro@buzzlabs.com.br`, via indicação do Wallysson). Elogio explícito a
Datomic + Pathom em sistemas financeiros. Convite para conversa de ~30 min
sobre vaga sênior: microsserviços, transações distribuídas com mensageria
(Kafka/MQ), bancos relacionais e não relacionais (Datomic, DynamoDB), Clojure.
Projeto inicial de 3 a 6 meses, possibilidade de emendar; remoto, dedicação
integral, contratação PJ.

**Sobre o contato anterior:** o "Leandro tentou contato antes, mas não obteve
resposta" **não foi ruído de canal** — foi um contato real do Leandro que ficou
sem retorno (confirmado pelo usuário em 2026-10-09). Portanto: assumir de forma
direta e breve, sem inventar desculpa técnica nem se alongar em justificativas.

**Decisões:** propor janelas amplas (não horários fixos); não tocar no gap de
Kafka por e-mail (tratar só na call, conforme prep); reconhecer o contato não
respondido sem rodeios.

---

## Versão principal (revisada — pronta para envio)

**Para:** marcelo@buzzlabs.com.br
**Assunto:** Re: Currículo - Patrick Serrano (Indicação: Wallysson Oliveira)

---

Olá, Marcelo, tudo bem?

Obrigado pelo retorno — fico contente que a experiência com Datomic e Pathom
em sistemas financeiros tenha chamado atenção.

E peço desculpas pelo contato do Leandro que ficou sem resposta da minha parte;
foi falha minha, e faço questão de retomar agora.

Tenho bastante interesse na vaga. O contexto que você descreveu está bem
alinhado com o que venho fazendo: arquitetura de microsserviços, modelagem em
Clojure e bancos não relacionais orientados a dados (Datomic) formaram a base
dos últimos projetos, principalmente em pagamentos e fintech. O modelo PJ,
remoto e com dedicação integral também funciona bem para mim, e um projeto
inicial de 3 a 6 meses com possibilidade de emendar outros é um formato que me
interessa.

Para eu me preparar melhor: essa conversa de 30 min é mais uma triagem com você
ou já um papo técnico? E o projeto é mais construir algo novo ou evoluir algo
que já existe?

Sobre horários, tenho flexibilidade nos próximos dias. Fico à disposição em um
destes blocos (horário de Brasília):

- sexta (hoje, 09/10) à tarde (13h–18h)
- terça (13/10) pela manhã (9h–12h)

Se algum deles funcionar, me diga o horário que preferir; se for melhor para
você outro período, também me ajusto — basta sugerir. Se preferir enviar um
link de agenda, uso direto por lá.

Um abraço,
Patrick Serrano
patrickcmserrano@gmail.com

---

### Nota sobre os horários

- **Segunda 12/10 é feriado** (não oferecer).
- Blocos oferecidos: **sexta 09/10 à tarde** e **terça 13/10 de manhã**.
- Objetivo: ganhar tempo para se preparar antes da conversa.

---

## Versão curta (se preferir algo mais direto)

**Assunto:** Re: Currículo - Patrick Serrano (Indicação: Wallysson Oliveira)

---

Olá, Marcelo, tudo bem?

Obrigado pelo retorno — fico contente que a experiência com Datomic e Pathom
em sistemas financeiros tenha chamado atenção. Peço desculpas pelo contato do
Leandro que ficou sem resposta da minha parte.

Tenho interesse na vaga: microsserviços, Clojure, modelagem em bancos não
relacionais (Datomic, XTDB) e o formato PJ remoto com dedicação integral estão
bem alinhados com o que venho fazendo. Para a conversa de ~30 min, tenho
flexibilidade nos próximos dias: quinta e sexta à tarde (13h–18h) ou segunda e
terça pela manhã (9h–12h), horário de Brasília. Me diga o que funciona melhor
ou me envie um link de agenda.

Um abraço,
Patrick Serrano
patrickcmserrano@gmail.com

---

## Notas para a call

- **Kafka:** o Marcelo listou "Kafka/MQ" no escopo. Tratar apenas na conversa,
  com o enquadramento já preparado: padrões de streaming distribuído dominados
  na prática (offsets, consumer groups, exactly-once) via Onyx/NATS
  JetStream/Redis Streams; lacuna é operação de cluster Kafka, não conceito.
  Ver `Preparacao_Entrevista_Buzzlabs.md` (Parte 4 — Kafka / Mensageria).
- **Jargões → evidência no código:** a seção "JARGÕES → EVIDÊNCIA NO SEU CÓDIGO"
  (Parte 4 da prep) mapeia cada termo de mercado ao artefato real — consumer
  group/ack/DLQ/at-least-once no `ark-engine` (Redis Streams, Clojure);
  `SignalID dedup`/replay/KV no `ark-streams` (NATS JetStream, Go). Evidência
  confirmada em 2026-10-09. Use os nomes literalmente na call, não "domino os
  conceitos".
- **Contato anterior não respondido:** foi um contato real do Leandro que ficou
  sem retorno. Já reconhecido de forma direta no e-mail; se surgir na call,
  manter a mesma postura — assumir brevemente, sem inventar causa técnica, e
  voltar rápido ao assunto. Não transformar em tema.
- **Social proof:** mencionar naturalmente que o primeiro contato veio por
  indicação (Wallysson) — mostra que a indicação é real, sem soar como cobrança.
  Não atribuir a falha de resposta ao Leandro nem ao canal.
- **Formato:** projeto inicial de 3 a 6 meses + possibilidade de emendar;
  PJ remoto integral. Não trazer salário nesta etapa (Parte 10 / Parte 12 da
  prep).
- **Agenda paralela:** há também a candidatura **SysManager** (Clojure e React,
  `todo/sysmanager/`) com entrevista ainda sem data — se as duas calls caírem
  próximas, reservar tempo de preparação para cada uma antes de confirmar
  horários.
