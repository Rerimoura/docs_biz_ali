As tarefas abaixo rodam sozinhas pelo Agendador de Tarefas do Windows, no notebook do Rerisson e na máquina virtual **windows10**, que fica no Hyper-V. Todas rodam todos os dias. A lista é de 27/12/2026.

### Como conferir

1. Na máquina em que a tarefa roda, abra o **Agendador de Tarefas** e clique em **Biblioteca do Agendador de Tarefas**.
2. Ache a tarefa pelo nome e veja as colunas **Hora da Última Execução** e **Resultado da Última Execução**.
3. Compare com a tabela:

| Resultado | O que significa |
| --- | --- |
| `0x0` | Terminou sem erro |
| `0x1` | O script deu erro |
| `0x2` | Arquivo não encontrado |
| `0xC000013A` | A janela do terminal foi fechada. Na máquina virtual isso é comum e o tempo de execução é igual ao das que terminam bem; confira o arquivo gerado antes de tratar como falha |

> O notebook e a máquina virtual precisam estar ligados no horário das tarefas.

### Notebook

**Pedidos, estoque e arquivos do BI**

| Tarefa | O que faz | Horários |
| --- | --- | --- |
| Atualizar_Y_Manhã, Atualizar_Y v2, v3 e v4 | Atualiza o Conversor Pedidos, copia os pedidos para as planilhas de destino e envia o resumo por e-mail | 00:30, 04:30, 08:30, 09:30, 12:30, 13:20, 16:30, 17:45 e 20:30 |
| Atualizar_horarios e Atualiza_horarios | Lista os arquivos da pasta Arquivos BI com data de modificação e quantidade de linhas | A cada 2 horas, de 00:30 a 22:30, e às 09:30 |
| Atualizar_estoque_completo | A confirmar | 08:00 |
| Atualizar_estoque_simplificado | A confirmar | 08:10 |
| Atualizar_estoque_compradores | A confirmar | 08:20 |
| ETL PEDCAB | Copia do Oracle para o PostgreSQL os pedidos novos ou alterados, com os prazos originais usados no investimento diário | 00:00, 06:00, 12:00 e 18:00 |
| Atualizar_Postgree_Comp | Envia ao Neon, o banco na nuvem dos apps Streamlit, só as vendas novas | 02:00 |
| Atualizar_Postgree_Full | Recria as tabelas no Neon (carga completa) | 02:00 |
| Atualizar_produtividade e Atualizar_produtividade2 | Atualiza as planilhas de pedidos e equipe do projeto de produtividade | 04:57 e 17:57 |

**Relatórios por fornecedor**

| Tarefa | O que faz | Horários |
| --- | --- | --- |
| Atualizar_CP e Atualizar_CP_fim_tarde | Atualiza o Relatório Colgate e envia por e-mail | 00:50, 04:50, 08:50, 12:50, 16:50, 17:55 e 20:50 |
| Atualizar_Diario | Atualiza o acompanhamento diário Sigma, base dos PDFs seguintes | 06:00 |
| Atualizar_Diario_pdf | Gera o PDF Sigma de cada vendedor | 06:10 |
| Atualizar_Diario_pdf_sup | Gera o PDF Sigma por supervisor | 06:40 |
| Atualizar_Top10 | Atualiza a planilha TOP 10 Nivea, base dos PDFs seguintes | 06:15 |
| Atualizar_Top10_Externos | Gera o PDF do TOP 10 dos vendedores externos | 06:20 |
| Atualizar_Top10_TLV | Gera o PDF do TOP 10 do televendas | 06:25 |
| Atualizar_Trax | Atualiza a planilha TRAX, da Nivea | 12:20 |
| Atualizar_Diario_MDLZ | Atualiza os acompanhamentos diários da Mondelez | 00:40, 06:40, 12:40 e 18:40 |
| Atualizar_Diario_MDLZ_PDF | Gera o PDF Mondelez de cada vendedor | 07:10 |
| Atualizar_msl_mdlz | Atualiza o acompanhamento de MSL da Mondelez e envia por e-mail | 02:50, 10:50 e 18:50 |

**Power BI e manutenção**

| Tarefa | O que faz | Horários |
| --- | --- | --- |
| Baixar_BI_... (seis tarefas) | Baixa os relatórios de supervisores e do televendas do Power BI | Entre 04:37 e 05:14 |
| Atualizar_BI_... (uma ativa) | Publica de novo um relatório de supervisor no Power BI. As outras cinco estão desativadas | 05:20 |
| Agenda Power BI | Gera os dados das agendas do Power BI e das tarefas | A cada hora |
| Fechar_Excel1, 2 e 3 | Fecha à força todas as janelas do Excel | 00:00, 06:30 e 07:30 |

> Salve e feche suas planilhas antes dos horários do Fechar_Excel. O que não estiver salvo se perde.

### Máquina virtual (windows10)

As pastas citadas estão na página **Arquivos auxiliares**.

| Tarefa | Script | O que faz | Horários |
| --- | --- | --- | --- |
| Atualizador_Automatico_Final 13h e Finalv2 a Finalv7 | fluxo_conversor.bat | Pede ao sistema os relatórios de faturados, pedidos e cancelados, que chegam por e-mail e vão para a pasta vendas_cli_mer | 04:15, 09:00, 11:20, 12:15, 13:00, 16:20, 17:30 e 20:15 |
| Atualizador_niver | fluxo_niver.bat | Entra no sistema e sai da tela de aniversário. Não altera nenhum arquivo | 01:00 |
| Atualizador_ocorrencias | fluxo_ocorrencias.bat | Atualiza a pasta Ocorrências de Carga | 02:15 e 14:15 |
| Atualizador_Estoque | fluxo_estoque.bat | Atualiza a pasta Estoque | 02:45 e 14:45 |
| Atualizador_neogridCP e neogridCP2 | fluxo_neogridCP.bat | Atualiza a base Neogrid Colgate | 03:00 e 06:30 |
| Atualizador_devolucoes | fluxo_devo.bat | Atualiza a pasta Devoluções | 03:30 |
| Atualizador_conta_corrente | fluxo_CC.bat | Atualiza a pasta Conta corrente + descontos | 04:00 |
| Atualizador_conta_corrente_sites | fluxo_CC_Ecom.bat | Atualiza a pasta Conta corrente + descontos | 04:15 |
| Atualizador_neogrid | fluxo_neogrid.bat | Atualiza a base Neogrid da Mondelez | 04:30 |
| Atualizador_conta_corrente_gera | fluxo_CC_Gera.bat | Atualiza a pasta Conta corrente + descontos | 05:45 |
| Atualizador_rotas | fluxo_rotas.bat | Atualiza a base logística de rotas, usada para consultar o status das cargas | 05:45, 11:45, 17:45 e 23:45 |
| Atualizador_cli_vend | fluxo_bd_cli_vend.bat | Atualiza o arquivo Base clientes vendedores.txt | 06:00 |
| Atualizador_debitos | fluxo_debitos.bat | Atualiza a pasta Débitos clientes Biz | 07:15 e 19:15 |
| Atualizador_Y | fluxo_y.bat | Sem utilidade nesta máquina. Quem faz esse trabalho são as tarefas Atualizar_Y do notebook | 08:00 |
| Atualizador_abatimentos | fluxo_abatimentos.bat | Atualiza a pasta Descontos em duplicatas | 21:00 |
| Atualizador_hora | fluxo_hora.bat | Fecha os programas abertos | A cada 2 horas, de 01:58 a 23:58 |
| Fechar_Excel | fluxo_excel_fechar.bat | Fecha as janelas do Excel que podem ter travado | A cada 3 horas, de 01:35 a 22:35 |

> Não deixe trabalho aberto na windows10. A Atualizador_hora e a Fechar_Excel fecham os programas, e o que não estiver salvo pode se perder.

### Falhas já conhecidas

Em 27/12/2026, estas tarefas já vinham falhando:

- **Notebook:** Atualizar_Diario_pdf_sup, Atualizar_Postgree_Comp, Atualizar_Postgree_Full, Atualizar_produtividade, Atualizar_produtividade2 e a Atualizar_BI_... ativa.
- **Máquina virtual:** Atualizador_Y. Pode ignorar, porque ela não tem utilidade nessa máquina.

Se uma das tarefas do notebook aparecer com erro:

1. Rode de novo **uma vez**: clique com o botão direito na tarefa e em **Executar**.
2. Quando terminar, atualize a lista (F5) e veja o **Resultado da Última Execução**.
3. Se falhar outra vez, avise o time de dados com o nome da tarefa e o código do resultado.
