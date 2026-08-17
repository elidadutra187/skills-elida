# Perfis de Marcas e Clientes

Esta pasta contém perfis públicos e resumidos usados para orientar agentes na identificação de contexto, identidade, canais, restrições e critérios de qualidade de cada marca.

## Finalidade

Os arquivos desta pasta ajudam o agente a responder perguntas como:

- para qual marca esta entrega será criada;
- quais sinais tornam a marca reconhecível;
- quais canais possuem papéis diferentes;
- quais escolhas devem ser evitadas;
- quais critérios específicos complementam as regras gerais do Método Dutra.

## Regra de publicação

Como este repositório é público, os perfis versionados aqui devem conter apenas:

- informações públicas da marca;
- interpretações estratégicas de alto nível;
- critérios visuais e verbais não confidenciais;
- restrições necessárias para manter consistência;
- exemplos conceituais ou já autorizados.

Nunca incluir:

- senhas, tokens, acessos ou identificadores de conta;
- nomes, contatos ou dados pessoais de clientes e colaboradores;
- valores negociados, contratos, propostas ou margens;
- métricas internas não publicadas;
- problemas jurídicos, financeiros ou operacionais confidenciais;
- fluxos internos detalhados, fornecedores ou decisões ainda não anunciadas;
- documentos, imagens ou ativos sem autorização de publicação.

## Separação entre público e privado

O repositório público funciona como camada metodológica e de identidade. Contexto confidencial deve permanecer em fonte privada separada e nunca ser copiado para esta pasta.

Arquivos locais privados devem usar um dos padrões ignorados pelo Git:

- `CLIENTES/PRIVADO/`
- `*.private.md`
- `*.confidential.md`

A ausência de uma informação no perfil público não autoriza o agente a inventá-la.

## Estrutura mínima de um perfil público

Cada perfil deve documentar, quando aplicável:

- status e escopo do documento;
- contexto público do negócio;
- identidade e tom;
- papel dos canais;
- regras específicas;
- erros a evitar;
- checklist de aderência.

Use `template-cliente.md` como base para novos perfis.
