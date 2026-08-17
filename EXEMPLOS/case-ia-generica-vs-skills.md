# Caso conceitual — IA genérica versus IA orientada por skills

## Contexto

Este caso demonstra como o mesmo pedido pode produzir resultados diferentes quando um agente recebe apenas uma solicitação genérica ou quando trabalha com critérios documentados de direção visual, branding e UX da informação.

O exemplo usa o produto NIVEA Soft Milk apenas para estudo conceitual. Não é uma campanha oficial, não foi produzido ou aprovado pela NIVEA e não indica vínculo comercial com a marca.

## Solicitação-base

> Gere uma imagem para postar no Instagram para a empresa NIVEA. Esse é o produto que deve ser divulgado.

## Execução sem skills

Quando o agente recebe somente a solicitação-base, tende a preencher as lacunas com padrões frequentes do próprio modelo:

- título excessivamente grande;
- composição previsível de produto à direita e benefícios à esquerda;
- ícones genéricos;
- efeitos de brilho, bolhas e respingos usados como decoração;
- excesso de informações com pesos semelhantes;
- estética intercambiável com outras marcas de cosméticos.

O resultado pode parecer pronto e visualmente agradável, mas não demonstra necessariamente pesquisa, intenção ou aderência profunda à identidade.

## Execução com skills

Na versão orientada pelo Método Dutra, o agente deve consultar:

- `SKILLS/direcao-visual/SKILL.md`;
- `SKILLS/consistencia-de-marca/SKILL.md`;
- `SKILLS/ux-da-informacao/SKILL.md`;
- arquivos aplicáveis em `KNOWLEDGE/`;
- perfil da marca em `CLIENTES/`, quando existir e estiver autorizado.

A execução passa a considerar:

- objetivo da peça;
- ponto focal dominante;
- ordem de leitura;
- relação entre benefício, produto e marca;
- redução de ruído;
- consistência com o ecossistema visual;
- clareza da ação ou mensagem principal.

## Diferença metodológica

A diferença não é apenas um prompt mais longo. O agente recebe uma arquitetura de decisão:

1. identifica o contexto;
2. consulta o perfil da marca;
3. seleciona skills aplicáveis;
4. organiza a entrega segundo critérios explícitos;
5. valida o resultado contra anti-padrões e barra de qualidade.

## Critério de avaliação

A comparação deve verificar:

- qual versão possui foco mais claro;
- qual organiza melhor a informação;
- qual parece pertencer à marca em vez de ao gerador;
- qual reduz elementos sem função;
- qual pode ser refinada sem reconstrução completa;
- qual demonstra decisões justificáveis.

## Limite da demonstração

Uma única comparação visual não prova superioridade universal. Ela serve para ilustrar a hipótese central do método: resultados de IA dependem não apenas do modelo, mas também da qualidade do contexto, dos critérios e da curadoria fornecidos ao agente.
