"""Junta num arquivo só (TUDO.md, na raiz do cofre) todo .md do projeto
e as memórias e skills do Claude de todas as pastas onde ele foi usado.
Põe também uma cópia na área de trabalho do dono.
Uso: python3 ferramentas/juntar-tudo.py          (TUDO.md)
     python3 ferramentas/juntar-tudo.py --html   (TUDO.html)"""
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
CLAUDE = Path.home() / ".claude"
SAIDA = RAIZ / "TUDO.md"
FORA = {".git", "node_modules", "__pycache__"}

def mds(base):
    return sorted(p for p in base.rglob("*.md") if not FORA & set(p.parts) and p != SAIDA and p.name != "CONTEXTO-TUDO.md")

partes, n = [], 0
grupos = [("Projeto x1-plantas", RAIZ, mds(RAIZ))]
for proj in sorted((CLAUDE / "projects").glob("*")):
    grupos.append((f"Memória do Claude na pasta {proj.name}", proj, mds(proj / "memory") if (proj / "memory").exists() else []))
grupos.append(("Skills do Claude (todas as pastas)", CLAUDE / "skills", mds(CLAUDE / "skills")))

indice = ["# TUDO: todo o contexto num arquivo só\n", "> Gerado por `ferramentas/juntar-tudo.py`. Não edite aqui: edite o original e rode de novo.\n"]
for titulo, base, arqs in grupos:
    indice.append(f"- **{titulo}:** {len(arqs)} arquivos")
    partes.append(f"\n\n# {titulo}\n")
    for a in arqs:
        partes.append(f"\n\n---\n## ARQUIVO: {a.relative_to(base).as_posix()}\n\n{a.read_text(encoding='utf-8', errors='replace')}")
        n += 1
SAIDA.write_text("\n".join(indice) + "".join(partes), encoding="utf-8")
print(f"{n} arquivos em {SAIDA.name} ({SAIDA.stat().st_size // 1024} KB)")
COFRE = Path.home() / "Desktop"  # o dono quer o arquivo na área de trabalho
import sys
if COFRE.exists() and "--html" not in sys.argv:
    (COFRE / SAIDA.name).write_text(SAIDA.read_text(encoding="utf-8"), encoding="utf-8")
    print("TUDO.md na área de trabalho")
elif COFRE.exists():
    import markdown  # pip install markdown
    corpo = markdown.markdown(SAIDA.read_text(encoding="utf-8"), extensions=["tables", "fenced_code"])
    (COFRE / "TUDO.html").write_text(f'<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><title>TUDO</title></head><body>{corpo}</body></html>', encoding="utf-8")
    print("TUDO.html na área de trabalho")
