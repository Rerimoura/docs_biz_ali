O que a documentação da Microsoft diz e que afeta os modelos da Biz e da Aliança. As regras são de workspaces com licença **Pro**. Consulta feita em 29/12/2026.

### Limites que afetam os modelos

| Regra da Microsoft | Limite | Onde prestar atenção |
| --- | --- | --- |
| Duração de uma atualização | 2 horas | **BIZ Comercial Gerencial**: leva cerca de 1h30 e já chegou a 1h51 |
| Atualizações programadas por dia, por modelo | 8 | **Modificacoes arquivos**: já usa as 8. Os demais usam até 4 |
| Tamanho do modelo publicado | 1 GB | Os arquivos do BIZ Comercial Gerencial e da Aliança Comercial têm menos de 300 MB |
| Falhas seguidas | 4 | Na quarta, o Power BI desliga a agenda do modelo |
| Tempo sem ninguém abrir os relatórios do modelo | 2 meses | O Power BI pausa a agenda. Pode acontecer com relatórios pouco usados |

As durações vêm do histórico de atualização até 27/12/2026. Nele, duas atualizações passaram de 2 horas e mesmo assim terminaram: uma do **BIZ Comercial Excelência** (2h07) e uma do **Aliança Comercial - Dilson** (2h56). Se isso se repetir, avise o time de dados.

A atualização feita à mão, em **Atualizar agora**, não conta no limite de 8. O horário programado também não é exato: ela costuma começar em até 15 minutos, mas pode atrasar até 1 hora.

### Receber aviso quando falhar

O Power BI manda e-mail de falha só para o dono do modelo. Dá para incluir outras pessoas:

1. Abra o modelo semântico e clique em **Atualizar > Agendar atualização**.
2. Na parte de notificação de falha, mantenha marcado o envio ao proprietário do modelo.
3. No campo de outros contatos, inclua o e-mail de quem confere as atualizações.
4. Clique em **Aplicar**.

O mesmo aviso chega quando a agenda é desligada ou pausada. Confira se ele não caiu no lixo eletrônico.

### Religar uma agenda desligada

1. No histórico de atualização, leia o erro e corrija a causa. As mais comuns estão em **Power BI e gateway**.
2. Volte em **Agendar atualização** e ligue a agenda de novo.
3. Clique em **Aplicar** e faça uma atualização à mão para confirmar.

Se a agenda foi pausada por falta de uso, abra antes um relatório do modelo.

### Cuidados com o gateway pessoal

- **Só funciona com alguém conectado ao Windows.** Ele não roda como serviço do Windows.
- **Só existe um por usuário.** Se a mesma conta instalar o gateway em outro computador, o novo substitui o anterior. Não instale para testar.
- **Desinstalar apaga as credenciais** das fontes de dados. Depois de reinstalar, é preciso preencher todas de novo.
- **Versão atualizada.** Se a última atualização do gateway tiver mais de um mês, a Microsoft recomenda instalar a mais nova antes de investigar um erro.
- **Só serve ao Power BI.** O Power Automate não usa esse gateway.
- **Se aparecer "Não conectado"**, abra o gateway pelo ícone ao lado do relógio, entre de novo na conta e confira a rede.

### Antes de mudar um modelo

A atualização precisa caber em 2 horas. Por isso:

1. **Traga só o que vai usar.** Retire colunas e períodos que nenhum relatório usa.
2. **Crie colunas no Power Query ou no banco**, e não em DAX. Colunas calculadas em DAX ocupam mais espaço e atrasam a atualização.
3. **Desative a carga** das consultas que só servem de apoio a outras.
4. **Mantenha a data/hora automática desligada.** Ela já está assim no BIZ Comercial Gerencial e na Aliança Comercial, que usam tabela de calendário.
5. **Não apague nem renomeie colunas** sem conferir os relatórios ligados ao modelo. A lista está em **Linktree e links curtos**.
6. **Meça antes de publicar.** Atualize no Desktop e veja quanto tempo leva.

Para tabelas muito grandes, existe a atualização incremental, que recarrega só o período recente. O **Resultado grupo - NFs** já usa.

### Fontes

- [Atualização de dados no Power BI](https://learn.microsoft.com/pt-br/power-bi/connect-data/refresh-data)
- [Configurar a atualização agendada](https://learn.microsoft.com/pt-br/power-bi/connect-data/refresh-scheduled-refresh)
- [Problemas na atualização](https://learn.microsoft.com/pt-br/power-bi/connect-data/refresh-troubleshooting-refresh-scenarios)
- [Gateway no modo pessoal](https://learn.microsoft.com/pt-br/power-bi/connect-data/service-gateway-personal-mode)
- [Problemas no gateway pessoal](https://learn.microsoft.com/pt-br/power-bi/connect-data/service-admin-troubleshooting-power-bi-personal-gateway)
- [Como reduzir o tamanho dos modelos](https://learn.microsoft.com/pt-br/power-bi/guidance/import-modeling-data-reduction)
