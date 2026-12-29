Cada pessoa que usa o Power BI tem uma licença. O relatório **Auditoria Acessos** mostra quem abriu cada relatório, quando e com qual licença.

### Tipos de licença

| Licença | O que permite |
| --- | --- |
| Free (gratuita) | Criar relatórios para uso próprio. Não publica nem compartilha com outras pessoas |
| Pro | Publicar, compartilhar e abrir relatórios nas áreas de trabalho (workspaces) |
| Premium por usuário | O mesmo da Pro, com recursos a mais, como modelos maiores e mais atualizações por dia |

Detalhes no [site da Microsoft](https://learn.microsoft.com/pt-br/power-bi/fundamentals/service-features-license-type).

**Para pedir uma licença:** o time de dados faz o pedido à TI, que libera. Depois da liberação, atualize a planilha de usuários, como explicado abaixo.

### O relatório Auditoria Acessos

Ele é atualizado às segundas e terças, às 15:00. Os registros começam em fevereiro de 2024.

| Página | O que mostra |
| --- | --- |
| Calendario Biz e Calendario Ali | Acessos por dia, por relatório e por usuário, com o último acesso |
| Acessos | Dias de acesso de cada usuário, por mês, setor e licença |
| Sem vinculo | Acessos de contas que não estão na planilha de usuários |

| Dado | Origem, em Y: > Arquivos BI > Auditorias Acessos |
| --- | --- |
| Acessos | Arquivos da pasta Alianca, com os registros de auditoria |
| Usuários, setores e licenças | Usuarios.xlsx, aba aliança |

As datas e feriados vêm do Calendario.xlsx, o mesmo do BIZ Comercial Gerencial.

### Baixar os registros de acesso

A **Maria Eduarda Beltramin** baixa os registros uma vez por semana, à mão, no portal Microsoft Purview e salva na pasta Alianca. O download precisa ser feito antes da atualização de segunda e terça, às 15:00. Sem arquivo novo, o relatório atualiza sem os acessos recentes e não mostra erro.

1. Abra a [pesquisa de auditoria do Microsoft Purview](https://purview.microsoft.com/audit/auditsearch) e entre com a conta da empresa.
2. Em **Intervalo de datas e horas**, preencha o início e o término. Comece onde o último arquivo terminou, para não faltar nem repetir dias.
3. Em **Atividades - nomes amigáveis**, escolha **Relatório do Power BI exibido**.
4. Deixe os outros campos em branco e clique em **Pesquisar**.

![Pesquisa de auditoria no Microsoft Purview](../imagens/purview-auditoria.png)

5. A pesquisa aparece na lista, no fim da página. Clique em **Refresh** até o status mostrar que terminou.
6. Abra a pesquisa e exporte o resultado.
7. Salve o arquivo em Y: > Arquivos BI > Auditorias Acessos > Alianca, junto com os anteriores. Não apague os antigos: o histórico do relatório vem deles.
8. Depois da atualização, confira a data em **Atualizado até**, no relatório.

> O horário do portal é o UTC, três horas à frente de Brasília. Com o término às 00:00, o dia do término não entra na pesquisa.

Se o portal não abrir ou não mostrar a pesquisa, peça o acesso à TI.

### Incluir ou corrigir um usuário

1. Abra a planilha **Usuarios.xlsx** e vá na aba **aliança**.
2. Preencha as cinco colunas: Usuário (a conta de acesso), Nome usuário, Setor, Cargo e Tipo licença.
3. Escreva a licença como **FREE**, **PRO** ou **PREMIUM**, para os filtros funcionarem.
4. Salve, feche a planilha e atualize o relatório.
5. Abra a página **Sem vinculo** e confira se a conta saiu de lá.

> Mudar a licença na planilha só muda o relatório. A licença de verdade é liberada pela TI.

### Conferir uma vez por mês

- **Contas em Sem vinculo:** inclua na planilha as que faltam.
- **Licenças Pro sem acesso recente:** podem ser liberadas para outra pessoa.
- **Usuários sem licença ou sem setor:** complete a planilha.

O relatório mostra a atividade de cada pessoa. Use só para gerir acessos e licenças, e não divulgue os dados individuais.
