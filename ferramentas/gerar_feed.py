"""Gera as artes de feed (1080x1350) a partir de ferramentas/calendario_feed.py.

Post único: feed-contagem/AAAA-MM-DD.jpg
Carrossel:  feed-contagem/AAAA-MM-DD-01.jpg, -02.jpg...
Também escreve feed-contagem/LEIA.md (calendário, arquivos e legendas).
Uso: python3 ferramentas/gerar_feed.py [AAAA-MM-DD ...]  (sem datas: todas)
"""
import base64, html, io, re, sys
from pathlib import Path
from PIL import Image
from playwright.sync_api import sync_playwright

sys.path.insert(0, str(Path(__file__).resolve().parent))
from calendario_feed import CALENDARIO  # noqa: E402

RAIZ = Path(__file__).resolve().parent.parent
SAIDA = RAIZ / "feed-contagem"
LOGO = base64.b64encode((RAIZ / "ferramentas" / "logo.png").read_bytes()).decode()
LARANJA = "#ff560a"
SLOGAN = ('Conectamos quem constrói <span class="l">com quem fornece.</span>')

CHECK = f'<svg width="40" height="40" viewBox="0 0 40 40"><circle cx="20" cy="20" r="17" fill="none" stroke="{LARANJA}" stroke-width="3.5"/><path d="M12 20.5l5.5 5.5L28 15" fill="none" stroke="{LARANJA}" stroke-width="3.8" stroke-linecap="round" stroke-linejoin="round"/></svg>'
XIS = '<svg width="40" height="40" viewBox="0 0 40 40"><circle cx="20" cy="20" r="17" fill="none" stroke="#777" stroke-width="3.5"/><path d="M14 14l12 12M26 14L14 26" stroke="#777" stroke-width="3.8" stroke-linecap="round"/></svg>'

CSS = f"""
*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:1080px;height:1350px;background:#0f0f0f;color:#fff;font-family:'Inter';position:relative;overflow:hidden}}
.canto{{position:absolute;top:0;right:0}}
.logo{{position:absolute;left:78px;top:82px;width:244px}}
.corpo{{position:absolute;left:86px;right:86px;top:216px}}
.olho{{font-family:'Montserrat';font-weight:700;font-size:29px;letter-spacing:5px;color:{LARANJA};margin-bottom:26px}}
h1{{font-family:'Montserrat';font-weight:800;font-size:92px;line-height:1.06;letter-spacing:-1.5px}}
h1.m{{font-size:80px}}
h2{{font-family:'Montserrat';font-weight:800;font-size:66px;line-height:1.1;letter-spacing:-1px;margin-bottom:44px}}
.l{{color:{LARANJA}}}
.txt{{font-size:40px;line-height:1.38;color:#e6e6e6;margin-top:30px}}
.itens{{margin-top:56px;display:flex;flex-direction:column;gap:26px}}
.it{{display:flex;align-items:center;gap:22px;font-weight:600;font-size:37px}}
.it svg{{flex:none}}
.lista{{display:flex;flex-direction:column;gap:40px}}
.li{{display:flex;gap:26px;align-items:flex-start}}
.li svg{{flex:none;margin-top:6px}}
.li b{{display:block;font-family:'Montserrat';font-weight:800;font-size:44px;line-height:1.15}}
.li span{{display:block;font-size:35px;line-height:1.35;color:#d0d0d0;margin-top:8px}}
.pnum{{font-family:'Montserrat';font-weight:900;font-size:300px;line-height:.8;color:{LARANJA};letter-spacing:-10px;margin:20px 0 50px -8px}}
.pnum small{{font-size:40px;letter-spacing:4px;color:#888;font-weight:700;margin-left:22px;vertical-align:top}}
.col{{border-radius:28px;padding:34px 36px;margin-bottom:28px}}
.col.a{{background:#1b1b1b}}
.col.b{{border:3px solid {LARANJA};background:#1a120d}}
.col .cab{{font-family:'Montserrat';font-weight:800;font-size:28px;letter-spacing:3px;margin-bottom:24px}}
.col.a .cab{{color:#999}} .col.b .cab{{color:{LARANJA}}}
.col .it{{font-size:34px;margin-bottom:18px}} .col.a .it{{color:#aaa;font-weight:500}}
.faq{{margin-bottom:56px}}
.faq b{{display:block;font-family:'Montserrat';font-weight:800;font-size:50px;line-height:1.15;color:{LARANJA}}}
.faq span{{display:block;font-size:39px;line-height:1.4;color:#e6e6e6;margin-top:16px}}
.cont{{display:flex;align-items:flex-end;gap:26px;margin-top:8px}}
.num{{font-family:'Montserrat';font-weight:900;font-size:250px;line-height:.8;color:{LARANJA};letter-spacing:-8px}}
.num.hoje{{font-size:170px;letter-spacing:-4px}}
.rot{{font-family:'Montserrat';font-weight:800;font-size:54px;line-height:1.08}}
.barra{{width:120px;height:4px;background:{LARANJA};margin:66px 0 40px}}
.cta{{position:absolute;left:84px;bottom:112px;background:{LARANJA};color:#111;border-radius:48px;padding:24px 46px;font-family:'Montserrat';font-weight:800;font-size:38px}}
.arraste{{position:absolute;left:86px;bottom:132px;font-family:'Montserrat';font-weight:700;font-size:32px;color:#fff}}
.arraste i{{color:{LARANJA};font-style:normal}}
.pag{{position:absolute;right:86px;top:112px;font-family:'Montserrat';font-weight:700;font-size:28px;color:#888}}
.slogan{{position:absolute;left:86px;right:86px;bottom:44px;padding-top:22px;border-top:2px solid #262626;font-family:'Montserrat';font-weight:700;font-size:30px;color:#d6d6d6}}
.arroba{{position:absolute;right:85px;bottom:138px;font-family:'Montserrat';font-weight:700;font-size:31px;color:#bdbdbd}}
"""


def realce(t):
    return re.sub(r"\*(.+?)\*", r'<span class="l">\1</span>', html.escape(t))


def miolo(s):
    t = s["tipo"]
    e = html.escape
    if t == "capa":
        h1c = "m" if len(s["titulo"]) > 30 else ""
        out = f'<div class="olho">{e(s["olho"])}</div><h1 class="{h1c}">{realce(s["titulo"])}</h1>'
        if s.get("texto"):
            out += f'<div class="txt">{e(s["texto"])}</div>'
        if s.get("itens"):
            out += '<div class="itens">' + "".join(f'<div class="it">{CHECK}{e(i)}</div>' for i in s["itens"]) + "</div>"
        return out
    if t == "passo":
        return (f'<div class="olho">PASSO {s["n"]} DE 3</div><div class="pnum">{s["n"]}</div>'
                f'<h2>{e(s["titulo"])}</h2><div class="txt" style="margin-top:-14px">{e(s["texto"])}</div>')
    if t == "comparar":
        a = "".join(f'<div class="it">{XIS}{e(i)}</div>' for i in s["antes"])
        b = "".join(f'<div class="it">{CHECK}{e(i)}</div>' for i in s["agora"])
        return (f'<h2>{e(s["titulo"])}</h2><div class="col a"><div class="cab">JEITO ANTIGO</div>{a}</div>'
                f'<div class="col b"><div class="cab">COM O SMART PRUMO</div>{b}</div>')
    if t == "lista":
        its = "".join(f'<div class="li">{CHECK}<div><b>{e(a)}</b><span>{e(b)}</span></div></div>' for a, b in s["itens"])
        return f'<h2>{e(s["titulo"])}</h2><div class="lista">{its}</div>'
    if t == "faq":
        return '<div style="margin-top:20px"></div>' + "".join(
            f'<div class="faq"><b>{e(p)}</b><span>{e(r)}</span></div>' for p, r in s["pares"])
    if t == "marco":
        if s["n"] == 0:
            c = '<div class="num hoje">HOJE</div><div class="rot">é o<br>lançamento</div>'
        else:
            c = f'<div class="num">{s["n"]}</div><div class="rot">{"dia" if s["n"] == 1 else "dias"} para o<br>lançamento</div>'
        return (f'<div class="olho">CONTAGEM · LANÇAMENTO 11/01 EM ASSIS</div><div class="cont">{c}</div>'
                f'<div class="barra"></div><h1 class="m">{realce(s["titulo"])}</h1><div class="txt">{e(s["texto"])}</div>')
    raise ValueError(t)


def montar_html(s, i, total):
    rodape = ""
    if s.get("cta"):
        rodape = f'<div class="cta">{html.escape(s["cta"])}</div>'
    elif total > 1 and i < total:
        rodape = '<div class="arraste">Arraste para o lado <i>→</i></div>'
    pag = f'<div class="pag">{i}/{total}</div>' if total > 1 else ""
    canto = "" if total > 1 else (f'<svg class="canto" width="230" height="230" viewBox="0 0 230 230"><polygon points="45,0 230,0 230,185" fill="{LARANJA}"/>'
                                  f'<line x1="0" y1="0" x2="230" y2="230" stroke="{LARANJA}" stroke-width="3"/></svg>')
    if total > 1 and i == 1:
        canto = (f'<svg class="canto" width="230" height="230" viewBox="0 0 230 230"><polygon points="45,0 230,0 230,185" fill="{LARANJA}"/>'
                 f'<line x1="0" y1="0" x2="230" y2="230" stroke="{LARANJA}" stroke-width="3"/></svg>')
        pag = ""
    return (f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body>{canto}'
            f'<img class="logo" src="data:image/png;base64,{LOGO}">{pag}<div class="corpo">{miolo(s)}</div>'
            f'{rodape}<div class="arroba">@smart_prumo</div><div class="slogan">{SLOGAN}</div></body></html>')


def arquivos(post):
    n = len(post["slides"])
    return [f'{post["data"]}.jpg'] if n == 1 else [f'{post["data"]}-{i:02d}.jpg' for i in range(1, n + 1)]


def escrever_leia():
    linhas = ["# Feed até o lançamento (11/01/2027)", "",
              "Feed com foco em benefícios, sem número da contagem (vale também depois do lançamento).",
              "A contagem diária fica nos stories; no feed só os marcos (30 dias, 7 dias, véspera e dia do lançamento).",
              "Gerado por `ferramentas/gerar_feed.py` a partir de `ferramentas/calendario_feed.py`.", "",
              "| Data | Público | Tema | Formato | Arquivos |", "| --- | --- | --- | --- | --- |"]
    for p in CALENDARIO:
        fs = arquivos(p)
        fmt = "Post único" if len(fs) == 1 else f"Carrossel ({len(fs)})"
        d = p["data"]
        linhas.append(f'| {d[8:]}/{d[5:7]} | {p["publico"]} | {p["tema"]} | {fmt} | {", ".join(fs)} |')
    linhas += ["", "## Legendas", ""]
    for p in CALENDARIO:
        d = p["data"]
        linhas += [f'### {d} — {p["tema"]}', "", "```", p["legenda"].strip(), "```", ""]
    (SAIDA / "LEIA.md").write_text("\n".join(linhas), encoding="utf-8")


def main():
    pedidas = set(sys.argv[1:])
    SAIDA.mkdir(exist_ok=True)
    with sync_playwright() as pw:
        nav = pw.chromium.launch()
        pg = nav.new_page(viewport={"width": 1080, "height": 1350})
        for post in CALENDARIO:
            if pedidas and post["data"] not in pedidas:
                continue
            total = len(post["slides"])
            for i, (s, nome) in enumerate(zip(post["slides"], arquivos(post)), 1):
                pg.set_content(montar_html(s, i, total))
                pg.wait_for_timeout(120)
                fim = pg.evaluate("document.querySelector('.corpo').getBoundingClientRect().bottom")
                if fim > 1350 - 220:
                    print(f"AVISO {nome}: conteúdo desce até {fim:.0f}px")
                Image.open(io.BytesIO(pg.screenshot())).convert("RGB").save(SAIDA / nome, quality=92)
        nav.close()
    escrever_leia()


if __name__ == "__main__":
    main()
