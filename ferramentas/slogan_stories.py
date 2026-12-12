"""Aplica o slogan nos stories da contagem (stories-contagem/AAAA-MM-DD.jpg).

O slogan entra no espaço livre entre o texto do motivo e o botão laranja.
Pula a arte se essa faixa já tiver conteúdo (slogan já aplicado).
Uso: python3 ferramentas/slogan_stories.py AAAA-MM-DD [AAAA-MM-DD ...]
"""
import base64, io, sys
from pathlib import Path
from PIL import Image
from playwright.sync_api import sync_playwright

RAIZ = Path(__file__).resolve().parent.parent
PASTA = RAIZ / "stories-contagem"
LARANJA = "#ff560a"
TOPO, BASE = 1270, 1410  # faixa livre acima do botão (que começa em y=1440)

CSS = f"""*{{margin:0;padding:0}}body{{width:1080px;height:1920px;position:relative}}
img{{position:absolute;inset:0}}
.s{{position:absolute;left:90px;top:{TOPO + 12}px;font-family:'Montserrat';font-weight:700;font-size:44px;line-height:1.22;color:#fff}}
.s span{{color:{LARANJA}}}"""


def faixa_livre(im):
    return max(im.convert("L").crop((80, TOPO, 1000, BASE)).getdata()) < 60


def main():
    with sync_playwright() as pw:
        nav = pw.chromium.launch()
        pg = nav.new_page(viewport={"width": 1080, "height": 1920})
        for d in sys.argv[1:]:
            arq = PASTA / f"{d}.jpg"
            im = Image.open(arq)
            if not faixa_livre(im):
                print(f"{d}: faixa ocupada, pulei")
                continue
            b64 = base64.b64encode(arq.read_bytes()).decode()
            pg.set_content(f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body>'
                           f'<img src="data:image/jpeg;base64,{b64}"><div class="s">Conectamos quem constrói<br>'
                           f'<span>com quem fornece.</span></div></body></html>')
            pg.wait_for_timeout(120)
            Image.open(io.BytesIO(pg.screenshot())).convert("RGB").save(arq, quality=92)
            print(f"{d}: ok")
        nav.close()


if __name__ == "__main__":
    main()
