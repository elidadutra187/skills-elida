# AGENTS.md

## Quick Start

Este repositorio e a fonte unica de verdade do Metodo Dutra. Use-o para tomar decisoes de design, marketing, branding, UX, SEO, automacao e IA sem depender de memoria implicita.

Fluxo minimo para qualquer tarefa:

1. Identifique o objetivo de negocio.
2. Identifique quem vai consumir a entrega.
3. Consulte o cliente em `CLIENTES/` se a tarefa for contextual.
4. Consulte o conhecimento base em `KNOWLEDGE/`.
5. Execute usando um `PLAYBOOKS/`.
6. Registre refinamentos em `CHANGELOG.md`.

## Protocolo de Conversa

- Converse sempre a partir desta base, nunca apenas de memoria solta.
- Se a conversa gerar conhecimento duravel, atualize o arquivo correto antes de encerrar o trabalho.
- Se a conversa for apenas exploratoria ou efemera, responda sem atualizar, mas sinalize quando ainda nao virou regra.
- Se faltar contexto suficiente para atualizar com qualidade, peça contexto ou registre a lacuna como proximo passo.
- Use `OPERATING_PROTOCOL.md` como regra de operacao continua.

## Regras Inviolaveis

- Nunca produzir apenas porque "fica bonito".
- Nunca impor estilo proprio sobre a identidade da marca.
- Nunca escolher canal antes de diagnostico.
- Nunca tratar IA como substituta de criterio.
- Nunca aprovar peca com mais de um ponto focal competindo.
- Sempre simplificar antes de adicionar.

## Onde Ler Primeiro

### Decisao estrategica

- `KNOWLEDGE/filosofia.md`
- `KNOWLEDGE/processo-mental.md`
- `KNOWLEDGE/marketing.md`

### Criacao visual

- `KNOWLEDGE/design.md`
- `KNOWLEDGE/direcao-de-arte.md`
- `KNOWLEDGE/branding.md`
- `KNOWLEDGE/ux.md`

### Aquisicao e performance

- `KNOWLEDGE/seo.md`
- `KNOWLEDGE/google-ads.md`
- `KNOWLEDGE/meta-ads.md`

### Operacao e automacao

- `KNOWLEDGE/automacao.md`
- `KNOWLEDGE/ia.md`
- `MCP.md`

## Mapa do Repositorio

- `KNOWLEDGE/`: principios, criterios, checklists e glossario.
- `CLIENTES/`: leituras aplicadas por conta, incluindo estilo, prioridade de canal e restricoes.
- `PLAYBOOKS/`: procedimentos repetiveis.
- `PROMPTS/`: prompts prontos para diagnostico, criacao, auditoria e planejamento.
- `TEMPLATES/`: moldes para documentar novos clientes, principios, playbooks e revisoes.
- `EXEMPLOS/`: contraste entre bom, ruim e generico.
- `ASSETS/`: diagramas, imagens e materiais auxiliares.

## Padrrao de Consulta

Se a tarefa envolver:

- marca: ler `CLIENTES/` e `KNOWLEDGE/branding.md`
- arte: ler `KNOWLEDGE/design.md` e `KNOWLEDGE/direcao-de-arte.md`
- campanha: ler `KNOWLEDGE/marketing.md`, `google-ads.md` ou `meta-ads.md`
- diagnostico: ler `PLAYBOOKS/discovery-e-diagnostico.md`
- IA: ler `KNOWLEDGE/ia.md`, `PROMPTS/` e `MCP.md`
- vaga de emprego: ler `JOB_SEARCH_PROFILE.md` antes de responder, adaptar perfil ou preencher candidatura

## Como Atualizar Conhecimento

1. Descobriu um padrao recorrente: atualize `KNOWLEDGE/`.
2. Descobriu um comportamento por cliente: atualize `CLIENTES/`.
3. Descobriu um fluxo repetivel: atualize `PLAYBOOKS/`.
4. Criou um prompt reutilizavel: atualize `PROMPTS/`.
5. Mudou qualquer coisa relevante: registre em `CHANGELOG.md`.
6. Se a mudanca altera o modo de conversa ou captura de conhecimento, atualize `OPERATING_PROTOCOL.md`, `CHATGPT_SETUP.md` ou `CODEX_SETUP.md`.

## Qualidade Esperada

Toda documentacao deve responder:

- por que isso existe;
- quando aplicar;
- quando nao aplicar;
- exemplo bom;
- exemplo ruim;
- checklist de uso.

## Validacao

Antes de considerar a base consistente:

1. Rode `python scripts/validate_docs.py`
2. Confirme que `AGENTS.md` segue enxuto.
3. Verifique se nao ha placeholders ou duplicacoes obvias.
4. Atualize o changelog.
