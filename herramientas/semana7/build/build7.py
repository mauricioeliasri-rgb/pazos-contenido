"""Semana 7 (sáb 2 – vie 8 ene 2027): 2 plantillas nuevas (Agenda del dueño, Matriz de permisos) + 1 story.
Reutiliza los ayudantes de la semana 2 (build2/build_final) y la semana 3 (build3) a través del módulo base (base1.py),
igual que la semana 4.
"""
import sys, json, re, html as _html
from html.parser import HTMLParser

B = '/home/claude/pazos/semana7/build/'
sys.path.insert(0, B)
import base1
sys.modules['build'] = base1            # build2.py hace `import build as b1`
sys.path.insert(1, '/home/claude/pazos/semana2/build')
sys.path.insert(2, '/home/claude/pazos/semana3/build')
import build2 as P2
import build_final as F2
import build3 as P3

b1, t, top, plain = P2.b1, P2.t, P2.top, P2.plain
spark, rings, dots, sec = P2.spark, P2.rings, P2.dots, P2.sec
foot_swipe, cursor = P2.foot_swipe, P2.cursor
CHECK_SVG = P3.CHECK_SVG
LIGHT_P = F2.LIGHT_P            # interiores claros: puntos + resplandor cielo

GUION = open('/home/claude/pazos-contenido/herramientas/semana7/guion_semana7.md').read()

# ------------------------------------------------------------------ fondos (guion)
BG_LUN = ('background-image:radial-gradient(circle at 100% 0%,rgba(10,102,255,.20),rgba(10,102,255,0) 46%),'
          'url(../../kit/tex/textura-cuadricula-claro.png)')                                  # paper + cuadrícula + resplandor azul
BG_JUE1 = ('background:radial-gradient(circle at 100% 0%,rgba(56,189,248,.34),rgba(56,189,248,0) 44%),'
           'linear-gradient(170deg,#E6F0FF 0%,#EEF4FD 45%,#F8FAFC 100%)')                     # hielo -> claro + resplandor cielo
BG_JUE6 = ('background:radial-gradient(circle at 100% 0%,rgba(56,189,248,.18),rgba(56,189,248,0) 40%),'
           'linear-gradient(160deg,#0B1B3A 0%,#0B1B3A 55%,#16305F 100%)')                     # marino (cierre)
BG_ST = ('background:radial-gradient(circle at 100% 100%,rgba(255,255,255,.28),rgba(255,255,255,0) 40%),'
         'linear-gradient(180deg,#0A66FF 0%,#0A66FF 26%,#38BDF8 100%)')                       # azul -> cielo


def svg(paths, sw=2):
    return (f'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="{sw}" stroke-linecap="round" '
            f'stroke-linejoin="round" aria-hidden="true">{paths}</svg>')


PERSON = svg('<circle cx="12" cy="8" r="4"/><path d="M4 21c0-4.4 3.6-7 8-7s8 2.6 8 7"/>', 2)
I_CAL = svg('<rect x="3.5" y="5" width="17" height="15.5" rx="2.5"/><path d="M3.5 10h17M8 3v4M16 3v4"/>')
I_LOCK = svg('<rect x="5" y="11" width="14" height="10" rx="2"/><path d="M8 11V8a4 4 0 0 1 8 0v3"/>', 2.4)
I_CHECK = CHECK_SVG.replace('<svg ', '<svg aria-hidden="true" ')

CSS = r"""
/* ====================== semana 7 ====================== */
@font-face{font-family:"PazOS Simbolos";font-style:normal;font-weight:400 900;font-display:block;src:url(fonts/pazos-simbolos.ttf) format("truetype");unicode-range:U+2713,U+2715}
:root{--font-sans:"Manrope","PazOS Simbolos",system-ui,sans-serif;--font-display:"Manrope","PazOS Simbolos",system-ui,sans-serif}
.s .top{top:126px}
.s .foot{bottom:126px}
.s{padding:216px var(--ig-margen) 200px}
.st .top{top:256px}
.dark .logo .os{color:#38BDF8}
.h1,.h2{text-wrap:balance}
.content.col{display:flex;flex-direction:column}
.cielo-n{color:#38BDF8}

/* ---------- Agenda del dueño ---------- */
.agd{flex:none;margin-top:34px;background:rgba(255,255,255,.95);border:1px solid rgba(255,255,255,.8);border-radius:28px;padding:22px 30px 14px;
     box-shadow:0 26px 60px rgba(11,27,58,.16),0 1px 2px rgba(11,27,58,.06);-webkit-backdrop-filter:blur(8px);backdrop-filter:blur(8px);color:var(--ink)}
.agd-h{display:flex;align-items:center;gap:18px;padding:2px 8px 14px}
.agd-h .ich{width:58px;height:58px;border-radius:16px;color:var(--accent)}
.agd-h b{font-family:var(--font-display);font-weight:800;font-size:36px;letter-spacing:-.5px;color:var(--ink)}
.ar{position:relative;display:flex;align-items:center;gap:26px;height:80px;padding:0 8px;border-top:1px solid var(--line)}
.ar .hr{flex:none;width:118px;font-size:32px;font-weight:700;color:var(--ink-3);font-variant-numeric:tabular-nums;line-height:1.2}
.ar .tk{flex:1;font-size:36px;font-weight:700;color:var(--ink);line-height:1.2;white-space:nowrap}
.ar .rail{flex:none;width:6px;height:46px;border-radius:3px;background:var(--accent)}
.ar:nth-child(odd) .rail{background:#38BDF8}
.tu{flex:none;display:inline-flex;align-items:center;gap:10px;font-size:30px;font-weight:800;line-height:1.2;background:var(--brand-soft);color:var(--brand);
    border-radius:999px;padding:9px 22px 9px 10px}
.tu i{display:block;width:34px;height:34px;border-radius:999px;background:var(--brand);color:#fff;display:flex;align-items:center;justify-content:center}
.tu i svg{width:22px;height:22px}

/* ---------- Matriz de permisos ---------- */
.mtx{flex:none;margin-top:52px;background:rgba(255,255,255,.95);border:1px solid rgba(255,255,255,.8);border-radius:28px;padding:18px 26px 16px;
     box-shadow:0 26px 60px rgba(11,27,58,.16),0 1px 2px rgba(11,27,58,.06);color:var(--ink);position:relative}
.mtx-g{display:grid;grid-template-columns:184px repeat(3,1fr);align-items:center}
.mtx-g > *{height:96px;display:flex;align-items:center;justify-content:center;border-top:1px solid var(--line)}
.mtx-g > .hd{height:78px;border-top:0;font-size:30px;font-weight:800;color:var(--ink-2);letter-spacing:-.2px}
.mtx-g > .hd.me{color:var(--brand)}
.mtx-g > .lb{justify-content:flex-start;padding-left:6px}
.mtx-g > .lb i{display:block;height:18px;border-radius:9px;background:var(--line-strong)}
.mtx-g > .lb.blank{border-top:0}
.ck{width:56px;height:56px;border-radius:999px;background:var(--accent);color:#fff;display:flex;align-items:center;justify-content:center;
    box-shadow:0 8px 18px rgba(10,102,255,.30)}
.ck svg{width:32px;height:32px}
.ck.no{background:transparent;border:3px dashed var(--line-strong);box-shadow:none}
.colhl{position:absolute;top:12px;bottom:12px;border-radius:20px;background:var(--accent-soft);z-index:0}
.mtx-g{position:relative;z-index:1}

.pw{flex:none;margin-top:52px;display:flex;align-items:center;gap:30px}
.avs{flex:none;display:flex}
.avs span{width:96px;height:96px;border-radius:999px;border:5px solid #F8FAFC;display:flex;align-items:center;justify-content:center;margin-left:-26px;
          box-shadow:0 10px 24px rgba(11,27,58,.14)}
.avs span:first-child{margin-left:0}
.avs span svg{width:48px;height:48px}
.avs .a1{background:var(--accent);color:#fff} .avs .a2{background:#38BDF8;color:var(--brand)} .avs .a3{background:var(--brand-soft);color:var(--brand)}
.pw .arr{flex:none;width:54px;height:54px;color:var(--ink-3)}
.pwf{flex:1;display:flex;align-items:center;gap:22px;height:104px;padding:0 30px;border-radius:999px;background:rgba(255,255,255,.96);border:1px solid var(--line);
     box-shadow:0 22px 50px rgba(11,27,58,.14)}
.pwf > svg{flex:none;width:40px;height:40px;color:var(--ink-3)}
.pwf .bul{display:flex;gap:14px}
.pwf .bul i{display:block;width:20px;height:20px;border-radius:999px;background:var(--ink)}
.pwf .caret{flex:none;width:4px;height:48px;border-radius:2px;background:var(--accent);margin-left:-6px}

.prof{flex:none;margin-top:48px;background:rgba(255,255,255,.95);border:1px solid rgba(255,255,255,.8);border-radius:28px;padding:30px 32px 32px;
      box-shadow:0 26px 60px rgba(11,27,58,.14),0 1px 2px rgba(11,27,58,.06);color:var(--ink)}
.prof-h{display:flex;align-items:center;gap:22px;padding-bottom:26px;border-bottom:1px solid var(--line)}
.prof-h .av{width:84px;height:84px;background:var(--accent);color:#fff}
.prof-h .av svg{width:44px;height:44px}
.prof-h b{flex:1;font-family:var(--font-display);font-weight:800;font-size:44px;letter-spacing:-1px;color:var(--ink);line-height:1.1}
.lvl{flex:none;display:flex;gap:8px;align-items:flex-end}
.lvl i{display:block;width:16px;border-radius:5px;background:var(--line)}
.lvl i.on{background:var(--accent)}
.chs{display:grid;grid-template-columns:1fr 1fr;gap:16px;margin-top:26px}
.chp{display:flex;align-items:center;justify-content:center;height:84px;border-radius:999px;font-size:32px;font-weight:700;line-height:1.2;white-space:nowrap;padding:0 20px}
.chp.on{background:var(--brand-soft);color:var(--brand)}
.chp.off{background:var(--surface-2);color:var(--ink-3);border:2px dashed var(--line-strong)}

.shot{flex:none;margin-top:30px;background:rgba(255,255,255,.96);border:1px solid rgba(255,255,255,.75);border-radius:24px;overflow:hidden;
      box-shadow:0 30px 70px rgba(2,8,23,.55),0 2px 6px rgba(2,8,23,.3)}
.shot .bar2{height:44px;display:flex;align-items:center;gap:10px;padding:0 20px;border-bottom:1px solid var(--line);background:var(--surface)}
.shot .bar2 i{width:13px;height:13px;border-radius:999px;background:var(--line-strong);display:block}
.shot .bar2 u{display:block;margin-left:16px;height:16px;width:260px;border-radius:8px;background:var(--surface-2)}
.shot .crop{position:relative;overflow:hidden}
.shot .crop img{position:absolute;display:block}
.pie7{font-size:36px;font-weight:600;line-height:1.28;color:var(--brand-soft);margin:28px 0 0;text-wrap:balance}
.pie7 b{color:#38BDF8;font-weight:800}

/* ---------- story ---------- */
.stp7{background:rgba(255,255,255,.96);border:1px solid rgba(255,255,255,.8);border-radius:32px;padding:10px 40px;margin-top:40px;
      box-shadow:0 30px 70px rgba(11,27,58,.30);-webkit-backdrop-filter:blur(8px);backdrop-filter:blur(8px)}
.stp7 .stp{padding:22px 0;gap:30px}
.stp7 .stp .n{width:80px;height:80px;border-radius:22px;background:var(--accent);font-size:38px}
.stp7 .stp span.t{font-size:40px;line-height:1.22}
.emo{font-family:"Noto Color Emoji";font-weight:400;filter:brightness(0) invert(9%) sepia(40%) saturate(2400%) hue-rotate(205deg) brightness(90%)}
.tocalink{font-family:var(--font-display);font-weight:800;font-size:56px;letter-spacing:-1px;color:var(--brand);margin:0;line-height:1.2}
.hole{position:relative}
"""


def doc(title, sections):
    return P3.doc(title, sections).replace('</style>', CSS + '</style>', 1)


def acc(w): return f'<span class="acc">{w}</span>'
def cielo(w): return f'<span class="cielo-n">{w}</span>'


# ====================================================================== LUN 4 · Agenda del dueño (imagen única)
LUN_ROWS = [('8:00', 'Abrir la cortina'), ('9:30', 'Cobrar en caja'), ('12:00', 'Recibir al proveedor'),
            ('16:00', 'Cubrir el turno'), ('22:00', 'Hacer el corte')]


CUR_X, CUR_Y = 900, 1080


def mk_lun():
    rows = ''.join(f'<div class="ar">{t("span","hr",h)}<span class="rail"></span>{t("span","tk",k)}'
                   f'<span class="tu"><i>{PERSON}</i>{t("span","","Tú")}</span></div>' for h, k in LUN_ROWS)
    card = f'<div class="agd box"><div class="agd-h"><span class="ich">{I_CAL}</span>{t("b","","Hoy · lunes 4 de enero")}</div>{rows}</div>'
    return [sec('s light', 'lun1', f'''{top(None)}
  <div class="content">
    {t("h1","h1",f'Primer lunes del año: otra vez {acc("todo tú")}.',"font-size:92px;letter-spacing:-3.2px;line-height:1.04")}
    {t("p","serif","sabemos cómo se siente","margin-top:14px;font-size:58px;color:var(--ink-2)")}
  </div>
  {card}
  {cursor(CUR_X, CUR_Y)}{spark(872, 236, 46, '#0A66FF')}{spark(948, 318, 22, '#38BDF8')}{rings(1080, 0, 'rgba(10,102,255,.07)', n=6, step=90, r0=120)}
  {b1.foot()}''', BG_LUN + ';justify-content:flex-start;padding-top:214px')]


# ====================================================================== JUE 7 · Matriz de permisos
JUE_PERF = [
    ('Cajero', f'Cobra y ve {acc("sus ventas")}.', 'Lo que necesita para atender bien. Nada más.',
     ['Cobrar ✓', 'Sus ventas ✓', 'Gastos ✕', 'Resultados ✕'], 1),
    ('Encargado', f'Lo del cajero, más {acc("el corte")} de su turno.', 'Puede cerrar sin esperarte. Lo demás sigue siendo tuyo.',
     ['Cobrar ✓', 'Corte de caja ✓', 'Gastos ✕', 'Resultados ✕'], 2),
    ('Dueño', f'Tú ves {acc("todo")}.', 'Ventas de todos, gastos, proveedores y estado de resultados. Los números del negocio son tuyos.',
     ['Ventas de todos ✓', 'Gastos ✓', 'Proveedores ✓', 'Resultados ✓'], 4),
]


def matrix():
    cols = ['Cajero', 'Encargado', 'Dueño']
    on = [1, 2, 4]
    widths = [128, 96, 140, 110]
    g = '<span class="lb blank"></span>' + ''.join(t('span', 'hd me' if c == 'Dueño' else 'hd', c) for c in cols)
    for r in range(4):
        g += f'<span class="lb"><i style="width:{widths[r]}px"></i></span>'
        for k in range(3):
            g += f'<span><span class="ck">{I_CHECK}</span></span>' if r < on[k] else '<span><span class="ck no"></span></span>'
    # columna del dueño resaltada (sin texto)
    return f'<div class="mtx box"><span class="colhl" style="right:14px;width:200px"></span><div class="mtx-g">{g}</div></div>'


def lvl(n):
    hs = [22, 32, 42, 52]
    return '<span class="lvl" aria-hidden="true">' + ''.join(f'<i class="{"on" if i < n else ""}" style="height:{h}px"></i>' for i, h in enumerate(hs)) + '</span>'


def shot():
    # captura REAL de la demo (Personal), recortada al área de contenido: perfiles Administrador, Gerencia, Colaborador y Administrador de inventario
    W = 840; sx0, sy0, sw, sh = 195, 0, 600, 326
    k = W / sw
    return (f'<div class="shot"><div class="bar2"><i></i><i></i><i></i><u></u></div>'
            f'<div class="crop" style="width:{W}px;height:{sh * k:.0f}px"><img src="../../kit/assets/demo-personal-permisos.jpg" alt="" '
            f'style="width:{800 * k:.0f}px;height:{500 * k:.0f}px;left:{-sx0 * k:.0f}px;top:{-sy0 * k:.0f}px"></div></div>')


def mk_jue():
    J = []
    J.append(sec('s light on-hielo', 'jue1', f'''{top(1)}
  <div class="content">
    {t("h1","h1",f'Cajero, encargado o {acc("dueño")}',"font-size:100px;letter-spacing:-3.5px;line-height:1.02")}
    {t("p","serif","¿qué ve cada quien en tu negocio?","margin-top:20px;font-size:58px;color:var(--ink-2)")}
  </div>
  {matrix()}
  {spark(884, 446, 44, '#38BDF8')}{spark(954, 382, 22, '#0A66FF', .6)}{rings(1080, 0, 'rgba(10,102,255,.07)', n=6, step=90, r0=120)}
  {foot_swipe()}''', BG_JUE1 + ';justify-content:flex-start;padding-top:214px'))
    bul = ''.join('<i></i>' for _ in range(8))
    arrow = svg('<path d="M4 12h16M14 6l6 6-6 6"/>', 2.4)
    J.append(sec('s light', 'jue2', f'''{top(2)}
  <div class="content col">
    {t("h2","h2",f'La misma contraseña para todos <span class="acc nw">no es confianza</span>.',"font-size:80px;letter-spacing:-2.5px;line-height:1.06")}
    {t("p","body","Si todos entran con el mismo usuario, al cerrar no sabes quién cobró ni en qué turno se fue la diferencia.","margin-top:30px;font-size:44px")}
  </div>
  <div class="pw mock" aria-hidden="true">
    <div class="avs"><span class="a1">{PERSON}</span><span class="a2">{PERSON}</span><span class="a3">{PERSON}</span></div>
    <span class="arr">{arrow}</span>
    <div class="pwf">{I_LOCK}<span class="bul">{bul}</span><span class="caret"></span></div>
  </div>
  {spark(904, 1080, 36, '#38BDF8')}
  {foot_swipe()}''', LIGHT_P + ';justify-content:center'))
    for k, (name, ttl, body, chips, n) in enumerate(JUE_PERF):
        ch = ''.join(t('span', 'chp ' + ('on' if c.endswith('✓') else 'off'), c) for c in chips)
        deco = spark(906, 262, 36, '#38BDF8') if k % 2 == 0 else spark(130, 1092, 30, '#38BDF8', .9)
        J.append(sec('s light', f'jue{k + 3}', f'''{top(k + 3)}
  <div class="content col">
    {t("h2","h2",ttl,"font-size:84px;letter-spacing:-2.5px;line-height:1.06")}
    {t("p","body",body,"margin-top:28px;font-size:44px")}
  </div>
  <div class="prof box">
    <div class="prof-h"><span class="av">{PERSON}</span>{t("b","",name)}{lvl(n)}</div>
    <div class="chs">{ch}</div>
  </div>
  {deco}
  {foot_swipe()}''', LIGHT_P + ';justify-content:center'))
    J.append(sec('s dark', 'jue6', f'''{top(6)}
  <div class="content col">
    {t("h2","h2",f'En PazOS, cada quien con {cielo("su perfil")}.',"font-size:68px;letter-spacing:-2.5px;line-height:1.06")}
    {t("p","body","Colaborador, Gerencia o Administrador. Y los permisos se afinan uno por uno.","margin-top:18px;font-size:38px;color:var(--brand-soft)")}
  </div>
  {shot()}
  <div class="content col">
    {t("p","pie7","Comenta <b>ADMINISTRACIÓN</b> y te mandamos la demo de 14 días.")}
  </div>
  {rings(1080, 1350, 'rgba(231,238,251,.08)', n=8, step=95, r0=140)}{spark(904, 250, 36, '#38BDF8')}{spark(966, 330, 18, '#E7EEFB', .7)}
  {b1.foot()}''', BG_JUE6 + ';justify-content:flex-start;padding-top:206px'))
    return J


# ====================================================================== MIÉ 6 · Story
def mk_story():
    steps = ['Entra a la demo', 'Elige tu perfil: dueño o empleado', 'Haz una venta de prueba con cada usuario']
    st = ''.join(f'<div class="stp"><span class="n">{i + 1}</span>{t("span","",s)}</div>' for i, s in enumerate(steps))
    return [sec('st azul', 'mie6', f'''{top(None)}
  <div class="st-c content">
    {t("h2","h2",f'Empieza enero con tu equipo <span class="hl white-box">en orden</span>.',"font-size:94px;letter-spacing:-3.2px;line-height:1.1;color:var(--on-brand)")}
    {t("p","body","Prueba PazOS 14 días, sin costo, en 3 pasos:","margin-top:26px;font-size:42px;color:var(--on-brand)")}
  </div>
  <div class="stp7 box">{st}</div>
  <div class="st-c content" style="margin-top:48px">
    {t("p","tocalink",'Toca el link <span class="emo">👇</span>')}
  </div>
  <div class="hole" style="height:310px;margin-top:20px"></div>
  {spark(880, 300, 44, '#fff')}{spark(952, 384, 22, '#E7EEFB', .85)}{rings(0, 1920, 'rgba(255,255,255,.20)', 1080, 1920, 7, 110, 180)}''', BG_ST)]


# ====================================================================== extracción de textos (.t) en orden del documento
class TextGrab(HTMLParser):
    VOID = {'img', 'br', 'hr', 'input', 'meta', 'link', 'path', 'circle', 'rect', 'line'}

    def __init__(self):
        super().__init__(); self.stack = []; self.out = []; self.depth_t = []

    def handle_starttag(self, tag, attrs):
        if tag in self.VOID and tag != 'br':
            return
        if tag == 'br':
            for d in self.depth_t: self.out[d][1].append(' ')
            return
        cls = dict(attrs).get('class', '') or ''
        is_t = 't' in cls.split()
        self.stack.append((tag, is_t))
        if is_t:
            self.out.append([tag, []]); self.depth_t.append(len(self.out) - 1)

    def handle_endtag(self, tag):
        if tag in self.VOID:
            return
        while self.stack:
            tg, is_t = self.stack.pop()
            if is_t: self.depth_t.pop()
            if tg == tag: break

    def handle_data(self, data):
        if self.stack and any(tg in ('svg', 'style', 'title') for tg, _ in self.stack):
            return
        for d in self.depth_t[-1:]:
            self.out[d][1].append(data)


def texts_of(html):
    g = TextGrab(); g.feed(html[html.index('<body>'):])
    return [re.sub(r'\s+', ' ', _html.unescape(''.join(x))).strip() for _, x in g.out]


def guion_quotes(sections=('## LUN 4', '## MIÉ 6', '## JUE 7')):
    """Textos entre comillas "..." de las secciones de las piezas (sin captions ni sticker)."""
    out, keep = [], False
    for line in GUION.split('\n'):
        s = line.strip()
        if s.startswith('## '): keep = s.startswith(sections)
        if s.startswith('Caption:'): keep = False
        if not keep or s.startswith('- Sticker'): continue
        out += re.findall(r'"([^"]+)"', s)
    return out


GUION_EXCLUIR = {'todo tú', 'Agenda del dueño', 'Matriz de permisos', 'Prueba la demo'}

if __name__ == '__main__':
    pieces = {'lun04': ('Lun 4 · Agenda del dueño', mk_lun()), 'jue07': ('Jue 7 · Matriz de permisos', mk_jue()),
              'stories': ('Mié 6 · Story', mk_story())}
    exp = {}
    for k, (title, secs) in pieces.items():
        html = doc('PazOS · ' + title, secs)
        open(B + k + '.html', 'w').write(html)
        exp[k] = texts_of(html)
    json.dump(exp, open(B + 'expected7.json', 'w'), ensure_ascii=False, indent=1)
    g = GUION.replace('\n', ' ')
    allt = [x for v in exp.values() for x in v]
    miss = [x for x in allt if x not in g]
    print('textos', len(allt), '| no encontrados tal cual en el guion:', miss)
    q = [x for x in guion_quotes() if x not in GUION_EXCLUIR]
    sin_usar = [x for x in q if not any(x == a for a in allt)]
    print('comillas del guion sin usar:', sin_usar)
    print('rayas largas:', [x for x in allt if '—' in x])
