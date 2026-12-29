O **BIZ Comercial Gerencial** é o relatório do Power BI com vendas, clientes, estoque, investimentos e conta corrente do Comercial Biz. Esta página mostra de onde vêm os dados, como as principais medidas são calculadas e o que há em cada grupo de páginas. A base é o arquivo do relatório de 28/12/2026.

### Conferir se está atualizado

Na página **Home** do relatório:

| Texto na tela | O que mostra |
| --- | --- |
| Atualizado em | Dia e hora da última atualização do relatório |
| Pedidos até | Dia e hora em que o arquivo Não faturados.xlsx foi salvo |
| Faturamento até | Última data com faturamento |

Se "Atualizado em" for de hoje e "Pedidos até" for antigo, o relatório atualizou, mas o arquivo de pedidos não. Siga o caminho dos pedidos na página **Arquivos auxiliares**.

### Como a tabela de vendas é montada

A tabela principal é a **Vendas Contabil**. Ela junta:

1. **Vendas do banco**, a partir de 01/01/2023.
2. **Pedidos extras**, da pasta de mesmo nome.
3. **Pedidos não faturados**, do arquivo Não faturados.xlsx.

Os arquivos Faturados da pasta Pedidos Sistema não somam vendas. Eles completam cada nota com o número do pedido, o código do Reppos ou do Compra Agora e o vendedor interno.

### De onde vem cada assunto

As pastas ficam em Arquivos auxiliares, salvo quando indicado. Para saber quem atualiza cada uma, veja a página **Arquivos auxiliares**.

| Assunto | Tabelas no relatório | Origem |
| --- | --- | --- |
| Vendas | Vendas Contabil | Banco (vendas), Pedidos extras e Pedidos Sistema |
| Clientes | Clientes | Banco (clientes) e vários arquivos da pasta Clientes |
| Produtos | Mercadorias | Banco (mercadorias), Divisões x Produtos, Estoque e Imagens > Produtos |
| Vendedores externos | Vendedores | Banco (vendedores) e Vendedores > Equipe BIZ.xlsx |
| Televendas | Carteira TLV e Vendedores Internos | Carteiras > Carteira MÊS ATUAL.xlsx |
| Base de clientes por vendedor | Base clientes vendedores | Clientes > Base clientes vendedores.txt |
| Datas e feriados | Dcalendario | Calendario.xlsx |
| Estoque por dia | Estoque_dia | Banco (estoque_dia) |
| Histórico de preços | Estoque 2025 e Preço Diário | Planilhas de estoque numa pasta do OneDrive, no notebook |
| Preços Cargill | Preço Diário Cargill | Divisões x Produtos > itens444 e itens445 |
| Conta corrente dos sites | CC Sites, CC Sites Creditos e CC Sites NFs | Conta corrente + descontos > Conta corrente Sites.txt |
| Conta corrente de trade | CC Trade | Conta corrente + descontos > Conta corrente sistema.txt |
| Conta corrente Gera e Polibras | CC Gera e CC Polibras | Conta corrente + descontos > Conta corrente Gera.txt e Polibras.txt |
| Pedidos Polibras | Pedidos Polibras | Banco |
| Compra Agora | Pedidos Compra Agora e Promoções | Pedidos Compra Agora e Pedidos Compra Agora Promoções |
| Reppos | Pedidos Reppos, Promoções e Itens | Pedidos Reppos |
| Débitos e abatimentos | Débitos Biz e Descontos em duplicatas | Pastas de mesmo nome |
| Devoluções | Relatório devoluções | Devoluções |
| Entregas | Análises entregas | Arquivos BI > Logistica - Biz > Análises entregas |
| Ruptura | Form Faltas Consolidado | Pesquisa ruptura |
| Promoções | Apura promoções | Apura promoções |
| Visitas Sigma | Relatorio visitas Sigma | Planilha do Power Automate numa pasta do OneDrive, no notebook |
| Situação cadastral | Clientes | Arquivos BI > CNPJs - Receita Federal |

> As duas origens no OneDrive do notebook só atualizam com o notebook ligado e o OneDrive sincronizado.

### Como as tabelas se ligam

A tabela **Vendas Contabil** fica no centro. Clientes, mercadorias e vendedores se ligam a ela pelo código.


![Vendas Contabil com Mercadorias, Clientes e Vendedores](../imagens/relacoes-geral.png)

| Tabela | Coluna | Liga com | Coluna |
| --- | --- | --- | --- |
| Vendas Contabil | cliente | Clientes | cliente |
| Vendas Contabil | mercadoria | Mercadorias | mercadoria |
| Vendas Contabil | Vendedor final | Vendedores | vendedor |
| Estoque_dia | mercadoria | Mercadorias | mercadoria |


![Vendas Contabil e Clientes](../imagens/relacoes-clientes.png)


![Estoque_dia, Mercadorias e Vendas Contabil](../imagens/relacoes-mercadorias.png)


![Estoque_dia e Mercadorias](../imagens/relacoes-estoque.png)


![Vendas Contabil e Vendedores](../imagens/relacoes-vendedores.png)

### Medidas principais

| Medida | O que calcula |
| --- | --- |
| T.Venda Fat | Valor líquido das vendas menos as devoluções, pela data de emissão |
| T.Venda Fat sem taxa boleto | T.Venda Fat menos a taxa de boleto |
| T.venda fat data pedido | Igual à anterior, mas pela data do pedido |
| Cli Pos | Clientes positivados: os que têm venda líquida acima de zero no período |
| Qtd venda | Unidades vendidas menos devolvidas, sem contar bonificação |
| T.Bonific | Valor das bonificações, menos as devolvidas |
| T.Desconto | Valor dos descontos, menos os das devoluções |
| T.Venda Fat Ano Atual e Ano Anterior | T.Venda Fat do ano de referência e do ano antes dele |
| YOY% T.venda fat | Variação do ano atual sobre o anterior |
| Venda Perdida | Estimativa do que deixou de vender nos dias sem estoque, pelo ritmo dos dias com estoque |
| Investimento preço dia | Diferença entre o valor pelo preço do dia e a venda líquida |

> Se dois números não baterem, confira primeiro qual data está em uso (emissão ou pedido) e se a taxa de boleto está incluída.

### O que há em cada grupo de páginas

As páginas são abertas pelo menu do relatório. O número no nome indica o grupo:

| Grupo | O que mostra |
| --- | --- |
| 1 | Faturamento geral, calendário de vendas e rota dos vendedores |
| 2 | Resultado por vendedor, externo e televendas, mapas, mix, visitas Sigma e descontos x promoções |
| 3 | Clientes e redes: ranking, comparação entre anos, clientes novos e sem compra |
| 4 | Estoque, venda perdida e variação de preços |
| 5 | Investimentos, conta corrente, Reppos e Compra Agora |
| 6 | Base de clientes, débitos, abatimentos e pedidos dos sites |
| Nome do fornecedor | Resultado de cada fornecedor, como Reckitt, Nivea e BIC |
| Colgate 360, Cohort e RFV | Análise da Colgate, retenção de clientes e segmentação por frequência e valor |

### O que o time de dados ajusta na virada do ano

Estes pontos têm o ano ou o período escrito no relatório e não mudam sozinhos:

| Onde | O que está fixo | Efeito se não mudar |
| --- | --- | --- |
| Medida DataRef | 31/12/2026 | As medidas de "Ano Atual" continuam mostrando 2026 |
| Consulta Estoque 2026 | Pasta Estoque 2026 | Os preços de 2027 não entram no histórico |
| Top Varejistas | Arquivo de julho a dezembro de 2026 | A lista de clientes fica no semestre anterior |
| Página inicial | Título "Dashboard Comercial 2026" | O título continua com 2026. Ele faz parte do plano de fundo; a troca está explicada na página **Figma** |
| Filtros de algumas páginas | Anos 2024, 2025 e 2026 | Essas páginas não mostram 2027 |

Se em janeiro um comparativo entre anos parecer errado, avise o time de dados e diga em qual página ele está.
