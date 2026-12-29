"""Testes de comportamento do app. Uso: python tests/test_app.py

Parte 1: o conteúdo real (menu.yaml). Ao mudar o menu, atualize PUBLICADAS.
Parte 2: recursos do app (rascunho, downloads, busca, senha) num menu de teste, criado numa pasta temporária.
"""
import shutil
import sys
import tempfile
from pathlib import Path

from streamlit.testing.v1 import AppTest

sys.stdout.reconfigure(encoding="utf-8")
RAIZ = Path(__file__).resolve().parent.parent
ok = True

GRUPOS = {  # Infraestrutura: grupo -> {título: endereço}
    "🧭 Comece por aqui": {
        "Fluxos e acessos": "fluxos-e-acessos",
        "Programas necessários": "programas-necessarios",
    },
    "📊 Power BI": {
        "Power BI e gateway": "power-bi-e-gateway",
        "Power BI: limites e cuidados": "power-bi-limites-e-cuidados",
        "Power BI: passo a passo": "power-bi-passo-a-passo",
    },
    "📈 Relatórios": {
        "BIZ Comercial Gerencial": "biz-comercial-gerencial",
        "Aliança Comercial": "alianca-comercial",
        "Resultado grupo - NFs (Mongo)": "resultado-grupo-nfs-mongo",
    },
    "⚙️ Automações e arquivos": {
        "Power Automate": "power-automate",
        "Tarefas agendadas": "tarefas-agendadas",
        "Arquivos auxiliares": "arquivos-auxiliares",
    },
    "🌐 Links e apps": {
        "Linktree e links curtos": "linktree-e-links-curtos",
        "Apps Streamlit": "apps-streamlit",
        "Figma": "figma",
    },
}

PUBLICADAS = {  # seções sem grupos
    "estudos": {"Sites para estudar": "sites-para-estudar"},
    "usuarios-e-licencas": {
        "Licenças e auditoria de acessos": "licencas-e-auditoria-de-acessos",
        "Lista de usuários": "lista-de-usuarios",
    },
    "ferias-rerisson": {
        "Máquinas virtuais": "maquinas-virtuais",
        "Scripts: salvar_anexos, imprimir e rodar_tudo": "scripts-salvar-anexos-imprimir-e-rodar-tudo",
    },
}

MENU_TESTE = """
titulo: Central de teste
secoes:
  - nome: Início
    itens:
      - titulo: Bem-vinda
        arquivo: inicio.md
  - nome: Manuais
    itens:
      - titulo: Exercícios
        arquivo: exercicios.md
        downloads:
          - titulo: Planilha
            arquivo: planilha.csv
      - titulo: Fluxo que falhou
        arquivo: fluxo.md
  - nome: Rotinas
    itens:
      - titulo: Página escondida
        arquivo: escondida.md
        rascunho: true
"""


def novo(pasta=RAIZ, qp=None, secrets=None):
    at = AppTest.from_file(str(pasta / "app.py"), default_timeout=30)
    for k, v in (qp or {}).items():
        at.query_params[k] = v
    for k, v in (secrets or {}).items():
        at.secrets[k] = v
    return at.run()


def check(nome, cond, extra=""):
    global ok
    ok &= bool(cond)
    print("PASS" if cond else "FAIL", nome, extra)


def criar_app_teste(pasta):
    shutil.copy(RAIZ / "app.py", pasta / "app.py")
    (pasta / "menu.yaml").write_text(MENU_TESTE, encoding="utf-8")
    (pasta / "conteudo").mkdir()
    (pasta / "arquivos").mkdir()
    (pasta / "arquivos" / "planilha.csv").write_text("a;b\n1;2\n", encoding="utf-8")
    for nome, texto in {
        "inicio.md": "Comece aqui.",
        "exercicios.md": "Preparação da planilha e resubmit.",
        "fluxo.md": "Clique em Resubmit para reenviar.",
        "escondida.md": "Texto secretíssimo.",
    }.items():
        (pasta / "conteudo" / nome).write_text(texto, encoding="utf-8")


# ---------------------------------------------------------------- conteúdo real
at = novo()
check("carrega sem exceção", not at.exception, [e.value for e in at.exception])
check("título da home", "Bem-vinda" in [t.value for t in at.title])
menu = at.radio(key="r_secao").options
check("menu publicado", menu == ["🏠 Início", "🗺️ Infraestrutura", "📖 Estudos", "👥 Usuários e licenças", "🌴 Férias Rerisson"], menu)
for secao, paginas in PUBLICADAS.items():
    at.radio(key="r_secao").set_value(secao).run()
    opcoes = at.radio(key="r_item").options
    check(f"{secao} mostra as páginas publicadas, com ícone", [o.split(" ", 1)[-1] for o in opcoes] == list(paginas), opcoes)
    for titulo, slug in paginas.items():
        at.radio(key="r_item").set_value(slug).run()
        check(f"{titulo} abre sem aviso nem erro",
              at.title[0].value == titulo and not at.warning and not at.error and not at.exception, at.title[0].value)

for pagina in ("biz-comercial-gerencial", "alianca-comercial"):
    at = novo(qp={"s": "infraestrutura", "i": pagina})
    check(f"anexo das medidas disponível: {pagina}", len(at.get("download_button")) == 1 and not at.error)
at.radio(key="r_secao").set_value("inicio").run()
at.radio(key="r_secao").set_value("infraestrutura").run()
cartoes = [b.key for b in at.button if b.key and b.key.startswith("card_")]
check("Infraestrutura abre no painel", at.title[0].value == "🗺️ Infraestrutura" and not at.exception, at.title[0].value)
check("painel mostra os grupos", [s.value for s in at.subheader] == list(GRUPOS), [s.value for s in at.subheader])
check("painel tem um cartão por página", cartoes == [f"card_{s}" for g in GRUPOS.values() for s in g.values()], len(cartoes))
check("no painel, o menu lateral não repete as páginas", [r.key for r in at.radio] == ["r_secao"])
for grupo, paginas in GRUPOS.items():
    for n, (titulo, slug) in enumerate(paginas.items()):
        if n == 0:
            at.button(key=f"card_{slug}").click().run()
            opcoes = [o.split(" ", 1)[-1] for o in at.radio(key="r_item").options]
            check(f"{grupo}: menu lateral só com o grupo", opcoes == ["Todas as páginas", *paginas], opcoes)
        else:
            at.radio(key="r_item").set_value(slug).run()
        check(f"{titulo} abre sem aviso nem erro",
              at.title[0].value == titulo and not at.warning and not at.error and not at.exception, at.title[0].value)
    at.button(key="voltar").click().run()
    check(f"{grupo}: volta ao painel", at.title[0].value == "🗺️ Infraestrutura", at.title[0].value)
at.button(key="card_power-bi-e-gateway").click().run()
at.radio(key="r_item").set_value("todas-as-paginas").run()
check("menu lateral volta ao painel", at.title[0].value == "🗺️ Infraestrutura")
at.button(key="card_programas-necessarios").click().run()
at.button(key="prox").click().run()
check("próximo passa para o grupo seguinte",
      at.title[0].value == "Power BI e gateway" and at.radio(key="r_item").value == "power-bi-e-gateway", at.title[0].value)
at.text_input(key="busca").set_value("todas as paginas").run()
check("busca não lista o painel", not any("Todas as páginas**" in m.value for m in at.markdown))
at.text_input(key="busca").set_value("salvar_anexos").run()
check("busca acha os scripts das férias", any("rodar_tudo" in m.value for m in at.markdown))
at = novo(qp={"rascunho": "1"})
check("não há rascunho publicado", at.radio(key="r_secao").options == menu, at.radio(key="r_secao").options)
at = novo(qp={"s": "infraestrutura", "i": "tarefas-agendadas"})
check("link direto abre a página certa", at.title[0].value == "Tarefas agendadas", at.title[0].value)
at = novo(qp={"s": "nao-existe", "i": "xx"})
check("link inválido cai na home", not at.exception and at.title[0].value == "Bem-vinda")

# --------------------------------------------------------------- recursos do app
with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as tmp:
    pasta = Path(tmp)
    criar_app_teste(pasta)

    at = novo(pasta)
    check("rascunho não aparece no menu", len(at.radio(key="r_secao").options) == 2, at.radio(key="r_secao").options)
    at.text_input(key="busca").set_value("secretissimo").run()
    check("busca não acha página escondida", len(at.info) == 1)
    at = novo(pasta, qp={"s": "rotinas", "i": "pagina-escondida"})
    check("link direto de página escondida cai na home", not at.exception and at.title[0].value == "Bem-vinda")
    at = novo(pasta, qp={"rascunho": "1"})
    check("rascunho=1 mostra a seção extra", len(at.radio(key="r_secao").options) == 3)
    at.radio(key="r_secao").set_value("rotinas").run()
    check("rascunho abre com aviso", not at.exception and len(at.warning) == 1)

    at = novo(pasta)
    at.radio(key="r_secao").set_value("manuais").run()
    check("troca de seção abre a primeira página", not at.exception and at.title[0].value == "Exercícios")
    check("download renderizado", len(at.get("download_button")) == 1)
    check("endereço acompanha a página", at.query_params["s"] in ("manuais", ["manuais"])
          and at.query_params["i"] in ("exercicios", ["exercicios"]))
    at.button(key="prox").click().run()
    check("próximo avança", at.title[0].value == "Fluxo que falhou", at.title[0].value)
    at.button(key="ant").click().run()
    check("anterior volta", at.title[0].value == "Exercícios", at.title[0].value)
    at.button(key="ant").click().run()
    check("anterior passa para a seção de antes", at.title[0].value == "Bem-vinda", at.title[0].value)

    at.text_input(key="busca").set_value("preparacao").run()
    check("busca sem acento acha 'Preparação'", any("Exercícios" in m.value for m in at.markdown))
    check("título dos resultados", "Resultados da busca" in [t.value for t in at.title])
    at.text_input(key="busca").set_value("zzzxxyy").run()
    check("busca sem resultado informa", len(at.info) == 1)
    at.text_input(key="busca").set_value("resubmit").run()
    botoes = [b for b in at.button if b.key and b.key.startswith("res_")]
    check("busca lista as duas páginas", len(botoes) == 2, len(botoes))
    botoes[1].click().run()
    check("abrir resultado navega e limpa a busca",
          at.title[0].value == "Fluxo que falhou" and at.text_input(key="busca").value == "", at.title[0].value)

    at = novo(pasta, secrets={"senha": "abc123"})
    check("pede senha", len(at.text_input) == 1 and not at.exception)
    at.text_input[0].set_value("errada")
    at.button[0].click().run()
    check("senha errada bloqueia", len(at.error) == 1)
    at.text_input[0].set_value("abc123")
    at.button[0].click().run()
    check("senha certa libera", at.title[0].value == "Bem-vinda")

print("TUDO OK" if ok else "HÁ FALHAS")
sys.exit(0 if ok else 1)
