O **Power Automate** roda os fluxos que recebem formulários, consultam cadastros e enviam relatórios por e-mail. Esta página lista os fluxos ligados e mostra o que fazer quando um deles falha. A lista é de 29/12/2026.

### Como acessar

1. Abra o [Power Automate](https://make.powerautomate.com/) e entre com a conta Microsoft da empresa.
2. No menu à esquerda, clique em **My flows** (Meus fluxos).
3. Abra a guia **Shared with me** (Compartilhado comigo). Os fluxos compartilhados com você ficam aí.

![Guia Shared with me, em My flows](../imagens/power-automate-compartilhados.png)

Se um fluxo desta página não aparecer na guia, peça o compartilhamento ao time de dados.

### Como os fluxos começam

| Tipo | O que inicia o fluxo | Ligados |
| --- | --- | --- |
| Formulário | Alguém envia uma resposta no Forms | 17 |
| Manual | Alguém clica em **Executar** | 8 |
| E-mail | Chega um e-mail na caixa da conta | 6 |

### Clientes e financeiro

Todos começam por um formulário.

| Fluxo | O que faz |
| --- | --- |
| Cadastro Clientes Biz | Consulta os dados, registra em planilha e envia por e-mail |
| Consulta cadastro clientes | Consulta o cadastro e responde por e-mail |
| Consulta clientes Registros | Registra o pedido em planilha e envia por e-mail |
| Alteração de Dados clientes v2 | Consulta o cliente e envia o pedido de alteração por e-mail |
| Retirada de clientes v2 | Consulta o cliente e envia o pedido de retirada por e-mail |
| Aumento limite Reppos | Envia por e-mail o pedido de aumento de limite |
| Segunda via boleto BIZ v2 | Envia por e-mail o pedido de segunda via do boleto |
| Segunda via NF BIZ v2 | Envia por e-mail o pedido de segunda via da nota fiscal |

### Pedidos, visitas e roteiros

Todos começam por um formulário.

| Fluxo | O que faz |
| --- | --- |
| COPIA PEDIDO EXCEL V3 | Busca os itens do pedido, preenche uma cópia do modelo em Excel e envia por e-mail |
| COPIA PEDIDO PDF | Busca os itens do pedido, gera um PDF e envia por e-mail |
| Relatório Visitas | Registra a visita em planilha |
| Relatório Visitas PDF | Gera o PDF da visita e envia por e-mail |
| Atualização roteiro Supervisores v2 | Registra o roteiro em planilha e envia por e-mail |
| Atualização Roteiro Gerentes v2 | Envia o roteiro por e-mail |

### Rotinas internas

Todos começam por um formulário.

| Fluxo | O que faz |
| --- | --- |
| RESERVA HOTÉIS | Registra o pedido de reserva em planilha e envia por e-mail |
| Banco curriculos entrevistas | Salva o currículo, registra em planilha e envia por e-mail |
| cria tarefa com anexo | Cria uma tarefa no Planner |

### Envio dos relatórios do BI

| Fluxo | Como começa | O que faz |
| --- | --- | --- |
| Atualização BI Biz - Resumo Diário | E-mail recebido | Encaminha o resumo |
| Atualização BI Aliança - Resumo Diário | E-mail recebido | Encaminha o resumo |
| Atualização BI Biz-Mondelez | E-mail recebido | Encaminha o relatório |
| Atualização BI Biz-Nivea | E-mail recebido | Encaminha o relatório |
| TOP Nivea | E-mail recebido | Encaminha o relatório |
| Atualização Sou mais BIC | E-mail recebido | Encaminha o relatório |
| Atualização BI Biz - Manual | Manual | Envia um e-mail |
| Atualização BI Aliança - Manual | Manual | Envia um e-mail |
| Atualização BI Biz Televendas - Manual | Manual | Envia um e-mail |
| Clube Nivea Televendas - Manual | Manual | Envia um e-mail |

### Envio de links e mensagens

São manuais e enviam um e-mail: **Envio LinkTree Sigma**, **Envio LinkTree Colgate**, **Envio LinkTree Unilever** e **Envio Mensagens Personalizadas**.

### Se um fluxo falhar

Siga esta ordem:

1. **Veja se o fluxo está ligado.** Abra o fluxo e confira o status.
2. **Procure a execução.** No **Histórico de execuções de 28 dias**, ache a data e a hora em que a pessoa enviou o formulário.
3. **Se não houver execução,** confira se o formulário ainda aceita respostas e se a conexão do Forms ou do Outlook expirou. Se expirou, entre de novo na conexão.
4. **Se houver falha,** abra a execução, ache a ação em vermelho e leia a mensagem.
5. **Corrija a causa** e clique em **Reenviar** na execução que falhou.
6. **Confirme** que o e-mail chegou e avise quem pediu.

| O que aparece | Causa provável | O que fazer |
| --- | --- | --- |
| Tabela não encontrada | A tabela do Excel foi renomeada ou apagada | Voltar o nome da tabela ou escolher de novo na ação |
| Coluna não encontrada | O cabeçalho da planilha mudou | Voltar o nome da coluna |
| Arquivo não encontrado | O arquivo foi apagado, renomeado ou movido | Restaurar o arquivo ou escolher de novo na ação |
| Nenhuma execução | Fluxo desligado ou conexão expirada | Ligar o fluxo ou entrar de novo na conexão |

> Reenviar repete tudo o que o fluxo faz, inclusive e-mails e linhas na planilha. Antes, confira se a parte que funcionou não vai ficar em duplicidade.

### Fluxos desligados

Há 53 fluxos desligados, entre versões antigas, testes e campanhas encerradas. Não ligue um deles sem falar com o time de dados: ele pode enviar e-mails para listas antigas.
