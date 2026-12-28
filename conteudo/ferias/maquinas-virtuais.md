Durante as férias do Rerisson, confira se três máquinas virtuais estão rodando: as Linux **lubu** e **airflow**, no VirtualBox, e a **windows10**, no Hyper-V. Se a airflow for reiniciada, é preciso subir o Docker de novo.

### Conferir as máquinas

1. Abra o **VirtualBox** e veja se a **lubu** e a **airflow** estão em execução.
2. Abra o **Gerenciador do Hyper-V** e veja se a **windows10** está em execução. As tarefas agendadas dela não rodam se ela estiver desligada.
3. Se alguma estiver desligada, selecione a máquina e clique em **Iniciar**.
4. Se a airflow foi reiniciada, siga o passo a passo abaixo.

Confira uma vez por dia, no começo da manhã. O acesso fica no cofre da empresa.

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
