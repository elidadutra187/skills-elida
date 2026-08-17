# Arquitetura do Método Dutra

Este documento explica como as camadas do repositório se relacionam e qual fonte deve prevalecer quando houver conflito.

## Camadas

### 1. Direção central

- `POSITIONING.md`: posicionamento profissional.
- `SERVICES.md`: escopo de atuação.
- `QUALITY_BAR.md`: padrão mínimo de qualidade.
- `ANTI_PATTERNS.md`: erros rejeitados pelo método.
- `DECISION_RULES.md`: regras rápidas de decisão.

### 2. Operação de agentes

- `AGENTS.md`: mapa rápido de consulta.
- `SYSTEM_PROMPT.md`: comportamento-base.
- `OPERATING_PROTOCOL.md`: conversa, atualização e captura de conhecimento.
- `CHATGPT_PROJECT_INSTRUCTIONS.md`: configuração canônica para o ChatGPT.

### 3. Conhecimento e capacidades

- `KNOWLEDGE/`: princípios e critérios conceituais.
- `SKILLS/`: capacidades operacionais formais.
- `PLAYBOOKS/`: procedimentos repetíveis.
- `PROMPTS/`: instruções reutilizáveis.

### 4. Contexto aplicado

- `CLIENTES/`: perfis, restrições, identidade e prioridades de cada marca.
- `EXEMPLOS/`: casos positivos, negativos e comentados.
- `EVALS/`: testes e rubricas para comparar resultados.

### 5. Governança

- `CHANGELOG.md`: histórico de mudanças.
- `VERSIONING.md`: política de versões.
- `CONTRIBUTING.md`: padrão de contribuição.
- `PUBLICATION_CHECKLIST.md`: revisão antes de publicação.
- `scripts/validate_docs.py`: validação automática.

## Ordem de precedência

Quando duas fontes entrarem em conflito, use esta ordem:

1. correção explícita da usuária na conversa atual;
2. perfil específico do cliente em `CLIENTES/`;
3. skill ou playbook diretamente aplicável;
4. regras centrais e barra de qualidade;
5. conhecimento geral do repositório;
6. memória de conversas anteriores;
7. conhecimento geral do agente.

Uma exceção específica de cliente não deve ser transformada em regra universal sem evidência de recorrência.

## Fluxo mínimo

1. identificar objetivo, público, canal e ação esperada;
2. consultar o perfil da marca, quando existir;
3. selecionar a skill e o playbook aplicáveis;
4. executar com base nos critérios documentados;
5. validar com `QUALITY_BAR.md`, `ANTI_PATTERNS.md` e, quando possível, `EVALS/`;
6. registrar novos aprendizados duráveis no arquivo correto.

## Princípio de separação

- Princípios gerais não devem conter detalhes de um cliente específico.
- Perfis de clientes não devem redefinir silenciosamente regras gerais.
- Skills descrevem capacidades; playbooks descrevem fluxos.
- Prompts são interfaces reutilizáveis, não substitutos do conhecimento-base.
- Exemplos ilustram critérios; não criam regras por si mesmos.
