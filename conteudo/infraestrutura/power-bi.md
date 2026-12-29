### O que é

Os relatórios do Power BI da Biz usam duas fontes principais:

- **Banco do BI (PostgreSQL):** vendas, clientes, mercadorias, vendedores e estoque. É atualizado todo dia à 0h, com dados até o dia anterior.
- **Arquivos auxiliares:** planilhas e arquivos de texto numa pasta da rede, como metas, carteiras e pedidos do Compra Agora e do Reppos. Parte deles é atualizada à mão.

O gateway liga o Power BI na nuvem a essas fontes, que ficam na rede interna. Tanto o banco quanto os arquivos auxiliares são atualizados por ele. A conexão com o banco é feita por ODBC.

### Onde roda e quem é o responsável

As atualizações rodam no gateway pessoal instalado no notebook do Rerisson. Para funcionarem, o notebook precisa estar ligado, com o usuário conectado ao Windows, sem suspender, na rede interna e com a unidade Y: mapeada. O gateway fica vinculado à conta que publica os relatórios.

Responsável pelo gateway e pelo Power BI: a confirmar.

### Rotina

**Banco do BI:** a carga roda sozinha todo dia à 0h e traz os dados até o dia anterior.

**Arquivos auxiliares:** os arquivos abaixo têm frequência definida.

| Frequência | Arquivos |
| --- | --- |
| Todos os dias | Apuração manual dos combos Colgate |
| Segunda a quinta | Calendário e datas de entrega das agendas |
| Uma vez por semana | Clientes e estoque do Compra Agora; pedidos do Reppos |
| Uma vez por mês | Carteira do mês atual, metas originais do televendas, pedidos extras e notas canceladas (nos primeiros dias do mês, pedidas à TI por chamado) |
| Quando necessário | Logins do BI e agendas da Mondelez |
| A cada atualização do BI | Pedidos faturados do mês atual e do mês anterior |

Estas pastas são atualizadas por tarefas agendadas da máquina virtual windows10. Se uma delas estiver desatualizada, confira a tarefa na página **Tarefas agendadas**.

| Pasta | Tarefa | Horários |
| --- | --- | --- |
| Conta corrente + descontos | Atualizador_conta_corrente, Atualizador_conta_corrente_sites e Atualizador_conta_corrente_gera | 04:00, 04:15 e 05:45, um horário para cada tarefa |
| Débitos clientes Biz | Atualizador_debitos | 07:15 e 19:15 |
| Devoluções | Atualizador_devolucoes | 03:30 |
| Estoque | Atualizador_Estoque | 02:45 e 14:45 |
| Ocorrências de Carga | Atualizador_ocorrencias | 02:15 e 14:15 |

Os demais arquivos da pasta: frequência a confirmar. A lista completa está na página **Arquivos auxiliares**.

**Atualização dos relatórios no Power BI:** a lista por workspace está em "Workspaces e atualizações programadas", abaixo.

**Quem confere:** a Flávia, uma vez por dia, no começo da manhã, pelo histórico de atualização no Power BI.

> Se uma nota mudar depois da carga (status ou vendedor, por exemplo), o banco não é corrigido sozinho. A TI precisa reprocessar. Isso pode explicar diferenças entre o BI e o sistema.

### Workspaces e atualizações programadas

Os relatórios publicados ficam em workspaces (áreas de trabalho). Estes são os que têm atualização programada ativa. Os horários são de Brasília, conforme a agenda de 27/12/2026, e o início pode atrasar alguns minutos.

| Workspace | Modelo semântico | Dias | Horários |
| --- | --- | --- | --- |
| Aliança + Biz - Comercial | BIZ + ALIANÇA | Todos os dias | 05:00 e 09:00 |
| Aliança - Comercial | Aliança Comercial New | Todos os dias | 04:00 |
| | Aliança Comercial - Dilson | Segunda a sexta | 08:00 |
| | Aliança Comercial - Patricia Aielo | Segunda e quinta | 10:00 |
| Auditorias Acessos | Auditoria Acessos | Segunda e terça | 15:00 |
| Biz - Comercial Gerencial | BIZ Comercial Gerencial | Todos os dias | 06:00, 10:00, 14:00 e 21:00 |
| | BIZ Televendas Gerencial | Segunda a sexta | 07:00, 09:00, 11:00 e 23:00 |
| Biz - Fornecedores | BIZ Comercial Excelência | Todos os dias | 07:00 e 13:30 |
| Biz - Rayovac | BIZ - Rayovac | Todos os dias | 07:00 |
| Biz - Relatórios | BIZ Comercial Relatórios | Todos os dias | 07:00, 11:00 e 16:00 |
| | BIZ Comercial Relatórios SIGMA | Todos os dias | 09:00, 13:00 e 17:00 |
| | BIZ Comercial Relatórios Mondelez | Todos os dias | 06:00 e 12:00 |
| | Modificacoes arquivos | Todos os dias | 05:00, 07:00, 09:00, 11:00, 13:00, 15:00, 17:00 e 19:00 |
| Biz - Supervisores | BIZ Sup.Joailson | Segunda a sexta | 01:00 |
| | BIZ Sup.Elmar | Segunda a sexta | 02:00 |
| | BIZ Sup.Claudio Felix | Segunda a sábado | 04:00 |
| | BIZ Sup.Fabricio | Todos os dias | 06:00 |
| | BIZ Sup.Thiago Pereira | Sábado | 06:30 |
| | BIZ Sup.Ricardo | Todos os dias | 07:30 |
| | BIZ Sup.Thiago Fernandes | Todos os dias | 08:00 |
| | BIZ Sup.Francisco | Todos os dias | 20:00 |
| | BIZ Sup.Matheus | Todos os dias | 21:00 |
| | BIZ Sup.Rosenvaldo - Sigma | Segunda a sexta | 22:30 |
| | BIZ Sup.Wislene | Domingo a quinta | 22:30 |
| Grupo Aliança - NFs | Resultado grupo - NFs | Todos os dias | 07:30 |

**Sem atualização programada ativa:** Biz - Orçamentos. Os dados só mudam se alguém atualizar à mão.

**Pode ignorar:** Biz - Fornecedores [Cargill], Receita - CNPJs e Lixeira. Eles aparecem na lista do Power BI, mas não fazem parte da rotina.

![Lista de workspaces no Power BI](../imagens/power-bi-workspaces.png)

Para conferir ou mudar um horário:

1. No Power BI, clique em **Workspaces** e abra o workspace.
2. Passe o mouse no modelo semântico e clique em **Agendar atualização**.
3. Em **Atualizar**, veja os dias, os horários e o fuso. Se o fuso for UTC, o horário de Brasília é três horas a menos.

### Como saber se está saudável

O histórico de atualização no Power BI não mostra falhas.

Depois de quatro falhas seguidas, o Power BI desliga a agenda do modelo. Os limites e como receber o aviso de falha por e-mail estão em **Power BI: limites e cuidados**.

### Se falhar

1. Abra o histórico de atualização no Power BI e leia a mensagem de erro.
2. Procure a mensagem na tabela abaixo e faça o tratamento.
3. Se não resolver, acione:
   - **TI:** banco do BI, rede ou pasta de arquivos.
   - **Time de dados:** gateway, Power BI ou arquivos auxiliares.

| O que aparece no erro | O que significa | O que fazer |
| --- | --- | --- |
| `A coluna '...' da tabela não foi encontrada` | Arquivo salvo errado ou com layout diferente | Baixar e salvar o arquivo de novo, conferir o cabeçalho e atualizar |
| O mesmo erro, com a coluna `Order ID` | O arquivo Conta corrente Sites.txt está no formato incorreto | Seguir o passo a passo "Erro da coluna Order ID", abaixo |
| `A atualização agendada foi desabilitada` | Algum arquivo está sem a fonte de dados conectada | Seguir o passo a passo "Atualização agendada desabilitada", abaixo |
| `Gateway_Offline` ou `GatewayUnreachable` | Gateway fora do ar | Conferir se o notebook está ligado, na rede e com o gateway aberto; depois atualizar |
| `Out of memory` ou `ficou sem memória` | Faltou memória na atualização | Esperar as outras atualizações terminarem e atualizar de novo |
| `SpooledOperationMissing` ou `AsyncOperationExpired` | Provável interrupção ou demora no gateway | Conferir o gateway e atualizar de novo |
| Arquivo em uso ou nome começando com `~$` | Alguém está com a planilha aberta | Fechar a planilha e atualizar |
| `é um caractere de atributo inválido` | Provável planilha corrompida ao salvar | Salvar o arquivo de novo e atualizar |
| `analisar a entrada fornecida como um valor Date` | Texto numa coluna de data | Corrigir a data na planilha e atualizar |

Se o erro for de arquivo, corrija o arquivo antes de atualizar de novo. Só repetir a atualização não resolve.

### Erro da coluna Order ID

A mensagem completa é `A coluna 'Order ID' da tabela não foi encontrada`, com o código `DM_GWPipeline_Gateway_MashupDataAccessError`. Ela indica que o arquivo **Conta corrente Sites.txt** está no formato incorreto. Ele fica em Y: > Arquivos BI > Comercial - Biz > Arquivos auxiliares > Conta corrente + descontos.

1. Abra o arquivo e olhe a primeira linha. Ela deve ter estas colunas, separadas por ponto e vírgula: Fornecedor, Descricao, Data, Obs, Order ID, Valor, Comprador e Saldo.
2. Se estiver diferente, rode de novo, uma vez, a tarefa **Atualizador_conta_corrente_sites** na windows10 e confira o arquivo outra vez.
3. Se continuar errado, gere o arquivo no sistema, em **Compras > Consultas > C/C fornecedores**, com a opção **e-commerce**.
4. Salve no lugar do atual, com o mesmo nome e na mesma pasta.
5. Atualize o relatório no Power BI e veja no histórico se terminou sem erro.

Se o erro voltar, acione o time de dados.

### Atualização agendada desabilitada

O Power BI mostra "Algo não deu certo" e avisa que a atualização agendada foi desabilitada.

![Aviso de atualização agendada desabilitada](../imagens/atualizacao-desabilitada-1.png)

1. No Power BI, passe o mouse no modelo semântico do relatório e clique em **Agendar atualização**.

![Botão Agendar atualização, ao lado do nome do modelo](../imagens/atualizacao-desabilitada-2.png)

2. Abra **Credenciais da fonte de dados** e procure o arquivo com o sinal de alerta.

![Credenciais da fonte de dados, nas configurações do modelo](../imagens/atualizacao-desabilitada-3.png)


![Sinal de alerta no arquivo sem conexão](../imagens/atualizacao-desabilitada-4.png)

3. Clique em **Editar credenciais** nesse arquivo.
4. Mantenha o método **Windows sem representação**, escolha o nível de privacidade **Public** e confirme.

![Método de autenticação e nível de privacidade](../imagens/atualizacao-desabilitada-5.png)

5. Em **Atualizar**, confira se o agendamento está ativado e clique em **Aplicar**.
6. Atualize o relatório e veja o histórico.

> Se a senha de uma conta usada pelo gateway mudar, a credencial também precisa ser atualizada nessa tela. O acesso fica no cofre da empresa.
