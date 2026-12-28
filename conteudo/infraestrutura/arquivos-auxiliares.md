Os relatórios do Comercial Biz usam, além do banco, os arquivos da pasta Y: > Arquivos BI > Comercial - Biz > Arquivos auxiliares. Esta página mostra o que há em cada pasta e qual tarefa ou pessoa a atualiza. Os horários são de 27/12/2026.

### Se um arquivo estiver desatualizado

1. Ache a pasta nas tabelas abaixo e veja como ela é atualizada.
2. Se for por tarefa, confira o resultado dela na página **Tarefas agendadas**.
3. Se for à mão, veja de onde vem o arquivo e se ele já foi enviado.
4. Se não resolver, acione o time de dados.

### Pedidos: da extração ao BI

1. As tarefas **Atualizador_Automatico_Final** (fluxo_conversor.bat, na windows10) pedem ao sistema os relatórios de vendas: faturados, pedidos e cancelados.
2. O sistema envia os relatórios por e-mail.
3. O **salvar_anexos**, no notebook, salva os arquivos txt na pasta vendas_cli_mer.
4. As tarefas **Atualizar_Y** (fluxo_y_email.bat, no notebook) atualizam a planilha Conversor Pedidos, que também fica nessa pasta.
5. As mesmas tarefas copiam cada aba do Conversor para o arquivo de destino em Excel:

| Conteúdo | Pasta de destino | Arquivo |
| --- | --- | --- |
| Faturados | Pedidos Sistema | Faturados mês atual.xlsx |
| Não faturados | Pedidos Sistema | Não faturados.xlsx |
| Cancelados | Pedidos Sistema Cancelados | Arquivo do período atual |
| Pedidos dos sites | Pedidos Sites | Arquivo do período atual |

| Etapa | Horários |
| --- | --- |
| Atualizador_Automatico_Final | 04:15, 09:00, 11:20, 12:15, 13:00, 16:20, 17:30 e 20:15 |
| Atualizar_Y | 00:30, 04:30, 08:30, 09:30, 12:30, 13:20, 16:30, 17:45 e 20:30 |

> As tarefas Atualizar_Y podem terminar sem erro e os pedidos continuarem antigos, se uma etapa anterior falhar. Confira nesta ordem: se a windows10 está ligada, se o e-mail com os relatórios chegou e se a janela do salvar_anexos está aberta.

### Outras pastas atualizadas por tarefa

| Pasta | O que tem | Tarefa e script | Onde roda | Horários |
| --- | --- | --- | --- | --- |
| Clientes | Base clientes vendedores.txt | Atualizador_cli_vend (fluxo_bd_cli_vend.bat) | windows10 | 06:00 |
| Conta corrente + descontos | Movimentação de conta corrente | Atualizador_conta_corrente (fluxo_CC.bat) | windows10 | 04:00 |
| Conta corrente + descontos | Movimentação de conta corrente | Atualizador_conta_corrente_sites (fluxo_CC_Ecom.bat) | windows10 | 04:15 |
| Conta corrente + descontos | Movimentação de conta corrente | Atualizador_conta_corrente_gera (fluxo_CC_Gera.bat) | windows10 | 05:45 |
| Débitos clientes Biz | Débitos dos clientes | Atualizador_debitos (fluxo_debitos.bat) | windows10 | 07:15 e 19:15 |
| Descontos em duplicatas | Descontos por período | Atualizador_abatimentos (fluxo_abatimentos.bat) | windows10 | 21:00 |
| Devoluções | Devoluções por mês | Atualizador_devolucoes (fluxo_devo.bat) | windows10 | 03:30 |
| Estoque | Estoque Biz e sites | Atualizador_Estoque (fluxo_estoque.bat) | windows10 | 02:45 e 14:45 |
| Ocorrências de Carga | Ocorrências de carga por período | Atualizador_ocorrencias (fluxo_ocorrencias.bat) | windows10 | 02:15 e 14:15 |
| _Arquivos Fornecedores > Arquivos Colgate | Base Neogrid Colgate | Atualizador_neogridCP e neogridCP2 (fluxo_neogridCP.bat) | windows10 | 03:00 e 06:30 |
| _Arquivos Fornecedores > Arquivos Mdlz | Base Neogrid da Mondelez | Atualizador_neogrid (fluxo_neogrid.bat) | windows10 | 04:30 |
| _Arquivos Fornecedores > Arquivos Nivea | Planilha TRAX.xlsx | Atualizar_Trax (atualizar_trax.bat) | Notebook | 12:20 |

### Arquivos atualizados à mão

| Arquivo | Pasta | De onde vem | Frequência |
| --- | --- | --- | --- |
| Calendário.xlsx | Pasta raiz | Calendário, com os feriados | Segunda a quinta |
| Agendas Data entrega.xlsx | Agendas entregas | Sistema Biz: Armazém > Descargas > Agenda recebimento | Segunda a quinta |
| Agendas MDLZ resumo.xlsx e pasta MDLZ | Agendas entregas | Planilhas enviadas por e-mail pelo agendamento da Mondelez e datas confirmadas pelo CD Biz | Quando necessário |
| CombosColgate Apuração manual.xlsx | _Arquivos Fornecedores > Arquivos Colgate | Recebido por e-mail | Todos os dias |
| Base clientes CA.xlsx | Clientes | Compra Agora: Cadastro lojistas | Uma vez por semana |
| estoque CA.xlsx | Divisões x Produtos | Compra Agora: Último preço estoque | Uma vez por semana |
| Pedidos REPPOS (arquivo do período) | Pedidos Reppos | Reppos: Portal do distribuidor > Base vendas | Uma vez por semana |
| Carteira MÊS ATUAL.xlsx | Carteiras | Enviado pela gestão do Televendas, por e-mail ou WhatsApp | Uma vez por mês |
| Metas originais do televendas | Metas > Televendas | Enviado pela gestão do Televendas, por e-mail ou WhatsApp | Uma vez por mês |
| Pedidos extras do mês atual e do mês anterior | Pedidos extras | A confirmar | Uma vez por mês |
| Notas canceladas.xlsx | Pasta raiz | Pedido à TI por chamado | Uma vez por mês, nos primeiros dias |
| Aniversários Redes.xlsx | Clientes | Gestores | Quando necessário |
| LoginsBI.xlsx | Pasta raiz | Analista ou assistente de cada divisão | Quando necessário |

### Pastas sem atualização definida

Como e quando estas pastas são atualizadas: a confirmar.

| Pasta | O que tem |
| --- | --- |
| Apura promoções | Promoções usadas na comparação com os descontos |
| Arquivos soltos na pasta raiz | Categorias de desconto em duplicata.xlsx e Visitas Sigma - visitantes e motivos.xlsx |
| Clientes (demais arquivos) | Cadastros, segmentações, cidades e rotas |
| Divisões x Produtos (demais arquivos) | Categorias de produtos, relação entre fornecedor e divisão e tabelas de preço Cargill (itens444 e itens445) |
| Imagens | Imagens de clientes, produtos, fornecedores e equipe usadas nos relatórios |
| Metas (demais arquivos) | Metas por ano e por equipe |
| Pedidos Compra Agora e Promoções | Pedidos e promoções do canal Compra Agora |
| Pedidos Sistema: mês anterior | Faturados do mês anterior e do penúltimo mês |
| Pesquisa ruptura | Formulários de ruptura por fornecedor |
| Roteiros e Roteiros Vendedores | Roteiros de visita por fornecedor e por vendedor |
| Vendedores | Cadastro da equipe, localidades e setores |
| _Arquivos Fornecedores (demais arquivos) | Metas e programas de excelência de cada fornecedor e a base Neogrid da Unilever |

### Históricos

Estes arquivos são de períodos fechados:

- **Pedidos Sistema [Antigos]:** faturados de 2016 a 2021, por semestre.
- **Pedidos Sistema:** faturados de 2022 em diante, por ano ou por mês.
- **Carteiras > Arquivos Cq biz:** cópia das carteiras dos meses anteriores.
