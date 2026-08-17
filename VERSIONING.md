# Versioning

## Objetivo

Este repositorio usa versionamento para marcar a maturidade do Metodo Dutra, nao apenas para registrar alteracoes de arquivo.

Cada versao deve comunicar uma mudanca real na capacidade do metodo de ser aplicado por humanos e agentes com consistencia.

## Esquema de versao

Padrao: `MAJOR.MINOR.PATCH`

### MAJOR

Subir `MAJOR` quando houver mudanca estrutural no modo como o metodo pensa, decide ou se organiza.

Exemplos:

- reorganizacao grande da arquitetura do repositorio;
- substituicao de principios centrais;
- mudanca incompatível em templates, playbooks ou contratos de uso por agentes.

### MINOR

Subir `MINOR` quando houver expansao relevante sem quebrar a base existente.

Exemplos:

- novos playbooks;
- novas secoes importantes em `KNOWLEDGE/`;
- onboarding de clientes bem documentados;
- novas rubricas, prompts ou contratos para agentes.

### PATCH

Subir `PATCH` quando houver refinamento, correcao ou clareza adicional sem ampliar ou mudar a estrutura do metodo.

Exemplos:

- correcao de regra mal escrita;
- melhoria em checklist;
- exemplos adicionais;
- ajustes de consistencia entre arquivos.

## Politica inicial

- `v0.x`: metodo em consolidacao. Pode haver mudancas estruturais frequentes.
- `v1.0.0`: metodo suficientemente estavel para operacao recorrente por terceiros e agentes.

## Changelog

O `CHANGELOG.md` deve registrar:

- `Added`: novos ativos de conhecimento ou operacao;
- `Changed`: mudancas em regras, estrutura ou criterio;
- `Removed`: conteudos descartados;
- `Fixed`: correcoes de clareza, conflito ou manutencao.

## Release

Criar release quando houver pelo menos um destes sinais:

- nova camada importante do metodo ficou operacional;
- backlog de uma milestone foi consolidado;
- houve mudanca que merece ponto de restauracao e referencia historica.

## Checklist de release

- versao definida com justificativa;
- `CHANGELOG.md` atualizado;
- validacao executada;
- mudancas publicadas na branch principal;
- tag criada;
- release criada no GitHub.
