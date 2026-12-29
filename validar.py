"""Confere o menu.yaml: arquivos existentes, nomes repetidos e imagens. Uso: python validar.py"""
import re
import sys
from pathlib import Path

import yaml

BASE = Path(__file__).parent
cfg = yaml.safe_load((BASE / "menu.yaml").read_text(encoding="utf-8"))
erros, avisos = [], []


def slug(t):
    import unicodedata
    s = unicodedata.normalize("NFKD", t).encode("ascii", "ignore").decode()
    return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")


usados_md = set()
secoes = set()
for secao in cfg["secoes"]:
    ss = slug(secao["nome"])
    if ss in secoes:
        erros.append(f"Seção repetida: {secao['nome']}")
    secoes.add(ss)
    itens = set()
    grupos = [g["nome"] for g in secao.get("grupos", [])]
    for g in grupos:
        if g not in [i.get("grupo") for i in secao["itens"]]:
            avisos.append(f"Grupo sem páginas em {secao['nome']}: {g}")
    for item in secao["itens"]:
        if (grupos or item.get("grupo")) and item.get("grupo") not in grupos:
            erros.append(f"Item sem grupo válido em {secao['nome']}: {item['titulo']}")
        si = slug(item["titulo"])
        if si in itens:
            erros.append(f"Item repetido em {secao['nome']}: {item['titulo']}")
        itens.add(si)
        if not any(k in item for k in ("arquivo", "link", "downloads")):
            erros.append(f"Item sem conteúdo: {item['titulo']}")
        if "arquivo" in item:
            caminho = BASE / "conteudo" / item["arquivo"]
            usados_md.add(caminho.resolve())
            if not caminho.is_file():
                erros.append(f"Página não encontrada: conteudo/{item['arquivo']}")
            else:
                texto = caminho.read_text(encoding="utf-8")
                if texto.lstrip().startswith("# "):
                    avisos.append(f"{item['arquivo']}: começa com título H1; o app já mostra o título do menu")
                for m in re.finditer(r"!\[[^\]]*\]\(([^)\s]+)\)", texto):
                    if not m.group(1).startswith("http") and not (caminho.parent / m.group(1)).is_file():
                        erros.append(f"{item['arquivo']}: imagem não encontrada: {m.group(1)}")
        for d in item.get("downloads", []):
            if not (BASE / "arquivos" / d["arquivo"]).is_file():
                erros.append(f"Download não encontrado: arquivos/{d['arquivo']}")

for md in (BASE / "conteudo").rglob("*.md"):
    if md.resolve() not in usados_md:
        avisos.append(f"Página fora do menu: {md.relative_to(BASE)}")

for a in avisos:
    print("aviso:", a)
for e in erros:
    print("ERRO:", e)
print("OK" if not erros else f"{len(erros)} erro(s)")
sys.exit(1 if erros else 0)
