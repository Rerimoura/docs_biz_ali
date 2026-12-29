# Central de Documentação de Dados

App em Streamlit com menu, submenu, busca e páginas escritas em Markdown. O menu inteiro vem do arquivo `menu.yaml`.

## Rodar no computador

```bash
pip install -r requirements.txt
streamlit run app.py
```

## Estrutura

```
app.py          o app (não precisa mexer para adicionar páginas)
menu.yaml       seções (menu) e itens (submenu)
conteudo/       páginas em .md, em subpastas por seção
  imagens/      prints usados nas páginas
arquivos/       arquivos para baixar (xlsx, pdf...)
validar.py      confere o menu antes de publicar
tests/          testes de comportamento do app
```

## Adicionar uma página

1. Crie o arquivo, por exemplo `conteudo/power-bi/gateway.md`. Não comece com `# Título`: o app já mostra o título do menu. Comece direto no texto ou em `###`.
2. Inclua o item no `menu.yaml`, dentro da seção certa:

```yaml
- titulo: Gateway
  icone: 🔄
  arquivo: power-bi/gateway.md
  atualizado: "05/01/2027"
```

3. Rode `python validar.py`. Ele avisa de arquivo faltando, item repetido e imagem quebrada.

4. Atualize a lista `PUBLICADAS` (ou `GRUPOS`, se a página for de Infraestrutura) em `tests/test_app.py` e rode `python tests/test_app.py`.

Uma seção nova é um bloco novo em `secoes`, com `nome`, `icone` e `itens`.

A seção Infraestrutura tem `grupos` e abre numa página de cartões. Nela, cada item também precisa de `grupo` (o nome de um dos grupos) e `resumo` (a frase do cartão).

## Imagens, links e arquivos

- **Imagem na página:** salve em `conteudo/imagens/` (crie a pasta, se ainda não existir) e escreva `![legenda](../imagens/print.png)`, com o caminho relativo à página. Imagens da web (`https://...`) funcionam como em qualquer Markdown.
- **Botão de link:** no item, `link: https://...` e `link_texto: Abrir o manual`. Serve para apontar para um site ou um documento que não vale copiar para cá.
- **Arquivo para baixar:** coloque em `arquivos/` (crie a pasta, se ainda não existir) e liste em `downloads` no item (os campos estão no início do `menu.yaml`).

## Rascunhos

Item com `rascunho: true` não aparece no menu. Para ver os rascunhos, abra o app com `?rascunho=1` no final do endereço. Isso só esconde a página do menu: não é segurança. O que não deve ser lido por todos não entra no repositório.

## Acesso por senha

Defina `senha` nos secrets (modelo em `.streamlit/secrets.toml.example`). No Streamlit Community Cloud, é em *Settings > Secrets*. Com a senha definida, o app pede a senha antes de mostrar qualquer página. Sem a senha definida, o app abre para quem tiver o link.

## Publicar

1. Suba a pasta para um repositório **privado** no GitHub (`.streamlit/secrets.toml` já está no `.gitignore`).
2. No Streamlit Community Cloud, crie o app apontando para `app.py` e cole a `senha` em Secrets.
3. A cada ajuste no conteúdo, rode `python validar.py` e `python tests/test_app.py`. Depois faça commit e push: o app atualiza sozinho.

A versão do Streamlit em `requirements.txt` é a mesma em que os testes passaram. Ao trocá-la, rode os testes de novo.

## O que não colocar nas páginas

Senhas, chaves, endereços de servidor e dados de clientes. Esses itens ficam no cofre da empresa. Páginas de infraestrutura devem dizer onde está o acesso, e não qual é.
