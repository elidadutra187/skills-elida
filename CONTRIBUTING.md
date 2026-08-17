# Como contribuir

O Método Dutra é uma base de decisão versionada. Contribuições devem aumentar clareza, consistência e capacidade de reutilização — não apenas adicionar volume.

## Antes de alterar

1. Leia `AGENTS.md` e `OPERATING_PROTOCOL.md`.
2. Identifique se a mudança pertence a `KNOWLEDGE/`, `CLIENTES/`, `PLAYBOOKS/`, `SKILLS/`, `PROMPTS/`, `EXEMPLOS/` ou `EVALS/`.
3. Verifique se o conteúdo já existe em outro arquivo.
4. Prefira consolidar a duplicar.

## Padrão de mudança

Toda regra nova deve explicar:

- por que existe;
- quando aplicar;
- quando não aplicar;
- quais entradas exige;
- como avaliar a qualidade;
- um exemplo positivo;
- um exemplo negativo ou anti-padrão.

## Fluxo recomendado

1. Crie uma branch com nome descritivo.
2. Faça alterações pequenas e coerentes.
3. Atualize `CHANGELOG.md` quando houver mudança relevante.
4. Rode `python scripts/validate_docs.py`.
5. Abra um pull request explicando problema, decisão, impacto e forma de validação.

## Critérios para pull requests

Um pull request deve ser rejeitado ou revisado quando:

- cria regras sem contexto;
- mistura fatos, inferências e preferências pessoais;
- duplica conteúdo existente;
- expõe dados pessoais, credenciais ou informações confidenciais;
- transforma exceção isolada em regra geral;
- reduz a identidade de uma marca a um estilo visual genérico;
- não apresenta forma de validação.

## Marcas de terceiros

Exemplos com marcas reais devem ser identificados como estudos conceituais e não oficiais. Não inclua ativos protegidos, documentos internos ou informações confidenciais sem autorização.
