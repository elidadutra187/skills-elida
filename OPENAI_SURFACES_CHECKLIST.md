# OpenAI Surfaces Checklist

Checklist minimo para deixar `metodo-dutra` alinhado no ChatGPT e no Codex.

## 1. ChatGPT Project

URL: `https://chatgpt.com/`

1. Criar um Project chamado `Metodo Dutra`.
2. Em Project instructions, colar o texto de `CHATGPT_SETUP.md`.
3. Adicionar os arquivos:
   - `AGENTS.md`
   - `OPERATING_PROTOCOL.md`
   - `SYSTEM_PROMPT.md`
   - pasta `KNOWLEDGE/`
   - pasta `CLIENTES/`
   - pasta `PLAYBOOKS/`
   - pasta `PROMPTS/`
4. Confirmar que novas conversas dentro do Project usam esses arquivos como contexto.

## 2. ChatGPT Global Instructions

URL: `https://chatgpt.com/`

1. Abrir Settings.
2. Abrir `Custom Instructions`.
3. Colar o texto de `C:\Users\elida\.codex\chatgpt-custom-instructions.md`.
4. Salvar.

## 3. GitHub App no ChatGPT

URL de referencia: `https://help.openai.com/en/articles/11145903-connecting-github-to-chatgpt`

1. Em `Settings > Apps`, localizar `GitHub`.
2. Conectar a conta GitHub.
3. Autorizar o repositório `elidadutra187/metodo-dutra`.
4. Se a tela pedir repositórios para sync, incluir `metodo-dutra`.

## 4. Codex Cloud

URL: `https://chatgpt.com/codex`

1. Abrir Codex cloud.
2. Conectar GitHub, se ainda nao estiver conectado.
3. Selecionar o repositório `elidadutra187/metodo-dutra`.
4. Criar ou ajustar um environment para o repositório.
5. Confirmar que o environment reconhece `AGENTS.md`.

## 5. Resultado esperado

Quando estiver pronto:

- ChatGPT conversa com a base via Project e Project files;
- ChatGPT consegue ler o repositório via GitHub app;
- Codex local usa `AGENTS.md` global + `AGENTS.md` do projeto;
- Codex cloud usa o repositório remoto + `AGENTS.md`.
