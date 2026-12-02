---
name: audit-adversarial
description: >-
  Executa validação adversarial multi-agente via /swarm com 3 auditores
  independentes (UX Black-Box, QA Funcional/Domínio e Segurança/Arquitetura/NFR),
  bloqueando aceite enquanto houver achados Críticos ou Altos e integrando
  /boost e /learn no ciclo de correção.
---

# Validação Adversarial (`/audit-adversarial`)

Gate obrigatório de validação antes de declarar qualquer entrega concluída.

> **Regra de Isolamento Obrigatório:** O contexto que implementou o código **não pode** atuar como único validador. Acione `/swarm` para disparar **3 auditores adversariais em paralelo**, com contexto limpo (sem `fork` do histórico de implementação). A missão de cada auditor é **encontrar falhas reais e quebrar o sistema** — aprovação baseada apenas em mocks ou passagem de testes unitários é **proibida**.

---

## Execução via `/swarm` (3 Auditores Paralelos)

Ao iniciar `/audit-adversarial`:

1. **Dispare `/swarm`** com os 3 auditores abaixo rodando em paralelo (read-only sobre o código-fonte; apenas o Auditor 1 interage com a UI em execução e o Auditor 2 executa fluxos reais em ambiente de teste/staging local).
2. **Proibição de Mocks como Prova:** Testes unitários ou respostas mockadas não substituem execução real contra banco/armazenamento, pipeline ou UI em execução.

---

### Auditor 1: Experiência do Usuário e Interação (UX & Black-Box UI)

* **Base & Referências:** `ECC browser-qa`, `ECC e2e-runner`, `ECC frontend-a11y` e **Heurísticas de Usabilidade de Jakob Nielsen** (*Visibility of System Status* e *Error Prevention*).
* **Restrição Black-Box:** Atuar **exclusivamente como usuário real** pelo navegador integrado (`browser`), **sem ler o código-fonte antes de testar**. *(Se o projeto não possuir interface web/dashboard, confirmar ausência de UI e registrar os checks de navegador como N/A).*
* **Critérios de Quebra:**
  * **Visibilidade de Estado e Feedback (Nielsen #1):** Toda ação interativa reage imediatamente (< 1s)? Operações síncronas/assíncronas exibem progresso claro, evitando telas congeladas, estados vazios ambíguos, saltos bruscos ou cliques duplicados?
  * **Prevenção e Fluxos de Erro (Nielsen #5 e #9):** Como a UI reage a entradas inválidas, timeouts, falhas de rede (4xx/5xx), campos obrigatórios e ações destrutivas (confirmação explícita, mensagens acionáveis que orientam o usuário a resolver o problema)?
  * **Consistência Visual, Responsividade e A11y:** Inspecionar layout, hierarquia visual, cortes/overflow de texto, erros de console/rede e usabilidade real nas resoluções `1366x768`, `1920x1080` e viewport mobile (`375px`), além de navegação por teclado, contraste e labels (`WCAG 2.2 AA`).

---

### Auditor 2: Requisitos Funcionais e Valor de Negócio (Functional & Domain QA)

* **Base & Referências:** `ECC e2e-runner` e verificação orientada a domínio.
* **Critérios de Quebra:**
  * **Objetivo Real vs. Critérios de Aceite:** Executar fluxos reais ponta a ponta com dados reais/representativos (sem mocks de banco ou rede) e confrontar com os requisitos de negócio e critérios de aceite do projeto.
  * **Integridade Matemática e de Dados:** Conferir consistência exata entre entradas, filtros, agregações, métricas exibidas na UI/CLI e registros persistidos no armazenamento (PostgreSQL / DuckDB / arquivos).
  * **Casos de Borda e Idempotência:** Forçar registros duplicados, payloads malformados/nulos/extremos, reinicialização da aplicação e persistência de configurações dinâmicas para garantir ausência de falhas silenciosas ou perda de estado.

---

### Auditor 3: Requisitos Não-Funcionais (Segurança, Arquitetura, Resiliência & Qualidade)

* **Base & Referências:** `ECC security-reviewer`, `ECC code-reviewer` (filtro de confiança > 80% e *Pre-Report Gate*), `ECC python-reviewer`, `ECC architect` e **OWASP Top 10 + OWASP Top 10 for LLM Applications**.
* **Critérios de Quebra:**
  * **Segurança Abrangente (OWASP & LLM Security):**
    * *Além de scan de segredos (`gitleaks`):* Auditar superfície de ataque completa — SQL Injection, Command Injection, Path Traversal, XSS/SSRF, deserialização insegura, permissões de arquivos/endpoints e exposição de PII/segredos em logs ou respostas de erro.
    * *OWASP LLM:* **LLM01 Prompt Injection** (direto e indireto via documentos, web ou registros externos não confiáveis), **Improper Output Handling** (saída de LLM usada sem validação/escape em SQL, shell ou HTML) e **Excessive Agency** (ferramentas sem menor privilégio ou ações destrutivas sem confirmação).
  * **Arquitetura e Desacoplamento:** Verificar separação real entre camadas (`UI` / `application` / `domain` / `infra`) e ausência de regras de negócio, prompts ou configurações críticas hardcoded.
  * **Resiliência, Concorrência e Qualidade:** Avaliar isolamento de falhas externas (rate limits, timeouts, retries com backoff, indisponibilidade parcial), ausência de chamadas bloqueantes no event loop async ou race conditions, logs estruturados, cobertura de testes e conformidade estrita com `uv run ruff check .`, `uv run ruff format --check .`, `uv run mypy src tests` e `uv run pytest`.

---

## Consolidação e Gate de Qualidade (Bloqueante)

1. **Relatório Único:** Consolidar todos os achados dos 3 auditores em um único relatório ordenado por severidade (`Crítico`, `Alto`, `Médio`, `Baixo`), exigindo **evidência reproduzível** para cada item (passos, inputs, prints/logs ou `arquivo:linha` + cenário concreto de falha).
2. **Regra de Bloqueio:** **Nenhuma entrega pode ser declarada concluída enquanto houver qualquer achado `Crítico` ou `Alto` aberto.**
3. **Ciclo de Remediação (`/boost` → Re-auditoria → `/learn`):**
   * Se houver falhas estruturais, de concorrência ou bugs assíncronos complexos, acionar `/boost` para diagnóstico profundo.
   * Aplicar as correções, atualizar `README.md` (Mermaid) e `docs/adr/` quando aplicável, e **re-executar `/audit-adversarial`** até zerar achados `Crítico` e `Alto`.
   * Ao zerar bloqueadores, executar `/learn` para registrar os aprendizados e evitar recorrência.
