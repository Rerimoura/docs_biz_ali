Os apps Streamlit são ferramentas da Biz que abrem no navegador: simuladores, consultas, conversores e análises de clientes. A porta de entrada é o [Portal de Aplicativos](https://aplicativosbiz.streamlit.app/), que leva aos principais.

### Apps do Portal

| App | Para que serve | De onde vêm os dados |
| --- | --- | --- |
| [Análise de Venda Cruzada](https://vennbiz.streamlit.app/) | Mostra quais clientes compram de mais de um grupo de produtos, com diagrama de Venn | Neon |
| [Clientes sem Compra Biz](https://clientessemcomprasigma.streamlit.app/) | Lista os clientes sem compra em um período | Neon |
| [Conversor de Pedidos](https://converter-pdf-excel-biz.streamlit.app/) | Converte pedidos de PDF para Excel | Arquivo enviado no app |
| Gerador de Rotas | Monta rotas no mapa a partir de uma planilha modelo. Abra pelo Portal, que tem o modelo | Arquivo enviado no app |
| Biz Net | Baixa o modelo de importação de pedidos e leva ao sistema Biz Net | Modelo em Excel, no Portal |
| [Consulta CNPJ](https://cnpjsmgconsulta.streamlit.app/) | Consulta situação cadastral e endereço de CNPJs de Minas Gerais | Base da Receita Federal |
| [Busca CNPJ por Endereço](https://buscacnpjmg.streamlit.app/) | Lista os CNPJs cadastrados em um endereço de Minas Gerais | Base da Receita Federal |
| [Simulador Nivea](https://simuladornivea.streamlit.app/) | Calcula os investimentos nas Top Redes | Planilhas enviadas no app |
| [Simulador Poliequipes](https://simuladorpolibras.streamlit.app/) | Calcula os investimentos a partir de orçamentos em PDF | Arquivos enviados no app |
| [Simulador Compra Agora](https://simuladorcompraagora.streamlit.app/) | Calcula os investimentos a partir de orçamentos em Excel | Planilhas enviadas no app |
| [Roteiro Biz](https://roteirobiz.streamlit.app/) | Converte o roteiro em Excel para o formato do Polibras | Planilha enviada no app |
| [Cadastro de Redes Biz](https://cadastrosredesbiz.streamlit.app/) | Preenche as fichas de cadastro de produtos das redes | Neon |

### Outros apps

Estes não estão no Portal. Abra pelo link.

| App | Para que serve |
| --- | --- |
| [Clientes sem Compra Cargill](https://clientessemcompracargill.streamlit.app/) | O mesmo do Clientes sem Compra Biz, para a Cargill |
| [Simulador de Promoções](https://sbpbizweb.streamlit.app/) e [versão para celular](https://sbpbizmobile.streamlit.app/) | Simula promoções para o varejo |
| [Relatório de Visitas](https://visitasbiz.streamlit.app/) e [versão Sigma](https://visitasbizsigma.streamlit.app/) | Registra as visitas aos clientes. Diferença entre os dois: a confirmar |
| [Venda Cruzada](https://vendacruzada.streamlit.app/) | Outra versão da Análise de Venda Cruzada. Se ainda é usada: a confirmar |
| [Análise de Oportunidades](https://analysesoportunidades.streamlit.app/) | A confirmar |

### Como os apps funcionam

- **Hospedagem:** todos rodam no Streamlit Community Cloud, na internet. Não dependem do notebook para abrir.
- **Código:** cada app tem um repositório no GitHub. Quando o código muda no repositório, o app atualiza sozinho.
- **Dados do Neon:** são uma cópia de parte do banco do BI. As tarefas **Atualizar_Postgree_Comp** e **Atualizar_Postgree_Full** atualizam essa cópia às 02:00, a partir do notebook.
- **Senhas:** ficam em **Settings > Secrets** de cada app, nunca no código.

### Se um app não abrir

| O que aparece | O que significa | O que fazer |
| --- | --- | --- |
| "This app has gone to sleep" | O app ficou sem uso e foi pausado | Clicar em **Yes, get this app back up!** e esperar alguns minutos |
| Erro de conexão com o banco | O Neon está fora do ar ou a senha mudou | Acionar o time de dados para conferir o Neon e os Secrets |
| Os dados estão antigos | A carga das 02:00 falhou | Conferir as tarefas do Neon na página **Tarefas agendadas** |
| Outra mensagem de erro | Falha no código ou no arquivo enviado | Testar com a planilha modelo. Se continuar, enviar a mensagem ao time de dados |

> Alguns apps mostram dados de clientes. Compartilhe o link só com quem precisa usar.

### Ao mudar um app

1. Mantenha o repositório **privado**.
2. Nunca envie ao GitHub o arquivo `secrets.toml`, arquivos `.env` nem planilhas com dados de clientes. Confira se eles estão no `.gitignore`.
3. Teste no computador antes de enviar a mudança.
4. Depois de enviar, abra o app e confira se ele carregou.

Se uma senha for parar no repositório, troque a senha na hora. Apagar o arquivo não basta, porque ele continua no histórico.
