O **BIZ Comercial Gerencial** é o relatório do Power BI com vendas, clientes, estoque, investimentos e conta corrente do Comercial Biz. Esta página mostra de onde vêm os dados, como as principais medidas são calculadas e o que há em cada grupo de páginas. A base é o arquivo do relatório de 28/12/2026 e a documentação do modelo de 29/12/2026.

| Tabelas | Medidas | Ligações entre tabelas | Páginas |
| --- | --- | --- | --- |
| 79 | 375 | 49 | 89 |

O menu do relatório abre as páginas principais. As demais são apoio, como detalhes que aparecem ao passar o mouse, detalhamentos por clique e rascunhos.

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
| Notas canceladas | Notas Canceladas | Notas canceladas.xlsx |
| Ocorrências de carga | Ocorrências de Carga | Ocorrências de Carga |
| Roteiros dos promotores | Roteiros x Promotores | Roteiros, aba RESUMO Roteiros de cada arquivo |
| Categorias dos abatimentos | Regras e Exceções desconto duplicata | Categorias de desconto em duplicata.xlsx |
| Visitantes e motivos das visitas | Visitantes Sigma e Motivos visita Sigma | Visitas Sigma - visitantes e motivos.xlsx |
| Clientes com acréscimo de preço | Clientes x acréscimo de preço | Clientes > clientes x acréscimo de preço.xlsx |
| Clientes da tabela Cargill 444 | Clientes Cargill 444 | Clientes > clientes444.txt |
| Mix Colgate por faixa | Mix Colgate | _Arquivos Fornecedores > Arquivos Colgate > mix colgate.xlsx |
| Metas Colgate | Metas Colgate PEX | _Arquivos Fornecedores > Arquivos Colgate > PEX 2025 > Metas Fat PEX.xlsx |
| Top Varejistas | Top Varejistas | _Arquivos Fornecedores > Arquivos Colgate > PEX 2026 |

Algumas tabelas não têm arquivo: o próprio relatório calcula a partir de outras. Se uma delas estiver errada, confira primeiro a origem:

- **Taxa boleto NF**, **RFV Base Clientes** e **Última venda Colgate:** vêm das vendas.
- **Mix Colgate x Cliente:** vem do mix Colgate, da faixa do cliente e das vendas.
- **Tabela vendas perdidas:** vem do estoque e das vendas.
- **Preço Diário:** vem do histórico de preços (Estoque 2025). Cada preço vale até aparecer um novo.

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
| Vendas Contabil | data_emissao | Dcalendario | Data |
| Vendas Contabil | nota | Notas Canceladas, Relatório devoluções e Ocorrências de Carga | nota |
| Vendas Contabil | carga | Análises entregas | CARGA |
| Vendas Contabil | ORDER_ID | Pedidos Compra Agora | IDPedido |
| Vendas Contabil | ID.REPPOS | Pedidos Reppos | Pedido |
| Vendas Contabil | PEDIDO POLIBRAS | Pedidos Polibras | codigo_pedido |
| Base clientes vendedores e Débitos Biz | cliente | Clientes | cliente |

O calendário está ligado à **data de emissão**. A ligação com a data do pedido existe, mas fica inativa: só vale nas medidas que terminam em "data pedido".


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

A fórmula completa de cada medida está no anexo, em "Arquivos para baixar", no fim desta página.

### Outras medidas

**Clientes**

| Medida | O que calcula |
| --- | --- |
| Clientes novos | Compraram no período e nunca tinham comprado antes. A base começa em 2023, então quem só comprou antes disso conta como novo |
| Clientes perdidos | Já compraram, mas não compram há mais de 6 meses |
| Clientes recuperados 6 meses | Estavam parados e voltaram a comprar no período |
| Qtd clientes ativos | Clientes com a situação de crédito "liberado" |
| Cli Pos / ativos | Parte dos clientes ativos que comprou no período |
| TicketMédio sem taxa boleto | Venda sem taxa de boleto dividida pelos clientes positivados |
| ABC Produtos | A: produtos que somam até 80% da venda. B: de 80% a 90%. C: o restante |

**Ritmo do mês e estoque**

| Medida | O que calcula |
| --- | --- |
| Tendência Fat mês atual | Venda média por dia trabalhado, multiplicada pelos dias do mês. Conta de segunda a sexta e **não desconta feriados** |
| Dias Uteis | Dias de segunda a sexta, sem feriados, até ontem |
| Dias estoque | Para quantos dias o estoque atual dá, no ritmo de venda dos últimos dias |
| Ruptura % | Parte dos itens ativos do cadastro que está sem estoque |

**Investimentos**

| Medida | O que calcula |
| --- | --- |
| Investimento site | Valores da conta corrente dos sites |
| Investimento teorico sem sites | Investimento preço dia menos a parte paga pelos sites |
| Desconto Gera | Descontos da conta corrente Gera |
| Abatimento | Descontos dados nas duplicatas |
| Saldo CC Trade atual e Saldo CC Ecom atual | Saldo antigo mais os lançamentos atuais de cada conta |
| Diferença desconto x promoções | Desconto dos pedidos apurados menos as promoções apuradas |

O **preço do dia** já inclui o prazo de pagamento e o acréscimo do cliente. Os clientes das tabelas Cargill usam a tabela de preço deles.

**Visitas e mix Colgate**

| Medida | O que calcula |
| --- | --- |
| % Efetividade visitas | Visitas marcadas como efetivas, divididas pelo total de visitas |
| % Cobertura do mix | Itens comprados nos últimos 6 meses, divididos pelos itens liberados para a faixa do cliente |
| Oportunidades de cadastro | Itens liberados que o cliente nunca comprou ou não compra há mais de 6 meses |

### Regras que mudam os números

| Regra | Como o relatório decide |
| --- | --- |
| Equipe | Pelo código do vendedor final. Televendas: 0, 1 e 5. Rota Extra: 2 e 3. Rota Balcão: 78, 478 e 800. ECF: 500. Rota Bali: 678. Os demais são Equipe Externa |
| Faturado ou não | Sem número de nota, ou com nota zero, o pedido é "não faturado" |
| Taxa de boleto | Diferença entre o valor da nota e o do pedido, quando é exatamente 1,90 ou 5,70 |
| Origem do pedido | Pelo operador: APP, Compra Agora, Reppos, Loja Mondelez, Nova Liz, Poliequipes, Site Colgate, Refaturamento ou Sistema |
| Situação de crédito | CNPJ baixado, antecipado, suspenso ou liberado. Cliente com limite zerado aparece como suspenso |
| Produto inativo | Produto com custo de 0,01 |
| Vendedor inativo | Sem venda há 30 dias ou mais. A partir de 60 dias, aparece como inativo (>60d) |

> O refaturamento é reconhecido por uma lista de operadores escrita no relatório. Se mudar quem faz o refaturamento, avise o time de dados.

### Filtros que já vêm nas páginas

Muitas diferenças entre duas páginas vêm de filtros que já estão salvos nelas. Antes de procurar erro, compare os filtros:

| Filtro | Onde está | Efeito |
| --- | --- | --- |
| Sem pedidos extras | Na maioria das páginas de venda | Pedidos marcados como EXTRA ficam de fora |
| Só Equipe Externa e Televendas | Maioria dos grupos 2 e 3, preços (4) e Investimento teórico | Rota Extra, Balcão, ECF e Bali ficam de fora |
| Só Equipe Externa | Páginas de fornecedor e rota dos vendedores | O Televendas fica de fora |
| Só clientes de MG | Parte dos grupos 2, 3, 5 e 6 | Vendas para outros estados ficam de fora |
| Sem notas canceladas | 1.1 Contábil, calendário, 2.3, 2.4, 3.4, 5.0, 5.3 e fornecedores | Notas canceladas não somam |
| Só pedidos faturados | Calendário (1.2), 4.5 Preço e 5.3 | Pedidos em aberto não somam |
| Só produtos ativos | Estoque (4), 4.5 Preço, 2.7-Mix e fornecedores | Produtos inativos não aparecem |
| Só divisão Sigma | 2.5, 2.7-Sigma, 2.8, 5.3 e 6.1 | Outras divisões ficam de fora |

Por exemplo, a venda da Nivea na página do fornecedor é menor que na página geral, porque lá só entra a Equipe Externa.

### Como ler o Cohort e o RFV

As duas análises usam só vendas faturadas, sem pedidos extras.

**Cohort:** agrupa os clientes pelo mês da primeira compra. M0 é esse mês, M1 é o seguinte, e assim por diante.

- **Cohort Retenção %:** parte do grupo que voltou a comprar em cada mês.
- **Cohort LTV por Cliente:** quanto cada cliente do grupo comprou, em média, até aquele mês.
- Como a base começa em 2023, os grupos dos primeiros meses juntam clientes antigos e novos.

**RFV:** dá notas de 1 a 5 para cada cliente, com base nos 12 meses até a última venda.

| Nota | O que mede | Como é dada |
| --- | --- | --- |
| R (recência) | Dias desde a última compra | 5: até 30 dias. 4: até 60. 3: até 90. 2: até 180. 1: mais de 180 |
| F (frequência) | Dias diferentes com compra | Comparação com os outros clientes, em cinco faixas |
| V (valor) | Compras menos devoluções | Comparação com os outros clientes, em cinco faixas |

FV é a média das notas F e V. O segmento sai da combinação de R e FV:

| Segmento | Regra |
| --- | --- |
| Novos | Primeira compra há menos de 3 meses |
| Campeões | R 4 ou 5 e FV 4 ou 5 |
| Leais | R 3 e FV 4 ou 5 |
| Potenciais leais | R 4 ou 5 e FV 2 ou 3 |
| Promissores | R 4 ou 5 e FV 1 |
| Precisam de atenção | R 3 e FV até 3 |
| Não pode perder | R 1 ou 2 e FV 4 ou 5 |
| Em risco | R 2 e FV até 3 |
| Hibernando | R 1 e FV 2 ou 3 |
| Perdidos | R 1 e FV 1 |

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
| Filtros salvos com 2026 como último ano | 1.1 (comparações entre anos), 5.0, detalhes do 5 e Escovas Top Varejistas | Essas páginas não mostram 2027 |
| Filtros salvos em anos anteriores | 1.4, 2.2-YOY, 2-MSL e detalhes de 2.2, 2.5 e 4 | Já param em 2024 ou 2025. Confira antes de usar |
| Colgate 360 | Mês de novembro de 2026 | Abre no mês antigo até alguém trocar o filtro |
| Metas Colgate PEX | Arquivo na pasta PEX 2025 | Se a meta nova for salva em outra pasta, ela não entra |
| Clientes da tabela Cargill 445 | Lista escrita na consulta | Cliente novo nessa tabela fica com o preço comum |

Se em janeiro um comparativo entre anos parecer errado, avise o time de dados e diga em qual página ele está.
