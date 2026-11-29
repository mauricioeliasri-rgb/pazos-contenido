import asyncio, json, re, sys
from playwright.async_api import async_playwright
from PIL import Image

B = "/home/claude/pazos/semana3/build/"
P = "/home/claude/pazos/semana3/final/_png/"
NAMES = {'sab05': ['sab05_bingo_01'],
         'lun07': [f'lun07_agenda_{i:02d}' for i in range(1, 7)],
         'mar08': [f'mar08_comparativa_{i:02d}' for i in range(1, 7)],
         'jue10': [f'jue10_enero_{i:02d}' for i in range(1, 7)],
         'stories': ['dom06_story_aguinaldos', 'mie09_story_preguntas', 'vie11_story_demo']}
JOBS = {k: (P, None, (1080, 1920) if k == 'stories' else (1080, 1350), (250, 90, 250, 90) if k == 'stories' else (120, 120, 120, 120)) for k in NAMES}

CHECK = r"""
([mt, mr, mb, ml]) => [...document.querySelectorAll('section')].map((s, i) => {
  const r = s.getBoundingClientRect(); const issues = [];
  const top = s.querySelector('.top').getBoundingClientRect();
  const ft = s.querySelector('.foot'); const foot = ft ? ft.getBoundingClientRect() : null;
  const hole = s.querySelector('.hole'); const hb = hole ? hole.getBoundingClientRect() : null;
  const els = [...s.querySelectorAll('.content *, .mock, .content')].filter(e => !e.closest('.top') && !e.closest('.foot'));
  for (const e of els) {
    const m = e.closest('.mock'); if (m && m !== e) continue;
    const q = e.getBoundingClientRect(); if (!q.width || !q.height) continue;
    if (e.classList.contains('content') && !e.querySelector('.t')) continue;
    const L = q.left - r.left, T = q.top - r.top, R = r.right - q.right, Bt = r.bottom - q.bottom;
    const name = (e.className || e.tagName).toString().slice(0, 30);
    if (L < ml - .5 || R < mr - .5 || T < mt - .5 || Bt < mb - .5) issues.push(`margen ${name} L${L|0} T${T|0} R${R|0} B${Bt|0}`);
    if (q.top < top.bottom + 30) issues.push(`cabecera ${name} ${T|0}`);
    if (foot && q.bottom > foot.top - 30) issues.push(`pie ${name} ${(q.bottom - r.top)|0}/${(foot.top - r.top)|0}`);
    if (hb && !e.classList.contains('content') && q.bottom > hb.top - 20 && q.top < hb.bottom) issues.push(`hueco ${name}`);
  }
  // texto que se corta dentro de su caja
  s.querySelectorAll('.t').forEach(e => { if (e.scrollWidth > e.clientWidth + 2 && e.tagName !== 'SPAN') issues.push('desborde ' + e.className); });
  const small = [];
  s.querySelectorAll('*').forEach(e => {
    if (![...e.childNodes].some(n => n.nodeType === 3 && n.textContent.trim())) return;
    const fs = parseFloat(getComputedStyle(e).fontSize); const min = e.closest('.mock') ? 22 : 30;
    if (fs < min) small.push(`${e.className}:${fs}`);
  });
  const c = s.querySelector('.content').getBoundingClientRect();
  const texts = [...s.querySelectorAll('.t')].map(e => e.innerText.replace(/\s+/g, ' ').trim());
  return {n: i + 1, issues, small, top: (c.top - r.top)|0, bottom: (c.bottom - r.top)|0,
          hole: hb ? [(hb.top - r.top)|0, (hb.bottom - r.top)|0] : null, texts};
})
"""

async def run(names):
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome")
        for name in names:
            out, pat, (w, h), marg = JOBS[name]
            pg = await b.new_page(viewport={"width": w, "height": h}, device_scale_factor=1)
            await pg.goto(f"file://{B}{name}.html")
            await pg.evaluate("document.fonts.ready"); await pg.wait_for_timeout(500)
            fonts = await pg.evaluate("[...document.fonts].filter(f=>f.status==='loaded').map(f=>f.family+' '+f.weight+' '+f.style)")
            cdp = await pg.context.new_cdp_session(pg)
            await cdp.send("DOM.enable"); await cdp.send("CSS.enable")
            d = await cdp.send("DOM.getDocument", {"depth": -1})
            used = set()
            for sel in ['.h1', '.h2', '.serif', '.body', '.cta2', '.etq', '.grid > div', '.num', '.logo span']:
                q = await cdp.send("DOM.querySelectorAll", {"nodeId": d["root"]["nodeId"], "selector": sel})
                for nid in q["nodeIds"][:3]:
                    f = await cdp.send("CSS.getPlatformFontsForNode", {"nodeId": nid})
                    used |= {x.get("postScriptName", x["familyName"]) for x in f["fonts"]}
            secs = await pg.query_selector_all("section")
            files = []
            for i, s in enumerate(secs, 1):
                fn = out + NAMES[name][i-1] + ".png"; await s.screenshot(path=fn); files.append(fn)

            # ---- contraste: color de cada texto vs. píxeles de fondo en el PNG ----
            info = await pg.evaluate("""() => [...document.querySelectorAll('section')].map(s => { const r = s.getBoundingClientRect();
              return [...s.querySelectorAll('*')].filter(e => [...e.childNodes].some(n => n.nodeType === 3 && n.textContent.trim()))
                .map(e => { const q = e.getBoundingClientRect(), cs = getComputedStyle(e);
                  return {txt: e.textContent.trim().slice(0, 28), c: cs.color, fs: parseFloat(cs.fontSize), sub: [...e.querySelectorAll('*')].map(d => getComputedStyle(d).color).filter(c => c !== cs.color),
                          x0: q.left - r.left, y0: q.top - r.top, x1: q.right - r.left, y1: q.bottom - r.top}; }); })""")
            def lum(rgb):
                f = lambda v: (v/255)/12.92 if v/255 <= .03928 else ((v/255+.055)/1.055)**2.4
                return .2126*f(rgb[0]) + .7152*f(rgb[1]) + .0722*f(rgb[2])
            def cr(a, b):
                la, lb = sorted([lum(a), lum(b)], reverse=True); return (la+.05)/(lb+.05)
            bad = []; worst = []
            for si, items in enumerate(info):
                im = Image.open(files[si]).convert('RGB'); W_, H_ = im.size
                for it in items:
                    tc = tuple(int(v) for v in re.findall(r'[\d.]+', it['c'])[:3])
                    subs = [tuple(int(v) for v in re.findall(r'[\d.]+', c)[:3]) for c in it['sub']]
                    x0, y0, x1, y1 = [int(round(v)) for v in (it['x0'], it['y0'], it['x1'], it['y1'])]
                    box = im.crop((max(0,x0), max(0,y0), min(W_,x1), min(H_,y1)))
                    from collections import Counter
                    cnt = Counter((r_//8*8, g_//8*8, b_//8*8) for r_, g_, b_ in box.get_flattened_data() if cr(tc, (r_, g_, b_)) > 1.35 and all(cr(sc, (r_, g_, b_)) > 1.35 for sc in subs))
                    if not cnt: continue
                    tot = sum(cnt.values()); acc_ = 0; cs_ = []
                    for col, n_ in cnt.most_common():
                        cs_.append(cr(tc, col)); acc_ += n_
                        if acc_ >= .6 * tot: break
                    v = min(cs_)
                    need = 3.0 if it['fs'] >= 32 else 4.5
                    worst.append((v, si+1, it['txt'], it['fs']))
                    if v < need: bad.append(f"{NAMES[name][si]} «{it['txt']}» {it['fs']:.0f}px {v:.2f}<{need}")
            worst.sort()
            print("   contraste: fallas", bad if bad else "ninguna", "| peores:", [(round(v,2), NAMES[name][i-1], t_, int(f)) for v, i, t_, f in worst[:6]])
            res = await pg.evaluate(CHECK, list(marg))
            exp = json.load(open(f"{B}expected3.json"))[name]
            got = [x for r in res for x in r['texts']]
            norm = lambda x: re.sub(r'\s+', ' ', x).strip()
            print(f"== {name}: fuentes cargadas {fonts}; usadas {sorted(used)}")
            print("   texto idéntico (renderizado == esperado, en orden):", [norm(a) for a in got] == [norm(e) for e in exp], "n =", len(got), len(exp))
            if [norm(a) for a in got] != [norm(e) for e in exp]:
                print("   DIFF", [(a, e) for a, e in zip(got, exp) if norm(a) != norm(e)][:4])
            if False:
                for a, e in zip(got, exp):
                    if norm(a) != norm(e): print("   DIFF", repr(a), '!=', repr(e))
            for r in res:
                print(f"   {r['n']}: content {r['top']}-{r['bottom']} hole {r['hole']} {r['issues']} {r['small']}")
            sizes = {Image.open(f).size for f in files}
            print("   tamaños:", sizes)
            await pg.close()
        await b.close()

asyncio.run(run(sys.argv[1:] or list(JOBS)))
