Durante as férias do Rerisson, confira se três máquinas virtuais estão rodando: as Linux **lubu** e **airflow**, no VirtualBox, e a **windows10**, no Hyper-V. Se a airflow for reiniciada, é preciso subir o Docker de novo.

### Conferir as máquinas

1. Abra o **VirtualBox** e veja se a **lubu** e a **airflow** estão em execução.
2. Abra o **Gerenciador do Hyper-V** e veja se a **windows10** está em execução. As tarefas agendadas dela não rodam se ela estiver desligada.
3. Se alguma estiver desligada, selecione a máquina e clique em **Iniciar**.
4. Se a airflow foi reiniciada, siga o passo a passo abaixo.

No VirtualBox, a máquina parada aparece como **Desligada**, como na imagem. Ligada, ela aparece como **Executando**.

![Máquinas lubu e Airflow desligadas, no VirtualBox](../imagens/virtualbox-maquinas.png)

| Máquina | O que roda | O que para se ela estiver desligada |
| --- | --- | --- |
| lubu | Painel da Colgate com link externo e envio por e-mail | O link do painel e os e-mails |
| airflow | Carga das notas fiscais (Mongo), às 06:00 | O relatório Resultado grupo - NFs fica com dados antigos |
| windows10 | Scripts em Python que extraem relatórios do sistema | Os arquivos auxiliares ficam desatualizados |

Confira uma vez por dia, no começo da manhã. O acesso fica no cofre da empresa.

> A carga das notas fiscais (Mongo) roda na **airflow**, todos os dias às 06:00. Se a máquina ou o Docker estiverem parados nesse horário, o relatório **Resultado grupo - NFs** atualiza às 07:30 com dados antigos, sem mostrar erro. Nesse caso, suba o Airflow e siga "Rodar a carga de novo no Airflow", na página **Resultado grupo - NFs (Mongo)**.

### Subir o Airflow depois de reiniciar

1. Na máquina **airflow**, abra o **QTerminal**.
2. Entre na pasta do projeto:

```bash
cd air
```

3. Suba os containers:

```bash
docker compose up -d
```

4. Confira se subiram. A coluna **STATUS** deve mostrar `Up`:

```bash
docker compose ps
```

### Se não funcionar

1. Copie a mensagem que apareceu no terminal.
2. Acione o time de dados e envie essa mensagem.
