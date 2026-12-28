O **Aliança Comercial** é o relatório do Power BI com as vendas, os clientes e os produtos da Aliança. Ele é mais simples que o BIZ Comercial Gerencial: quase tudo vem do banco, e só alguns arquivos são usados. A base desta página é o arquivo do relatório de 28/12/2026.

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

### Se o número não bater

- **Nota cancelada aparecendo:** confira se ela está na planilha Notas Aliança.xlsx. Como a planilha é mensal, um cancelamento recente pode ainda não estar nela.
- **Nota faltando:** veja se ela entrou por engano nessa planilha. Toda nota com status preenchido sai do relatório.
- **Cliente faltando:** veja se ele está na planilha Clientes Inativos Aliança.xlsx.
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

> Aqui não há desconto de taxa de boleto. Ao comparar com a Biz, use a medida T.Venda Fat nos dois relatórios.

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
| Filtros de ano das páginas N-1.1 a N-5.1 | Anos 2024, 2025 e 2026 | Parte dos gráficos e cartões não mostra 2027 |

Se em janeiro um comparativo entre anos parecer errado, avise o time de dados e diga em qual página ele está.
