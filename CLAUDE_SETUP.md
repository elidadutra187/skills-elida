# Claude Setup

## Objetivo

Usar o `metodo-dutra` como base persistente dentro do Claude Code sem depender de memoria solta.

## O que ja foi preparado

- `CLAUDE.md` como entrypoint do Claude Code
- imports de `@AGENTS.md` e `@OPERATING_PROTOCOL.md`
- `.claude/settings.json` com protecao basica para arquivos sensiveis

## Como usar

1. Abrir o repositório `metodo-dutra` no Claude Code.
2. Confiar no workspace, se o Claude pedir trusted workspace.
3. Confirmar que o Claude leu `CLAUDE.md`.
4. Trabalhar a partir da base do repo, nao de memoria solta.

## Limite real

`CLAUDE.md` e `.claude/settings.json` preservam instrucoes e configuracao de projeto.

Eles nao substituem:

- auto memory local do Claude;
- acessos externos como MCPs;
- estado de navegacao, login ou cache do navegador.

## Quando atualizar a base

Siga `OPERATING_PROTOCOL.md`.
