O **Resultado grupo - NFs** é o relatório do Power BI com o faturamento das empresas do grupo, a partir das notas fiscais eletrônicas guardadas no Mongo. Ele fica na área **Grupo Aliança - NFs** e compara cinco empresas: alianca, redebiz, prisma, pialli e aloba.

### O caminho dos dados

1. As notas fiscais eletrônicas ficam no **Mongo**.
2. Às 06:00, a DAG **nfe_mongo_pg**, no **Airflow** da máquina virtual **airflow**, leva as notas do Mongo para o **PostgreSQL**, já em formato de tabela.
3. O **Power BI** lê o PostgreSQL pelo gateway, todos os dias às 07:30.

> Se a carga das 06:00 falhar ou atrasar, o relatório atualiza às 07:30 com os dados antigos, sem mostrar erro.

| Tabela | O que tem | Origem |
| --- | --- | --- |
| fato_nfe | Uma linha por nota: empresa, cliente, cidade, data de emissão e situação | PostgreSQL |
| fato_nfe_item | Os itens de cada nota | PostgreSQL |
| dim_cfop | Códigos fiscais de operação (CFOP) | PostgreSQL |
| dim_municipio | Municípios, UF e população estimada | API pública do IBGE |
| dCalendario | Datas, meses e anos | Criada no próprio relatório |

A população é sempre a do último ano publicado pelo IBGE. O ano novo entra sozinho, uma vez por ano.

### O que há em cada página

| Página | O que mostra |
| --- | --- |
| Vendas por Empresa | Vendas, ticket médio, clientes ativos e devolução de cada empresa, mês a mês |
| Vendas por Cidade | Faturamento por cidade, média mensal, faturamento por habitante e clientes por 10 mil habitantes |
| Comparativo Anual | Ano selecionado contra o anterior, por empresa, cidade e UF |
| Página 1 | Tabelas de conferência por empresa, produto e natureza da operação |

O cartão **Último faturamento** deve mostrar a data da nota mais recente carregada.

### Medidas principais

| Medida | O que calcula |
| --- | --- |
| Vendas NF | Soma das vendas nas notas com situação "autorizado" |
| Média Mensal Vendas | Vendas divididas pelos meses com venda no período |
| Vendas per Capita | Vendas divididas pela população das cidades atendidas |
| Clientes por 10 mil Hab | Clientes ativos para cada 10 mil habitantes |
| Vendas Ano Anterior | Vendas do mesmo período do ano anterior |
| Var R$ YoY e Var % YoY | Diferença entre o ano selecionado e o anterior, em reais e em % |

### Cuidados ao ler os números

- **Notas sem situação ficam de fora.** Em 2026, cerca de 49 mil notas estavam com esse campo vazio, embora autorizadas pela SEFAZ. Sem elas, 2026 parece pior do que foi, principalmente na prisma. A correção está pendente.
- **Escolha um ano por vez.** Com mais de um ano marcado, a variação fica em branco.
- **Mês em andamento conta como mês inteiro** na média mensal e puxa o valor para baixo.
- **O comparativo usa o mesmo período.** Se a última nota é do dia 10, o mês do ano anterior também conta só até o dia 10.
- **Cidade ou empresa sem venda no ano anterior** mostra a variação em reais, mas não em %.
- **Não há filtro de vendedor.** Esse dado não chega ao relatório.

### Como funciona a atualização incremental

O relatório não recarrega tudo todos os dias:

| | No serviço do Power BI | No Power BI Desktop |
| --- | --- | --- |
| Período carregado | Mês atual e mês anterior | O que estiver entre RangeStart e RangeEnd |
| Histórico | Guarda 5 anos | Não guarda: cada atualização substitui a anterior |

Por isso:

- **Mudança em mês antigo não entra sozinha.** Uma nota cancelada depois, ou carregada com atraso, só aparece com uma carga completa.
- **Publicar o modelo de novo apaga o histórico do serviço.** A atualização seguinte volta a ser completa e demora.
- **Para analisar o histórico no Desktop,** conecte-se ao modelo publicado, em **Obter dados > Modelos semânticos do Power BI**.

### Mudar o período no Desktop

1. Na Página Inicial, clique na seta de **Transformar dados** e escolha **Editar parâmetros**.
2. Preencha **RangeStart** e **RangeEnd** com o primeiro dia do mês, à meia-noite. A data final não entra: para carregar até 31/12/2026, use 01/01/2027 00:00:00.
3. Clique em **OK** e depois em **Aplicar alterações**.

Isso não muda o período do serviço. O serviço segue a política de atualização incremental, que precisa ser igual na fato_nfe e na fato_nfe_item. Se ficar diferente, aparecem notas sem itens ou itens sem nota.

### Se falhar

| O que acontece | Causa | O que fazer |
| --- | --- | --- |
| A atualização parece travada, em "Aguardando" | Falta de memória: o driver do PostgreSQL tenta baixar tudo de uma vez | Conferir se a conexão das três tabelas do PostgreSQL tem `UseDeclareFetch=1;Fetch=10000`, que faz a leitura em lotes |
| Erro de credencial na fonte do IBGE | O teste de conexão falha, mas a fonte funciona | Usar o método **Anônimo**, privacidade **Public** e marcar **Ignorar conexão de teste** |
| Erro de conexão com o PostgreSQL | Gateway fora do ar ou credencial vencida | Conferir o gateway na página **Power BI e gateway**. O acesso ao banco fica no cofre da empresa |
| O relatório atualizou, mas "Último faturamento" está antigo | A carga das 06:00 no Airflow não terminou | Conferir a máquina airflow, como na página **Máquinas virtuais**, e seguir "Rodar a carga de novo no Airflow", abaixo |
| Um mês antigo está com valor errado | A atualização diária só recarrega dois meses | Pedir uma carga completa ao time de dados |

Se não resolver, acione o time de dados.

### Rodar a carga de novo no Airflow

Use quando a carga das 06:00 falhar ou não rodar. O endereço da tela do Airflow fica a confirmar.

1. Confira se a máquina **airflow** e o Docker estão no ar, como na página **Máquinas virtuais**.
2. Abra o Airflow no navegador e entre com o seu acesso, que fica no cofre da empresa.
3. No menu **Dags**, abra a DAG **nfe_mongo_pg** e veja a execução de hoje:
   - **Em andamento:** espere terminar. Não inicie outra.
   - **Com falha:** abra a execução e clique em **Clear Run** para rodar de novo.
   - **Sem execução hoje:** clique em **Trigger** e confirme.
4. Espere a execução ficar como **Success**.
5. No Power BI, atualize o **Resultado grupo - NFs** e confira a data em "Último faturamento".

Rode de novo só uma vez. Se falhar outra vez, abra a tarefa que falhou, copie a mensagem da aba **Logs** e envie ao time de dados.
