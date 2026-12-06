"""Renderiza la semana 4 con Playwright, exporta JPG (calidad 90) y corre los chequeos obligatorios.

Chequeos por pieza:
  1. Texto renderizado (innerText de cada .t, en orden) == expected4.json, y cada texto existe tal cual en el guion.
  2. Tamaño exacto del JPG (1080×1350 posts, 1080×1920 stories).
  3. Márgenes seguros: todo texto (incluidos cabecera y pie) y toda tarjeta/mockup dentro de 120px (stories 250 arriba/abajo, 90 a los lados).
  4. Hueco del sticker (stories): alto ≥ 300px, sin texto ni tarjetas encima.
  5. Letra ≥ 30px fuera de mockups (≥ 22px dentro de .mock).
  6. Contraste ≥ 4.5:1 (≥ 3:1 en 32px o más) contra el píxel más claro y el más oscuro del fondo detrás de cada línea
     (el fondo se mide en una segunda captura con el texto transparente).
  7. Fuentes: Manrope 500/700/800 e Instrument Serif itálica cargadas (document.fonts.check + FontFace 'loaded')
     y usadas de verdad por el motor (CSS.getPlatformFontsForNode).
  8. Nada encimado: ningún texto se cruza con otro texto ni con decoración (destellos, puntos, cursores); ningún texto desborda su caja.
  9. Sin rayas largas (—) ni emojis en el texto renderizado.
"""
import asyncio, json, re, sys, os
from collections import defaultdict
from playwright.async_api import async_playwright
from PIL import Image

B = "/home/claude/pazos/semana4/build/"
PNG = B + "_png/"
FINAL = "/home/claude/pazos/semana4/final/"
os.makedirs(PNG, exist_ok=True); os.makedirs(FINAL, exist_ok=True)
GUION = open('/home/claude/pazos/semana4/guion_semana4.md').read().replace('\n', ' ')

NAMES = {'sab12': [f'sab12_diccionario_{i:02d}' for i in range(1, 7)],
         'lun14': ['lun14_quincena_01'],
         'mar15': [f'mar15_corte_{i:02d}' for i in range(1, 7)],
         'jue17': [f'jue17_sololosabe_{i:02d}' for i in range(1, 7)],
         'stories': ['dom13_story_frases', 'mie16_story_quiz', 'vie18_story_permisos']}
STORY = {'stories'}

COLLECT = r"""
([mt, mr, mb, ml]) => [...document.querySelectorAll('section')].map((s, si) => {
  const r = s.getBoundingClientRect();
  const rel = q => ({x0: q.left - r.left, y0: q.top - r.top, x1: q.right - r.left, y1: q.bottom - r.top});
  // nodos de texto visibles (incluye cabecera y pie)
  const runs = [];
  const tw = document.createTreeWalker(s, NodeFilter.SHOW_TEXT);
  let n, id = 0;
  while ((n = tw.nextNode())) {
    if (!n.textContent.trim()) continue;
    const el = n.parentElement; if (el.closest('svg')) continue;
    const cs = getComputedStyle(el);
    const rg = document.createRange(); rg.selectNodeContents(n);
    const rects = [...rg.getClientRects()].filter(q => q.width > 1 && q.height > 1).map(rel);
    const owner = el.closest('.t') || el;
    runs.push({id: id++, txt: n.textContent.trim().slice(0, 40), color: cs.color, fill: cs.webkitTextFillColor, fs: parseFloat(cs.fontSize),
               family: cs.fontFamily, mock: !!el.closest('.mock'), rects, owner: owner.className + '|' + [...s.querySelectorAll('*')].indexOf(owner)});
  }
  // cajas: tarjetas, mockups, botones
  const boxes = [...s.querySelectorAll('.box, .mock, .cta4, .ctrl')].map(e => ({name: e.className.toString().slice(0, 24), ...rel(e.getBoundingClientRect())}));
  // decoración que no debe tapar texto (los anillos ocupan toda la pieza y van detrás: se excluyen)
  const deco = [...s.querySelectorAll('.deco, .float')].map(e => ({name: e.className.baseVal ?? e.className, ...rel(e.getBoundingClientRect())}))
      .filter(d => (d.x1 - d.x0) < 900);
  const hole = s.querySelector('.hole'); const hb = hole ? rel(hole.getBoundingClientRect()) : null;
  const over = [...s.querySelectorAll('.t')].filter(e => e.tagName !== 'SPAN' && e.scrollWidth > e.clientWidth + 2).map(e => e.className);
  const texts = [...s.querySelectorAll('.t')].map(e => e.innerText.replace(/\s+/g, ' ').trim());
  const furniture = {logo: !!s.querySelector('.top .logo'), num: (s.querySelector('.top .num') || {}).textContent || null,
                     handle: !!s.querySelector('.foot') && s.querySelector('.foot').textContent.includes('@paz.os_mx'),
                     swipe: !!s.querySelector('.foot .swipe')};
  return {si, w: r.width, h: r.height, runs, boxes, deco, hole: hb, over, texts, furniture};
})
"""

HIDE_TEXT = "* { color: transparent !important; -webkit-text-fill-color: transparent !important; text-shadow: none !important; caret-color: transparent !important }"


def lum(rgb):
    f = lambda v: (v / 255) / 12.92 if v / 255 <= .03928 else ((v / 255 + .055) / 1.055) ** 2.4
    return .2126 * f(rgb[0]) + .7152 * f(rgb[1]) + .0722 * f(rgb[2])


def ratio(la, lb):
    a, b = max(la, lb), min(la, lb); return (a + .05) / (b + .05)


def inter(a, b, pad=0):
    return a['x0'] < b['x1'] - pad and b['x0'] < a['x1'] - pad and a['y0'] < b['y1'] - pad and b['y0'] < a['y1'] - pad


def rgb_of(c):
    v = [float(x) for x in re.findall(r'[\d.]+', c)]
    return tuple(int(x) for x in v[:3]), (v[3] if len(v) > 3 else 1.0)


EMOJI = re.compile('[\U0001F300-\U0001FAFF☀-➿\U0001F000-\U0001F2FF]')


async def run(keys):
    exp_all = json.load(open(B + 'expected4.json'))
    total_fail = 0
    async with async_playwright() as p:
        br = await p.chromium.launch(executable_path="/usr/bin/google-chrome")
        for key in keys:
            W, H = (1080, 1920) if key in STORY else (1080, 1350)
            mt, mr, mb, ml = (250, 90, 250, 90) if key in STORY else (120, 120, 120, 120)
            pg = await br.new_page(viewport={"width": W, "height": H}, device_scale_factor=1)
            await pg.goto(f"file://{B}{key}.html")
            await pg.evaluate("document.fonts.ready"); await pg.wait_for_timeout(400)
            fails = []
            # ---- 7. fuentes
            fchk = await pg.evaluate("""() => ({
                m500: document.fonts.check('500 40px Manrope'), m700: document.fonts.check('700 40px Manrope'),
                m800: document.fonts.check('800 40px Manrope'), serif: document.fonts.check('italic 400 40px "Instrument Serif"'),
                loaded: [...document.fonts].filter(f => f.status === 'loaded').map(f => f.family.replace(/"/g,'') + ' ' + f.weight + ' ' + f.style)})""")
            need = ['Manrope 500 normal', 'Manrope 700 normal', 'Manrope 800 normal', 'Instrument Serif 400 italic']
            if not all(fchk[k] for k in ('m500', 'm700', 'm800', 'serif')) or any(x not in fchk['loaded'] for x in need):
                fails.append(f"fuentes: {fchk}")
            cdp = await pg.context.new_cdp_session(pg)
            await cdp.send("DOM.enable"); await cdp.send("CSS.enable")
            d = await cdp.send("DOM.getDocument", {"depth": -1})
            used = set()
            for sel in ['.h1', '.h2', '.serif', '.body', '.def', '.pos', '.w', '.cta4', '.num', '.logo span', '.foot span', '.t']:
                q = await cdp.send("DOM.querySelectorAll", {"nodeId": d["root"]["nodeId"], "selector": sel})
                for nid in q["nodeIds"][:6]:
                    f = await cdp.send("CSS.getPlatformFontsForNode", {"nodeId": nid})
                    used |= {x["familyName"] for x in f["fonts"]}
            # los woff2 de fontsource reportan nombres internos como "Manrope ExtraLight ExtraBold": cuenta el prefijo de familia
            fam = {('Manrope' if u.startswith('Manrope') else 'Instrument Serif' if u.startswith('Instrument Serif') else u) for u in used}
            has_serif = await pg.evaluate("!!document.querySelector('.serif, .pos')")
            if fam - {'Manrope', 'Instrument Serif'} or 'Manrope' not in fam or (has_serif and 'Instrument Serif' not in fam):
                fails.append(f"fuentes usadas por el motor: {sorted(used)}")
            # ---- capturas
            secs = await pg.query_selector_all("section")
            names = NAMES[key]
            if len(secs) != len(names): fails.append(f"número de piezas {len(secs)} != {len(names)}")
            pngs = []
            for i, s in enumerate(secs):
                fn = PNG + names[i] + ".png"; await s.screenshot(path=fn); pngs.append(fn)
            info = await pg.evaluate(COLLECT, [mt, mr, mb, ml])
            # captura del fondo sin texto (para el contraste)
            await pg.add_style_tag(content=HIDE_TEXT); await pg.wait_for_timeout(150)
            bgs = []
            for i, s in enumerate(await pg.query_selector_all("section")):
                fn = PNG + names[i] + "_bg.png"; await s.screenshot(path=fn); bgs.append(fn)
            # ---- JPG final
            for fn, nm in zip(pngs, names):
                Image.open(fn).convert('RGB').save(FINAL + nm + '.jpg', 'JPEG', quality=90, optimize=True)
            # ---- 1. texto
            exp = exp_all[key]
            got = [x for sec_ in info for x in sec_['texts']]
            norm = lambda x: re.sub(r'\s+', ' ', x).strip()
            if [norm(a) for a in got] != [norm(e) for e in exp]:
                fails.append(f"texto distinto: {[(a, e) for a, e in zip(got, exp) if norm(a) != norm(e)][:5]} n={len(got)}/{len(exp)}")
            fuera = [x for x in got if x not in GUION]
            if fuera: fails.append(f"texto que no está tal cual en el guion: {fuera}")
            for x in got:
                if '—' in x: fails.append(f"raya larga: {x}")
                if EMOJI.search(x): fails.append(f"emoji: {x}")
            worst = []
            for sec_ in info:
                nm = names[sec_['si']]
                pre = f"{nm}:"
                # ---- 2. tamaño
                jw, jh = Image.open(FINAL + nm + '.jpg').size
                if (jw, jh) != (W, H): fails.append(f"{pre} tamaño {jw}×{jh}")
                # cabecera / pie
                fu = sec_['furniture']
                if not fu['logo'] or not fu['handle'] and key not in STORY: fails.append(f"{pre} falta logo o @paz.os_mx {fu}")
                # ---- 3. márgenes
                for rn in sec_['runs']:
                    for q in rn['rects']:
                        if q['x0'] < ml - .5 or q['y0'] < mt - .5 or q['x1'] > W - mr + .5 or q['y1'] > H - mb + .5:
                            fails.append(f"{pre} margen texto «{rn['txt']}» {[int(v) for v in q.values()]}")
                for bx in sec_['boxes']:
                    if bx['x0'] < ml - .5 or bx['y0'] < mt - .5 or bx['x1'] > W - mr + .5 or bx['y1'] > H - mb + .5:
                        fails.append(f"{pre} margen caja {bx['name']} {[int(bx[k]) for k in ('x0','y0','x1','y1')]}")
                # ---- 4. hueco del sticker
                if key in STORY:
                    hb = sec_['hole']
                    if not hb: fails.append(f"{pre} sin hueco para sticker")
                    else:
                        if hb['y1'] - hb['y0'] < 300: fails.append(f"{pre} hueco de {hb['y1'] - hb['y0']:.0f}px < 300")
                        if hb['y1'] > H - mb + .5: fails.append(f"{pre} hueco fuera del margen inferior")
                        for rn in sec_['runs']:
                            if any(inter(q, hb) for q in rn['rects']): fails.append(f"{pre} texto sobre el hueco «{rn['txt']}»")
                        for bx in sec_['boxes']:
                            if inter(bx, hb): fails.append(f"{pre} caja sobre el hueco {bx['name']}")
                # ---- 5. tamaño de letra
                for rn in sec_['runs']:
                    mn = 22 if rn['mock'] else 30
                    if rn['fs'] < mn - .01: fails.append(f"{pre} letra {rn['fs']}px < {mn} «{rn['txt']}»")
                # ---- 8. encimados
                runs = sec_['runs']
                for i in range(len(runs)):
                    for j in range(i + 1, len(runs)):
                        if runs[i]['owner'] == runs[j]['owner']: continue
                        for a in runs[i]['rects']:
                            for b_ in runs[j]['rects']:
                                # se recorta el alto de la línea al cuerpo de la letra para no contar el interlineado
                                ai = dict(a, y0=a['y0'] + .2 * (a['y1'] - a['y0']), y1=a['y1'] - .2 * (a['y1'] - a['y0']))
                                bi = dict(b_, y0=b_['y0'] + .2 * (b_['y1'] - b_['y0']), y1=b_['y1'] - .2 * (b_['y1'] - b_['y0']))
                                if inter(ai, bi, 1): fails.append(f"{pre} texto encimado «{runs[i]['txt']}» / «{runs[j]['txt']}»")
                for rn in runs:
                    for dc in sec_['deco']:
                        if any(inter(q, dc, 2) for q in rn['rects']): fails.append(f"{pre} decoración {dc['name']} sobre «{rn['txt']}»")
                for o in sec_['over']: fails.append(f"{pre} texto desborda su caja: {o}")
                # ---- 6. contraste (fondo sin texto; píxel más claro y más oscuro detrás de cada línea)
                im = Image.open(bgs[sec_['si']]).convert('RGB'); px = im.load()
                for rn in runs:
                    (tc, alpha) = rgb_of(rn['color'])
                    if alpha < 1: fails.append(f"{pre} color de texto con transparencia «{rn['txt']}»"); continue
                    lt = lum(tc); lums = []
                    for q in rn['rects']:
                        h_ = q['y1'] - q['y0']
                        y0, y1 = int(q['y0'] + .18 * h_), int(q['y1'] - .22 * h_)
                        x0, x1 = int(q['x0']) + 3, int(q['x1']) - 3
                        for y in range(max(0, y0), min(H, y1), 2):
                            for x in range(max(0, x0), min(W, x1), 2):
                                lums.append(lum(px[x, y]))
                    if not lums: continue
                    lums.sort(); k = max(0, int(len(lums) * .005))
                    lo, hi = lums[k], lums[-1 - k]
                    v = min(ratio(lt, lo), ratio(lt, hi))
                    req = 3.0 if rn['fs'] >= 32 else 4.5
                    worst.append((round(v, 2), nm, rn['txt'][:24], int(rn['fs'])))
                    if v < req: fails.append(f"{pre} contraste {v:.2f} < {req} «{rn['txt']}» {rn['fs']:.0f}px")
            worst.sort()
            fails = list(dict.fromkeys(fails))
            total_fail += len(fails)
            print(f"== {key}: {len(names)} piezas · textos {len(got)}/{len(exp)} · fuentes {sorted(used)}")
            print("   contraste más bajo:", worst[:4])
            print("   FALLAS:" if fails else "   OK: sin fallas", *(["\n     - " + f for f in fails] if fails else []))
            await pg.close()
        await br.close()
    print("\nTOTAL DE FALLAS:", total_fail)
    return total_fail


ROWS = [('Sáb 12 dic', '9:00', 'Carrusel 6 · Diccionario', 'Entretenimiento · TOFU', NAMES['sab12']),
        ('Dom 13 dic', '12:00', 'Story · Frases (encuesta)', 'Entretenimiento · TOFU', ['dom13_story_frases']),
        ('Lun 14 dic', '8:00', 'Imagen única · Pagos de la quincena', 'Empatía · TOFU', NAMES['lun14']),
        ('Mar 15 dic', '8:00', 'Carrusel 6 · Pasos (corte de caja)', 'Educación · MOFU', NAMES['mar15']),
        ('Mié 16 dic', '13:00', 'Story · Quiz', 'Educación · MOFU', ['mie16_story_quiz']),
        ('Jue 17 dic', '8:00', 'Carrusel 6 · Solo lo sabe', 'Miedo · TOFU', NAMES['jue17']),
        ('Vie 18 dic', '13:00', 'Story · Personal y permisos (link)', 'Miedo · BOFU', ['vie18_story_permisos'])]


async def revision():
    fonts = open('/home/claude/pazos/semana2/build/base.css').read().split('*{box-sizing')[0].replace('url(fonts/', 'url(../../semana2/build/fonts/')
    rows = ''
    for dia, hora, pieza, rama, files in ROWS:
        story = 'story' in files[0]
        ims = ''.join(f'<figure><img class="{"st" if story else "po"}" src="../final/{f}.jpg"><figcaption>{f}.jpg</figcaption></figure>' for f in files)
        rows += (f'<div class="row"><div class="lab"><b>{dia}</b><span class="h">{hora}</span><span class="p">{pieza}</span><span class="r">{rama}</span></div>'
                 f'<div class="ims">{ims}</div></div>')
    html = f"""<!DOCTYPE html><html lang="es"><head><meta charset="utf-8"><style>{fonts}
*{{box-sizing:border-box}} body{{margin:0;background:#F8FAFC;font-family:Manrope,sans-serif;color:#0F172A}}
#sheet{{width:2400px;padding:72px 80px 56px}}
.hd{{display:flex;align-items:center;gap:22px;margin-bottom:10px}} .hd img{{width:68px;height:68px}}
.hd b{{font-weight:800;font-size:54px;letter-spacing:-1.5px}} .hd span{{margin-left:auto;font-size:30px;font-weight:600;color:#475569}}
.sub{{font-family:"Instrument Serif",serif;font-style:italic;font-size:42px;color:#334155;margin:0 0 40px}}
.row{{display:flex;gap:40px;align-items:flex-start;background:#fff;border:1px solid #E2E8F0;border-radius:28px;padding:30px 34px;margin-bottom:28px;
      box-shadow:0 4px 14px rgba(11,27,58,.06)}}
.lab{{flex:none;width:330px;display:flex;flex-direction:column;gap:8px;padding-top:6px}}
.lab b{{font-weight:800;font-size:42px;letter-spacing:-1px}} .lab .h{{font-size:32px;font-weight:700;color:#0A66FF}}
.lab .p{{font-size:30px;font-weight:700;line-height:1.25}} .lab .r{{font-size:26px;font-weight:600;color:#475569}}
.ims{{display:flex;gap:20px;flex-wrap:wrap}}
figure{{margin:0}} figure img{{display:block;border-radius:12px;box-shadow:0 8px 22px rgba(11,27,58,.16)}}
img.po{{width:276px;height:345px}} img.st{{width:216px;height:384px}}
figcaption{{font-size:20px;font-weight:600;color:#475569;margin-top:10px}}
</style></head><body><div id="sheet">
<div class="hd"><img src="../../kit/assets/pazos-isotipo.svg"><b>PazOS · Semana 4 · 12 al 18 de diciembre 2026</b><span>@paz.os_mx</span></div>
<p class="sub">Revisión de piezas finales, una fila por post en orden de fecha</p>{rows}</div></body></html>"""
    open(B + 'revision.html', 'w').write(html)
    async with async_playwright() as p:
        br = await p.chromium.launch(executable_path="/usr/bin/google-chrome")
        pg = await br.new_page(viewport={"width": 2400, "height": 1200})
        await pg.goto(f"file://{B}revision.html"); await pg.evaluate("document.fonts.ready"); await pg.wait_for_timeout(500)
        await (await pg.query_selector('#sheet')).screenshot(path=FINAL + 'revision.png')
        await br.close()
    print("revision.png:", Image.open(FINAL + 'revision.png').size)


if __name__ == '__main__':
    keys = sys.argv[1:] or list(NAMES)
    n = asyncio.run(run(keys))
    if keys == list(NAMES):
        asyncio.run(revision())
