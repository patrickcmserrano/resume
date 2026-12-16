# Preparação para Entrevista — Applied AI Engineer (Tecla / Banking & SMB Partner)

**Data de Elaboração:** 2026-11-06  
**Função:** Applied AI Engineer  
**Compensação:** $3,500/mês USD (Remoto LATAM)  

---

## 1. As 3 Etapas Típicas do Processo (Tecla + Cliente)

### Etapa 1: Screening Inicial Tecla (20–30 min · Recrutador Tecla em Inglês)
- **Foco:** Fluência em inglês, postura profissional, disponibilidade e conferência dos requisitos básicos (Python, anos de experiência com LLMs, trabalho remoto).
- **Objetivo:** Garantir que você é um candidato seguro e pronto para ser apresentado ao cliente final.

### Etapa 2: Entrevista Técnica / Arquitetura com o Senior Applied AI Engineer do Cliente (45–60 min)
- **Foco:** Como você projeta sistemas de IA de ponta a ponta. Discussão sobre RAG, avaliação de qualidade (evals), guardrails, roteamento de contexto e trade-offs de modelos.
- **Formato comum:** Discussão em cima dos seus projetos reais (Rohana, NeoTek/AI Platform) ou um exercício prático de *System Design para IA* (ex: "Como você desenharia um assistente que consulta dados financeiros de milhares de PMEs sem alucinar e com baixa latência?").

### Etapa 3: Cultural & Negócio com os Fundadores / Liderança de Produto (30–45 min)
- **Foco:** Pragmatismo de produto, capacidade de trabalhar com ambiguidade, foco em métricas de negócio (ROI, adoção) e fit de comunicação.

---

## 2. O Que Precisa Estar na Ponta da Língua

### Bloco A: O Domínio de Negócio (A Intersecção de Ouro)
Eles atendem **bancos e cooperativas de crédito (FIs)** para ajudá-los a identificar, avaliar e engajar **pequenas empresas (SMBs)**.

- **Por que isso é crítico?**
  Bancos têm pavor de alucinação, dados desatualizados e vazamento de compliance. Já pequenas empresas têm dados caóticos, desestruturados e dispersos.
- **Sua narrativa na ponta da língua:**
  > *"I come from 7+ years in high-availability fintech and payment orchestration. I understand that when building for financial institutions, non-deterministic outputs can break customer trust. At the same time, in my Rohana project, I built an OSM scraper and digital scoring engine specifically to analyze 88 local SMBs. I’ve seen both sides: the strict reliability required by financial systems and the messy, unstructured reality of small business data."*

---

### Bloco B: Avaliações e Confiabilidade (Evals & Reliability)
A vaga pede explicitamente: *"build evaluations, investigate failures and use evidence to improve reliability"*. A maioria dos candidatos só sabe dizer "fiz um prompt e funcionou".

- **O que responder quando perguntarem "Como você avalia seus agentes/sistemas de IA?":**
  1. **Deterministic Test Suite vs. LLM-as-a-Judge:** 
     Cite os **815 testes e 3.104 asserções** do seu pipeline. Mostre que você testa os invariantes de software (validação de schemas, extração de JSON, rotas de ferramentas, isolamento de tenant) deterministicamente, antes mesmo de avaliar a qualidade do texto gerado.
  2. **Grounding Verification:**
     Explique o mecanismo que você implementou no *Rohana*: a resposta só é considerada válida e enviada ao usuário se ela citar uma fonte de evidência real retornada pelo RAG (`grounding true`), bloqueando alucinações antes de saírem para o cliente.
  3. **Métricas de Performance:**
     Fale de **Time-To-First-Token (TTFT)**, latência p95, taxa de cache de prefixos e custo por sessão.

---

### Bloco C: Arquitetura de RAG e Isolamento Multi-Tenant
Eles lidam com múltiplos bancos e dados sensíveis de milhares de empresas.

- **Como responder sobre RAG e Vector Stores:**
  - **Estratégia de Busca:** Híbrida (Dense Embeddings + BM25/Sparse + RRF - Reciprocal Rank Fusion) com cross-encoder para rerank dos top chunks.
  - **Multi-Tenant Physical Isolation (LGPD / Privacy by Design):**
    > *"In multi-tenant AI systems, soft filtering by metadata (WHERE tenant_id = '...') is a security risk. In my architectures, I enforce physical isolation—either dedicated indices per tenant or datastore-stamped immutable context envelopes validated fail-closed on every single retrieval."*
  - **Sanitização Pré-Ingestão:** Uso do Presidio (PII redaction) para garantir que números de cartão, CPF ou dados bancários nunca sejam indexados em texto puro nem vazem em prompts de terceiros.

---

### Bloco D: Engenharia de Software em Python & Agentes
A vaga menciona Python fortemente e frameworks como LangChain, LangGraph, CrewAI, DSPy ou Pydantic AI.

- **Qual é o seu posicionamento sobre frameworks?**
  - Mostre senioridade: frameworks são úteis para prototipar rápido, mas em produção o que importa são **invariantes de engenharia, tipagem estrita (Pydantic / schemas), controle de estado e grafos determinísticos de resolvers**.
  - Você transita com fluência entre Python (FastAPI, libpython, async, pipelines de embedding) e Go/Clojure para roteamento de alta performance.
  - Cite seu entendimento prático do loop dos agentes: *observe $\to$ plan $\to$ act $\to$ verify*.

---

## 3. Respostas Rápidas para as Perguntas Mais Prováveis

1. **"Tell me about a complex AI system you built from scratch."**
   - Responda estruturado: 
     - **Problema:** Necessidade de prover agentes com RAG para múltiplos clientes corporativos sem vazamento de dados e com compliance estrito.
     - **Arquitetura:** Roteador de inferência resiliente (fallback + circuit breaking), RAG híbrido com Presidio PII scrubbing e verificação determinística de citações.
     - **Resultado:** Zero vazamento entre tenants, cobertura de milhares de asserções automatizadas e controle absoluto de custo por token.

2. **"How do you handle model hallucinations in financial workflows?"**
   - 1) Grounding obrigatório com citações explícitas de documentos; 2) Temperatura baixa (0.0 ou 0.1); 3) Schema validation estrita na saída (JSON Schema / Pydantic); 4) Fail-closed: se a evidência não sustenta a resposta com confiança estatística, o sistema recusa educadamente em vez de inventar.

3. **"Why do you want to join this partner / Tecla?"**
   - *"Because this is the exact intersection of my two passions: high-stakes financial technology and applied agentic AI that directly solves a real-world problem for millions of small businesses."*
