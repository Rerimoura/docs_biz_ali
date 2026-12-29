Esta página mostra o caminho dos dados, da origem até os relatórios e apps, e que tipo de acesso cada sistema pede. Nenhuma senha fica neste site: usuários, senhas e endereços ficam no cofre da empresa.

### Resumo dos fluxos

![Caminho dos dados, da origem ao consumo](../imagens/fluxos-dados.png)

| Fluxo | Como funciona | Onde ver mais |
| --- | --- | --- |
| Vendas e cadastros | A carga diária leva os dados do Oracle para o banco do BI, até o dia anterior | **Power BI e gateway** |
| Notas fiscais do grupo | O Airflow, com dbt, leva as notas do MongoDB para o PostgreSQL | **Resultado grupo - NFs (Mongo)** |
| Prazos dos pedidos | Um script em Python copia os pedidos do Oracle para o PostgreSQL | Seção "Prazos originais dos pedidos", abaixo |
| Apps Streamlit | Scripts em Python copiam parte do banco do BI para o Neon, na nuvem | **Apps Streamlit** |
| Formulários | O Power Automate recebe as respostas do Forms e gera e-mails e planilhas | **Power Automate** |

O **gateway** é o ponto mais sensível: todos os relatórios publicados que usam o banco ou a pasta Y: dependem dele.

### Acessos

| Sistema | Para que serve | Tipo de acesso |
| --- | --- | --- |
| Banco do BI (PostgreSQL) | Vendas, clientes, mercadorias, vendedores e estoque | Usuário do BI, só na rede interna |
| Oracle | Tabelas de origem, como os pedidos do Polibras | Usuário individual, só na rede interna |
| MongoDB | Notas fiscais eletrônicas das empresas | Usuário individual |
| Neon | Banco na nuvem que alimenta os apps | Conta do serviço |
| Power BI, Power Automate, Forms e OneNote | Relatórios, fluxos, formulários e anotações | Conta Microsoft da empresa. Veja **Usuários e licenças** |
| [Apps Streamlit](https://aplicativosbiz.streamlit.app/) | Portal, Biz Net e Gerador de Rotas | Os apps são publicados a partir do GitHub |
| [Linktree da Biz](https://linktr.ee/bizdistribuidora) | Links usados pela equipe. Veja **Linktree e links curtos** | Conta da Biz |
| Tiny (tiny.cc) | Links curtos e contagem de cliques | Conta do serviço |
| Pasta Y: | Arquivos auxiliares dos relatórios | Conta de rede da empresa |
| Máquinas virtuais | Scripts, painéis e Airflow | Um usuário em cada máquina. Veja **Máquinas virtuais** |

**Para pedir um acesso:**

1. Confira no cofre da empresa se ele já existe.
2. Se for banco, rede ou licença, o time de dados pede à TI.
3. Para os demais sistemas, fale com o time de dados.

> Nunca envie senha por e-mail, chat ou OneNote. Se uma senha for exposta, avise a TI para trocar.

### Prazos originais dos pedidos

O banco do BI não traz o prazo original de cada pedido. Por isso, a tarefa **ETL PEDCAB** copia essa informação das tabelas do Polibras, no Oracle, para o PostgreSQL. O BI usa os prazos para calcular o investimento diário.

A origem são as tabelas do esquema **POLIBRAS**, no Oracle:

![Tabelas do esquema Polibras, no Oracle](../imagens/oracle-polibras.png)

O destino é a tabela **pedcab**, no esquema **polibras** do PostgreSQL:

![Tabela pedcab, no PostgreSQL](../imagens/postgresql-pedcab.png)

A tarefa roda no notebook, às 00:00, 06:00, 12:00 e 18:00. Se o investimento diário parecer errado, confira primeiro o resultado dela na página **Tarefas agendadas**.
