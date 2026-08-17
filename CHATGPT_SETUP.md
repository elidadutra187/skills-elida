# ChatGPT Setup

## Objetivo

Usar o repositório `elidadutra187/metodo-dutra` como fonte canônica e principal de contexto profissional da Élida Dutra no ChatGPT.

## Limite real

O ChatGPT não herda automaticamente este repositório em toda conversa solta. A configuração mais consistente é usar um Projeto do ChatGPT com instruções próprias e o GitHub conectado.

As instruções do projeto valem apenas dentro daquele projeto. Portanto, conversas que precisam seguir o Método Dutra devem ser iniciadas ou movidas para esse projeto.

## Configuração recomendada

### 1. Conectar o GitHub

No ChatGPT, acesse `Configurações > Apps > GitHub`, conecte a conta e autorize o repositório `elidadutra187/metodo-dutra`.

Para solicitar a indexação manual do repositório, use uma busca do GitHub no ChatGPT com:

`repo:elidadutra187/metodo-dutra import`

A disponibilidade do índice pode não ser imediata.

### 2. Criar o projeto

Crie um projeto privado chamado `Método Dutra`.

Dentro das configurações do projeto, copie integralmente o conteúdo de `CHATGPT_PROJECT_INSTRUCTIONS.md` para as instruções do projeto.

### 3. Fonte principal

Dentro do projeto, o ChatGPT deve:

- consultar o GitHub antes de responder sobre áreas cobertas pelo método;
- tratar a branch `main` como versão estável;
- tratar branches e pull requests como propostas ainda não consolidadas;
- usar o repositório em vez de depender apenas de memória ou conversas antigas;
- informar quando uma conclusão for inferência e não uma regra existente;
- registrar conhecimento durável por branch e pull request quando houver autorização de escrita.

## Ordem mínima de leitura

1. `CHATGPT_PROJECT_INSTRUCTIONS.md`
2. `AGENTS.md`
3. `OPERATING_PROTOCOL.md`
4. `SYSTEM_PROMPT.md`
5. `DECISION_RULES.md`
6. `QUALITY_BAR.md`
7. `ANTI_PATTERNS.md`
8. `SKILLS/`
9. `KNOWLEDGE/`
10. `CLIENTES/`
11. `PLAYBOOKS/`
12. `PROMPTS/`
13. `EXEMPLOS/` e `EVALS/`

## Arquivos opcionais no projeto

Quando a integração com GitHub não estiver disponível, adicione ao projeto cópias dos arquivos prioritários:

- `CHATGPT_PROJECT_INSTRUCTIONS.md`
- `AGENTS.md`
- `OPERATING_PROTOCOL.md`
- `SYSTEM_PROMPT.md`
- `DECISION_RULES.md`
- `QUALITY_BAR.md`
- `ANTI_PATTERNS.md`
- arquivos específicos de `SKILLS/`, `KNOWLEDGE/`, `CLIENTES/` e `PLAYBOOKS/` necessários ao trabalho.

Evite manter cópias locais antigas quando o GitHub conectado estiver disponível, porque elas podem divergir da versão atual do repositório.

## GPT personalizado

Um GPT personalizado pode ser usado como alternativa para uma experiência dedicada. Porém, arquivos anexados ao GPT não substituem a consulta ao repositório atualizado. Use o GitHub como fonte principal sempre que a integração estiver disponível.

## Escrita no GitHub

Consultar o repositório e alterar o repositório são capacidades diferentes. Quando houver ferramenta de escrita conectada e autorização explícita:

1. crie ou use uma branch;
2. faça alterações documentadas;
3. atualize o changelog quando necessário;
4. abra um pull request;
5. não altere a `main` diretamente sem solicitação explícita.
