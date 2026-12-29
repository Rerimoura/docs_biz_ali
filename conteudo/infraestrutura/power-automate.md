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
| Formulário | Alguém envia uma resposta no Forms | 20 |
| Manual | Alguém clica em **Executar** | 7 |
| E-mail | Chega um e-mail na caixa da conta | 10 |

### Clientes e financeiro

Todos começam por um formulário. A maioria deles está no Linktree da Biz: veja **Linktree e links curtos**.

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
| Segunda via XML BIZ v2 | Envia por e-mail o pedido de segunda via do XML |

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
| Liberar clientes fora de Rota v2 | Envia por e-mail o pedido de clientes fora da rota |

### Rotinas internas

Todos começam por um formulário, menos o **Hotel Patos Retorno**, que começa por um e-mail recebido.

| Fluxo | O que faz |
| --- | --- |
| RESERVA HOTÉIS | Registra o pedido de reserva em planilha e envia por e-mail |
| Hotel Patos Retorno | Encaminha o e-mail recebido |
| Banco curriculos | Salva em uma pasta o currículo enviado |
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
| Atualização BI Biz-Hypera | E-mail recebido | Encaminha o relatório |
| Atualização BI Biz-Rayovac | E-mail recebido | Encaminha o relatório |
| Atualização BI Biz - BIC | E-mail recebido | Encaminha o relatório |
| Atualização Sou mais BIC | E-mail recebido | Encaminha o relatório |
| Atualização BI Biz - Manual | Manual | Envia um e-mail |
| Atualização BI Aliança - Manual | Manual | Envia um e-mail |
| Atualização BI Biz Televendas - Manual | Manual | Envia um e-mail |
| Clube Nivea Televendas - Manual | Manual | Envia um e-mail |

### Assinaturas do Power BI

Vários fluxos de envio de relatórios começam com o e-mail de uma assinatura do Power BI. Se a assinatura estiver desativada, o e-mail não chega e o fluxo não roda.

Para ver quais estão ativas:

1. Abra o [Power BI](https://app.powerbi.com/) e clique na engrenagem, no alto à direita.
2. Abra as configurações e clique em **Notificações**.
3. Na guia **Assinaturas do Power BI**, veja a coluna **Status**: **Ativado** ou **Desativado**. Role até o fim da lista.

![Guia Assinaturas do Power BI, em Notificações](../imagens/power-bi-assinaturas.png)

- **Quem vê o quê:** cada pessoa vê as próprias assinaturas. Para ver e editar as de outra pessoa, é preciso ser administrador do workspace. Se faltar alguma na lista, peça o acesso ao time de dados.
- **Data de término:** por padrão, a assinatura vence um ano depois de criada. Quando vence, ela para até ser reativada.
- **Remetente do e-mail:** o Power BI está mudando o remetente para o proprietário da assinatura. Se um fluxo que começa por e-mail parar de rodar, confira se o campo **De** do gatilho ainda corresponde ao remetente do e-mail recebido.

**Modelo semântico das assinaturas**

A maior parte das assinaturas é de relatórios ligados ao modelo semântico **BIZ Comercial Excelência**: Biz Hypera, Biz BIC v2, Biz Cargill, PEX, Biz Nivea, MAX, SOU+BIC, Biz TOP Nivea Q4 e o próprio BIZ Comercial Excelência.

![Relatórios ligados ao modelo BIZ Comercial Excelência](../imagens/power-bi-dependencias-excelencia.png)

Se esse modelo não atualizar, os e-mails dessas assinaturas podem sair com dados antigos. Quando vários relatórios chegarem desatualizados no mesmo dia, confira primeiro a atualização dele no Power BI.

As assinaturas **Aliança resumo** e **Biz Resumo** são do relatório BIZ + ALIANÇA, que tem um modelo próprio, com o mesmo nome.

Os horários de atualização de cada modelo estão na página **Power BI e gateway**. Os relatórios dos outros modelos estão em **Linktree e links curtos**.

### Envio de links

São manuais e enviam um e-mail: **Envio LinkTree Sigma**, **Envio LinkTree Colgate** e **Envio LinkTree Mondelez**.

### Se um fluxo falhar

Siga esta ordem:

1. **Veja se o fluxo está ligado.** Abra o fluxo e confira o status.
2. **Procure a execução.** No **Histórico de execuções de 28 dias**, ache a data e a hora em que a pessoa enviou o formulário.
3. **Se não houver execução,** confira se o formulário ainda aceita respostas e se a conexão do Forms ou do Outlook expirou. Se expirou, entre de novo na conexão. Nos fluxos que começam por e-mail, confira também se a assinatura do Power BI está ativa.
4. **Se houver falha,** abra a execução, ache a ação em vermelho e leia a mensagem.
5. **Corrija a causa** e clique em **Reenviar** na execução que falhou.
6. **Confirme** que o e-mail chegou e avise quem pediu.

| O que aparece | Causa provável | O que fazer |
| --- | --- | --- |
| Tabela não encontrada | A tabela do Excel foi renomeada ou apagada | Voltar o nome da tabela ou escolher de novo na ação |
| Coluna não encontrada | O cabeçalho da planilha mudou | Voltar o nome da coluna |
| Arquivo não encontrado | O arquivo foi apagado, renomeado ou movido | Restaurar o arquivo ou escolher de novo na ação |
| Nenhuma execução | Fluxo desligado, conexão expirada ou assinatura do Power BI desativada | Ligar o fluxo, entrar de novo na conexão ou reativar a assinatura |

> Reenviar repete tudo o que o fluxo faz, inclusive e-mails e linhas na planilha. Antes, confira se a parte que funcionou não vai ficar em duplicidade.

### Quando o Power Automate desliga um fluxo sozinho

| Situação | Prazo |
| --- | --- |
| O fluxo falha em todas as execuções | 14 dias |
| O fluxo não é usado nenhuma vez | 90 dias, com aviso ao dono 30 dias antes |

- A regra dos 90 dias não vale para fluxos de quem tem licença Premium do Power Automate.
- Os fluxos mais sujeitos a isso são os manuais e os de formulários pouco usados. Uma vez por mês, confira se eles continuam ligados.
- Se um fluxo foi desligado, abra-o e clique em **Ativar**. Se ele vinha falhando, corrija a causa antes.

Detalhes na página da Microsoft sobre [limites dos fluxos](https://learn.microsoft.com/pt-br/power-automate/limits-and-config).

### Fluxos desligados

Há três fluxos desligados: **Ajustes sites** e dois que enviam tarefas por e-mail. Os três rodavam em horário programado. Não ligue nenhum sem falar com o time de dados.
