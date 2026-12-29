Três tarefas comuns no Power BI: conectar ao banco do BI, trazer uma planilha nova para o relatório e juntar duas tabelas. Os dados de clientes foram cobertos nas imagens.

### Conectar ao banco do BI pelo ODBC

Só funciona na rede interna, em computadores liberados pela TI. O computador também precisa do driver psqlODBC, que está na página **Programas necessários**. A conexão deve ser por ODBC para a atualização funcionar pelo gateway.

1. No Power BI Desktop, clique em **Obter dados** e depois em **Mais...**

![Obter dados > Mais](../imagens/odbc-1.png)

2. Procure por **odbc**, selecione **ODBC** e clique em **Conectar**.

![Conector ODBC](../imagens/odbc-2.png)

3. Em **Opções avançadas**, preencha a **Cadeia de conexão** e clique em **OK**.

![Cadeia de conexão, com o endereço coberto](../imagens/odbc-3.png)

A cadeia de conexão, o usuário e a senha ficam no cofre da empresa.

### Trazer uma planilha do Excel para o relatório

No Power BI Desktop:

1. Na Página Inicial, importe a pasta de trabalho do Excel e escolha o arquivo.

![Pasta de trabalho do Excel, na Página Inicial](../imagens/excel-1.png)

2. Marque as abas ou tabelas que vai usar.

![Navegador, com as abas do arquivo](../imagens/excel-2.png)

3. Clique em **Transformar Dados** para abrir o Power Query.
4. Clique com o botão direito na consulta nova, vá em **Mover Para o Grupo** e escolha o grupo do assunto, como Clientes ou Vendas.

![Mover Para o Grupo, no Power Query](../imagens/excel-3.png)

Depois de publicar, a planilha nova pode aparecer sem conexão. Se isso acontecer, veja "Atualização agendada desabilitada" na página **Power BI e gateway**.

### Trazer uma coluna de outra tabela

No Power Query, a mesclagem funciona como um PROCV:

1. Abra a tabela que vai receber a coluna e clique em **Mesclar Consultas**.

![Mesclar Consultas, na Página Inicial do Power Query](../imagens/mesclar-1.png)

2. Selecione a tabela de onde a coluna vem.
3. Clique na coluna em comum em cada uma das duas tabelas.

![Tabela de origem e coluna em comum](../imagens/mesclar-2.png)

4. Na coluna nova, clique no botão do cabeçalho e marque só as colunas que quer trazer.

![Botão no cabeçalho da coluna nova](../imagens/mesclar-3.png)

5. Desmarque **Use o nome da coluna original como prefixo** e confirme.

![Escolha das colunas e opção de prefixo](../imagens/mesclar-4.png)

> Se a coluna em comum tiver valores repetidos na segunda tabela, as linhas da primeira se multiplicam. Confira o total antes e depois.
