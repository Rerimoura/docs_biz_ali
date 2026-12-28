Três scripts precisam ser iniciados à mão no notebook do Rerisson: **salvar_anexos**, **imprimir.bat** e **rodar_tudo.bat**. Inicie os três sempre que o notebook for ligado ou reiniciado.

| Script | O que faz | Como saber que está rodando |
| --- | --- | --- |
| salvar_anexos | Salva os relatórios de vendas que chegam por e-mail nas pastas certas, dentro de Y: > Arquivos BI > Comercial - Biz > Arquivos auxiliares > vendas_cli_mer. Eles atualizam os relatórios de pedidos, faturados e cancelados | A janela mostra "Monitorando e-mails a cada 30 segundos..." |
| imprimir.bat | Imprime os anexos dos e-mails que chegam para aprendiz@bizdistribuidora.com.br com o assunto "imprimir" | A janela mostra "Iniciando monitoramento de e-mails para impressão..." |
| rodar_tudo.bat | Monitora os e-mails de alterações e as respostas, junta os dados numa planilha única e compara com o preço do relatório de vendas | A janela fica aberta e mostra uma mensagem de execução |

### Passo a passo

1. Confira se o notebook está ligado, na rede interna e com acesso às pastas Arquivos BI e Sigma, no Y:.
2. Confira se a impressora está ligada.
3. Inicie o **salvar_anexos** e deixe a janela aberta.
4. Inicie o **imprimir.bat** e deixe a janela aberta.
5. Inicie o **rodar_tudo.bat** e deixe a janela aberta.

### Onde ficam

- **salvar_anexos** e **imprimir.bat**: no notebook, em Downloads > pyautomações.
- **rodar_tudo.bat**: em Y: > Sigma > Alterações.

### Cuidados

- Não feche as janelas dos três scripts. Fechar a janela para o script.
- Não abra os e-mails antes do salvar_anexos e do imprimir.bat. Os dois só tratam mensagens não lidas.

### Se falhar

1. Leia a mensagem na janela. O salvar_anexos e o imprimir.bat mostram o erro e tentam de novo em 30 segundos.
2. Se a janela fechou, inicie o script de novo.
3. Se um relatório de vendas não foi para a pasta certa, procure na pasta **Outros**, dentro de vendas_cli_mer.
4. Se não resolver, acione o time de dados e envie a mensagem de erro.
