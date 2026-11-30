# Checklist de Publicação

Use este checklist antes de tornar o repositório público e antes de cada release relevante.

## Privacidade e segurança

- [ ] A licença vigente e a autoria dos materiais foram confirmadas; visibilidade pública não equivale a licença aberta.
- [ ] Caminhos de usuário, contas pessoais, URLs privadas e instruções operacionais identificáveis foram substituídos por exemplos portáveis.
- [ ] Conteúdo privado permanece no workspace autorizado, não em branches públicas, issues ou históricos de demonstração.

- [ ] Nenhum token, senha, chave de API, cookie ou credencial está presente nos arquivos ou no histórico.
- [ ] Nenhum dado pessoal sensível de clientes, colaboradores ou candidatos está exposto.
- [ ] Nenhum contrato, proposta comercial ou informação confidencial foi publicado.
- [ ] Arquivos em `CLIENTES/` contêm apenas informações autorizadas para publicação.
- [ ] Imagens, marcas e exemplos de terceiros estão identificados como estudos conceituais quando aplicável.

## Qualidade documental

- [ ] O `README.md` explica o que é o projeto, para quem serve e como começar.
- [ ] Toda skill possui objetivo, entradas, processo, critérios de aprovação e anti-padrões.
- [ ] Novas regras explicam quando aplicar, quando não aplicar e por quê.
- [ ] Não há placeholders, duplicações evidentes ou instruções conflitantes.
- [ ] O changelog foi atualizado.

## Validação

- [ ] `python scripts/validate_docs.py` foi executado com sucesso.
- [ ] Links internos foram revisados.
- [ ] A branch está atualizada em relação à `main`.
- [ ] O pull request descreve riscos, escopo e critérios de aceite.

## Governança

- [ ] `main` representa apenas conteúdo estável.
- [ ] Mudanças relevantes passaram por branch e pull request.
- [ ] Conteúdo específico de clientes foi separado de princípios gerais.
- [ ] Conhecimento recorrente foi consolidado em vez de duplicado.

## Marcas de terceiros

O Método Dutra pode usar marcas conhecidas em estudos conceituais para demonstrar processos de design, branding e IA. Esses materiais devem declarar claramente que:

- não são campanhas oficiais;
- não foram produzidos ou aprovados pela marca;
- existem apenas para estudo, portfólio e demonstração metodológica;
- não devem sugerir vínculo comercial inexistente.
