"""feed.png (simulación de la cuadrícula del perfil) y propuesta_hoja.png (lámina de presentación)."""
import asyncio
from playwright.async_api import async_playwright
from PIL import Image

B = '/home/claude/pazos/semana2/build/'
P = '/home/claude/pazos/semana2/propuesta/'
FONTS = open(B + 'base.css').read().split('*{box-sizing')[0]   # solo los @font-face
HEAD = f'<!DOCTYPE html><html lang="es"><head><meta charset="utf-8"><link rel="stylesheet" href="../../kit/test_tokens.css"><style>{FONTS}'

feed_cells = [(P + 'D_portada.png', True), (P + 'C_portada.png', True), (P + 'B_imagen_unica.png', True),
              (P + 'A_portada.png', True), ('/home/claude/pazos/semana1/c4/c4_01.png', False), ('/home/claude/pazos/semana1/c3/c3_01.png', False),
              ('/home/claude/pazos/semana1/c2/c2_01.png', False), ('/home/claude/pazos/post1_corto/pazos_excel_corto_01.png', False), (None, False)]
cells = ''.join(
    (f'<div class="c"><img src="file://{f}">' + ('<span class="new">NUEVO</span>' if n else '') + '</div>') if f else '<div class="c empty"></div>'
    for f, n in feed_cells)
FEED = HEAD + '''
*{box-sizing:border-box} body{margin:0;background:#fff;font-family:"Manrope",sans-serif}
#feed{width:1080px;background:#fff}
.bar{display:flex;align-items:center;gap:16px;padding:28px 32px}
.bar img{width:56px;height:56px} .bar b{font-weight:800;font-size:34px;color:#0f172a;letter-spacing:-.5px}
.grid{display:grid;grid-template-columns:repeat(3,1fr);gap:4px}
.c{position:relative;aspect-ratio:3/4;overflow:hidden;background:#fff}
.c img{width:100%;height:100%;object-fit:cover;object-position:center;display:block}
.c.empty{background:#eef1f5}
.new{position:absolute;top:16px;right:16px;background:var(--accent);color:var(--on-brand);font-weight:800;font-size:18px;letter-spacing:1px;padding:5px 12px;border-radius:999px;
     box-shadow:0 4px 12px rgba(0,0,0,.2);border:2px solid #fff}
</style></head><body><div id="feed"><div class="bar"><img src="../../kit/assets/pazos-isotipo.svg"><b>paz.os_mx</b></div>
<div class="grid">''' + cells + '</div></div></body></html>'

posts = [
    ('A', 'Sáb 28 nov · 9:00', 'Entretenimiento', 'Selector de perfiles', 'Carrusel', [('A_portada', 'Portada · cielo'), ('A_interior', 'Interior 2/6 · claro')]),
    ('B', 'Lun 30 nov · 8:00', 'Empatía', 'Notificaciones', 'Imagen única', [('B_imagen_unica', 'Imagen única · marino → azul')]),
    ('C', 'Mar 1 dic · 8:00', 'Educación', 'Panel de resultados', 'Carrusel', [('C_portada', 'Portada · hielo → claro'), ('C_interior', 'Interior 2/6 · claro')]),
    ('D', 'Jue 3 dic · 8:00', 'Miedo', 'Alertas', 'Carrusel', [('D_portada', 'Portada · cobalto → azul'), ('D_interior', 'Interior 2/6 · marino')]),
]
stories = [('S_a', 'S-a · Dom 29 nov', 'Entretenimiento', 'Expectativa vs. realidad'),
           ('S_b', 'S-b · Mié 2 dic', 'Entretenimiento', 'Mito o realidad'),
           ('S_c', 'S-c · Vie 4 dic', 'Educación / Producto', 'Pregúntale a Maurice')]

def card(k, dia, rama, plant, fmt, imgs):
    ims = ''.join(f'<figure><img src="file://{P}{f}.png"><figcaption>{c}</figcaption></figure>' for f, c in imgs)
    return (f'<div class="card"><div class="lab"><span class="k">{k}</span><div><b>{plant}</b><span>{dia} · {rama} · {fmt}</span></div></div>'
            f'<div class="imgs">{ims}</div></div>')

HOJA = HEAD + '''
*{box-sizing:border-box} body{margin:0;background:#e9edf3;font-family:"Manrope",sans-serif;color:var(--ink)}
#hoja{width:2520px;padding:80px;background:var(--paper)}
.h{display:flex;align-items:center;gap:22px} .h img{width:72px;height:72px}
.h b{font-weight:800;font-size:56px;letter-spacing:-1.5px} .h span{font-size:30px;color:var(--ink-3);margin-left:auto;font-weight:600}
.sub{font-family:"Instrument Serif",serif;font-style:italic;font-size:44px;color:var(--ink-2);margin:12px 0 56px}
.posts{display:grid;grid-template-columns:1fr 1fr;gap:48px}
.card{background:var(--surface);border:1px solid var(--line);border-radius:28px;padding:36px;box-shadow:0 4px 14px rgba(27,42,78,.07)}
.lab{display:flex;align-items:center;gap:20px;margin-bottom:28px}
.lab .k{width:64px;height:64px;border-radius:16px;background:var(--brand);color:var(--on-brand);font-weight:800;font-size:34px;display:flex;align-items:center;justify-content:center}
.lab b{display:block;font-weight:800;font-size:36px;letter-spacing:-.5px} .lab span{display:block;font-size:26px;color:var(--ink-3);font-weight:600;margin-top:4px}
.imgs{display:flex;gap:24px}
figure{margin:0} figure img{display:block;width:520px;border-radius:14px;box-shadow:0 10px 30px rgba(15,23,42,.14)}
figcaption{font-size:24px;font-weight:700;color:var(--ink-3);margin-top:14px;letter-spacing:.5px}
h2{font-weight:800;font-size:44px;letter-spacing:-1px;margin:72px 0 28px}
.st{display:flex;gap:48px}
.st .card{flex:1}
.st figure img{width:100%}
</style></head><body><div id="hoja">
<div class="h"><img src="../../kit/assets/pazos-isotipo.svg"><b>Propuesta visual · semana del 28 nov al 4 dic</b><span>@paz.os_mx</span></div>
<p class="sub">Una familia visual distinta por post, inspirada en pantallas reales de PazOS · paleta solo azul</p>
<div class="posts">''' + ''.join(card(*p) for p in posts) + '''</div>
<h2>Stories</h2><div class="st">''' + ''.join(
    f'<div class="card"><div class="lab"><div><b>{n}</b><span>{d} · {r}</span></div></div><figure><img src="file://{P}{f}.png"></figure></div>'
    for f, d, r, n in stories) + '</div></div></body></html>'

async def main():
    open(B + 'feed.html', 'w').write(FEED)
    open(B + 'hoja.html', 'w').write(HOJA)
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome')
        for name, sel, out, vw in [('feed', '#feed', 'feed.png', 1080), ('hoja', '#hoja', 'propuesta_hoja.png', 2520)]:
            pg = await b.new_page(viewport={'width': vw, 'height': 1200})
            await pg.goto(f'file://{B}{name}.html'); await pg.evaluate('document.fonts.ready'); await pg.wait_for_timeout(500)
            await (await pg.query_selector(sel)).screenshot(path=P + out)
            print(out, Image.open(P + out).size)
        await b.close()

asyncio.run(main())
