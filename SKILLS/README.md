# Skills do Metodo Dutra

Esta pasta transforma os principios do Metodo Dutra em instrucoes operacionais para agentes de IA.

Cada skill deve conter:

- objetivo;
- gatilhos de uso;
- entradas obrigatorias;
- processo de decisao;
- criterios de aprovacao;
- anti-padroes;
- exemplos;
- casos de avaliacao.

## Skills iniciais

- `direcao-visual/SKILL.md`: estrutura foco, hierarquia, composicao e reducao de ruido.
- `consistencia-de-marca/SKILL.md`: preserva identidade verbal e visual entre entregas.
- `ux-da-informacao/SKILL.md`: organiza leitura, decisao, CTA e fluxo cognitivo.

## Regra de uso

Uma skill nao substitui o contexto do cliente. Antes de executar, o agente deve consultar `CLIENTES/`, `KNOWLEDGE/` e o playbook correspondente.

## Regra de manutencao

Quando um criterio novo se tornar recorrente, ele deve ser incorporado a uma skill existente ou justificar a criacao de uma nova skill. Toda alteracao relevante deve ser registrada no `CHANGELOG.md`.
