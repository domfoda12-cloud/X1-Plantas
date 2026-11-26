"""Junta os prompts do dono, palavra por palavra e com o assunto, em pedidos/historico/PROMPTS.md.

Pedido do dono (26/11/2026): "Every prompt of mine is to be analyzed and the information stored categorically".
O PROMPTS.md tinha parado em 22/11; daí em diante os prompts só existiam dentro de cada ficha (pedidos/AAAA-MM/).

  python3 ferramentas/prompts.py juntar    acrescenta ao PROMPTS.md os prompts das fichas que ainda não estão lá
  python3 ferramentas/prompts.py testar    confere a classificação com exemplos (roda sem gravar nada)

Cada linha sai "- [assunto] texto (ficha `AAAA-MM-DD-HHMM`)", embaixo do dia da ficha. Só acrescenta, nunca apaga.
Ficha com a lista numerada "1. ... 2. ..." (conversa longa) vira uma linha por prompt.
"""
import re
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
PROMPTS = RAIZ / "pedidos" / "historico" / "PROMPTS.md"
DESDE = "2026-11-23"  # até 22/11 o PROMPTS.md já tem tudo

# A primeira regra que bate decide; a ordem importa (pagamento antes de página, porque "Pix na página" é venda).
ASSUNTOS = [
    ("contas e acessos", r"e-?mail|gmail|password|senha|\baccounts?\b|\bconta\b|its taken"),
    ("pagamento e venda", r"\bpix\b|kiwify|hotmart|pagamento|pre[cç]o|r\$ ?\d|cpf|vend[ae]|upsell|checkout|premium|free stuff|offering|free options"),
    ("instagram e anúncio", r"insta|an[uú]ncio|\bad\b|\bads\b|reels?|post|bio\b|perfil|keyword|palavra-chave|seguidor"),
    ("vídeo", r"v[ií]deo|anima[cç]|openart|minoai|clip"),
    ("página e funil", r"landing|p[aá]gina|\bpage\b|funil|funnel|whatsapp|lead|calculadora|vitrine|client|passo|mobile|celular|telefone|\btab\b"),
    ("e-book e plantas", r"e[ -]?book|pdf|planta|casa|lote|capa|guia|b[oô]nus|checklist|3d|arquitet|design|image|imagem|separated|compacted"),
    ("equipe e sistema", r"agente|agent|skill|fluxo|workflow|gitkraken|graphify|github|commit|merge|branch|token|modelo|opus|fable|haiku|j[uú]ri|planejador|redator|revisor|maestro|sistema|limite|reset|s[oó]cio|associate|artifact|artefato|artofect"),
    ("organização e memória", r"organiz|categor|prompt|guard|stor|plano|plan\b|ficha|registr|lembr|memori|agenda|calendar|secret|question|pergunt|salvar|usage|first time|visualizar|direction|keep working"),
]
OUTROS = "outros"


def assunto(texto):
    t = texto.lower()
    for nome, padrao in ASSUNTOS:
        if re.search(padrao, t):
            return nome
    return OUTROS


def prompts_da_ficha(txt):
    m = re.search(r"\*\*Prompt \(palavra por palavra\):\*\*(.*?)\n\n\*\*O que ele pediu", txt, re.S)
    if not m:
        return []
    bloco = m.group(1).strip()
    itens = re.findall(r"^\d+\. (.+)$", bloco, re.M)
    if itens:  # conversa longa: uma linha por prompt
        return [i.strip() for i in itens]
    return [re.sub(r"\s+", " ", bloco)]


def juntar():
    atual = PROMPTS.read_text(encoding="utf-8")
    novas, dias = 0, {}
    for f in sorted((RAIZ / "pedidos").glob("20*/*.md")):
        codigo = f.stem[:15]  # AAAA-MM-DD-HHMM
        if codigo[:10] < DESDE:
            continue
        for p in prompts_da_ficha(f.read_text(encoding="utf-8")):
            if f"{p} (ficha `{codigo}`)" in atual:  # por prompt, não por ficha: a ficha de uma conversa longa cresce
                continue
            dia = f"{codigo[8:10]}/{codigo[5:7]}/{codigo[:4]}"
            dias.setdefault(dia, []).append(f"- [{assunto(p)}] {p} (ficha `{codigo}`)")
            novas += 1
    if not novas:
        print("nada novo")
        return
    ultimo = (re.findall(r"^## (\S+)", atual, re.M) or [""])[-1]  # o dia que já fecha o arquivo não ganha título de novo
    partes = [("\n" if dia == ultimo else f"\n\n## {dia}\n\n") + "\n".join(linhas) for dia, linhas in dias.items()]
    PROMPTS.write_text(atual.rstrip() + "".join(partes) + "\n", encoding="utf-8")
    print(f"{novas} prompt(s) acrescentado(s) em {len(dias)} dia(s)")


def testar():
    casos = {"Use a kiwify": "pagamento e venda", "On the AD, the text saying its a ilustrative": "instagram e anúncio",
             "a page converting the Client to get in contact": "página e funil", "As plantas das casas me parecem": "e-book e plantas",
             "And finish connecting to GITkraken": "equipe e sistema", "Organize and think about all prompts": "organização e memória",
             "When were you born?": OUTROS, "Make a password for the gmail": "contas e acessos"}
    erros = [(t, assunto(t), e) for t, e in casos.items() if assunto(t) != e]
    assert not erros, erros
    assert prompts_da_ficha("**Prompt (palavra por palavra):** x\n\n1. um\n2. dois\n\n**O que ele pediu") == ["um", "dois"]
    print("ok")


if __name__ == "__main__":
    {"juntar": juntar, "testar": testar}.get(sys.argv[1] if len(sys.argv) > 1 else "", lambda: sys.exit(__doc__))()
