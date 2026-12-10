"""Gera as artes de feed (1080x1350) da contagem para o lançamento.

Lê a tabela de stories-contagem/LEIA.md e cria feed-contagem/AAAA-MM-DD.jpg.
Uso: python3 ferramentas/gerar_feed.py [AAAA-MM-DD ...]  (sem datas: todas)
"""
import base64, html, io, re, sys
from pathlib import Path
from PIL import Image
from playwright.sync_api import sync_playwright

RAIZ = Path(__file__).resolve().parent.parent
SAIDA = RAIZ / "feed-contagem"
LOGO = base64.b64encode((RAIZ / "ferramentas" / "logo.png").read_bytes()).decode()


def ler_tabela():
    linhas = (RAIZ / "stories-contagem" / "LEIA.md").read_text(encoding="utf-8").splitlines()
    dias = []
    for l in linhas:
        m = re.match(r"\|\s*(\d\d)/(\d\d)\s*\|\s*(\d+)\s*\|\s*([^|]+?)\s*\|\s*(.+?)\s*\|$", l)
        if not m:
            continue
        dd, mm, n, publico, motivo = m.groups()
        ano = "2027" if mm == "01" else "2026"
        titulo, _, sub = motivo.partition(" — ")
        dias.append(dict(data=f"{ano}-{mm}-{dd}", n=int(n), publico=publico, titulo=titulo, sub=sub))
    return dias


def montar_html(d):
    deposito = d["publico"].lower().startswith("dep")
    chip = "PARA DEPÓSITOS" if deposito else "PARA QUEM CONSTRÓI"
    cta = "Seja parceiro: link da bio" if deposito else "Entre pelo link da bio"
    if d["n"] == 0:
        contador = '<div class="num hoje">HOJE</div><div class="rot">é o<br>lançamento</div>'
    else:
        palavra = "dia" if d["n"] == 1 else "dias"
        contador = f'<div class="num">{d["n"]}</div><div class="rot">{palavra} para o<br>lançamento</div>'
    e = html.escape
    return f"""<!doctype html><html><head><meta charset="utf-8"><style>
*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:1080px;height:1350px;background:#0f0f0f;color:#fff;font-family:'Inter';position:relative;overflow:hidden}}
.canto{{position:absolute;top:0;right:0}}
.logo{{position:absolute;left:78px;top:82px;width:244px}}
.olho{{position:absolute;left:86px;top:216px;font-family:'Montserrat';font-weight:700;font-size:29px;letter-spacing:5px;color:#ff560a}}
.cont{{position:absolute;left:80px;top:270px;display:flex;align-items:flex-end;gap:26px}}
.num{{font-family:'Montserrat';font-weight:900;font-size:250px;line-height:.8;color:#ff560a;letter-spacing:-8px}}
.num.hoje{{font-size:170px;letter-spacing:-4px}}
.rot{{font-family:'Montserrat';font-weight:800;font-size:54px;line-height:1.08;padding-bottom:2px}}
.barra{{position:absolute;left:86px;top:560px;width:120px;height:4px;background:#ff560a}}
.chip{{position:absolute;left:86px;top:596px;background:#fff;color:#111;border-radius:30px;padding:9px 24px;font-family:'Montserrat';font-weight:800;font-size:27px;letter-spacing:2.5px}}
.tit{{position:absolute;left:86px;top:672px;width:910px;font-family:'Montserrat';font-weight:800;font-size:76px;line-height:1.08;letter-spacing:-1px}}
.sub{{margin-top:30px;font-family:'Inter';font-weight:400;font-size:40px;line-height:1.35;color:#e6e6e6;letter-spacing:0}}
.cta{{position:absolute;left:84px;bottom:84px;background:#ff560a;color:#111;border-radius:48px;padding:24px 46px;font-family:'Montserrat';font-weight:800;font-size:38px}}
.arroba{{position:absolute;right:85px;bottom:110px;font-family:'Montserrat';font-weight:700;font-size:31px;color:#bdbdbd}}
</style></head><body>
<svg class="canto" width="230" height="230" viewBox="0 0 230 230"><polygon points="45,0 230,0 230,185" fill="#ff560a"/><line x1="0" y1="0" x2="230" y2="230" stroke="#ff560a" stroke-width="3"/></svg>
<img class="logo" src="data:image/png;base64,{LOGO}">
<div class="olho">CONTAGEM · LANÇAMENTO 11/01 EM ASSIS</div>
<div class="cont">{contador}</div>
<div class="barra"></div>
<div class="chip">{chip}</div>
<div class="tit">{e(d['titulo'])}<div class="sub">{e(d['sub'])}</div></div>
<div class="cta">{cta}</div>
<div class="arroba">@smart_prumo</div>
</body></html>"""


def main():
    pedidas = set(sys.argv[1:])
    dias = [d for d in ler_tabela() if not pedidas or d["data"] in pedidas]
    SAIDA.mkdir(exist_ok=True)
    with sync_playwright() as p:
        nav = p.chromium.launch()
        pg = nav.new_page(viewport={"width": 1080, "height": 1350})
        for d in dias:
            pg.set_content(montar_html(d))
            pg.wait_for_timeout(150)
            # título não pode invadir o botão
            fim = pg.evaluate("document.querySelector('.tit').getBoundingClientRect().bottom")
            topo_cta = pg.evaluate("document.querySelector('.cta').getBoundingClientRect().top")
            if fim > topo_cta - 40:
                print(f"AVISO {d['data']}: texto encosta no botão ({fim:.0f} > {topo_cta:.0f})")
            png = pg.screenshot()
            Image.open(io.BytesIO(png)).convert("RGB").save(SAIDA / f"{d['data']}.jpg", quality=92)
            print("ok", d["data"])
        nav.close()


if __name__ == "__main__":
    main()
