"""Semana 3 (sáb 5 – vie 11 dic 2026): 4 plantillas nuevas + 3 stories. Reutiliza los ayudantes de la semana 2."""
import sys, json, re
sys.path.insert(0, '/home/claude/pazos/semana2/build')
import build2 as P2
import build_final as F2
b1, t, top, plain = P2.b1, P2.t, P2.top, P2.plain
spark, rings, dots, sec, ICONS, ARR = P2.spark, P2.rings, P2.dots, P2.sec, P2.ICONS, P2.ARR
foot_swipe = P2.foot_swipe

B = '/home/claude/pazos/semana3/build/'
GUION = open('/home/claude/pazos/semana3/guion_semana3.md').read()

DEEP = ('background:radial-gradient(circle at 100% 0%,rgba(56,189,248,.30),rgba(56,189,248,0) 40%),'
        'linear-gradient(160deg,#0B1B3A 0%,#0A4BD6 70%,#0A66FF 100%)')
COBALTO = ('background:radial-gradient(circle at 0% 100%,rgba(11,27,58,.35),rgba(11,27,58,0) 45%),'
           'radial-gradient(circle at 100% 0%,rgba(56,189,248,.24),rgba(56,189,248,0) 36%),linear-gradient(160deg,#0A4BD6 0%,#0A66FF 100%)')
HIELO = ('background:radial-gradient(circle at 100% 0%,rgba(56,189,248,.30),rgba(56,189,248,0) 42%),'
         'linear-gradient(180deg,#E6F0FF 0%,#F8FAFC 75%)')
LIGHT_R = 'background-image:url(../../kit/tex/textura-resplandor-claro.png)'
CALMA = 'background-image:url(../../kit/tex/textura-calma-navy.png)'

CHECK_SVG = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="3.2" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12.5l4.5 4.5L19 7.5"/></svg>'
HEART = ('<svg class="heart" viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M12 21s-7.5-4.6-9.6-9.2C.9 8.4 2.9 4.5 6.6 4.5c2.2 0 3.6 1.2 4.4 2.6.8-1.4 2.2-2.6 '
         '4.4-2.6 3.7 0 5.7 3.9 4.2 7.3C19.5 16.4 12 21 12 21z"/></svg>')
CUR = ('<svg class="hlcur" viewBox="0 0 24 24"><path d="M4 2.5 19.5 11l-6.6 1.9L10 19.6Z" fill="#fff" stroke="#0B1B3A" stroke-width="1.6" stroke-linejoin="round"/></svg>')

CSS = r"""
/* ---------- Bingo ---------- */
.bingo{flex:none;display:grid;grid-template-columns:repeat(3,1fr);gap:16px;margin-top:44px}
.bc{position:relative;background:var(--surface);border:1px solid var(--line);border-radius:24px;min-height:184px;padding:22px 20px;
    display:flex;align-items:center;justify-content:center;text-align:center;box-shadow:0 14px 32px rgba(11,27,58,.08)}
.bc span.t{font-size:30px;line-height:1.18;font-weight:700;color:var(--ink)}
.bc.mk{background:var(--brand-soft);border-color:#c9d7f2}
.bc .chk{position:absolute;top:-12px;right:-12px;width:50px;height:50px;border-radius:999px;background:var(--accent);color:var(--on-brand);
         display:flex;align-items:center;justify-content:center;box-shadow:0 6px 14px rgba(10,102,255,.35)}
.bc .chk svg{width:30px;height:30px}
.bc.free{background:var(--accent);border-color:var(--accent);box-shadow:0 18px 40px rgba(10,102,255,.35)}
.bc.free span.t{color:var(--on-brand);font-family:var(--font-display);font-weight:800;font-size:34px}
.heart{display:inline-block;width:.9em;height:.9em;vertical-align:-.1em;margin-left:.15em;color:#E7EEFB}
/* ---------- Agenda ---------- */
.agenda{flex:none;margin-top:40px;background:rgba(255,255,255,.95);border:1px solid rgba(255,255,255,.75);border-radius:24px;
        box-shadow:0 22px 50px rgba(2,8,23,.38);padding:22px 26px 24px;color:var(--ink)}
.ag-h{display:flex;justify-content:space-between;align-items:center}
.ag-h b{font-family:var(--font-display);font-weight:800;font-size:30px}
.ag-days{display:grid;grid-template-columns:52px repeat(6,1fr);margin-top:14px;font-size:22px;font-weight:700;color:var(--ink-3);text-align:center}
.ag-body{position:relative;display:grid;grid-template-columns:52px repeat(6,1fr);height:300px;margin-top:8px}
.ag-hours{display:flex;flex-direction:column;justify-content:space-between;font-size:22px;color:var(--ink-3);font-weight:600;padding:2px 0}
.ag-col{position:relative;border-left:1px solid var(--line)}
.ag-body::before{content:"";position:absolute;left:52px;right:0;top:0;bottom:0;
  background:repeating-linear-gradient(180deg,var(--line) 0 1px,transparent 1px 60px)}
.ev{position:absolute;left:5px;right:5px;border-radius:10px;opacity:.92;box-shadow:0 2px 6px rgba(11,27,58,.15)}
.ev.e-a{background:#0A66FF} .ev.e-c{background:#38BDF8} .ev.e-m{background:#0B1B3A} .ev.e-s{background:#BFD6FB}
.strip{flex:none;position:relative;height:300px;border-radius:24px;overflow:hidden}
.light .strip{background:var(--surface);border:1px solid var(--line);box-shadow:0 18px 40px rgba(11,27,58,.10)}
.dark .strip{background:rgba(255,255,255,.08);border:1px solid rgba(231,238,251,.22)}
.strip::before{content:"";position:absolute;left:84px;right:0;top:0;bottom:0;background:repeating-linear-gradient(180deg,rgba(148,163,184,.35) 0 1px,transparent 1px 60px)}
.strip .rail{position:absolute;left:0;top:0;bottom:0;width:84px;border-right:1px solid rgba(148,163,184,.35)}
.strip .rail i{position:absolute;left:28px;width:28px;height:4px;border-radius:2px;background:rgba(148,163,184,.55)}
.strip .ev{left:auto;right:auto}
/* ---------- Comparativa ---------- */
.trio{flex:none;position:relative;height:400px;margin-top:56px}
.ill{position:absolute;width:262px;height:330px;border-radius:24px;background:rgba(255,255,255,.96);border:1px solid var(--line);
     box-shadow:0 22px 46px rgba(11,27,58,.16);padding:22px;overflow:hidden}
.ill svg{width:100%;height:100%;display:block}
.tile{flex:none;width:200px;height:200px;border-radius:24px;padding:16px;background:rgba(255,255,255,.96);border:1px solid var(--line);box-shadow:0 18px 40px rgba(11,27,58,.14)}
.tile svg{width:100%;height:100%;display:block}
.dark .tile{box-shadow:0 18px 40px rgba(2,8,23,.4)}
.cmp-head{display:flex;align-items:center;gap:36px}
.box2{flex:none;border-radius:var(--radius-lg);padding:28px 32px;margin-top:28px;display:flex;gap:22px;align-items:flex-start}
.box2 .ic{flex:none;width:52px;height:52px;border-radius:999px;display:flex;align-items:center;justify-content:center}
.box2 .ic svg{width:30px;height:30px}
.box2 b{display:block;font-family:var(--font-display);font-weight:800;font-size:32px}
.box2 p{margin:6px 0 0;font-size:40px;line-height:1.28;font-weight:500}
.light .box2.ok{background:var(--surface);border:1px solid var(--line);box-shadow:0 12px 30px rgba(11,27,58,.08)}
.light .box2.no{background:var(--brand-soft);border:1px solid #c9d7f2}
.dark .box2.ok{background:rgba(255,255,255,.96);color:var(--ink)}
.dark .box2.no{background:rgba(231,238,251,.10);border:1px solid rgba(231,238,251,.28);color:var(--on-brand)}
.box2.ok .ic{background:var(--accent-soft);color:var(--brand)} .box2.ok b{color:var(--brand)} .box2.ok p{color:var(--ink)}
.light .box2.no .ic{background:var(--surface);color:var(--brand)} .light .box2.no b{color:var(--brand)} .light .box2.no p{color:var(--ink)}
.dark .box2.no .ic{background:rgba(231,238,251,.16);color:var(--on-brand)} .dark .box2.no b{color:#38BDF8} .dark .box2.no p{color:var(--on-brand)}
.q{display:flex;align-items:center;gap:28px;background:var(--surface);border:1px solid var(--line);border-radius:var(--radius-lg);padding:24px 30px;margin-top:18px;
   box-shadow:0 12px 30px rgba(11,27,58,.08)}
.q i{flex:none;width:54px;height:54px;border:5px solid var(--accent);border-radius:12px;background:var(--surface)}
.q span.t{font-size:40px;font-weight:700;line-height:1.22;color:var(--ink)}
/* ---------- Calendario ---------- */
.cal2{position:absolute;width:330px;border-radius:24px;overflow:hidden;background:rgba(255,255,255,.95);border:1px solid rgba(255,255,255,.7);
      box-shadow:0 24px 54px rgba(2,8,23,.38)}
.cal2 .band{font-family:var(--font-display);font-weight:800;font-size:44px;letter-spacing:3px;color:var(--on-brand);background:var(--brand);padding:18px 26px}
.cal2.back{background:rgba(231,238,251,.55)} .cal2.back .band{background:rgba(11,27,58,.55)}
.cal2 .gridd{display:grid;grid-template-columns:repeat(7,1fr);gap:9px;padding:22px 24px 26px}
.cal2 .gridd i{height:30px;border-radius:7px;background:var(--surface-2)}
.cal2 .gridd i.on{background:#38BDF8}
.cal2 .gridd i.x{background:transparent}
.calh{flex:none;width:180px;border-radius:22px;overflow:hidden;background:var(--surface);border:1px solid var(--line)}
.light .calh{box-shadow:0 16px 36px rgba(11,27,58,.14)}
.dark .calh{box-shadow:0 16px 36px rgba(2,8,23,.45);border-color:rgba(255,255,255,.7)}
.calh .band{font-family:var(--font-display);font-weight:800;font-size:32px;letter-spacing:3px;color:var(--on-brand);background:var(--brand);padding:10px 0;text-align:center}
.calh .big{font-family:var(--font-display);font-weight:800;font-size:96px;line-height:1;color:var(--ink);text-align:center;padding:16px 0 20px;letter-spacing:-3px}
.calh .big svg{width:84px;height:84px;color:var(--brand)}
/* ---------- comunes ---------- */
.dark .swipe{color:var(--on-brand)}
.hl .hlcur{position:absolute;right:-30px;bottom:-26px;width:52px;height:52px;filter:drop-shadow(0 6px 10px rgba(2,8,23,.4))}
.dark .ctrl{box-shadow:0 14px 34px rgba(2,8,23,.35)}
.steps{background:rgba(255,255,255,.96);border-radius:28px;padding:18px 40px;box-shadow:0 26px 60px rgba(11,27,58,.3);margin-top:48px}
.stp{display:flex;align-items:center;gap:28px;padding:26px 0;border-top:1px solid var(--line)}
.stp:first-child{border-top:0}
.stp .n{flex:none;width:76px;height:76px;border-radius:20px;background:var(--brand);color:var(--on-brand);font-family:var(--font-display);font-weight:800;font-size:34px;
        display:flex;align-items:center;justify-content:center}
.stp span.t{font-size:44px;font-weight:700;color:var(--ink);line-height:1.2}
.stp svg{width:36px;height:36px;color:var(--ink-3);margin-left:auto}
.qcard2{background:rgba(255,255,255,.96);border:1px solid var(--line);border-radius:32px;box-shadow:0 26px 60px rgba(11,27,58,.16);padding:56px 52px}
"""

def doc(title, sections):
    return F2.doc(title, sections).replace('</style>', CSS + '</style>', 1)

def deep_logo_fix(html):
    return html

# ------------------------------------------------------------------ ilustraciones (sin texto)
def ill_libreta():
    lines = ''.join(f'<line x1="46" y1="{60+i*26}" x2="{190 - (i % 3) * 22}" y2="{60+i*26}" stroke="#94A3B8" stroke-width="3" stroke-linecap="round"/>' for i in range(8))
    rings_ = ''.join(f'<rect x="10" y="{40+i*44}" width="26" height="12" rx="6" fill="#0B1B3A"/>' for i in range(6))
    return (f'<svg viewBox="0 0 218 286"><rect x="22" y="14" width="186" height="262" rx="14" fill="#E7EEFB"/>'
            f'<rect x="22" y="14" width="186" height="262" rx="14" fill="none" stroke="#C9D7F2" stroke-width="2"/>{lines}{rings_}'
            '<g transform="translate(150 196) rotate(-38)"><rect width="18" height="96" rx="4" fill="#38BDF8"/><path d="M0 96h18l-9 18z" fill="#0B1B3A"/></g></svg>')

def ill_hoja():
    cells = ''
    for r in range(7):
        for c in range(3):
            x, y = 10 + c * 68, 34 + r * 34
            fill = '#F1F5F9' if r == 0 else '#FFFFFF'
            cells += f'<rect x="{x}" y="{y}" width="68" height="34" fill="{fill}" stroke="#CBD5E1" stroke-width="1.5"/>'
            if r > 0:
                cells += f'<rect x="{x+18 + (r*c) % 14}" y="{y+14}" width="{40 - (r+c) % 3 * 8}" height="6" rx="3" fill="#94A3B8"/>'
    return (f'<svg viewBox="0 0 218 286"><rect x="10" y="10" width="204" height="24" fill="#E7EEFB"/>{cells}'
            '<rect x="78" y="136" width="68" height="34" fill="none" stroke="#0B1B3A" stroke-width="4"/>'
            '<rect x="140" y="164" width="10" height="10" fill="#0B1B3A"/></svg>')

def ill_sistema():
    rows = ''.join(f'<rect x="22" y="{80+i*36}" width="174" height="28" rx="7" fill="#F1F5F9"/>'
                   f'<rect x="32" y="{90+i*36}" width="{70+i*12}" height="8" rx="4" fill="#94A3B8"/>'
                   f'<rect x="160" y="{90+i*36}" width="26" height="8" rx="4" fill="#0B1B3A"/>' for i in range(4))
    return ('<svg viewBox="0 0 218 286"><rect x="10" y="10" width="198" height="266" rx="16" fill="#FFFFFF" stroke="#CBD5E1" stroke-width="2"/>'
            '<path d="M26 10h166a16 16 0 0 1 16 16v32H10V26a16 16 0 0 1 16-16z" fill="#0B1B3A"/>'
            '<rect x="26" y="23" width="22" height="22" rx="6" fill="#38BDF8"/><rect x="58" y="29" width="70" height="10" rx="5" fill="#E7EEFB"/>'
            f'{rows}<rect x="22" y="232" width="174" height="30" rx="9" fill="#38BDF8"/><rect x="78" y="243" width="62" height="8" rx="4" fill="#0B1B3A"/></svg>')

ILL = {'libreta': ill_libreta, 'hoja': ill_hoja, 'sistema': ill_sistema}

def agenda_card():
    days = ['Lun', 'Mar', 'Mié', 'Jue', 'Vie', 'Sáb']
    # (columna, inicio 0-300, alto, color) bloques que se enciman
    evs = [(0, 10, 90, 'm'), (0, 70, 120, 'c'), (0, 200, 70, 's'),
           (1, 30, 150, 'a'), (1, 120, 110, 's'),
           (2, 0, 80, 'c'), (2, 50, 190, 'm'), (2, 210, 80, 'a'),
           (3, 40, 100, 's'), (3, 110, 150, 'a'),
           (4, 0, 140, 'a'), (4, 90, 120, 'c'), (4, 190, 100, 'm'),
           (5, 0, 290, 'm'), (5, 30, 150, 'a'), (5, 150, 130, 'c')]
    cols = ''
    for d in range(6):
        ev = ''.join(f'<span class="ev e-{c}" style="top:{y}px;height:{h}px;{"left:16px;right:4px" if k % 2 else ""}"></span>'
                     for k, (dd, y, h, c) in enumerate(evs) if dd == d)
        cols += f'<div class="ag-col">{ev}</div>'
    return ('<div class="agenda mock"><div class="ag-h"><b>Agenda</b><span class="tag-ej">EJEMPLO</span></div>'
            '<div class="ag-days"><span></span>' + ''.join(f'<span>{d}</span>' for d in days) + '</div>'
            '<div class="ag-body"><div class="ag-hours"><span>8</span><span>11</span><span>14</span><span>17</span><span>20</span></div>' + cols + '</div></div>')

def strip(seed):
    evs = {2: [(0, 20, 300, 90, 'a'), (1, 120, 520, 110, 's'), (2, 260, 380, 120, 'c')],
           3: [(0, 10, 420, 70, 'a'), (1, 60, 560, 130, 'c'), (2, 170, 700, 110, 'm'), (3, 230, 640, 60, 's')],
           4: [(0, 20, 360, 120, 'c'), (1, 80, 300, 150, 'a'), (2, 200, 520, 90, 's')],
           5: [(0, 0, 680, 160, 'a'), (1, 70, 460, 160, 'c'), (2, 170, 720, 110, 's'), (3, 230, 380, 60, 'm')]}[seed]
    rail = ''.join(f'<i style="top:{28+i*60}px"></i>' for i in range(5))
    ev = ''.join(f'<span class="ev e-{c}" style="left:{110+k*40}px;width:{w}px;top:{y}px;height:{h}px"></span>' for k, y, w, h, c in evs)
    return f'<div class="strip mock" aria-hidden="true"><div class="rail">{rail}</div>{ev}</div>'

def mk3():
    out = {}
    # =============================== Sáb 5 · Bingo (imagen única)
    casillas = ['El proveedor subió precios', 'Se acabó lo que más se vende', 'Cliente que paga «en enero»',
                'El corte no cuadró', None, 'Cerraste después de las 10',
                'Aguinaldos y no sabes de dónde', 'La libreta desapareció', 'Comiste parado detrás del mostrador']
    marcadas = {1, 3, 8}
    cells = ''
    for i, c in enumerate(casillas):
        if c is None:
            cells += f'<div class="bc free">{t("span","",f"Sigues abierto{HEART}")}</div>'
        else:
            chk = f'<span class="chk">{CHECK_SVG}</span>' if i in marcadas else ''
            cells += f'<div class="bc{" mk" if i in marcadas else ""}">{t("span","",c)}{chk}</div>'
    out['sab05'] = [sec('s light', 'b1', f'''{top(None)}
  <div class="content">
    {t("h1","h1","Bingo del dueño<br>en diciembre","font-size:100px;letter-spacing:-3.5px")}
    {t("p","serif","¿cuántas te tocaron?","margin-top:14px;font-size:56px;color:var(--ink-2)")}
  </div>
  <div class="bingo mock">{cells}</div>
  {spark(880, 236, 46, '#38BDF8')}{spark(946, 330, 22, '#0A66FF', .5)}{dots(700, 1170, 380, 180, 'l')}
  {b1.foot()}''', HIELO + ';justify-content:flex-start;padding-top:200px')]

    # =============================== Lun 7 · Agenda
    L = []
    L.append(sec('s dark', 'l1', f'''{top(None)}
  <div class="content">
    {t("h1","h1",'La semana de un dueño en <span class="cielo-n">diciembre</span>',"font-size:92px;letter-spacing:-3px;line-height:1.04")}
    {t("p","serif","lo que nadie ve desde el otro lado del mostrador","margin-top:18px;font-size:56px;color:var(--brand-soft)")}
  </div>
  {agenda_card()}
  {rings(1080, 0, 'rgba(231,238,251,.08)', n=7, step=95, r0=140)}{spark(930, 560, 30, '#38BDF8')}
  {foot_swipe()}''', DEEP + ';color:var(--on-brand);justify-content:flex-start;padding-top:200px'))
    dias = [('Lunes', 'Llegas temprano a acomodar lo que llegó el sábado. El proveedor mandó de menos.'),
            ('Miércoles', 'Vendiste como nunca. A las 10 de la noche sigues contando para ver si cuadra.'),
            ('Viernes', 'Toca pagar aguinaldos. Haces cuentas en la calculadora del celular, en una servilleta.'),
            ('Sábado', 'El día más fuerte. No comiste. Tu familia ya cenó.')]
    for k, (dia, txt) in enumerate(dias):
        n = k + 2; dark = k % 2 == 1
        cls = 's dark tex-grano' if dark else 's light'
        bg = ('' if dark else LIGHT_R + ';') + 'justify-content:center'
        deco = rings(1080, 1350, 'rgba(231,238,251,.07)', n=7, step=95, r0=140) if dark else dots(700, 1150, 380, 200, 'l')
        L.append(sec(cls, f'l{n}', f'''{top(n)}
  {strip(n)}
  <div class="content">
    {t("h2","h2",dia,"font-size:120px;letter-spacing:-4px;margin-top:56px")}
    {t("p","body",txt,"margin-top:28px")}
  </div>
  {deco}
  {b1.foot()}''', bg))
    L.append(sec('s dark', 'l6', f'''{top(6)}
  <div class="content">
    {t("p","serif","Sabemos cómo se siente.","font-size:64px;color:var(--brand-soft)")}
    {t("h2","h2","No tienes que cargarlo todo tú solo","margin-top:32px")}
    {t("p","body","Comparte esto con alguien que también tiene negocio. A veces ayuda saber que no eres el único.","margin-top:40px")}
  </div>
  {spark(900, 300, 36, '#38BDF8')}
  {b1.foot()}''', CALMA))
    out['lun07'] = L

    # =============================== Mar 8 · Comparativa
    M = []
    trio = (f'<div class="trio mock" aria-label="Libreta, hoja de cálculo y sistema">'
            f'<div class="ill" style="left:0;top:40px;transform:rotate(-4deg)">{ill_libreta()}</div>'
            f'<div class="ill" style="left:289px;top:0;z-index:2">{ill_hoja()}</div>'
            f'<div class="ill" style="left:578px;top:48px;transform:rotate(4deg)">{ill_sistema()}</div></div>')
    M.append(sec('s light', 'm1', f'''{top(None)}
  <div class="content">
    {t("h1","h1",'Libreta, Excel<br>o <span class="hl acc-box">sistema</span>',"font-size:104px;letter-spacing:-3.5px;line-height:1.12")}
    {t("p","serif","¿cuál le queda a tu negocio?","margin-top:20px;font-size:56px;color:var(--ink-2)")}
  </div>
  {trio}
  {spark(880, 250, 44, '#38BDF8')}{dots(660, 1150, 420, 200, 'l')}
  {foot_swipe()}''', HIELO + ';justify-content:flex-start;padding-top:200px'))
    OKI = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.8" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12.5l4.5 4.5L19 7.5"/></svg>'
    NOI = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"><path d="M12 7v6M12 17h.01"/></svg>'
    comps = [('libreta', 'La libreta', 'Vendes poco, tú atiendes todo y no manejas inventario.',
              'Hay más de una persona en la caja o necesitas saber cuánto ganas.'),
             ('hoja', 'Excel', 'Te gustan las fórmulas y tienes tiempo de capturar todo.',
              'Capturas a mano, se borra una fórmula o dos personas editan el mismo archivo.'),
             ('sistema', 'Un sistema', 'Vendes todos los días, manejas inventario o tienes empleados.',
              'Es caro o difícil de aprender. Por eso hay que probarlo antes.')]
    for k, (ill, ttl, si, no) in enumerate(comps):
        n = k + 2; dark = k % 2 == 0
        cls = 's dark tex-grano' if dark else 's light'
        bg = ('' if dark else LIGHT_R + ';') + 'justify-content:center'
        deco = rings(1080, 0, 'rgba(231,238,251,.07)', n=7, step=90, r0=110) if dark else dots(700, 1150, 380, 200, 'l')
        M.append(sec(cls, f'm{n}', f'''{top(n)}
  <div class="cmp-head"><div class="tile mock">{ILL[ill]()}</div>
    <div class="content">{t("h2","h2",ttl,"font-size:92px")}</div></div>
  <div class="box2 ok mock"><span class="ic">{OKI}</span><div>{t("b","","Le queda si:")}{t("p","",si)}</div></div>
  <div class="box2 no mock"><span class="ic">{NOI}</span><div>{t("b","","Se complica cuando:")}{t("p","",no)}</div></div>
  {deco}
  {b1.foot()}''', bg))
    qs = ['¿Vendes más de 20 veces al día?', '¿Tienes inventario que se acaba?', '¿Alguien más cobra por ti?']
    M.append(sec('s light', 'm5', f'''{top(5)}
  <div class="content">
    {t("h2","h2","Cómo saber cuál es el tuyo","font-size:84px")}
    <div style="margin-top:28px">{''.join(f'<div class="q"><i></i>{t("span","",q)}</div>' for q in qs)}</div>
    {t("p","body","Si dijiste sí a dos, la libreta y el Excel ya te están costando tiempo.","margin-top:40px;font-size:44px;color:var(--ink)")}
  </div>
  {spark(905, 300, 36, '#38BDF8')}
  {b1.foot()}''', 'background:radial-gradient(circle at 100% 0%,rgba(56,189,248,.20),rgba(56,189,248,0) 40%),url(../../kit/tex/textura-puntos-claro.png);justify-content:center'))
    lis = ''.join(f'<li><span class="n">{i}.</span>{t("span","",x)}</li>' for i, x in
                  enumerate(['Punto de venta y corte de caja', 'Inventario', 'Tus números del mes'], 1))
    M.append(sec('s dark', 'm6', f'''{top(6)}
  <div class="content clos" style="display:flex;flex-direction:column">
    {t("h2","h2",'PazOS es un sistema hecho para <span class="cielo-n">pequeños negocios</span>',"font-size:80px")}
    <ol class="mini">{lis}</ol>
    {t("span","cta2","Comenta ERP")}
    {t("p","pie","Te mandamos el link a la demo de 14 días.")}
  </div>
  {rings(1080, 1350, 'rgba(231,238,251,.08)', n=8, step=95, r0=140)}{spark(905, 300, 36, '#38BDF8')}
  {b1.foot()}''', DEEP))
    out['mar08'] = M

    # =============================== Jue 10 · Calendario
    J = []
    def grid(on):
        return ''.join(f'<i class="{"x" if i < 2 else ("on" if i == on else "")}"></i>' for i in range(35))
    cals = (f'<div class="mock" style="flex:none;position:relative;height:430px;margin-top:48px">'
            f'<div class="cal2 back" style="left:300px;top:0;transform:rotate(7deg)"><div class="band">ENE</div><div class="gridd">{grid(4)}</div></div>'
            f'<div class="cal2" style="left:40px;top:40px;transform:rotate(-4deg);z-index:2"><div class="band">DIC</div><div class="gridd">{grid(11)}</div></div></div>')
    J.append(sec('s dark azul', 'j1', f'''{top(None)}
  <div class="content">
    {t("h1","h1",f'3 errores de diciembre que se pagan en <span class="hl white-box">enero{CUR}</span>',"font-size:92px;letter-spacing:-3px;line-height:1.34")}
    {t("p","serif","la cuesta de enero empieza hoy","margin-top:18px;font-size:56px;color:var(--on-brand)")}
  </div>
  {cals}
  {rings(1080, 1350, 'rgba(248,250,252,.10)', n=8, step=100, r0=160)}{spark(900, 820, 34, '#E7EEFB', .9)}
  {foot_swipe()}''', COBALTO + ';color:var(--on-brand);justify-content:flex-start;padding-top:200px'))
    DOWN = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"><path d="M3 7l6 6 4-4 8 8"/><path d="M21 11v6h-6"/></svg>'
    def calh(month, big):
        return f'<div class="calh mock"><div class="band">{month}</div><div class="big">{big}</div></div>'
    J.append(sec('s light', 'j2', f'''{top(2)}
  {calh("ENE", DOWN)}
  <div class="content">
    {t("h2","h2","Enero vende menos","margin-top:52px")}
    {t("p","body","Después de las fiestas la gente gasta menos, pero la renta, la luz y los proveedores siguen igual.","margin-top:32px")}
  </div>
  {dots(700, 1150, 380, 200, 'l')}
  {b1.foot()}''', LIGHT_R + ';justify-content:center'))
    errs = [('1. Gastar todo lo que entra', 'Diciembre se siente rico. Si no apartas, en enero no hay colchón.',
             'Aparta un porcentaje fijo de cada venta para enero.'),
            ('2. Comprar inventario a ojo', 'Compras de más por la temporada y en enero se queda en el anaquel.',
             'Compra según lo que vendiste el diciembre pasado, no por corazonada.'),
            ('3. Mezclar tu dinero con el del negocio', 'Los regalos, la cena y el aguinaldo salen de la misma caja. En enero no sabes qué fue de qué.',
             'Págate un sueldo fijo y no saques de la caja para lo personal.')]
    for k, (ttl, body, ctrl) in enumerate(errs):
        n = k + 3; dark = k % 2 == 0
        num, rest = ttl.split(' ', 1)
        cls = 's dark tex-grano' if dark else 's light'
        bg = ('' if dark else LIGHT_R + ';') + 'justify-content:center'
        deco = rings(1080, 0, 'rgba(231,238,251,.07)', n=7, step=90, r0=110) if dark else dots(700, 1150, 380, 200, 'l')
        J.append(sec(cls, f'j{n}', f'''{top(n)}
  <div class="cmp-head">{calh("DIC", str(k + 1))}
    <div class="content">{t("h2","h2",f'<span class="{"cielo-n" if dark else "acc"}">{num}</span> {rest}',"font-size:66px;letter-spacing:-1.5px")}</div></div>
  <div class="content" style="display:flex;flex-direction:column">
    {t("p","body",body,"margin-top:44px;font-size:44px")}
    <div class="ctrl">{t("b","","Contrólalo:")}{t("p","",ctrl)}</div>
  </div>
  {deco}
  {b1.foot()}''', bg))
    J.append(sec('s light', 'j6', f'''{top(6)}
  <div class="content clos" style="display:flex;flex-direction:column">
    {t("p","serif","Hay cosas que no controlas. Estas tres sí.","color:var(--ink-2)")}
    {t("h2","h2","Guárdalo para tu próximo corte","margin-top:36px")}
    {t("span","cta2","Comenta NEGOCIO")}
    {t("p","pie","Te mandamos el link a la demo de 14 días.","color:var(--ink-3)")}
  </div>
  {spark(905, 300, 40, '#38BDF8')}{dots(660, 1130, 420, 220, 'l')}
  {b1.foot()}''', HIELO))
    out['jue10'] = J

    # =============================== Stories
    S = []
    S.append(sec('st dark', 's1', f'''{top(None)}
  <div class="st-c content">
    <div class="calh mock" style="width:200px;transform:rotate(-4deg);margin:0 0 56px 14px"><div class="band">DIC</div><div class="big">{CHECK_SVG.replace('<svg ', '<svg style="width:90px;height:90px;color:#0A66FF" ')}</div></div>
    {t("h2","h2",'¿Ya pagaste <span class="cielo-n">aguinaldos</span>?',"font-size:104px;letter-spacing:-3px")}
  </div>
  <div class="hole" style="height:480px"></div>
  {rings(1080, 0, 'rgba(231,238,251,.08)', 1080, 1920, 8, 110, 180)}{spark(880, 560, 44, '#38BDF8')}{spark(950, 660, 22, '#E7EEFB', .8)}''',
        DEEP.replace('160deg', '170deg') + ';color:var(--on-brand)'))
    S.append(sec('st light', 's2', f'''{top(None)}
  <div class="st-c content">
    <div class="qcard2">{t("h2","h2","¿Qué es lo que más te cuesta controlar en diciembre?","font-size:84px;color:var(--ink)")}</div>
  </div>
  <div class="hole" style="height:560px"></div>
  {spark(890, 470, 44, '#38BDF8')}{spark(960, 560, 22, '#0A66FF', .5)}{dots(600, 1480, 480, 340, 'l')}''', HIELO))
    pasos = ['Entra a la demo', 'Elige tu perfil', 'Haz una venta de prueba']
    stp = ''.join(f'<div class="stp"><span class="n">0{i}</span>{t("span","",p)}{ARR}</div>' for i, p in enumerate(pasos, 1))
    S.append(sec('st sb', 's3', f'''{top(None)}
  <div class="st-c content">
    {t("h2","h2","Prueba PazOS 14 días","font-size:100px;letter-spacing:-3px")}
    <div class="steps mock">{stp}</div>
  </div>
  <div class="hole" style="height:300px"></div>
  {rings(0, 1920, 'rgba(248,250,252,.14)', 1080, 1920, 8, 110, 180)}{spark(890, 440, 40, '#fff')}{spark(950, 530, 20, '#fff', .8)}''',
        'background:linear-gradient(180deg,#0A66FF 0%,#38BDF8 100%);color:var(--on-brand)'))
    out['stories'] = S
    return out

if __name__ == '__main__':
    b1.USED.clear()
    O = mk3()
    exp = {}
    titles = {'sab05': 'Sáb 5 · Bingo', 'lun07': 'Lun 7 · Agenda', 'mar08': 'Mar 8 · Comparativa', 'jue10': 'Jue 10 · Calendario', 'stories': 'Stories'}
    for k, secs in O.items():
        html = doc('PazOS · ' + titles[k], secs)
        open(B + k + '.html', 'w').write(html)
        body = html[html.index('<body>'):]
        items = re.findall(r'<(\w+) class="t(?: [^"]*)?"(?: style="[^"]*")?>(.*?)</\1>', body, flags=re.S)
        exp[k] = [plain(x) for _, x in items]
    json.dump(exp, open(B + 'expected3.json', 'w'), ensure_ascii=False, indent=1)
    g = GUION.replace('\n', ' ')
    allt = [x for v in exp.values() for x in v]
    miss = [x for x in allt if x not in g]
    print('textos', len(allt), '| no encontrados tal cual en el guion:', miss)
