O **Aliança Comercial** é o relatório do Power BI com as vendas, os clientes e os produtos da Aliança. Ele é mais simples que o BIZ Comercial Gerencial: quase tudo vem do banco, e só alguns arquivos são usados. A base desta página é o arquivo do relatório de 28/12/2026 e a documentação do modelo de 29/12/2026.

| Tabelas | Medidas | Ligações entre tabelas | Páginas |
| --- | --- | --- | --- |
| 24 | 84 | 9 | 19 |

O menu do relatório abre as páginas principais. As demais são apoio, como os detalhes que aparecem ao passar o mouse.

### Conferir se está atualizado

Na página **Home** do relatório:

| Texto na tela | O que mostra |
| --- | --- |
| Atualizado em | Dia e hora da última atualização do relatório |
| Faturamento até | Última data com faturamento |

Se "Atualizado em" for de hoje e "Faturamento até" for antigo, o relatório atualizou, mas o banco não recebeu vendas novas. Nesse caso, acione a TI.

O horário de atualização está na página **Power BI e gateway**, na linha Aliança - Comercial.

### De onde vêm os dados

A Aliança tem um banco próprio, separado do banco da Biz. A conexão também é por ODBC. A carga roda sozinha todo dia à 0h e traz os dados até o dia anterior.

| Assunto | Tabela no relatório | Origem |
| --- | --- | --- |
| Vendas | Vendas Contabil | Banco (vendas), sem as notas da planilha Notas Aliança.xlsx |
| Clientes | Clientes | Banco (clientes), sem os da planilha Clientes Inativos Aliança.xlsx |
| Produtos | Mercadorias | Banco (mercadorias) e as imagens dos produtos |
| Vendedores | Vendedores | Banco (vendedores) |
| Estoque por dia | Estoque_dia | Banco (estoque_dia) |
| Datas e feriados | Dcalendario | Calendario.xlsx |
| Cidades e população | Clientes e População IBGE | CidadesIBGE.xlsx e PopulaçãoIBGE.xlsx |

O nome de cada fornecedor vem do produto ativo de maior código dele. Se o nome aparecer errado, o cadastro desse produto está desatualizado.

Os pedidos ainda não faturados não entram neste relatório. Só aparece o que está na tabela de vendas do banco.

### Arquivos usados

| Arquivo | Pasta, em Y: > Arquivos BI | Para que serve | Frequência |
| --- | --- | --- | --- |
| Notas Aliança.xlsx | Comercial - Aliança > Arquivos auxiliares | Tira das vendas as notas canceladas | Uma vez por mês, pedido à TI por chamado |
| Clientes Inativos Aliança.xlsx | Comercial - Aliança > Arquivos auxiliares > Clientes | Tira os clientes inativos da base | A confirmar |
| Imagens dos produtos | Comercial - Aliança > Arquivos auxiliares > Imagens > Produtos > REDIMENSIONADA | Mostra a foto de cada produto | A confirmar |
| Calendario.xlsx | Comercial - Biz > Arquivos auxiliares | Datas e feriados | Segunda a quinta |
| CidadesIBGE.xlsx e PopulaçãoIBGE.xlsx | Comercial - Biz > Arquivos auxiliares > Clientes | Cidades, regiões e população | A confirmar |

> O calendário e as cidades são os mesmos arquivos do BIZ Comercial Gerencial. Um erro neles afeta os dois relatórios.

### Como as tabelas se ligam

A tabela **Vendas Contabil** fica no centro:

| Tabela | Coluna | Liga com | Coluna |
| --- | --- | --- | --- |
| Vendas Contabil | data_emissao | Dcalendario | Data |
| Vendas Contabil | cliente | Clientes | cliente |
| Vendas Contabil | mercadoria | Mercadorias | mercadoria |
| Vendas Contabil | vendedor | Vendedores | vendedor |
| Estoque_dia | mercadoria e data | Mercadorias e Dcalendario | mercadoria e Data |
| Tabela vendas perdidas | mercadoria | Mercadorias | mercadoria |
| Clientes | CIDADE IBGE-UF | População IBGE | UF-Cidade |

O calendário está ligado à **data de emissão**. A ligação com a data do pedido fica inativa e só vale nas medidas que terminam em "data pedido".

A **Tabela vendas perdidas** não tem arquivo: o relatório calcula a partir do estoque e das vendas dos últimos 45 dias. Hoje, nem ela nem o estoque por dia aparecem em alguma página.

### Se o número não bater

- **Nota cancelada aparecendo:** confira se ela está na planilha Notas Aliança.xlsx. Como a planilha é mensal, um cancelamento recente pode ainda não estar nela.
- **Nota faltando:** veja se ela entrou por engano nessa planilha. Toda nota com status preenchido sai do relatório.
- **Cliente faltando:** veja se ele está na planilha Clientes Inativos Aliança.xlsx.
- **Venda sem nome de cliente:** as vendas dos clientes inativos continuam no total, mas aparecem em branco nas listas por cliente.
- **Cidade em branco:** a cidade do cadastro não foi encontrada na planilha CidadesIBGE.xlsx.
- **Produto sem foto:** o nome da imagem precisa ser o código do produto.
- **Total diferente entre duas telas:** confira se uma usa a data do pedido e a outra a de emissão.

### Medidas principais

| Medida | O que calcula |
| --- | --- |
| T.Venda Fat | Valor líquido das vendas menos as devoluções, pela data de emissão |
| T.venda fat data pedido | O mesmo valor, pela data do pedido |
| T.Devo e T.Devo % | Valor devolvido e quanto ele representa das vendas |
| Cli Pos | Clientes positivados: os que têm venda líquida acima de zero no período |
| Qtd venda | Unidades vendidas menos devolvidas, sem contar bonificação |
| TicketMédio Cliente | T.Venda Fat dividido pelos clientes positivados |
| Clientes novos | Clientes que compraram no período e nunca tinham comprado antes |
| Clientes recuperados 6 meses | Clientes que voltaram a comprar depois de cerca de 6 meses parados |
| PHD | Média de pedidos por dia útil para cada vendedor |
| Venda em ton (bruto) | Peso bruto vendido, em toneladas |

### Outras medidas

| Medida | O que calcula |
| --- | --- |
| Tendência Fat mês | Venda média por dia trabalhado do mês, multiplicada pelos dias do mês. Conta de segunda a sexta e **não desconta feriados** |
| Tendência Qtd mês | A mesma conta, em unidades |
| Fat mês vigente e Fat mês anterior | Venda do mês atual e do anterior, sem depender do filtro de data da tela |
| Dias Uteis | Dias de segunda a sexta, sem feriados, até ontem |
| T.Venda Fat Ano Atual e Ano Anterior | Venda do ano de referência (medida DataRef) e do ano antes dele |
| YTD T.venda Fat | Venda do começo do ano até a última data faturada. O ano anterior para na mesma data, para a comparação ser justa |
| T.Bonific e T.Desconto | Bonificações e descontos, menos os das devoluções |
| Qtd venda Caixas | Unidades vendidas convertidas em caixas, pelo cadastro do produto |
| Qtd Itens por cliente | Média de produtos diferentes comprados por cliente positivado |
| Frequencia mensal | Soma dos meses em que cada cliente comprou no período |
| Posit.Ult.6 meses | Clientes positivados nos últimos 6 meses |
| Cidades Positivadas e Cidades ativas | Cidades com venda no período e cidades com cliente ativo no cadastro |
| Clientes cadastrados ativos | Clientes com situação "A" no cadastro |
| % Fat s/ total e % Cli Pos s/ total | Participação dos produtos filtrados na venda e nos clientes do total |

A fórmula completa de cada medida está no anexo, em "Arquivos para baixar", no fim desta página.

### Diferenças em relação ao relatório da Biz

| Assunto | Aliança | Biz |
| --- | --- | --- |
| Devolução (T.Devo) | Soma todas as devoluções | Não conta as devoluções refaturadas |
| Taxa de boleto | Não existe | Há medidas com e sem a taxa |
| Notas canceladas | Saem já na carga | Ficam na base e saem pelo filtro de cada página |
| Pedidos não faturados | Não entram | Entram, com a situação "não faturado" |

> Aqui não há desconto de taxa de boleto. Ao comparar com a Biz, use a medida T.Venda Fat nos dois relatórios.

### Regras que mudam os números

| Regra | Como o relatório decide |
| --- | --- |
| Vendedor ativo | "Desligado" se tiver data de desligamento no cadastro. Os demais são "ativo" |
| Produto inativo | Produto com custo de 0,01 |
| Cliente ativo | Situação "A" no cadastro do banco |

### Filtros que já vêm nas páginas

| Página | Filtro salvo | Efeito |
| --- | --- | --- |
| N-1.1, N-2.1, N-3.1, N-4.1 a N-4.4 e N-5.1 | Só anos depois de 2021 | Vendas de 2021 para trás não aparecem |
| N-3.2 | Só anos depois de 2020 | Mostra um ano a mais que as outras |
| N-5.0 | Estado do RJ | Abre só com as cidades do RJ. Troque o estado para ver os demais |
| N-1.df (detalhe ao passar o mouse) | Sem pedidos extras | O valor do detalhe pode ser menor que o da tela |
| Melitta | Cinco produtos escolhidos pelo código | Produto novo da Melitta só entra se for incluído no filtro |

### Como escolher o que ver nas tabelas

Várias páginas têm seletores que trocam as linhas e os valores das tabelas:

- **Tempo:** ano, mês, data de faturamento, data do pedido ou observação.
- **Clientes:** código, CNPJ, razão social, rede, atividade, cidade, estado ou região.
- **Produtos:** fornecedor, grupo, subgrupo, categoria, nome, código ou código de barras.
- **Equipe:** gerente, vendedor ou setor.
- **Valores:** faturamento, positivação, quantidade, ticket médio e outros.

Ao comparar duas telas, confira se os seletores estão iguais. Na análise por data do pedido, há menos valores para escolher.

### O que há em cada grupo de páginas

| Páginas | O que mostram |
| --- | --- |
| N-1.1 | Faturamento geral, metas e comparação entre anos |
| N-2.1 | Resultado por equipe e vendedor |
| N-3.1 e N-3.2 | Clientes por período e por produto |
| N-4.1 a N-4.4 | Produtos e fornecedores por período, por cliente e participação no faturamento |
| N-5.0 e N-5.1 | Cidades, regiões e população |
| N-6.1 e N-6.2 | Listas completas de produtos e de clientes |
| Melitta | Vendas e positivação da Melitta |

### O que o time de dados ajusta na virada do ano

| Onde | O que está fixo | Efeito se não mudar |
| --- | --- | --- |
| Medida DataRef | 31/12/2026 | As medidas de "Ano Atual" continuam mostrando 2026 |
| Medida Tendência Fat ano atual | Ano de 2025 | Já está um ano atrás: não use essa tendência até o ajuste |
| Página Melitta | Lista de cinco produtos | Produtos novos ficam de fora |
| Filtros de ano das páginas N-1.1 a N-5.1 | Anos 2024, 2025 e 2026 | Parte dos gráficos e cartões não mostra 2027 |

Se em janeiro um comparativo entre anos parecer errado, avise o time de dados e diga em qual página ele está.
