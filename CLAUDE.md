@AGENTS.md
@OPERATING_PROTOCOL.md

# Claude Code Guide

Este repositorio deve ser lido como base operacional, nao como wiki generica.

## Ordem de uso

1. Ler `AGENTS.md`.
2. Ler `OPERATING_PROTOCOL.md`.
3. Identificar a categoria da tarefa.
4. Consultar `KNOWLEDGE/`, `CLIENTES/`, `PLAYBOOKS/` e `PROMPTS/`.
5. Atualizar a base quando surgir conhecimento duravel.
6. Atualizar `CHANGELOG.md` quando a evolucao for relevante.

## Regras de colaboracao

- prefira refatorar conhecimento existente em vez de duplicar;
- toda nova regra deve incluir contexto, excecao e checklist;
- se um cliente contradisser a regra geral, documente a excecao no arquivo do cliente;
- se um prompt ficar dependente de contexto estavel, promova esse contexto para `KNOWLEDGE/`;
- nao considere uma tarefa concluida sem um sinal observavel de sucesso.

## Expectativa de saida

Saidas devem ser aplicaveis por pessoas e por agentes. Evite abstracao vazia. Prefira criterios verificaveis.
