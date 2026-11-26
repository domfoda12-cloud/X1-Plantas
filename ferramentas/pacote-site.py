"""Monta a pasta da página das casas para subir no Netlify Drop (app.netlify.com/drop):
index.html + vitrine-img/ + vitrine-arquivos/, na área de trabalho do dono.
Uso: python3 ferramentas/pacote-site.py
Avisa (sem travar) se a página ainda tem espaço reservado, como NUMERO-DO-WHATSAPP."""
import shutil
from pathlib import Path

VENDAS = Path(__file__).resolve().parent.parent / "ebook" / "vendas"
DESTINO = Path.home() / "Desktop" / "pagina-primeirotijolo"

html = (VENDAS / "vitrine-casas.html").read_text(encoding="utf-8")
shutil.rmtree(DESTINO, ignore_errors=True)  # a pasta é só cópia: refeita do zero a cada vez
DESTINO.mkdir(parents=True)
(DESTINO / "index.html").write_text(html, encoding="utf-8")
for pasta in ("vitrine-img", "vitrine-arquivos"):
    shutil.copytree(VENDAS / pasta, DESTINO / pasta)
pendentes = [p for p in ("NUMERO-DO-WHATSAPP", "[WhatsApp do negócio]", "[LINK") if p in html]
print(f"pasta pronta: {DESTINO}")
print("ATENÇÃO, ainda na página: " + ", ".join(pendentes) if pendentes else "sem espaço reservado na página")
assert (DESTINO / "index.html").exists() and any((DESTINO / "vitrine-arquivos").iterdir())
