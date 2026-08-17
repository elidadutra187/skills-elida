# MCP e Automacao

Este documento define como o Metodo Dutra deve ser consumido por MCPs, n8n, agentes proprios e outras camadas de automacao.

## Papel do repositorio

O repositorio e a camada de criterio. Ele nao substitui ferramentas operacionais. Ele define:

- como diagnosticar;
- como tomar decisoes;
- como revisar;
- como adaptar por cliente;
- como transformar experiencia em regra.

## Padrao de integracao

### Entrada

Toda automacao deve receber, no minimo:

- cliente ou contexto da marca;
- objetivo da tarefa;
- canal ou hipotese de canal;
- ativo ou tipo de entrega;
- restricoes conhecidas;
- estado do funil, quando houver.

### Consulta

O agente deve consultar:

1. `CLIENTES/<cliente>.md`, se existir.
2. `KNOWLEDGE/<disciplina>.md`
3. `PLAYBOOKS/<fluxo>.md`
4. `PROMPTS/<prompt>.md`, se a automacao usar prompt.

### Saida

A automacao deve retornar:

- decisao tomada;
- justificativa;
- regras aplicadas;
- incertezas;
- proximo passo recomendado.

## Regras para agentes

- Nunca executar sem diagnostico minimo.
- Nunca usar prompt solto sem vincular a regra do metodo.
- Nunca sobrescrever identidade da marca por conveniencia do modelo.
- Sempre registrar novo padrao relevante no repositorio.

## Casos de uso

- gerar briefing estruturado;
- revisar peca por checklist;
- planejar mix de canais;
- auditar pagina para SEO e UX;
- gerar variacoes de copy com tom aderente a marca;
- criar rotinas de onboarding e revisao em n8n.
