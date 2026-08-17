# Automacao

## Papel da automacao

Automacao serve para escalar criterio, nao para multiplicar ruido.

## Regras

- automatizar depois que o processo manual estiver claro;
- preservar checkpoints humanos em decisoes sensiveis;
- toda automacao precisa declarar entrada, regra e saida;
- automacao sem observabilidade vira caixa-preta;
- preferir fluxo seguro e local antes de escalar para nuvem quando a operacao ainda esta sendo provada;
- nunca misturar contas, dados, permissoes ou acoes sensiveis sem escopo explicito.

## Escopo explicito

Automacao operacional so e confiavel quando o alvo da acao esta declarado de forma inequívoca.

Boas praticas:

- exigir selecao explicita de cliente, empresa ou conta quando houver multiplos contextos;
- usar aliases claros e configuracoes separadas por empresa;
- evitar selecao implicita da conta "mais provavel";
- diferenciar fluxos de leitura, planejamento e revisao de fluxos de escrita ou execucao online.

## Seguranca operacional

Quando a automacao interage com plataformas reais:

- acoes sensiveis devem exigir confirmacao;
- a validacao deve mostrar o estado real, nao apenas o log do script;
- a arquitetura mais simples que resolve o problema deve ser preferida antes de adicionar infraestrutura pesada.

Exemplo:

- hub de conexoes pode ser suficiente para centralizar autenticacoes e rotas;
- infraestrutura dedicada so entra quando houver necessidade clara de operacao continua, auditoria ou hospedagem always-on.

## Casos ideais

- coleta de briefing
- triagem de ativos
- auditorias baseadas em checklist
- roteamento por cliente
- geracao de rascunhos controlados
- revisao de estado atual versus stack maduro

## Checklist

- o processo ja foi provado manualmente?
- a automacao sabe qual regra consultar?
- existe log da decisao tomada?
- existe ponto de revisao humana quando necessario?
- existe escopo explicito de cliente, conta ou contexto?
- existe um sinal observavel de sucesso no mundo real?
