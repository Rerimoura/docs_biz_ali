Estes são os programas usados nas rotinas de dados, com o link oficial de cada um. Baixe sempre por estes links. Se a instalação pedir permissão de administrador, acione a TI.

### Para os relatórios

| Programa | Para que serve | Download |
| --- | --- | --- |
| Power BI Desktop | Abrir, editar e publicar os relatórios | [Site da Microsoft](https://www.microsoft.com/pt-br/download/details.aspx?id=58494) |
| psqlODBC | Ligar o Power BI ao banco PostgreSQL | [Site do PostgreSQL](https://www.postgresql.org/ftp/odbc/releases/) |
| Gateway do Power BI, modo pessoal | Atualizar os relatórios publicados. Só no computador que faz as atualizações | [Site da Microsoft](https://www.microsoft.com/pt-br/microsoft-fabric/features/power-bi/gateway), em **Baixe no modo pessoal** |
| Microsoft Excel | Abrir e corrigir os arquivos auxiliares | Pedir à TI, por causa da licença |
| Figma | Criar os planos de fundo dos relatórios e os quadros visuais. Veja a página **Figma** | [Site do Figma](https://www.figma.com/pt-br/downloads/) |

### Para os scripts

| Programa | Para que serve | Download |
| --- | --- | --- |
| Python 3.13 | Rodar os scripts das tarefas agendadas e das férias | [Site do Python](https://www.python.org/downloads/windows/), em uma versão **3.13** |
| VS Code, ou outro editor | Ler e corrigir os scripts | [Site do VS Code](https://code.visualstudio.com/download) |

Bibliotecas usadas pelos scripts: a confirmar.

### Para as máquinas virtuais

| Programa | Para que serve | Download |
| --- | --- | --- |
| VirtualBox | Rodar as máquinas Linux **lubu** e **airflow** | [Site do VirtualBox](https://www.virtualbox.org/wiki/Downloads) |
| Hyper-V | Rodar a máquina **windows10** | Já vem no Windows Pro. [Como ativar](https://learn.microsoft.com/pt-br/windows-server/virtualization/hyper-v/get-started/install-hyper-v) |

### Ordem de instalação para trabalhar com os relatórios

1. Instale o **Power BI Desktop**.
2. Instale o **psqlODBC**: entre na versão mais recente e baixe o arquivo de 64 bits (**x64**). A conexão usa o driver **PostgreSQL ANSI(x64)**.
3. Peça à TI a liberação do computador para acessar o banco e o acesso à pasta Y: > Arquivos BI.
4. Siga "Conectar ao banco do BI pelo ODBC", na página **Power BI: passo a passo**.

> Não instale o gateway em um segundo computador sem falar com o time de dados. As atualizações dependem do que já está configurado.

### Se for rodar os scripts em outro computador

1. Instale o **Python 3.13**. Na primeira tela, marque a opção que adiciona o Python ao **PATH**.
2. Instale o **VS Code** e, dentro dele, a extensão **Python**.
3. Peça ao time de dados as bibliotecas de cada script.

Usuários e senhas ficam no cofre da empresa.
