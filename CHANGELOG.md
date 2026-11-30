# Changelog

## [Unreleased]

### Added

- camada formal de skills em `SKILLS/` para direção visual, consistência de marca e UX da informação
- casos de avaliação em `EVALS/skills-visuais.md` para comparar aderência de agentes ao método
- instruções canônicas para Projeto do ChatGPT em `CHATGPT_PROJECT_INSTRUCTIONS.md`
- arquitetura do repositório em `ARCHITECTURE.md`
- guia de contribuição em `CONTRIBUTING.md`
- checklist de publicação em `PUBLICATION_CHECKLIST.md`
- caso conceitual de IA genérica versus IA orientada por skills em `EXEMPLOS/`

### Changed

- delimita a vitrine pública e o contexto operacional privado; substitui caminhos pessoais por referências portáveis

- `scripts/validate_docs.py` passa a validar a existência e a estrutura mínima das skills
- `CHATGPT_SETUP.md` passa a orientar o uso do GitHub conectado como fonte principal e da `main` como versão estável
- `SYSTEM_PROMPT.md` passa a definir precedência entre repositório, conversa, memória e conhecimento geral
- `CLIENTES/` passa a separar explicitamente perfis públicos de contexto confidencial
- perfis de clientes foram revisados e separados da camada metodológica pública
- `.gitignore` passa a bloquear padrões de arquivos confidenciais de clientes e arquivos de ambiente

## [0.1.0] - 2026-07-07

### Added

- bootstrap inicial do repositorio `metodo-dutra`
- arquitetura base para humanos e agentes
- base de conhecimento em `KNOWLEDGE/`
- perfis iniciais de clientes em `CLIENTES/`
- playbooks, prompts, templates e exemplos iniciais
- validacao mecanica por script Python e workflow GitHub Actions
- politica de versionamento em `VERSIONING.md`
- templates de issue para evolucao orientada por backlog
- protocolo operacional para conversar e atualizar a base
- guias de setup para ChatGPT e Codex com esta base
- principios aprofundados com base em historicos de validacao, escopo, stack atual vs maduro e automacao segura
- checklist final das superficies OpenAI e configuracao de projeto do Codex
- setup inicial do Claude Code e orientacao de performance do ChatGPT
- perfil centralizado para vagas com LinkedIn, GitHub e uso do Notion conectado
- camada de posicionamento, escopo, barra de qualidade, anti-padroes e regras de decisao
