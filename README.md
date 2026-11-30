# Metodo Dutra

Single Source of Truth do metodo de trabalho da Elida Dutra para marketing, branding, direcao de arte, UX, SEO, Google Ads, Meta Ads, automacao e IA.

Esta é a camada pública e demonstrativa do Método Dutra. O contexto operacional completo permanece em workspace privado autorizado. A branch `main` representa a versão estável desta vitrine; ela não concede acesso a clientes, contas ou materiais internos. Consulte [Escopo público e privacidade](PUBLIC_SCOPE.md).

## Objetivo

Este repositorio existe para transformar conhecimento tacito em um sistema documentado, reutilizavel e acionavel por humanos e agentes.

O foco nao e produzir "documentacao bonita". O foco e preservar criterios de decisao, processos, excecoes, exemplos e checklists para que a execucao mantenha consistencia mesmo quando feita por outros profissionais ou por IA.

## Principios Centrais

1. O objetivo vem antes da estetica.
2. A identidade pertence a marca, nunca ao executor.
3. Nenhum canal deve ser escolhido antes do diagnostico.
4. Toda regra precisa explicar por que existe, quando aplicar e quando quebrar.
5. O metodo deve ser modular, versionado e facil de atualizar sem duplicacao.

## Estrutura

- `AGENTS.md`: mapa rapido para agentes.
- `SYSTEM_PROMPT.md`: prompt-base para agentes genericos.
- `CHATGPT_PROJECT_INSTRUCTIONS.md`: instrucoes canonicas para o Projeto do ChatGPT.
- `CHATGPT_SETUP.md`: como usar esta base no ChatGPT de forma persistente.
- `CHATGPT_PERFORMANCE.md`: como aliviar peso do ChatGPT sem confundir cache com base persistente.
- `CLAUDE.md`: instrucoes de uso do repositorio em Claude Code.
- `CLAUDE_SETUP.md`: como usar esta base no Claude Code.
- `CODEX_SETUP.md`: como usar esta base no Codex de forma persistente.
- `OPENAI_SURFACES_CHECKLIST.md`: checklist de configuracao final no ChatGPT e Codex cloud.
- `MCP.md`: diretrizes para integracoes com MCPs, n8n e agentes.
- `OPERATING_PROTOCOL.md`: protocolo de conversa e atualizacao do metodo.
- `JOB_SEARCH_PROFILE.md`: ativos e regras de uso para vagas de emprego.
- `POSITIONING.md`: posicionamento central da Élida dentro do metodo.
- `SERVICES.md`: escopo dos servicos principais.
- `QUALITY_BAR.md`: criterio minimo de qualidade por tipo de entrega.
- `ANTI_PATTERNS.md`: erros recorrentes que o metodo rejeita.
- `DECISION_RULES.md`: regras curtas de decisao para reduzir ambiguidade.
- `VERSIONING.md`: politica de versao, changelog e releases.
- `SKILLS/`: capacidades operacionais formais para agentes.
- `EVALS/`: casos de teste e rubricas de avaliacao.
- `KNOWLEDGE/`: base conceitual do metodo.
- `CLIENTES/`: leituras aplicadas por marca.
- `PLAYBOOKS/`: fluxos operacionais repetiveis.
- `PROMPTS/`: prompts reutilizaveis e controlados.
- `TEMPLATES/`: modelos para capturar e expandir conhecimento.
- `EXEMPLOS/`: exemplos positivos, negativos e comentados.
- `ASSETS/`: recursos auxiliares.
- `scripts/validate_docs.py`: validacao mecanica da estrutura.
- `.github/ISSUE_TEMPLATE/`: padroes de backlog para evolucao do metodo.
- `.codex/config.toml`: defaults de projeto para o Codex.
- `.claude/settings.json`: configuracao de projeto para o Claude Code.

## Como Usar

### No ChatGPT

1. Para estudar a camada pública, use este repositório (`skills-elida`). A base operacional privada só deve ser conectada por quem tem autorização expressa.
2. Crie um Projeto chamado `Metodo Dutra`.
3. Copie `CHATGPT_PROJECT_INSTRUCTIONS.md` para as instrucoes do projeto.
4. Use o projeto para conversas que devam seguir o metodo.
5. Consulte `CHATGPT_SETUP.md` para detalhes e limites.

### Para humanos

1. Comece por `KNOWLEDGE/filosofia.md`.
2. Leia o playbook mais proximo da tarefa.
3. Use o modelo fictício em `CLIENTES/`. Para trabalho real, consulte exclusivamente o contexto autorizado em ambiente privado.
4. Use `TEMPLATES/` para registrar novos aprendizados.
5. Atualize `CHANGELOG.md` sempre que uma regra, processo ou cliente mudar.
6. Use `CHATGPT_SETUP.md`, `CHATGPT_PERFORMANCE.md`, `CODEX_SETUP.md` e `CLAUDE_SETUP.md` para configurar as superficies de conversa com esta base.

### Para agentes

1. Leia `AGENTS.md`.
2. Siga os links indicados para a area da tarefa.
3. Nunca invente criterio quando houver regra existente.
4. Se encontrar padrao novo, atualize o arquivo correto e registre no changelog.
5. Siga `OPERATING_PROTOCOL.md` para decidir quando responder, quando atualizar e quando pedir contexto.
6. Use `SKILLS/` quando houver uma capacidade formal aplicavel.
7. Use `EVALS/` para validar aderencia e comparar versoes.

## Evolucao

Este repositorio deve ser refatorado continuamente. Quando um principio aparecer em mais de um lugar, ele deve ser consolidado. Quando uma regra depender de contexto, esse contexto deve ser explicitado. Quando um caso real gerar excecao valida, a excecao deve virar conhecimento.
