"""Semana 4 (sáb 12 – vie 18 dic 2026): 4 plantillas nuevas (Diccionario, Pagos de la quincena, Pasos, Solo lo sabe) + 3 stories.
Reutiliza los ayudantes de la semana 2 (build2/build_final) y la semana 3 (build3) a través del módulo base reconstruido (base1.py).
"""
import sys, json, re, html as _html
from html.parser import HTMLParser

B = '/home/claude/pazos/semana4/build/'
sys.path.insert(0, B)
import base1
sys.modules['build'] = base1            # build2.py hace `import build as b1` (semana1/build ya no existe)
sys.path.insert(1, '/home/claude/pazos/semana2/build')
sys.path.insert(2, '/home/claude/pazos/semana3/build')
import build2 as P2
import build_final as F2
import build3 as P3

b1, t, top, plain = P2.b1, P2.t, P2.top, P2.plain
spark, rings, dots, sec, ARR, ARROW = P2.spark, P2.rings, P2.dots, P2.sec, P2.ARR, P2.ARROW
foot_swipe, cursor = P2.foot_swipe, P2.cursor
CUR, CHECK_SVG = P3.CUR, P3.CHECK_SVG
LIGHT_R, LIGHT_P, CALMA, DEEP = P3.LIGHT_R, F2.LIGHT_P, P3.CALMA, P3.DEEP

GUION = open('/home/claude/pazos/semana4/guion_semana4.md').read()

# ------------------------------------------------------------------ fondos (guion)
BG_SAB_PORTADA = 'background-image:url(../../kit/tex/textura-resplandor-claro.png)'           # claro: paper + resplandor
BG_LUN = CALMA                                                                                # marino con textura calma
BG_CIELO = ('background:radial-gradient(circle at 96% 4%,rgba(255,255,255,.62),rgba(255,255,255,0) 42%),'
            'radial-gradient(circle at 0% 100%,rgba(255,255,255,.18),rgba(255,255,255,0) 38%),#38BDF8')  # portada-cielo con brillo blanco
BG_JUE = 'background:linear-gradient(155deg,#0B1B3A 12%,#0A66FF 100%)'                        # brand -> accent
BG_MARINO = 'background:#0B1B3A'
BG_CIERRE_JUE = 'background:radial-gradient(circle at 100% 0%,rgba(56,189,248,.20),rgba(56,189,248,0) 40%),linear-gradient(160deg,#0B1B3A 0%,#16305F 100%)'
BG_ST_DOM = 'background:radial-gradient(circle at 100% 0%,rgba(56,189,248,.28),rgba(56,189,248,0) 40%),linear-gradient(180deg,#E6F0FF 0%,#F8FAFC 78%)'
BG_ST_MIE = BG_CIELO
BG_ST_VIE = 'background:linear-gradient(180deg,#0B1B3A 0%,#0B1B3A 22%,#0A66FF 100%)'

# ------------------------------------------------------------------ íconos (sin texto)
def svg(paths, sw=2):
    return (f'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="{sw}" stroke-linecap="round" '
            f'stroke-linejoin="round" aria-hidden="true">{paths}</svg>')
MAG = svg('<circle cx="10.5" cy="10.5" r="6.5"/><path d="M15.5 15.5 21 21"/>', 2.4)
PERSON = svg('<circle cx="12" cy="8" r="4"/><path d="M4 21c0-4.4 3.6-7 8-7s8 2.6 8 7"/>', 2)
I_USERS = svg('<circle cx="9" cy="8" r="3.5"/><path d="M2.5 20c0-3.6 2.9-6 6.5-6s6.5 2.4 6.5 6"/><path d="M16 4.6a3.5 3.5 0 0 1 0 6.8M18 14.3c2.1.7 3.5 2.6 3.5 5.7"/>')
I_GIFT = svg('<rect x="3" y="8" width="18" height="5" rx="1"/><path d="M5 13v8h14v-8M12 8v13"/><path d="M12 8c-1.5-3.5-6-4-6-1.2C6 8 9 8 12 8zM12 8c1.5-3.5 6-4 6-1.2C18 8 15 8 12 8z"/>')
I_BOX = P2.ICONS['box'].replace('<svg ', '<svg aria-hidden="true" ')
I_STORE = svg('<path d="M3 10 4.5 4h15L21 10"/><path d="M3 10c0 1.7 1.3 3 3 3s3-1.3 3-3c0 1.7 1.3 3 3 3s3-1.3 3-3c0 1.7 1.3 3 3 3s3-1.3 3-3"/><path d="M5 13v8h14v-8M10 21v-5h4v5"/>')
I_WALLET = svg('<path d="M4 7h14a2 2 0 0 1 2 2v10a2 2 0 0 1-2 2H6a2 2 0 0 1-2-2V7z"/><path d="M4 7l11-3.5V7"/><circle cx="16" cy="14" r="1.4"/>')
I_LOCK = svg('<rect x="5" y="11" width="14" height="10" rx="2"/><path d="M8 11V8a4 4 0 0 1 8 0v3"/>', 2.4)
I_CAL = svg('<rect x="3.5" y="5" width="17" height="15.5" rx="2.5"/><path d="M3.5 10h17M8 3v4M16 3v4"/>')
I_CHECK = CHECK_SVG.replace('<svg ', '<svg aria-hidden="true" ')

CSS = r"""
/* ====================== semana 4 ====================== */
/* cabecera y pie dentro del margen seguro de 120px */
.s .top{top:126px}
.s .foot{bottom:126px}
.s{padding:216px var(--ig-margen) 200px}
.st .top{top:256px}
.dark .logo .os{color:#38BDF8}
.color .num{color:var(--brand)}
.s.dark .num,.st.dark .num{color:var(--brand-soft)}
.s.dark .swipe{color:var(--on-brand)}
.h1,.h2{text-wrap:balance}
.content.col{display:flex;flex-direction:column}
.pie-w{color:var(--on-brand)!important}

/* ---------- Diccionario: buscador + tarjeta de resultado ---------- */
.sbar{flex:none;display:flex;align-items:center;gap:22px;height:112px;padding:0 40px;border-radius:999px;background:rgba(255,255,255,.96);
      border:1px solid var(--line);box-shadow:0 22px 50px rgba(11,27,58,.14),0 1px 2px rgba(11,27,58,.06);color:var(--ink)}
.sbar svg{flex:none;width:46px;height:46px;color:var(--ink-3)}
.sbar .sq{font-size:44px;font-weight:600;color:var(--ink);line-height:1.2;white-space:nowrap}
.caret{flex:none;display:inline-block;width:4px;height:56px;border-radius:2px;background:var(--accent)}
.sbar .ph{flex:none;height:18px;width:220px;border-radius:9px;background:var(--surface-2)}
.sbar.mini{height:96px;width:560px;padding:0 34px}
.sbar.mini svg{width:40px;height:40px}
.sbar.mini .caret{height:46px}
.dark .sbar.dk{background:rgba(255,255,255,.08);border:1px solid rgba(231,238,251,.28);box-shadow:none}
.dark .sbar.dk svg{color:var(--brand-soft)}
.res{flex:none;background:rgba(255,255,255,.97);border:1px solid var(--line);border-radius:32px;padding:44px 52px 50px;margin:30px 6px 0 44px;
     box-shadow:0 26px 60px rgba(11,27,58,.14);color:var(--ink);transform:rotate(-1.2deg)}
.res .w{font-family:var(--font-display);font-weight:800;font-size:70px;letter-spacing:-2px;line-height:1.05;color:var(--ink)}
.gl{display:block;height:20px;border-radius:10px;background:var(--line-strong)}
.entry{flex:none;background:rgba(255,255,255,.97);border:1px solid var(--line);border-radius:32px;padding:52px 56px 58px;margin-top:36px;
       box-shadow:0 26px 60px rgba(11,27,58,.12);color:var(--ink)}
.entry .w{font-family:var(--font-display);font-weight:800;font-size:80px;letter-spacing:-2.5px;line-height:1.06;color:var(--ink);margin:0}
.entry .pos{font-family:var(--font-serif);font-style:italic;font-size:54px;line-height:1.1;color:var(--accent);margin:12px 0 0}
.entry .rule{display:block;height:2px;background:var(--line);margin:34px 0 30px}
.entry .def{font-size:46px;line-height:1.32;font-weight:500;color:var(--ink-2);margin:0;text-wrap:pretty}

/* ---------- Pagos de la quincena ---------- */
.pagos{flex:none;margin-top:36px;background:rgba(255,255,255,.985);border:1px solid rgba(255,255,255,.75);border-radius:28px;padding:26px 28px 22px;
       box-shadow:0 26px 60px rgba(2,8,23,.45);color:var(--ink)}
.pg-h{display:flex;align-items:center;gap:18px;padding:0 14px 14px}
.pg-h .ich{width:58px;height:58px;border-radius:16px;color:var(--accent)}
.pg-h b{font-family:var(--font-display);font-weight:800;font-size:38px;letter-spacing:-.5px;color:var(--ink)}
.pg-r{display:flex;align-items:center;gap:20px;height:80px;padding:0 14px;border-top:1px solid var(--line)}
.pg-r .ic{flex:none;width:52px;height:52px;border-radius:14px;background:var(--surface-2);color:var(--ink-3);display:flex;align-items:center;justify-content:center}
.pg-r .ic svg{width:30px;height:30px}
.pg-r b{flex:1;font-size:36px;font-weight:700;color:var(--ink);line-height:1.2}
.stp4{flex:none;display:inline-flex;align-items:center;gap:10px;font-size:30px;font-weight:700;line-height:1.2;padding:10px 22px 10px 16px;border-radius:999px}
.stp4 svg{width:28px;height:28px}
.stp4.ok{background:var(--brand-soft);color:var(--brand)}
.stp4.pend{background:var(--accent);color:var(--on-brand);padding:10px 24px;box-shadow:0 8px 18px rgba(10,102,255,.35)}
.pg-r.me{background:var(--accent-soft);border:2px solid var(--accent);border-radius:20px;margin-top:8px;height:88px}
.pg-r.me + .x{display:none}
.pg-r.me .ic{background:var(--surface);color:var(--accent)}
.pg-r.me b{font-weight:800}

/* ---------- Pasos: stepper vertical ---------- */
.wiz{flex:none;margin-top:44px;background:rgba(255,255,255,.95);border:1px solid rgba(255,255,255,.8);border-radius:28px;padding:22px 30px;
     box-shadow:0 26px 60px rgba(11,27,58,.22);color:var(--ink)}
.wz{position:relative;display:flex;align-items:center;gap:28px;height:96px;padding:0 18px;border-radius:18px}
.wz .nd{position:relative;z-index:1;flex:none;width:52px;height:52px;border-radius:999px;border:4px solid var(--line-strong);background:var(--surface);
        display:flex;align-items:center;justify-content:center;color:var(--on-brand)}
.wz .nd svg{width:30px;height:30px}
.wz:not(:last-child)::before{content:"";position:absolute;left:42px;top:70px;width:4px;height:52px;background:var(--line-strong);border-radius:2px}
.wz.done:not(:last-child)::before{background:var(--brand)}
.wz.done .nd{background:var(--brand);border-color:var(--brand)}
.wz.cur{background:var(--accent-soft)}
.wz.cur .nd{border-color:var(--accent);box-shadow:0 0 0 8px rgba(10,102,255,.16)}
.wz.cur .nd::after{content:"";width:20px;height:20px;border-radius:999px;background:var(--accent)}
.wz span.t{font-size:38px;font-weight:600;color:var(--ink-2);line-height:1.2}
.wz.done span.t{color:var(--ink);font-weight:700}
.wz.cur span.t{color:var(--ink);font-weight:800}
.wz .bar{display:block;height:20px;border-radius:10px;background:var(--line-strong)}
.wz.cur .bar{background:#9DBFF5}
.wcard{flex:none;display:flex;gap:40px;background:rgba(255,255,255,.97);border:1px solid var(--line);border-radius:32px;padding:52px 52px 56px 40px;
       box-shadow:0 26px 60px rgba(11,27,58,.12);color:var(--ink)}
.rail{position:relative;flex:none;width:52px;display:flex;flex-direction:column;justify-content:space-between;align-items:center;padding:8px 0}
.rail::before{content:"";position:absolute;left:24px;top:30px;bottom:30px;width:4px;border-radius:2px;background:var(--line-strong)}
.rail .fill{position:absolute;left:24px;top:30px;width:4px;border-radius:2px;background:var(--brand)}
.rail .nd{position:relative;z-index:1;width:52px;height:52px;border-radius:999px;border:4px solid var(--line-strong);background:var(--surface);
          display:flex;align-items:center;justify-content:center;color:var(--on-brand)}
.rail .nd svg{width:30px;height:30px}
.rail .nd.done{background:var(--brand);border-color:var(--brand)}
.rail .nd.cur{border-color:var(--accent);box-shadow:0 0 0 8px rgba(10,102,255,.16)}
.rail .nd.cur::after{content:"";width:20px;height:20px;border-radius:999px;background:var(--accent)}
.wtext{flex:1;min-width:0}
.wtext .h2{font-size:68px;letter-spacing:-2px;line-height:1.06;color:var(--ink)}
.wtext .body{font-size:42px;line-height:1.34;margin-top:30px;color:var(--ink-2)}
/* mockup Corte de caja */
.corte{flex:none;margin-top:30px;background:var(--surface);border:1px solid var(--line);border-radius:24px;padding:22px 34px 22px;
       box-shadow:0 22px 50px rgba(2,8,23,.38);color:var(--ink)}
.corte-h{display:flex;justify-content:space-between;align-items:center;padding-bottom:12px}
.corte-h b{font-family:var(--font-display);font-weight:800;font-size:34px;letter-spacing:-.5px}
.cr{display:flex;justify-content:space-between;align-items:center;padding:9px 0;border-top:1px solid var(--line);font-size:30px;line-height:1.2}
.cr span{font-weight:500;color:var(--ink-2)} .cr b{font-weight:700;color:var(--ink)}
.cr.tot{border-top:2px solid var(--ink);margin-top:4px;padding-top:16px}
.cr.tot span,.cr.tot b{font-family:var(--font-display);font-weight:800;font-size:34px;color:var(--ink)}
.cta4{display:inline-block;align-self:flex-start;background:var(--accent);color:var(--on-brand);font-family:var(--font-display);font-weight:800;font-size:56px;
      letter-spacing:-1px;line-height:1;padding:28px 58px;border-radius:var(--radius-pill);margin-top:40px;box-shadow:0 18px 40px rgba(2,8,23,.35);
      border:2px solid rgba(255,255,255,.35)}

/* ---------- Solo lo sabe: filas de perfil ---------- */
.who{flex:none;margin-top:44px;background:rgba(255,255,255,.95);border:1px solid rgba(255,255,255,.75);border-radius:28px;padding:12px 32px;
     box-shadow:0 26px 60px rgba(2,8,23,.42);color:var(--ink)}
.wr{display:flex;align-items:center;gap:22px;height:100px;border-top:1px solid var(--line)}
.wr:first-child{border-top:0}
.av4{flex:none;width:68px;height:68px;border-radius:999px;background:var(--accent);color:var(--on-brand);font-family:var(--font-display);font-weight:800;
     font-size:30px;display:flex;align-items:center;justify-content:center;letter-spacing:-.5px}
.wr b{flex:1;font-size:36px;font-weight:700;line-height:1.2;color:var(--ink);white-space:nowrap}
.solo{flex:none;display:inline-flex;align-items:center;gap:10px;font-size:30px;font-weight:700;line-height:1.2;background:var(--brand);color:var(--on-brand);
      border-radius:999px;padding:10px 22px 10px 18px}
.solo svg{width:26px;height:26px}
.seats{flex:none;display:flex;gap:22px;align-items:center}
.seat{flex:none;width:104px;height:104px;border-radius:999px;display:flex;align-items:center;justify-content:center}
.seat svg{width:52px;height:52px}
.seat.me{background:var(--accent);color:var(--on-brand);box-shadow:0 12px 28px rgba(10,102,255,.35)}
.light .seat.no{border:3px dashed var(--line-strong);color:var(--line-strong)}
.dark .seat.no{border:3px dashed rgba(231,238,251,.35);color:rgba(231,238,251,.35)}
.seat.team{background:var(--brand-soft);color:var(--brand)}
.seat.team2{background:#38BDF8;color:var(--brand)}
.dark .ctrl{box-shadow:0 14px 34px rgba(2,8,23,.35)}
.light .ctrl{box-shadow:0 12px 30px rgba(11,27,58,.08)}
.ctrl p{text-wrap:pretty}

/* ---------- stories ---------- */
.bubs{flex:none;position:relative;height:250px}
.bub4{position:absolute;display:flex;flex-direction:column;gap:18px;justify-content:center;background:rgba(255,255,255,.97);border:1px solid var(--line);
      border-radius:34px;padding:34px 40px;box-shadow:0 22px 50px rgba(11,27,58,.12)}
.bub4.l{left:0;top:0;width:520px;border-bottom-left-radius:10px;transform:rotate(-2deg)}
.bub4.r{right:0;top:120px;width:460px;border-bottom-right-radius:10px;background:var(--accent);border-color:var(--accent);transform:rotate(1.5deg);
        box-shadow:0 22px 50px rgba(10,102,255,.30)}
.bub4 i{display:block;height:20px;border-radius:10px;background:var(--line-strong)}
.bub4.r i{background:rgba(255,255,255,.55)}
.perm{flex:none;margin-top:40px;background:var(--surface);border:1px solid var(--line);border-radius:24px;padding:24px 32px 12px;
      box-shadow:0 26px 60px rgba(2,8,23,.45);color:var(--ink)}
.perm-h{display:flex;justify-content:space-between;align-items:center;padding-bottom:14px}
.perm-h b{font-family:var(--font-display);font-weight:800;font-size:36px;letter-spacing:-.5px}
.pr{display:flex;align-items:center;gap:22px;height:104px;border-top:1px solid var(--line)}
.pr .av{width:68px;height:68px;color:var(--ink-3)}
.pr .av svg{width:36px;height:36px}
.pr b{flex:1;font-size:36px;font-weight:700;line-height:1.2}
.chip4{flex:none;font-size:30px;font-weight:700;line-height:1.2;border-radius:999px;padding:10px 24px}
.chip4.all{background:var(--accent);color:var(--on-brand)}
.chip4.lim{background:var(--brand-soft);color:var(--brand)}
.hole{position:relative}
.st .wiz .wz{height:82px}
.st .wiz .wz:not(:last-child)::before{top:64px;height:40px}
"""


def doc(title, sections):
    return P3.doc(title, sections).replace('</style>', CSS + '</style>', 1)


def hl_acc(w):   return f'<span class="acc">{w}</span>'
def hl_cielo(w): return f'<span class="cielo-n">{w}</span>'


# ====================================================================== SÁB 12 · Diccionario
SAB = {
    'titulo': f'Diccionario del dueño en {hl_acc("diciembre")}',
    'serif': 'lo que dices y lo que significa',
    'busca': 'ahorita cuadra',
    'palabra': '«Ahorita cuadra»',
    'entradas': [
        ('«Ahorita cuadra»', 'expresión', 'El corte lleva 40 minutos sin cuadrar y todavía no sabes de dónde salió la diferencia.'),
        ('«Luego lo anoto»', 'expresión', 'No lo vas a anotar. En enero vas a preguntar a dónde se fue ese dinero.'),
        ('«Yo me acuerdo»', 'expresión', 'Te acordabas el lunes. El viernes ya son veinte pendientes y la libreta está en la otra chamarra.'),
        ('«Ya casi cierro»', 'expresión', 'Faltan dos clientes, el corte, barrer y contestarle al proveedor.'),
    ],
    'c_serif': 'Nos ha pasado a todos.',
    'c_titulo': f'¿Cuál dijiste {hl_cielo("esta semana")}?',
    'c_pie': 'Comenta la tuya y etiqueta a quien siempre la dice.',
}


def mk_sab():
    S = []
    S.append(sec('s light', 'sab1', f'''{top(1)}
  <div class="content">
    {t("h1","h1",SAB["titulo"],"font-size:100px;letter-spacing:-3.5px;line-height:1.02")}
    {t("p","serif",SAB["serif"],"margin-top:18px;font-size:58px;color:var(--ink-2)")}
  </div>
  <div class="sbar mock" style="margin-top:52px">{MAG}{t("span","sq",SAB["busca"])}<span class="caret"></span></div>
  <div class="res mock">{t("div","w",SAB["palabra"])}<span class="gl" style="margin-top:30px;width:92%"></span><span class="gl" style="margin-top:18px;width:64%"></span></div>
  {cursor(818, 842)}{spark(866, 248, 46, '#38BDF8')}{spark(944, 334, 22, '#0A66FF', .55)}{dots(560, 1072, 500, 104, 'l')}
  {foot_swipe()}''', BG_SAB_PORTADA + ';justify-content:flex-start;padding-top:214px'))
    for k, (w, pos, d) in enumerate(SAB['entradas']):
        n = k + 2
        deco = spark(902, 248, 38, '#38BDF8') if k % 2 == 0 else spark(130, 1090, 30, '#38BDF8', .9)
        S.append(sec('s light', f'sab{n}', f'''{top(n)}
  <div class="sbar mini mock" aria-hidden="true">{MAG}<span class="caret"></span><span class="ph"></span></div>
  <div class="entry content">
    {t("p","w",w)}
    {t("p","pos",pos)}
    <span class="rule"></span>
    {t("p","def",d)}
  </div>
  {deco}
  {foot_swipe()}''', LIGHT_P + ';justify-content:center'))
    S.append(sec('s dark', 'sab6', f'''{top(6)}
  <div class="sbar mini dk mock" aria-hidden="true">{MAG}<span class="caret" style="background:#38BDF8"></span></div>
  <div class="content col" style="margin-top:64px">
    {t("p","serif",SAB["c_serif"],"font-size:64px;color:var(--brand-soft)")}
    {t("h2","h2",SAB["c_titulo"],"margin-top:26px;font-size:96px;letter-spacing:-3px")}
    {t("p","body",SAB["c_pie"],"margin-top:40px;font-size:44px;color:var(--brand-soft)")}
  </div>
  {rings(1080, 1350, 'rgba(231,238,251,.08)', n=8, step=95, r0=140)}{spark(900, 260, 38, '#38BDF8')}{spark(960, 352, 20, '#E7EEFB', .7)}
  {b1.foot()}''', BG_MARINO + ';justify-content:center'))
    return S


# ====================================================================== LUN 14 · Pagos de la quincena (imagen única)
LUN_ROWS = [(I_USERS, 'Nómina', 'Pagado'), (I_GIFT, 'Aguinaldos', 'Pagado'), (I_BOX, 'Proveedor', 'Pagado'),
            (I_STORE, 'Renta del local', 'Pagado'), (I_WALLET, 'Tu sueldo', 'Pendiente')]


def mk_lun():
    rows = ''
    for ic, name, est in LUN_ROWS:
        me = est == 'Pendiente'
        chip = (f'<span class="stp4 pend">{t("span","",est)}</span>' if me else
                f'<span class="stp4 ok">{I_CHECK}{t("span","",est)}</span>')
        rows += f'<div class="pg-r{" me" if me else ""}"><span class="ic">{ic}</span>{t("b","",name)}{chip}</div>'
    card = (f'<div class="pagos box"><div class="pg-h"><span class="ich">{I_CAL}</span>{t("b","","Pagos de la quincena")}</div>{rows}</div>')
    title = 'Pagaste a todos.<br>¿Y a <span class="hl white-box">ti</span>?'
    return [sec('s dark', 'lun1', f'''{top(None)}
  <div class="content">
    {t("h1","h1",title,"font-size:100px;letter-spacing:-3.5px;line-height:1.18;color:var(--on-brand)")}
    {t("p","serif","sabemos cómo se siente","margin-top:20px;font-size:58px;color:var(--brand-soft)")}
  </div>
  {card}
  {cursor(890, 1080)}{spark(880, 392, 44, '#38BDF8')}{spark(950, 476, 22, '#E7EEFB', .8)}
  {b1.foot()}''', BG_LUN + ';justify-content:flex-start;padding-top:214px')]


# ====================================================================== MAR 15 · Pasos
MAR_STEPS = ['Fondo de caja', 'Por forma de pago', 'Contra tus ventas', 'La diferencia']
MAR_INT = [('1.', 'Anota con cuánto abres', 'Antes de la primera venta, cuenta el efectivo con el que empiezas: tu fondo de caja. Sin ese número, nada cuadra.'),
           ('2.', 'Separa por forma de pago', 'Efectivo, tarjeta y transferencias se cuentan por separado. La terminal y la app del banco te dan su propio total.'),
           ('3.', 'Compara contra lo que vendiste', 'Lo que hay en caja, menos el fondo y más lo que pagaste desde la caja, debe dar tus ventas en efectivo.'),
           ('4.', 'Anota la diferencia y el porqué', 'Un faltante pequeño sin explicación hoy se vuelve un misterio a fin de mes. Escríbelo aunque sean pocos pesos.')]
CORTE = [('Efectivo', '$4,850'), ('Tarjeta', '$3,120'), ('Pagos digitales', '$1,430')]


def node(state):
    inner = I_CHECK if state == 'done' else ''
    return f'<span class="nd {state}">{inner}</span>'


def mk_mar():
    M = []
    states = ['done', 'cur', '', '']
    wz = ''.join(f'<div class="wz {s}"><span class="nd">{I_CHECK if s == "done" else ""}</span>{t("span","",lab)}</div>'
                 for s, lab in zip(states, MAR_STEPS))
    M.append(sec('s color', 'mar1', f'''{top(1)}
  <div class="content">
    {t("h1","h1",f'Tu corte de caja en <span class="hl white-box">4 pasos{CUR}</span>',"font-size:104px;letter-spacing:-3.5px;line-height:1.14;color:var(--ink)")}
    {t("p","serif","para no contar tres veces","margin-top:18px;font-size:58px;color:var(--brand)")}
  </div>
  <div class="wiz box">{wz}</div>
  {spark(874, 236, 48, '#fff')}{spark(950, 330, 24, '#fff', .85)}{rings(0, 1350, 'rgba(255,255,255,.22)', n=6, step=95, r0=150)}
  {foot_swipe()}''', BG_CIELO + ';justify-content:flex-start;padding-top:214px'))
    for k, (num, ttl, body) in enumerate(MAR_INT):
        n = k + 2
        nds = ''.join(node('done' if i < k else ('cur' if i == k else '')) for i in range(4))
        fill = f'<span class="fill" style="height:{[0, 33, 66, 92][k]}%"></span>' if k else ''
        M.append(sec('s light', f'mar{n}', f'''{top(n)}
  <div class="wcard content box">
    <div class="rail mock" aria-hidden="true">{fill}{nds}</div>
    <div class="wtext">
      {t("h2","h2",f'<span class="acc">{num}</span> {ttl}')}
      {t("p","body",body)}
    </div>
  </div>
  {spark(904, 1086, 36, '#38BDF8')}
  {foot_swipe()}''', LIGHT_P + ';justify-content:center'))
    rows = ''.join(f'<div class="cr">{t("span","",a)}{t("b","",v)}</div>' for a, v in CORTE)
    corte = (f'<div class="corte mock"><div class="corte-h">{t("b","","Corte de caja")}{t("span","tag-ej","EJEMPLO")}</div>{rows}'
             f'<div class="cr tot">{t("span","","Total del día")}{t("b","","$9,400")}</div></div>')
    M.append(sec('s dark', 'mar6', f'''{top(6)}
  <div class="content col">
    {t("h2","h2",f'En PazOS el corte se calcula {hl_cielo("solo")}',"font-size:70px;letter-spacing:-2.5px")}
    {t("p","body","Separado en efectivo, tarjeta y pagos digitales.","margin-top:16px;font-size:38px;color:var(--on-brand);text-wrap:balance")}
  </div>
  {corte}
  <div class="content col">
    {t("span","cta4","Comenta POS","font-size:50px;padding:26px 54px;margin-top:34px")}
    {t("p","pie pie-w","Te mandamos el link a la demo de 14 días.","margin-top:18px")}
  </div>
  {rings(1080, 0, 'rgba(231,238,251,.08)', n=7, step=95, r0=140)}{spark(916, 262, 34, '#38BDF8')}
  {b1.foot()}''', DEEP + ';color:var(--on-brand);justify-content:center'))
    return M


# ====================================================================== JUE 17 · Solo lo sabe
JUE_ROWS = ['Cuánto hay en caja', 'Qué hay que surtir', 'A quién le debes', 'Los accesos']
JUE_INT = [('1.', 'Cuánto hay en caja', 'Si nadie más sabe hacer el corte, el negocio cierra cuando tú no estás.',
            'Enséñale a alguien de confianza a hacer el corte, con los pasos por escrito.'),
           ('2.', 'Qué hay que surtir', 'El inventario vive en tu cabeza. Si faltas, se acaba justo lo que más se vende.',
            'Anota un mínimo por producto: cuando llegue ahí, se pide.'),
           ('3.', 'A quién le debes y quién te debe', 'Los pagos que solo tú conoces se vuelven recargos, y los cobros, dinero que nadie pide.',
            'Lleva una lista de pagos y cobros con fechas, donde alguien más la pueda ver.'),
           ('4.', 'Los accesos', 'Banco, proveedores, la terminal. Si solo tú puedes entrar, todo se detiene contigo.',
            'Decide quién puede entrar a qué y déjalo por escrito en un lugar seguro.')]


def seats(kind):
    if kind == 'solo':
        cells = f'<span class="seat me">{PERSON}</span>' + ''.join(f'<span class="seat no">{PERSON}</span>' for _ in range(3))
    else:
        cells = (f'<span class="seat me">{PERSON}</span><span class="seat team">{PERSON}</span>'
                 f'<span class="seat team2">{PERSON}</span><span class="seat team">{PERSON}</span>')
    return f'<div class="seats mock" aria-hidden="true">{cells}</div>'


def mk_jue():
    J = []
    rows = ''.join(f'<div class="wr">{t("span","av4","Tú")}{t("b","",r)}<span class="solo">{I_LOCK}{t("span","","Solo tú")}</span></div>' for r in JUE_ROWS)
    J.append(sec('s dark', 'jue1', f'''{top(1)}
  <div class="content">
    {t("h1","h1",f'Si faltas {hl_cielo("una semana")}, ¿qué pasa?',"font-size:100px;letter-spacing:-3.5px;line-height:1.04;color:var(--on-brand)")}
    {t("p","serif","4 cosas que hoy solo sabes tú","margin-top:18px;font-size:58px;color:var(--brand-soft)")}
  </div>
  <div class="who box">{rows}</div>
  {rings(1080, 0, 'rgba(231,238,251,.09)', n=7, step=95, r0=140)}{spark(890, 300, 40, '#38BDF8')}{spark(956, 392, 20, '#E7EEFB', .8)}
  {foot_swipe()}''', BG_JUE + ';color:var(--on-brand);justify-content:flex-start;padding-top:214px'))
    for k, (num, ttl, body, ctrl) in enumerate(JUE_INT):
        n = k + 2
        dark = k % 2 == 1
        cls = 's dark tex-grano' if dark else 's light'
        bg = ('' if dark else LIGHT_R + ';') + 'justify-content:center'
        deco = (rings(1080, 0, 'rgba(231,238,251,.07)', n=7, step=90, r0=110) + spark(906, 1076, 32, '#38BDF8')) if dark \
            else (rings(1080, 1350, 'rgba(11,27,58,.05)', n=7, step=95, r0=140) + spark(906, 266, 36, '#38BDF8'))
        J.append(sec(cls, f'jue{n}', f'''{top(n)}
  {seats('solo')}
  <div class="content col">
    {t("h2","h2",f'<span class="{"cielo-n" if dark else "acc"}">{num}</span> {ttl}',"margin-top:48px;font-size:76px;letter-spacing:-2px")}
    {t("p","body",body,"margin-top:26px;font-size:44px")}
    <div class="ctrl box">{t("b","","Contrólalo:")}{t("p","",ctrl)}</div>
  </div>
  {deco}
  {foot_swipe()}''', bg))
    J.append(sec('s dark', 'jue6', f'''{top(6)}
  {seats('equipo')}
  <div class="content col" style="margin-top:52px">
    {t("p","serif","Descansar también es parte del negocio.","font-size:60px;color:var(--brand-soft)")}
    {t("h2","h2",f'Que tu negocio no dependa {hl_cielo("solo de ti")}',"margin-top:26px;font-size:86px;letter-spacing:-2.5px")}
    {t("span","cta4","Comenta NEGOCIO")}
    {t("p","pie pie-w","Te mandamos el link a la demo de 14 días.","margin-top:22px")}
  </div>
  {rings(1080, 1350, 'rgba(231,238,251,.08)', n=8, step=95, r0=140)}{spark(904, 262, 36, '#38BDF8')}
  {b1.foot()}''', BG_CIERRE_JUE + ';justify-content:center'))
    return J


# ====================================================================== Stories
def mk_stories():
    S = []
    S.append(sec('st light', 'dom13', f'''{top(None)}
  <div class="bubs mock" aria-hidden="true">
    <div class="bub4 l"><i style="width:86%"></i><i style="width:58%"></i></div>
    <div class="bub4 r"><i style="width:80%"></i><i style="width:50%"></i></div>
  </div>
  <div class="st-c content" style="margin-top:72px">
    {t("h2","h2",f'¿Cuál dices más en {hl_acc("diciembre")}?',"font-size:108px;letter-spacing:-3.5px;line-height:1.04")}
    {t("p","serif","sin juzgar, todos tenemos una","margin-top:22px;font-size:62px;color:var(--ink-2)")}
  </div>
  <div class="hole" style="height:420px;margin-top:56px"></div>
  {spark(880, 1650, 40, '#38BDF8')}{spark(950, 1600, 20, '#0A66FF', .5)}{dots(560, 1690, 520, 230, 'l')}''', BG_ST_DOM))
    wz = ''.join(f'<div class="wz {s}"><span class="nd"></span><span class="bar" style="width:{w}px"></span></div>'
                 for s, w in [('cur', 330), ('', 400), ('', 280), ('', 360)])
    S.append(sec('st color', 'mie16', f'''{top(None)}
  <div class="wiz mock" aria-hidden="true" style="margin:24px 0 0 26px;width:640px;padding:16px 26px;transform:rotate(-2deg)">{wz}</div>
  <div class="st-c content" style="margin-top:64px">
    {t("h2","h2","¿Qué va primero en tu corte de caja?","font-size:100px;letter-spacing:-3.5px;line-height:1.04;color:var(--brand)")}
    {t("p","serif","la respuesta está en el post del martes","margin-top:22px;font-size:60px;color:var(--brand)")}
  </div>
  <div class="hole" style="height:470px;margin-top:48px"></div>
  {spark(880, 420, 48, '#fff')}{spark(950, 516, 24, '#fff', .85)}{rings(1080, 1920, 'rgba(255,255,255,.22)', 1080, 1920, 7, 110, 180)}''', BG_ST_MIE))
    prow = (f'<div class="pr"><span class="av">{PERSON}</span>{t("b","","Dirección")}{t("span","chip4 all","Ve todo")}</div>'
            f'<div class="pr"><span class="av">{PERSON}</span>{t("b","","Personal")}{t("span","chip4 lim","Acceso limitado")}</div>')
    perm = f'<div class="perm mock"><div class="perm-h">{t("b","","Personal y permisos")}{t("span","tag-ej","EJEMPLO")}</div>{prow}</div>'
    S.append(sec('st dark', 'vie18', f'''{top(None)}
  <div class="st-c content">
    {t("h2","h2",f'Tú ves todo.<br>Tu equipo,<br>{hl_cielo("solo lo suyo")}.',"font-size:96px;letter-spacing:-3px;line-height:1.04")}
    {t("p","body","En PazOS la dirección ve toda la información y tu personal solo lo que necesita para trabajar.","margin-top:28px;font-size:42px;color:var(--brand-soft)")}
  </div>
  {perm}
  <div class="st-c content" style="margin-top:64px">
    {t("p","h2","Prueba PazOS 14 días","font-size:60px;letter-spacing:-1.5px;color:var(--on-brand)")}
  </div>
  <div class="hole" style="height:300px;margin-top:28px"></div>
  {rings(1080, 0, 'rgba(231,238,251,.08)', 1080, 1920, 8, 110, 180)}{spark(900, 390, 40, '#38BDF8')}''', BG_ST_VIE + ';color:var(--on-brand)'))
    return S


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

    def handle_startendtag(self, tag, attrs):
        pass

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


# ====================================================================== cotejo contra el guion
GUION_EXCLUIR = {   # entre comillas en el guion pero no son texto de las piezas
    'Así se hace', 'Te entendemos', 'Diccionario', 'Pagos de la quincena (plantilla)', 'Pasos', 'Solo lo sabe', 'Contrólalo',
    'ti', '4 pasos', 'una semana', 'portada-cielo', 'brand-soft', 'accent', 'brand', 'Prueba la demo',
    'Ahorita cuadra', 'Luego lo anoto', 'Contar los billetes', 'Saber con cuánto abriste', 'Revisar la terminal',
}


def guion_quotes():
    """Textos entre comillas "..." de las secciones de piezas (sin captions ni stickers)."""
    out = []
    keep = True
    for line in GUION.split('\n'):
        s = line.strip()
        if s.startswith('Caption:'): keep = False
        if s.startswith('## ') or s.startswith('### '): keep = True
        if not keep or s.startswith('- Sticker'): continue
        out += re.findall(r'"([^"]+)"', s)
    return out


if __name__ == '__main__':
    pieces = {'sab12': ('Sáb 12 · Diccionario', mk_sab()), 'lun14': ('Lun 14 · Pagos de la quincena', mk_lun()),
              'mar15': ('Mar 15 · Pasos', mk_mar()), 'jue17': ('Jue 17 · Solo lo sabe', mk_jue()),
              'stories': ('Stories', mk_stories())}
    exp = {}
    for k, (title, secs) in pieces.items():
        html = doc('PazOS · ' + title, secs)
        open(B + k + '.html', 'w').write(html)
        exp[k] = texts_of(html)
    json.dump(exp, open(B + 'expected4.json', 'w'), ensure_ascii=False, indent=1)
    g = GUION.replace('\n', ' ')
    allt = [x for v in exp.values() for x in v]
    miss = [x for x in allt if x not in g]
    print('textos', len(allt), '| no encontrados tal cual en el guion:', miss)
    q = [x for x in guion_quotes() if x not in GUION_EXCLUIR]
    sin_usar = [x for x in q if not any(x == a or x in a for a in allt)]
    print('comillas del guion sin usar:', sin_usar)
    print('rayas largas:', [x for x in allt if '—' in x])
