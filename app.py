"""Central de documentação em Streamlit.

Tudo que aparece no menu vem do arquivo menu.yaml. O conteúdo das páginas fica em
arquivos .md dentro de conteudo/. Veja o README.md para adicionar páginas.
"""
import hmac
import re
import unicodedata
from pathlib import Path

import streamlit as st
import yaml

BASE = Path(__file__).parent
CONTEUDO = BASE / "conteudo"
ARQUIVOS = BASE / "arquivos"
PAINEL = "todas-as-paginas"  # endereço da página de cartões das seções com grupos
IMG = re.compile(r"!\[([^\]]*)\]\(([^)\s]+)\)")


# ----------------------------------------------------------------------------
# Menu
# ----------------------------------------------------------------------------
def slug(texto: str) -> str:
    sem_acento = unicodedata.normalize("NFKD", texto).encode("ascii", "ignore").decode()
    return re.sub(r"[^a-z0-9]+", "-", sem_acento.lower()).strip("-")


def carregar_menu() -> dict:
    cfg = yaml.safe_load((BASE / "menu.yaml").read_text(encoding="utf-8"))
    for secao in cfg["secoes"]:
        secao["slug"] = slug(secao["nome"])
        for item in secao["itens"]:
            item["slug"] = slug(item["titulo"])
    return cfg


CFG = carregar_menu()

st.set_page_config(
    page_title=CFG.get("titulo", "Documentação"),
    page_icon=CFG.get("icone", "📚"),
    layout="wide",
)


def mostrar_rascunhos() -> bool:
    return st.query_params.get("rascunho") == "1"


def rotulo(x: dict) -> str:
    """Ícone (se houver) e nome de uma seção, grupo ou item."""
    return f"{x.get('icone', '')} {x.get('titulo') or x.get('nome')}".strip()


def secoes_visiveis() -> list[dict]:
    """Seções com os itens visíveis. Itens com `rascunho: true` só aparecem com ?rascunho=1.

    Seção com `grupos` ganha um primeiro item, o painel: a página com um cartão para cada página.
    """
    resultado = []
    for secao in CFG["secoes"]:
        itens = [i for i in secao["itens"] if mostrar_rascunhos() or not i.get("rascunho")]
        if itens and secao.get("grupos"):
            itens.insert(0, {"titulo": "Todas as páginas", "icone": "🗂️", "slug": PAINEL, "painel": True})
        if itens:
            resultado.append({**secao, "itens": itens})
    return resultado


# ----------------------------------------------------------------------------
# Acesso por senha (opcional)
# ----------------------------------------------------------------------------
def exigir_senha() -> None:
    """Se existir `senha` nos secrets, pede a senha antes de mostrar qualquer coisa."""
    try:
        senha = st.secrets.get("senha")
    except Exception:  # sem arquivo de secrets
        senha = None
    if not senha or st.session_state.get("autenticado"):
        return
    st.title(f"{CFG.get('icone', '')} {CFG.get('titulo', '')}")
    with st.form("login"):
        digitada = st.text_input("Senha de acesso", type="password")
        entrar = st.form_submit_button("Entrar")
    if entrar:
        if hmac.compare_digest(digitada.encode(), str(senha).encode()):
            st.session_state["autenticado"] = True
            st.rerun()
        else:
            st.error("Senha incorreta.")
    st.stop()


# ----------------------------------------------------------------------------
# Navegação
# ----------------------------------------------------------------------------
def ir(secao: str, item: str) -> None:
    """Callback de navegação programática (busca, anterior, próximo)."""
    st.session_state["r_secao"] = secao
    st.session_state["r_item"] = item
    st.session_state["busca"] = ""


def limpar_busca() -> None:
    st.session_state["busca"] = ""


def inicializar_estado(secoes: list[dict]) -> None:
    slugs_secao = [s["slug"] for s in secoes]
    if "r_secao" not in st.session_state:
        st.session_state["r_secao"] = st.query_params.get("s", slugs_secao[0])
        st.session_state["r_item"] = st.query_params.get("i", "")
    if st.session_state["r_secao"] not in slugs_secao:
        st.session_state["r_secao"] = slugs_secao[0]
    atual = next(s for s in secoes if s["slug"] == st.session_state["r_secao"])
    if st.session_state.get("r_item") not in [i["slug"] for i in atual["itens"]]:
        st.session_state["r_item"] = atual["itens"][0]["slug"]


def itens_do_menu(secao: dict, atual: dict) -> list[dict]:
    """Páginas do menu lateral. Em seção com grupos: o painel e as páginas do grupo aberto."""
    if not secao.get("grupos"):
        return secao["itens"]
    return [i for i in secao["itens"] if i.get("painel") or i.get("grupo") == atual.get("grupo")]


def lista_plana(secoes: list[dict]) -> list[tuple[dict, dict]]:
    return [(s, i) for s in secoes for i in s["itens"]]


# ----------------------------------------------------------------------------
# Busca
# ----------------------------------------------------------------------------
def dobrar(texto: str) -> str:
    """Minúsculas e sem acento, preservando o tamanho do texto (para achar o trecho)."""
    return "".join(unicodedata.normalize("NFKD", c)[0].lower()[0] for c in texto)


def texto_do_item(item: dict) -> str:
    if item.get("arquivo"):
        caminho = CONTEUDO / item["arquivo"]
        if caminho.is_file():
            return caminho.read_text(encoding="utf-8")
    return ""


def buscar(secoes: list[dict], termo: str) -> list[dict]:
    alvo = dobrar(termo.strip())
    achados = []
    for secao, item in lista_plana(secoes):
        if item.get("painel"):
            continue
        corpo = texto_do_item(item)
        no_titulo = alvo in dobrar(item["titulo"])
        pos = dobrar(corpo).find(alvo)
        if not no_titulo and pos < 0:
            continue
        trecho = ""
        if pos >= 0:
            ini, fim = max(0, pos - 70), min(len(corpo), pos + len(alvo) + 110)
            trecho = re.sub(r"[#*`|>]+|\s+", " ", corpo[ini:fim]).strip()
            trecho = ("… " if ini > 0 else "") + trecho + (" …" if fim < len(corpo) else "")
        achados.append({"secao": secao, "item": item, "trecho": trecho, "peso": 0 if no_titulo else 1})
    return sorted(achados, key=lambda a: a["peso"])


# ----------------------------------------------------------------------------
# Renderização
# ----------------------------------------------------------------------------
def renderizar_markdown(texto: str, pasta: Path) -> None:
    """Markdown com suporte a imagens locais: ![legenda](imagens/arquivo.png)."""
    raiz = CONTEUDO.resolve()
    posicao = 0
    for m in IMG.finditer(texto):
        destino = m.group(2)
        if destino.startswith(("http://", "https://")):
            continue
        antes = texto[posicao : m.start()]
        if antes.strip():
            st.markdown(antes)
        caminho = (pasta / destino).resolve()
        if caminho.is_file() and raiz in caminho.parents:
            st.image(str(caminho), caption=m.group(1) or None)
        else:
            st.warning(f"Imagem não encontrada: {destino}")
        posicao = m.end()
    resto = texto[posicao:]
    if resto.strip():
        st.markdown(resto)


def mostrar_painel(secao: dict) -> None:
    """Página de entrada das seções com grupos: um cartão para cada página."""
    st.title(rotulo(secao))
    st.caption("Escolha uma página. Para procurar por palavra, use a busca do menu.")
    for grupo in secao["grupos"]:
        paginas = [i for i in secao["itens"] if i.get("grupo") == grupo["nome"]]
        if not paginas:
            continue
        st.subheader(rotulo(grupo))
        for ini in range(0, len(paginas), 3):
            for coluna, item in zip(st.columns(3), paginas[ini : ini + 3]):
                with coluna.container(border=True, height="stretch"):
                    st.button(
                        rotulo(item), key=f"card_{item['slug']}", on_click=ir,
                        args=(secao["slug"], item["slug"]), width="stretch",
                    )
                    if item.get("resumo"):
                        st.caption(item["resumo"])


def mostrar_pagina(secao: dict, item: dict, plana: list[tuple[dict, dict]]) -> None:
    trilha = [rotulo(secao), rotulo(item)]
    if secao.get("grupos"):
        st.button(f"← Todas as páginas de {secao['nome']}", key="voltar", type="tertiary", on_click=ir, args=(secao["slug"], PAINEL))
        trilha[1:1] = [rotulo(g) for g in secao["grupos"] if g["nome"] == item.get("grupo")]
    st.caption("  ›  ".join(trilha))
    st.title(item["titulo"])
    if item.get("rascunho"):
        st.warning("Rascunho: esta página ainda não está pronta e não aparece para quem não usa o modo rascunho.")
    if item.get("descricao"):
        st.write(item["descricao"])

    if item.get("arquivo"):
        caminho = CONTEUDO / item["arquivo"]
        if caminho.is_file():
            renderizar_markdown(caminho.read_text(encoding="utf-8"), caminho.parent)
        else:
            st.error(f"Arquivo da página não encontrado: conteudo/{item['arquivo']}")

    if item.get("link"):
        st.link_button(item.get("link_texto", "Abrir"), item["link"])

    if item.get("downloads"):
        st.subheader("Arquivos para baixar")
        for n, d in enumerate(item["downloads"]):
            arquivo = ARQUIVOS / d["arquivo"]
            if not arquivo.is_file():
                st.error(f"Arquivo não encontrado: arquivos/{d['arquivo']}")
                continue
            col1, col2 = st.columns([3, 2])
            col1.markdown(f"**{d.get('titulo', d['arquivo'])}**" + (f"  \n{d['descricao']}" if d.get("descricao") else ""))
            col2.download_button(
                "Baixar", arquivo.read_bytes(), file_name=arquivo.name, key=f"dl_{item['slug']}_{n}",
            )

    st.divider()
    if item.get("atualizado"):
        st.caption(f"Atualizado em {item['atualizado']}")

    idx = next(k for k, (s, i) in enumerate(plana) if s["slug"] == secao["slug"] and i["slug"] == item["slug"])
    col_ant, col_vazio, col_prox = st.columns([2, 1, 2])
    if idx > 0:
        s, i = plana[idx - 1]
        col_ant.button(f"← {i['titulo']}", on_click=ir, args=(s["slug"], i["slug"]), key="ant", use_container_width=True)
    if idx < len(plana) - 1:
        s, i = plana[idx + 1]
        col_prox.button(f"{i['titulo']} →", on_click=ir, args=(s["slug"], i["slug"]), key="prox", use_container_width=True)


def mostrar_busca(achados: list[dict], termo: str) -> None:
    st.title("Resultados da busca")
    st.caption(f"{len(achados)} página(s) com “{termo}”")
    if not achados:
        st.info("Nada encontrado. Tente uma palavra mais curta ou sem acento.")
    for n, a in enumerate(achados):
        with st.container(border=True):
            st.markdown(f"**{rotulo(a['item'])}**  \n{rotulo(a['secao'])}")
            if a["trecho"]:
                st.caption(a["trecho"])
            st.button("Abrir página", key=f"res_{n}", on_click=ir, args=(a["secao"]["slug"], a["item"]["slug"]))


# ----------------------------------------------------------------------------
# App
# ----------------------------------------------------------------------------
def main() -> None:
    exigir_senha()
    secoes = secoes_visiveis()
    inicializar_estado(secoes)

    with st.sidebar:
        st.markdown(f"## {CFG.get('icone', '')} {CFG.get('titulo', '')}")
        if CFG.get("subtitulo"):
            st.caption(CFG["subtitulo"])
        termo = st.text_input("Buscar", key="busca", placeholder="Buscar nos manuais…", label_visibility="collapsed")
        st.radio(
            "Menu",
            [s["slug"] for s in secoes],
            key="r_secao",
            on_change=limpar_busca,
            format_func=lambda sl: next(rotulo(s) for s in secoes if s["slug"] == sl),
        )
        secao = next(s for s in secoes if s["slug"] == st.session_state["r_secao"])
        item = next(i for i in secao["itens"] if i["slug"] == st.session_state["r_item"])
        if not item.get("painel"):  # no painel, os cartões já são o menu
            st.radio(
                "Páginas",
                [i["slug"] for i in itens_do_menu(secao, item)],
                key="r_item",
                on_change=limpar_busca,
                format_func=lambda sl: next(rotulo(i) for i in secao["itens"] if i["slug"] == sl),
            )
        if CFG.get("rodape"):
            st.divider()
            st.caption(CFG["rodape"])

    if termo.strip():
        mostrar_busca(buscar(secoes, termo), termo.strip())
        return

    st.query_params["s"] = secao["slug"]
    st.query_params["i"] = item["slug"]
    if item.get("painel"):
        mostrar_painel(secao)
    else:
        mostrar_pagina(secao, item, lista_plana(secoes))


main()
