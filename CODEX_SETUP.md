# Codex Setup

## O que ja foi preparado

Este repositorio ja possui `AGENTS.md` e `OPERATING_PROTOCOL.md`, que sao as principais superficies de instrucao para Codex no nivel do projeto.

Tambem possui `.codex/config.toml` para defaults do projeto.

## Como fazer o Codex usar esta base sempre

### Nivel 1: repositorio

Sempre abra ou rode o Codex dentro deste repositorio quando o assunto for Metodo Dutra.

### Nivel 2: instrucao global

Mantenha um `C:\\Users\\elida\\.codex\\AGENTS.md` com a regra de trabalhar em modo `base-first` para qualquer projeto.

### Nivel 3: conversa

Ao iniciar uma conversa, a tarefa deve apontar para o repo ou para o contexto de Metodo Dutra. A partir disso, o Codex deve:

- ler `AGENTS.md`;
- ler `OPERATING_PROTOCOL.md`;
- responder com base no repositorio;
- atualizar os arquivos corretos quando houver aprendizado duravel.

## Limite real

O Codex local trabalha melhor com checkout local ou ambiente remoto de arquivos. O GitHub remoto sozinho nao substitui totalmente este workspace para edicao e validacao.

## Codex cloud

Para usar o repositório sem depender do checkout local, configure o repositório em `https://chatgpt.com/codex` e siga `OPENAI_SURFACES_CHECKLIST.md`.
