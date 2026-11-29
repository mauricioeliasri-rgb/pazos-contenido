"""Propuesta visual semana 2 (28 nov – 4 dic): 4 familias de plantilla + 3 stories + feed + lámina."""
import sys, json, re
sys.path.insert(0, '/home/claude/pazos/semana1/build')
import build as b1                     # reutiliza BASE, EXTRA, t(), top(), plain(), doc()

BRIEF = open('/home/claude/pazos/semana2/propuesta.md').read()
t, top, plain, LOGO, ARROW = b1.t, b1.top, b1.plain, b1.LOGO, b1.ARROW

# Paleta solo azul (kit actualizado): paper, hielo, brand-soft, cielo, azul, marino, brand-hover
CIELO, HIELO, AZUL, MARINO, BHOVER = '#38BDF8', '#E6F0FF', '#0A66FF', '#0B1B3A', '#16305F'

EXTRA2 = r"""
.tex-puntos{background-image:url(../../kit/tex/textura-puntos-claro.png)}
.tex-resplandor{background-image:url(../../kit/tex/textura-resplandor-claro.png)}
/* portadas de color: texto oscuro siempre */
.color{color:var(--ink)}
.color .logo{color:var(--brand)}
.color .logo .os{color:var(--brand)}
.color .foot{color:var(--brand)}
.color .swipe{color:var(--ink)}
.on-hielo .logo{color:var(--ink)} .on-hielo .logo .os{color:var(--accent)} .on-hielo .foot{color:var(--ink-3)}
.grad .logo{color:var(--on-brand)} .grad .foot{color:var(--brand-soft)} .grad .swipe{color:var(--on-brand)}
/* portada azul sólido: todo en on-brand; el isotipo lleva un aro claro para no perderse sobre su mismo azul */
.azul{color:var(--on-brand)} .azul .logo,.azul .logo .os,.azul .foot,.azul .swipe{color:var(--on-brand)}
.azul .logo img,.sb .logo img{box-shadow:0 0 0 3px var(--on-brand);border-radius:13px}
.grad .logo .os{color:var(--accent)}
/* resaltado de palabra clave (bloque rectangular detrás) */
.hl{padding:0 .12em;margin:0;border-radius:12px;-webkit-box-decoration-break:clone;box-decoration-break:clone}
.hl.acc-box{background:var(--accent);color:var(--on-brand)}
.hl.white-box{background:var(--surface);color:var(--brand)}
/* ---------- A · selector de perfiles ---------- */
.modal{flex:none;background:var(--surface);border-radius:var(--radius-xl);box-shadow:var(--shadow-lg);padding:22px 30px 8px;margin-top:44px;color:var(--ink)}
.modal-h{font-size:26px;font-weight:700;color:var(--ink-3);padding-bottom:12px}
.prow{display:flex;align-items:center;gap:18px;padding:13px 0;border-top:1px solid var(--line)}
.av{flex:none;width:64px;height:64px;border-radius:999px;background:var(--surface-2);display:flex;align-items:center;justify-content:center;
    font-family:var(--font-display);font-weight:800;font-size:24px;color:var(--ink-2);letter-spacing:.5px}
.pinfo{flex:1;min-width:0}
.pinfo b{display:block;font-weight:700;font-size:30px;line-height:1.2;white-space:nowrap}
.pinfo span{display:block;font-size:24px;color:var(--ink-3);line-height:1.25;margin-top:2px}
.pill{flex:none;font-size:22px;font-weight:700;border-radius:var(--radius-pill);padding:7px 16px;background:var(--surface-2);color:var(--ink-2);white-space:nowrap}
.pill.on{background:var(--accent);color:var(--on-brand)}
.ficha{flex:none;background:var(--surface);border:1px solid var(--line);border-radius:var(--radius-xl);box-shadow:var(--shadow-md);padding:44px 48px;color:var(--ink)}
.ficha-top{display:flex;justify-content:space-between;align-items:flex-start}
.av.big{width:140px;height:140px;font-size:52px}
.pill.big{font-size:30px;padding:10px 24px}
.lbl{font-size:30px;font-weight:700;color:var(--ink-3);letter-spacing:.5px;margin:44px 0 0}
ul.sint{list-style:none;margin:14px 0 0;padding:0}
ul.sint li{position:relative;padding-left:40px;font-size:40px;line-height:1.3;font-weight:500;color:var(--ink-2);margin-top:14px}
ul.sint li::before{content:"";position:absolute;left:6px;top:22px;width:12px;height:12px;border-radius:999px;background:var(--ink-3)}
.pill.warn{background:var(--accent-soft);color:var(--accent);font-size:32px;padding:12px 26px;align-self:flex-start;margin-top:40px}
/* ---------- B · notificaciones ---------- */
.stack{flex:none;position:relative;height:420px}
.noti{position:absolute;left:0;width:750px;background:var(--surface);border-radius:var(--radius-lg);box-shadow:0 12px 30px rgba(11,27,58,.14),0 1px 2px rgba(11,27,58,.06);
      padding:22px 28px;display:flex;gap:20px;align-items:flex-start;color:var(--ink)}
.dot{flex:none;width:20px;height:20px;border-radius:999px;margin-top:6px}
.noti .w{flex:1}
.noti .from{display:flex;justify-content:space-between;font-size:22px;font-weight:600;color:var(--ink-3)}
.noti .msg{font-size:30px;font-weight:700;line-height:1.25;margin-top:6px}
.ticket{flex:none;align-self:flex-start;width:600px;margin-top:52px;background:var(--surface);color:var(--ink);padding:44px 44px 40px;position:relative;
        --z:16px;
        -webkit-mask:conic-gradient(from -45deg at bottom,#0000,#000 1deg 89deg,#0000 90deg) 50% 100%/calc(2*var(--z)) 51% repeat-x,
                     conic-gradient(from 135deg at top,#0000,#000 1deg 89deg,#0000 90deg) 50% 0/calc(2*var(--z)) 51% repeat-x;
        filter:drop-shadow(0 18px 30px rgba(0,0,0,.3))}
.ticket .th{display:flex;justify-content:space-between;align-items:center;border-bottom:2px dashed var(--line-strong);padding-bottom:16px;margin-bottom:8px}
.ticket .th b{font-family:var(--font-display);font-weight:800;font-size:30px}
.ticket .r{display:flex;justify-content:space-between;font-size:30px;font-weight:500;color:var(--ink-2);padding:7px 0}
.ticket .more{color:var(--ink-3);font-size:30px;padding:0 0 4px;letter-spacing:4px}
.ticket .tot{display:flex;justify-content:space-between;border-top:2px dashed var(--line-strong);margin-top:10px;padding-top:18px;
             font-family:var(--font-display);font-weight:800;font-size:36px;color:var(--ink)}
/* ---------- C · panel de resultados ---------- */
.g22{flex:none;display:grid;grid-template-columns:1fr 1fr;gap:20px}
.rcard{background:var(--surface);border-radius:var(--radius-lg);box-shadow:0 18px 40px rgba(2,8,23,.28);padding:28px 28px 26px;color:var(--ink);display:flex;flex-direction:column;min-height:218px}
.rcard svg{width:40px;height:40px;display:block;color:var(--brand)}
.rcard b{font-weight:700;font-size:30px;line-height:1.2;margin-top:16px;flex:1}
.pend{align-self:flex-start;font-size:24px;font-weight:700;background:var(--brand-soft);color:var(--brand);border-radius:var(--radius-pill);padding:6px 16px;margin-top:16px}
.tip{flex:none;margin-top:56px;background:var(--accent-soft);border-radius:var(--radius-lg);padding:34px 40px;display:flex;gap:26px;border:2px solid var(--accent)}
.tip .ic{flex:none;width:52px;height:52px;border-radius:999px;border:4px solid var(--accent);color:var(--accent);display:flex;align-items:center;justify-content:center;
         font-family:var(--font-display);font-weight:800;font-size:34px;margin-top:2px}
.tip b{display:block;font-family:var(--font-display);font-weight:800;font-size:36px;color:var(--ink)}
.tip p{margin:8px 0 0;font-size:38px;line-height:1.3;font-weight:500;color:var(--ink-2)}
/* ---------- D · alertas ---------- */
.alerts{flex:none;margin-top:44px}
.alr{display:flex;align-items:center;gap:22px;background:var(--surface);border-radius:var(--radius-md);padding:0 28px;height:78px;margin-bottom:12px;
     box-shadow:0 8px 22px rgba(11,27,58,.22);color:var(--ink)}
.alr b{flex:1;font-weight:700;font-size:30px}
.alr svg{width:30px;height:30px;color:var(--ink-3)}
.big-num{font-family:var(--font-display);font-weight:800;font-size:176px;line-height:.95;letter-spacing:-6px;color:#38BDF8;margin:0}
/* ---------- stories ---------- */
.st.split{background:linear-gradient(180deg,#38BDF8 0 800px,#0B1B3A 800px 100%)}
.sb .logo,.sb .logo .os{color:var(--on-brand)}
.st.split .logo{color:var(--brand)} .st.split .logo .os{color:var(--brand)}
.half{flex:none;display:flex;flex-direction:column;justify-content:center}
.etq.brand{background:var(--brand);color:var(--on-brand)}
.etq.white{background:var(--surface);color:var(--brand)}
.qcard{background:var(--surface);border-radius:var(--radius-xl);box-shadow:0 26px 60px rgba(11,27,58,.3);padding:64px 56px;margin-top:40px}
.btns{display:flex;gap:24px;margin-top:40px}
.btns span{flex:1;text-align:center;font-family:var(--font-display);font-weight:800;font-size:44px;border-radius:var(--radius-pill);padding:30px 0;box-shadow:0 12px 30px rgba(11,27,58,.2)}
.chat{background:var(--surface);border:1px solid var(--line);border-radius:var(--radius-xl);box-shadow:var(--shadow-lg);overflow:hidden;color:var(--ink)}
.chat-h{display:flex;align-items:center;gap:18px;padding:26px 32px;border-bottom:1px solid var(--line)}
.mav{flex:none;width:72px;height:72px;border-radius:999px;background:var(--brand);display:flex;align-items:center;justify-content:center}
.mav img{width:38px;height:38px}
.chat-h b{display:block;font-weight:800;font-size:32px} .chat-h div span{display:block;font-size:24px;color:var(--ink-3)}
.chat-b{padding:34px 32px 40px;background:var(--paper)}
.bub{max-width:640px;font-size:38px;line-height:1.3;font-weight:500;padding:24px 30px;border-radius:30px}
.bub.me{margin-left:auto;background:var(--accent);color:var(--on-brand);border-bottom-right-radius:8px}
.bub.bot{background:var(--surface);border:1px solid var(--line);color:var(--ink);border-bottom-left-radius:8px}
.botrow{display:flex;gap:16px;align-items:flex-end;margin-top:30px}
.botrow .mav{width:56px;height:56px} .botrow .mav img{width:30px;height:30px}
.chips{display:flex;gap:16px;margin:26px 0 0 72px}
.chips span{font-size:30px;font-weight:700;border-radius:var(--radius-pill);padding:14px 28px}

/* ---------- semana 2 · composición "tech" (Pinterest): decoración sin texto ---------- */
.s,.st{isolation:isolate}
.deco{position:absolute;z-index:-1;pointer-events:none;display:block}
.float{position:absolute;z-index:3;pointer-events:none;display:block;filter:drop-shadow(0 6px 10px rgba(11,27,58,.35))}
.dots-l{background-image:radial-gradient(#cbd5e1 2.4px,transparent 2.6px);background-size:26px 26px}
.dots-d{background-image:radial-gradient(rgba(231,238,251,.22) 2.4px,transparent 2.6px);background-size:26px 26px}
.glass{background:rgba(255,255,255,.95)!important;border:1px solid rgba(255,255,255,.75);-webkit-backdrop-filter:blur(8px);backdrop-filter:blur(8px)}
.bdeep .noti{box-shadow:0 12px 26px rgba(2,8,23,.32),0 1px 2px rgba(2,8,23,.2)}
.azul .alr{box-shadow:0 10px 26px rgba(11,27,58,.30)}
.bdeep .logo{color:var(--on-brand)} .bdeep .foot{color:var(--brand-soft)}
.cielo-w{color:#38BDF8}
.hl{position:relative}
.hlcur{position:absolute;right:-30px;bottom:-26px;width:52px;height:52px;filter:drop-shadow(0 6px 10px rgba(2,8,23,.4))}
.toggle{width:110px;height:60px;border-radius:999px;background:rgba(255,255,255,.18);border:1px solid rgba(255,255,255,.45)}
.toggle::after{content:"";position:absolute;right:6px;top:6px;width:46px;height:46px;border-radius:999px;background:#fff;box-shadow:0 4px 10px rgba(2,8,23,.3)}
.bento{flex:none;display:grid;grid-template-columns:1.12fr .88fr;gap:20px;margin-top:48px}
.bento .rcard{border-radius:24px;box-shadow:0 18px 40px rgba(11,27,58,.10),0 1px 2px rgba(11,27,58,.05);border:1px solid var(--line);min-height:206px}
.bento .rcard:nth-child(3){grid-column:1/2} 
.bento.alt{grid-template-columns:.88fr 1.12fr}
.ich{width:64px;height:64px;border-radius:18px;background:var(--accent-soft);display:flex;align-items:center;justify-content:center}
.ich svg{width:36px!important;height:36px!important}
.numgrad{-webkit-text-fill-color:transparent;background:linear-gradient(100deg,#38BDF8 0%,#E7EEFB 85%);-webkit-background-clip:text;background-clip:text}
"""

def sec(cls, sid, inner, style=''):
    return b1.section(cls, sid, inner, style)

def doc(title, sections):
    return b1.doc(title, sections).replace('</style>', EXTRA2 + '</style>', 1)

def foot_swipe(color_cls=''):
    return f'<div class="foot"><span>@paz.os_mx</span><span class="swipe">Desliza {ARROW}</span></div>'

ICONS = {
 'box': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M21 8 12 3 3 8v8l9 5 9-5V8z"/><path d="M3 8l9 5 9-5M12 13v8"/></svg>',
 'pause': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/></svg>',
 'cash': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><rect x="3" y="6" width="18" height="12" rx="2"/><circle cx="12" cy="12" r="2.5"/><path d="M6 9.5v5M18 9.5v5"/></svg>',
 'flag': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="9"/><circle cx="12" cy="12" r="5"/><circle cx="12" cy="12" r="1.2"/></svg>',
}
ARR = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><path d="M4 12h16M14 6l6 6-6 6"/></svg>'


SPARK_P = 'M12 0C12.9 7.2 16.8 11.1 24 12 16.8 12.9 12.9 16.8 12 24 11.1 16.8 7.2 12.9 0 12 7.2 11.1 11.1 7.2 12 0Z'
def spark(x, y, size, color, op=1):
    return f'<svg class="deco" style="left:{x}px;top:{y}px;width:{size}px;height:{size}px;opacity:{op}" viewBox="0 0 24 24"><path d="{SPARK_P}" fill="{color}"/></svg>'
def rings(cx, cy, color, w=1080, h=1350, n=7, step=95, r0=120):
    cs = ''.join(f'<circle cx="{cx}" cy="{cy}" r="{r0+i*step}" fill="none" stroke="{color}" stroke-width="1.6"/>' for i in range(n))
    return f'<svg class="deco" style="left:0;top:0;width:{w}px;height:{h}px" viewBox="0 0 {w} {h}">{cs}</svg>'
def dots(x, y, w, h, kind='l'):
    return f'<div class="deco dots-{kind}" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;-webkit-mask:radial-gradient(closest-side,#000 40%,transparent);mask:radial-gradient(closest-side,#000 40%,transparent)"></div>'
def cursor(x, y, size=54):
    return (f'<svg class="float" style="left:{x}px;top:{y}px;width:{size}px;height:{size}px" viewBox="0 0 24 24">'
            '<path d="M4 2.5 19.5 11l-6.6 1.9L10 19.6Z" fill="#fff" stroke="#0B1B3A" stroke-width="1.6" stroke-linejoin="round"/></svg>')
def toggle(x, y):
    return f'<span class="deco toggle" style="left:{x}px;top:{y}px;z-index:-1"></span>'

def mk():
    out = {}
    # ======================= A · Selector de perfiles =======================
    perf = [('CT', 'El que cuenta tres veces', 'Por si acaso', 'Desconfiado'),
            ('LS', 'El de la libreta sagrada', 'Nadie la toca', 'Clásico'),
            ('PM', 'El que lo deja para mañana', 'Total, mañana cuadra', 'Optimista'),
            ('RC', 'El que le reza a la calculadora', 'Que dé, que dé', 'Creyente'),
            ('5M', 'El que cierra en 5 minutos', 'Y se va a cenar', 'En calma')]
    rows = ''.join(f'<div class="prow"><span class="av">{a}</span><div class="pinfo">{t("b","",n)}{t("span","",s)}</div>'
                   f'{t("span","pill on" if i == 4 else "pill", p)}</div>' for i, (a, n, s, p) in enumerate(perf))
    A1 = sec('s color', 's1', f'''{top(None)}
  <div class="content">
    {t("h1","h1","¿Qué tipo de<br>dueño eres?","font-size:104px;letter-spacing:-3.5px")}
    {t("p","serif","al cerrar la caja","margin-top:18px;font-size:56px;color:var(--brand)")}
  </div>
  <div class="modal mock glass">{t("div","modal-h","Elige tu perfil")}{rows}</div>
  {spark(842, 236, 46, '#fff')}{spark(910, 330, 24, '#fff', .8)}{dots(700, 1150, 380, 200, 'l')}
  {cursor(905, 1046)}
  {foot_swipe()}''', f'background:radial-gradient(circle at 96% 4%,rgba(255,255,255,.55),rgba(255,255,255,0) 40%),{CIELO};justify-content:flex-start;padding-top:200px')
    A2 = sec('s light', 's2', f'''{top(2)}
  <div class="ficha mock">
    <div class="ficha-top"><span class="av big">CT</span>{t("span","pill big","Desconfiado")}</div>
    {t("h2","h2","El que cuenta tres veces","font-size:72px;margin-top:30px;letter-spacing:-1.5px")}
  </div>
  <div class="content" style="display:flex;flex-direction:column">
    {t("p","lbl","Síntomas:")}
    <ul class="sint">
      <li>{t("span","","Cuenta los billetes, luego otra vez, luego le pide a alguien más.")}</li>
      <li>{t("span","","Su frase: «nomás para estar seguros».")}</li>
      <li>{t("span","","Cierra a las 9. Se va a las 10.")}</li>
    </ul>
    {t("span","pill warn","Nivel de estrés: alto")}
  </div>
  {spark(900, 1070, 40, '#38BDF8')}
  {b1.foot()}''', 'background-image:radial-gradient(circle at 100% 0%,rgba(56,189,248,.20),rgba(56,189,248,0) 40%),url(../../kit/tex/textura-puntos-claro.png);justify-content:flex-start;padding-top:210px')
    out['A'] = (A1, A2)

    # ======================= B · Notificaciones =======================
    notis = [('var(--accent)', 'Proveedor', 'Tu pago de $3,200 vence hoy', '8:02', 0, -1.6, 0),
             ('#38BDF8', 'Banco', 'Cargo de $180. ¿Y esto qué fue?', '11:47', 60, 1.2, 132),
             ('var(--brand)', 'Recordatorio', 'Pagar la luz del local', '18:30', 26, -0.6, 264)]
    stack = ''.join(f'<div class="noti glass" style="left:{x}px;top:{y}px;transform:rotate({r}deg);z-index:{3-i}">'
                    f'<span class="dot" style="background:{c}"></span><div class="w"><div class="from"><span>{t("span","",f)}</span><span>{t("span","",h)}</span></div>'
                    f'{t("div","msg",m)}</div></div>' for i, (c, f, m, h, x, r, y) in enumerate(notis))
    B1 = sec('s dark bdeep', 's1', f'''{top(None)}
  <div class="content">
    {t("h1","h1",'Sabemos lo que es administrar los <span class="cielo-w">gastos</span>',"font-size:96px;letter-spacing:-3px;line-height:1.02;color:var(--on-brand)")}
    {t("p","serif","y que todo llegue el mismo día","margin-top:16px;font-size:56px;color:var(--brand-soft)")}
  </div>
  <div class="stack mock" style="margin-top:40px;height:380px">{stack}</div>
  <div class="content" style="margin-top:28px">{t("p","serif","No estás solo. Hay forma de que no te tomen por sorpresa.","font-size:56px;color:var(--on-brand)")}</div>
  {rings(1080, 0, 'rgba(231,238,251,.09)')}{spark(930, 520, 34, '#38BDF8')}{spark(880, 1140, 22, '#E7EEFB', .7)}
  {b1.foot()}''', f'background:radial-gradient(circle at 100% 58%,rgba(56,189,248,.38),rgba(56,189,248,0) 42%),linear-gradient(160deg,{MARINO} 0%,#0A4BD6 70%,{AZUL} 100%);color:var(--on-brand);justify-content:flex-start;padding-top:200px')
    items = [('Café', '45'), ('Gasolina', '300'), ('Bolsas', '80'), ('Propina', '50'), ('Refresco', '30'), ('Envío', '120')]
    tk = ('<div class="ticket mock"><div class="th" style="justify-content:flex-end"><span class="tag-ej">EJEMPLO</span></div>' +
          ''.join(f'<div class="r"><span>{a}</span><span>{v}</span></div>' for a, v in items) +
          '<div class="more">· · ·</div><div class="tot"><span>Total del mes:</span><span>$1,860</span></div></div>')
    B2 = sec('s dark tex-grano', 's2', f'''{top(2)}
  <div class="content">
    {t("h2","h2","Los gastos hormiga")}
    {t("p","body","$45 de aquí, $80 de allá. Ninguno parece grave… hasta que sumas el mes.")}
  </div>
  {tk}
  {b1.foot()}''', 'justify-content:flex-start')
    out['B'] = (B1,)   # imagen única: B2 queda fuera por indicación del cliente

    # ======================= C · Panel de resultados =======================
    cards = [('box', 'Inventario físico vs. registrado'), ('pause', 'Lo que no se movió'),
             ('cash', 'Cuentas por cobrar'), ('flag', 'Metas de enero')]
    g = ''.join(f'<div class="rcard">{ICONS[i]}{t("b","",l)}{t("span","pend","Pendiente")}</div>' for i, l in cards)
    g = ''.join(f'<div class="rcard"><span class="ich">{ICONS[i]}</span>{t("b","",l)}{t("span","pend","Pendiente")}</div>' for i, l in cards)
    C1 = sec('s light', 's1', f'''{top(None)}
  <div class="content">
    {t("h1","h1",'Cierra el año<br><span class="hl acc-box">en orden</span>',"font-size:100px;letter-spacing:-3.5px;line-height:1.14")}
    {t("p","serif","4 cosas antes del 31","margin-top:18px;font-size:56px;color:var(--ink-2)")}
  </div>
  <div class="bento mock">{g}</div>
  {spark(850, 250, 44, '#38BDF8')}{spark(916, 340, 22, '#0A66FF', .55)}{dots(640, 1120, 440, 230, 'l')}
  {foot_swipe()}''', 'background:radial-gradient(circle at 100% 0%,rgba(56,189,248,.30),rgba(56,189,248,0) 42%),linear-gradient(180deg,#E6F0FF 0%,#F8FAFC 75%);justify-content:flex-start;padding-top:200px')
    C2 = sec('s light tex-resplandor', 's2', f'''{top(2)}
  <div class="content">
    {t("h2","h2",'<span class="acc">1.</span> Cuenta lo que hay')}
    {t("p","body","Compara tu inventario físico contra lo que dice tu registro. La diferencia es dinero que no sabías dónde estaba.")}
  </div>
  {spark(890, 1080, 40, '#38BDF8')}<div class="tip"><span class="ic">i</span><div>{t("b","","Tip")}{t("p","","Hazlo un día con el negocio cerrado y en equipo: uno cuenta, otro anota.")}</div></div>
  {b1.foot()}''')
    out['C'] = (C1, C2)

    # ======================= D · Alertas =======================
    al = ['No saber cuánto ganas de verdad', 'Gastos que no anotas', 'Inventario a ojo', 'Pagos que te sorprenden', 'Que todo dependa de ti']
    lst = ''.join(f'<div class="alr glass"><span class="dot" style="margin:0;background:var(--{"accent" if i % 2 == 0 else "brand"})"></span>{t("b","",a)}{ARR}</div>'
                  for i, a in enumerate(al))
    D1 = sec('s azul', 's1', f'''{top(None)}
  <div class="content">
    {t("h1","h1",'5 cosas que hacen <span class="hl white-box">quebrar<svg class="hlcur" viewBox="0 0 24 24"><path d="M4 2.5 19.5 11l-6.6 1.9L10 19.6Z" fill="#fff" stroke="#0B1B3A" stroke-width="1.6" stroke-linejoin="round"/></svg></span> un negocio',"font-size:96px;letter-spacing:-3px;line-height:1.14")}
    {t("p","serif","y que sí puedes controlar","margin-top:18px;font-size:56px;color:var(--on-brand)")}
  </div>
  <div class="alerts mock">{lst}</div>
  {rings(1080, 1350, 'rgba(248,250,252,.10)', n=8, step=100, r0=160)}{toggle(850, 1112)}{spark(930, 360, 30, '#E7EEFB', .8)}
  {foot_swipe()}''', 'background:radial-gradient(circle at 0% 100%,rgba(11,27,58,.35),rgba(11,27,58,0) 45%),radial-gradient(circle at 100% 0%,rgba(56,189,248,.22),rgba(56,189,248,0) 35%),linear-gradient(160deg,#0A4BD6 0%,#0A66FF 100%);justify-content:flex-start;padding-top:200px')
    D2 = sec('s dark tex-grano', 's2', f'''{top(2)}
  <div class="content">
    {t("p","big-num numgrad","1.4<br>millones")}
    {t("p","body","de establecimientos cerraron en México entre mayo de 2019 y mayo de 2023.","color:var(--on-brand);margin-top:36px")}
    {t("p","serif","Hay cosas que no controlas. Estas cinco sí.","margin-top:44px;color:var(--brand-soft)")}
  </div>
  {rings(1080, 0, 'rgba(231,238,251,.07)', n=7, step=90, r0=110)}{spark(890, 300, 36, '#38BDF8')}
  <div class="foot" style="align-items:flex-end"><span>@paz.os_mx</span>{t("span","",'Fuente: INEGI, Estudio sobre<br>la Demografía de los Negocios 2023',"text-align:right")}</div>''')
    out['D'] = (D1, D2)

    # ======================= Stories =======================
    Sa = sec('st split', 's1', f'''{top(None)}
  <div class="half content" style="height:440px">
    {t("span","etq brand","EXPECTATIVA")}
    {t("h2","h2","Cierro a las 9 y me voy a cenar.","margin-top:28px;font-size:84px;color:var(--ink)")}
  </div>
  <div class="half content" style="margin-top:64px;color:var(--on-brand)">
    {t("span","etq","REALIDAD")}
    {t("h2","h2","11:40 p.m. Sigo contando monedas.","margin-top:28px;font-size:84px")}
  </div>
  <div class="content" style="margin-top:28px;color:var(--on-brand)">{t("p","serif","¿Te ha pasado?","font-size:56px;color:var(--brand-soft)")}</div>
  <div class="hole" style="height:420px;margin-top:24px"></div>
  {spark(900, 420, 44, '#fff')}{spark(960, 520, 22, '#fff', .8)}{rings(1080, 1920, 'rgba(231,238,251,.08)', 1080, 1920, 8, 110, 180)}''')
    Sb = sec('st sb', 's2', f'''{top(None)}
  <div class="st-c content">
    {t("span","etq white","MITO O REALIDAD")}
    <div class="qcard">{t("h2","h2","Si vendo mucho, gano mucho.","font-size:92px;color:var(--ink)")}</div>
    <div class="btns">{t("span","","Mito","background:var(--brand);color:var(--on-brand)")}{t("span","","Realidad","background:var(--surface);color:var(--brand)")}</div>
  </div>
  <div class="hole" style="height:460px"></div>
  {rings(0, 1920, 'rgba(248,250,252,.14)', 1080, 1920, 8, 110, 180)}{spark(890, 430, 40, '#fff')}{spark(950, 520, 20, '#fff', .8)}''', 'background:linear-gradient(180deg,#0A66FF 0%,#38BDF8 100%);color:var(--on-brand)')
    iso = '<img src="../../kit/assets/pazos-isotipo.svg" alt="">'
    Sc = sec('st light tex-resplandor', 's3', f'''{top(None)}
  <div class="st-c content">
    <div class="chat mock">
      <div class="chat-h"><span class="mav">{iso}</span><div><b>Maurice</b><span>tu asistente de IA</span></div><span class="tag-ej" style="margin-left:auto">EJEMPLO</span></div>
      <div class="chat-b">
        {t("div","bub me","Maurice, ¿por dónde empiezo?")}
        <div class="botrow"><span class="mav">{iso}</span>{t("div","bub bot","Te enseño dónde está cada cosa y te digo cómo va tu negocio. ¿Empezamos?")}</div>
        <div class="chips">{t("span","","Sí, enséñame","background:var(--accent);color:var(--on-brand)")}{t("span","","Ahora no","background:var(--surface-2);color:var(--ink-2)")}</div>
      </div>
    </div>
  </div>''')
    out['S'] = (Sa, Sb, Sc)
    return out

if __name__ == '__main__':
    b1.USED.clear()
    P = mk()
    B = '/home/claude/pazos/semana2/build/'
    open(B + 'posts.html', 'w').write(doc('PazOS · Propuesta semana 2 · posts', [s for k in 'ABCD' for s in P[k]]))
    open(B + 'stories.html', 'w').write(doc('PazOS · Propuesta semana 2 · stories', list(P['S'])))
    used = list(b1.USED)
    json.dump(used, open(B + 'expected.json', 'w'), ensure_ascii=False)
    # cotejo palabra por palabra contra el brief
    bn = BRIEF.replace('\n', ' ')
    miss = [u for u in used if u not in bn and u not in ('Fuente: INEGI, Estudio sobre la Demografía de los Negocios 2023','No estás solo. Hay forma de que no te tomen por sorpresa.')]
    print('textos', len(used), 'no encontrados en brief:', miss)
    print('fuente en brief:', 'Fuente: INEGI, Estudio sobre la Demografía de los Negocios 2023' in bn)
