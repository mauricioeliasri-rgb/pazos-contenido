"""Semana 2 · piezas finales (guion_semana2.md). Reutiliza las piezas aprobadas de build2.py y agrega las slides que faltan."""
import sys, json, re
sys.path.insert(0, '/home/claude/pazos/semana2/build')
import build2 as P2
b1, t, top, plain, ARROW = P2.b1, P2.t, P2.top, P2.plain, P2.ARROW
spark, rings, dots, sec, doc, foot_swipe, ICONS, ARR = P2.spark, P2.rings, P2.dots, P2.sec, P2.doc, P2.foot_swipe, P2.ICONS, P2.ARR

B = '/home/claude/pazos/semana2/build/'
GUION = open('/home/claude/pazos/semana2/guion_semana2.md').read()
BRIEF = open('/home/claude/pazos/semana2/propuesta.md').read()
APROBADOS = ['No estás solo. Hay forma de que no te tomen por sorpresa.',      # ajuste del cliente en la propuesta (B)
             'Fuente: INEGI, Estudio sobre la Demografía de los Negocios 2023']  # fuente que pide el brief (D 2)

CSS = r"""
.dark .sint li{color:var(--brand-soft)} .dark .sint li::before{background:var(--brand-soft)} .dark .lbl{color:var(--brand-soft)}
.cielo-n{color:#38BDF8}
/* fila de alerta grande (D 3–7) */
.alr.big{height:100px;padding:0 34px;margin:0;border-radius:var(--radius-lg)}
.alr.big b{font-size:34px}
.alr.big .dot{width:22px!important;height:22px!important}
.light .alr.big{box-shadow:0 14px 34px rgba(11,27,58,.12);border:1px solid var(--line)}
.dark .alr.big{box-shadow:0 14px 34px rgba(2,8,23,.4)}
.ctrl{flex:none;margin-top:44px;background:var(--accent-soft);border:2px solid var(--accent);border-radius:var(--radius-lg);padding:28px 36px;color:var(--ink)}
.ctrl b{display:block;font-family:var(--font-display);font-weight:800;font-size:32px;color:var(--brand)}
.ctrl p{margin:8px 0 0;font-size:40px;line-height:1.28;font-weight:600;color:var(--ink)}
/* C 3: lista de productos sin movimiento */
.plist{flex:none;margin-top:52px;background:var(--surface);border-radius:var(--radius-xl);padding:20px 34px 8px;color:var(--ink)}
.plist-h{display:flex;justify-content:flex-end;padding-bottom:6px}
.prod{display:flex;align-items:center;gap:22px;padding:18px 0;border-top:1px solid var(--line)}
.prod .ich{flex:none}
.prod b{display:block;font-weight:700;font-size:32px;line-height:1.2}
.prod span.nt{display:block;font-size:24px;color:var(--ink-3);margin-top:4px;font-weight:600}
/* C 4: renglones de cuentas por cobrar */
.debts{flex:none;margin-top:52px}
.debts .tagrow{display:flex;justify-content:flex-end;margin-bottom:14px}
.debt{display:flex;align-items:center;gap:22px;background:var(--surface);border:1px solid var(--line);border-radius:var(--radius-lg);padding:0 30px;height:96px;margin-bottom:14px;
      box-shadow:0 12px 30px rgba(11,27,58,.10);color:var(--ink)}
.debt b{flex:1;font-weight:700;font-size:32px}
.debt .m{font-family:var(--font-display);font-weight:800;font-size:36px;color:var(--brand)}
/* C 5: metas */
.metas{flex:none;display:grid;grid-template-columns:1.12fr .88fr;gap:20px;margin-top:56px}
.meta{background:var(--surface);border-radius:24px;padding:30px 30px 34px;color:var(--ink);box-shadow:0 18px 40px rgba(2,8,23,.35)}
.meta b{display:block;font-weight:700;font-size:30px;color:var(--ink-2);margin-top:18px}
.meta .v{display:block;font-family:var(--font-display);font-weight:800;font-size:64px;letter-spacing:-1px;color:var(--ink);margin-top:10px}
/* cierres */
.clos .cta2{margin-top:44px}
"""
_doc = doc
def doc(title, sections):
    return _doc(title, sections).replace('</style>', CSS + '</style>', 1)

DEEP = 'background:radial-gradient(circle at 100% 0%,rgba(56,189,248,.30),rgba(56,189,248,0) 40%),linear-gradient(160deg,#0B1B3A 0%,#0A4BD6 100%)'
LIGHT_P = 'background-image:radial-gradient(circle at 100% 0%,rgba(56,189,248,.20),rgba(56,189,248,0) 40%),url(../../kit/tex/textura-puntos-claro.png)'
LIGHT_R = 'background-image:url(../../kit/tex/textura-resplandor-claro.png)'

# ----------------------------------------------------------------- A · fichas
def ficha(n, av, name, pill, sints, stress=None, dark=False, cierre=None, total=6):
    lis = ''.join(f'<li>{t("span","",x)}</li>' for x in sints)
    pcls = 'pill big on' if dark else 'pill big'
    end = (f'{t("span","pill warn",stress)}' if stress else '')
    if cierre:
        ttl, pie = cierre
        end = f'{t("h2","h2",ttl,"font-size:72px;margin-top:44px")}{t("p","pie",pie,"margin-top:14px")}'
    cls = 's dark' if dark else 's light'
    bg = (DEEP if dark else LIGHT_P) + ';justify-content:flex-start;padding-top:210px'
    deco = (rings(1080, 1350, 'rgba(231,238,251,.08)', n=7, step=95, r0=140) + spark(905, 1040, 34, '#38BDF8')) if dark else spark(900, 1070, 40, '#38BDF8')
    fcls = 'ficha mock glass' if dark else 'ficha mock'
    avs = 'style="width:120px;height:120px;font-size:44px"' if dark else ''
    h2s = 'font-size:64px;margin-top:22px;letter-spacing:-1.5px' if dark else 'font-size:72px;margin-top:30px;letter-spacing:-1.5px'
    fpad = ' style="padding:34px 44px"' if dark else ''
    return sec(cls, f'a{n}', f'''{top(n, total)}
  <div class="{fcls}"{fpad}>
    <div class="ficha-top"><span class="av big" {avs}>{av}</span>{t("span",pcls,pill)}</div>
    {t("h2","h2",name,h2s)}
  </div>
  <div class="content" style="display:flex;flex-direction:column">
    {t("p","lbl","Síntomas:","margin-top:" + ("34px" if dark else "44px"))}
    <ul class="sint">{lis}</ul>
    {end}
  </div>
  {deco}
  {b1.foot()}''', bg)

# ----------------------------------------------------------------- D · alertas
D_ITEMS = ['No saber cuánto ganas de verdad', 'Gastos que no anotas', 'Inventario a ojo', 'Pagos que te sorprenden', 'Que todo dependa de ti']
def alerta(n, k, title, body, ctrl, dark, cta=None):
    dot = 'accent' if k % 2 == 0 else 'brand'
    numc = 'cielo-n' if dark else 'acc'
    tnum, trest = title.split(' ', 1)
    row = f'<div class="alr big glass mock"><span class="dot" style="margin:0;background:var(--{dot})"></span>{t("b","",D_ITEMS[k])}{ARR}</div>'
    extra = ''
    if cta:
        extra = f'{t("span","cta2",cta[0])}{t("p","pie",cta[1],"margin-top:16px;color:var(--ink-3)" if not dark else "margin-top:16px")}'
    cls = 's dark tex-grano' if dark else 's light'
    bg = ('' if dark else LIGHT_R + ';') + 'justify-content:flex-start;padding-top:210px'
    deco = rings(1080, 0, 'rgba(231,238,251,.07)', n=7, step=90, r0=110) if dark else dots(700, 1120, 380, 230, 'l')
    return sec(cls, f'd{n}', f'''{top(n, 7)}
  {row}
  <div class="content clos" style="display:flex;flex-direction:column;margin-top:48px">
    {t("h2","h2",f'<span class="{numc}">{tnum}</span> {trest}',"font-size:80px")}
    {t("p","body",body,"margin-top:28px;font-size:44px")}
    <div class="ctrl">{t("b","","Contrólalo:")}{t("p","",ctrl)}</div>
    {extra}
  </div>
  {deco}
  {b1.foot()}''', bg)

def mk_final():
    P = P2.mk()
    A1, A2 = P['A']; (B1,) = P['B']; C1, C2 = P['C']; D1, D2 = P['D']; Sa, Sb, Sc = P['S']
    # ---------------- A
    A = [A1, A2,
         ficha(3, 'LS', 'El de la libreta sagrada', 'Clásico',
               ['Todo está en la libreta. Y la libreta solo la entiende él.', 'Su frase: «yo sé dónde está todo».', 'Si se moja la libreta, se moja el negocio.'],
               'Nivel de estrés: medio'),
         ficha(4, 'PM', 'El que lo deja para mañana', 'Optimista',
               ['El corte de hoy lo hace mañana. El de mañana, el lunes.', 'Su frase: «total, ahorita cuadra».', 'El viernes ya no sabe de qué día es cada billete.'],
               'Nivel de estrés: llega el viernes'),
         ficha(5, 'RC', 'El que le reza a la calculadora', 'Creyente',
               ['Suma tres veces y le salen tres resultados.', 'Su frase: «que dé, que dé».', 'Cuando por fin da, ya no vuelve a sumar.'],
               'Nivel de estrés: alto'),
         ficha(6, '5M', 'El que cierra en 5 minutos', 'En calma',
               ['Su sistema le hace el corte solo.', 'Su frase: «ya cuadró, me voy».', 'Llega a cenar.'],
               dark=True, cierre=('¿Cuál eres tú?', 'Comenta tu perfil y etiqueta a quien cierra contigo.'))]
    # ---------------- C
    prods = ['Tinte rojo cobrizo', 'Cera brillo extremo', 'Peine de madera']
    plist = ('<div class="plist mock glass" style="box-shadow:0 18px 40px rgba(2,8,23,.35)"><div class="plist-h"><span class="tag-ej">EJEMPLO</span></div>' +
             ''.join(f'<div class="prod"><span class="ich">{ICONS["box"]}</span><div>{t("b","",p)}{t("span","nt","Sin ventas desde agosto")}</div></div>' for p in prods) + '</div>')
    C3 = sec('s dark tex-grano', 'c3', f'''{top(3)}
  <div class="content">
    {t("h2","h2",'<span class="cielo-n">2.</span> Encuentra lo que no se movió')}
    {t("p","body","Lo que lleva meses en el anaquel es dinero detenido. Haz la lista y decide: promoción, paquete o ya no lo vuelves a pedir.","margin-top:32px;font-size:44px")}
  </div>
  {plist}
  {rings(1080, 0, 'rgba(231,238,251,.07)', n=7, step=90, r0=110)}
  {b1.foot()}''', 'justify-content:flex-start;padding-top:210px')
    debts = [('Don Ernesto', '$850'), ('Salón Lupita', '$1,200'), ('Pedido pendiente', '$430')]
    dl = ('<div class="debts mock"><div class="tagrow"><span class="tag-ej">EJEMPLO</span></div>' +
          ''.join(f'<div class="debt"><span class="ich">{ICONS["cash"]}</span>{t("b","",a)}{t("span","m",m)}</div>' for a, m in debts) + '</div>')
    C4 = sec('s light', 'c4', f'''{top(4)}
  <div class="content">
    {t("h2","h2",'<span class="acc">3.</span> Cobra lo que te deben')}
    {t("p","body","Haz la lista de quién te debe y cuánto. Diciembre es buen mes para cobrar: hay aguinaldo.","margin-top:32px")}
  </div>
  {dl}
  {spark(905, 1090, 38, '#38BDF8')}
  {b1.foot()}''', LIGHT_R + ';justify-content:flex-start;padding-top:210px')
    metas = (f'<div class="metas mock"><div class="meta"><span class="ich">{ICONS["cash"]}</span>{t("b","","Ventas de enero")}{t("span","v","$____")}</div>'
             f'<div class="meta"><span class="ich">{ICONS["flag"]}</span>{t("b","","Gasto máximo")}{t("span","v","$____")}</div></div>')
    C5 = sec('s dark tex-grano', 'c5', f'''{top(5)}
  <div class="content">
    {t("h2","h2",'<span class="cielo-n">4.</span> Pon tus metas de enero')}
    {t("p","body","Una meta de ventas y una de gasto. Solo dos, escritas y con número. Lo que no tiene número no se revisa.","margin-top:32px")}
  </div>
  {metas}
  {rings(1080, 1350, 'rgba(231,238,251,.07)', n=7, step=95, r0=140)}{spark(905, 1080, 34, '#38BDF8')}
  {b1.foot()}''', 'justify-content:flex-start;padding-top:210px')
    lis = ''.join(f'<li><span class="n">{i}.</span>{t("span","",x)}</li>' for i, x in
                  enumerate(['Inventario con conteo', 'Deudas y cuentas por cobrar', 'Estado de resultados'], 1))
    C6 = sec('s dark', 'c6', f'''{top(6)}
  <div class="content clos" style="display:flex;flex-direction:column">
    {t("p","serif","Sabemos que diciembre no da tregua.","color:var(--brand-soft)")}
    {t("h2","h2",'PazOS te ayuda a llegar al 31 <span class="cielo-n">en orden</span>',"font-size:80px;margin-top:36px")}
    <ol class="mini">{lis}</ol>
    {t("span","cta2 long","Comenta ADMINISTRACIÓN")}
    {t("p","pie","Te mandamos el link a la demo de 14 días.")}
  </div>
  {rings(1080, 1350, 'rgba(231,238,251,.08)', n=8, step=95, r0=140)}{spark(905, 300, 36, '#38BDF8')}
  {b1.foot()}''', 'background:radial-gradient(circle at 100% 0%,rgba(56,189,248,.26),rgba(56,189,248,0) 40%),linear-gradient(160deg,#0B1B3A 0%,#16305F 100%)')
    C = [C1, C2, C3, C4, C5, C6]
    # ---------------- D
    D = [D1, D2,
         alerta(3, 0, '1. No saber cuánto ganas', 'Vender mucho no es ganar mucho. Si no restas costos y gastos, no sabes si el negocio te deja o te cuesta.',
                'Saca tu utilidad una vez al mes.', dark=False),
         alerta(4, 1, '2. Gastos que no anotas', '$50 aquí, $120 allá. Los gastos chicos sin anotar se comen la ganancia sin que lo notes.',
                'Anota cada gasto el mismo día, aunque sea chico.', dark=True),
         alerta(5, 2, '3. Inventario a ojo', 'Si no sabes qué tienes, compras de más o te quedas sin lo que más vendes.',
                'Cuenta cada semana tus 10 productos más vendidos.', dark=False),
         alerta(6, 3, '4. Pagos que te sorprenden', 'Renta, proveedor, impuestos: si llegan sin aviso, se llevan la caja del día.',
                'Ten un calendario de pagos fijos y aparta cada semana.', dark=True),
         alerta(7, 4, '5. Que todo dependa de ti', 'Si un día no vas, ¿alguien sabe cuánto se vendió? Tu negocio no puede vivir solo en tu memoria.',
                'Que el registro lo lleve un sistema, no tu cabeza.', dark=False,
                cta=('Comenta NEGOCIO', 'Te mandamos el link a la demo de 14 días.'))]
    # D 1 y D 2 llevan número de 7, no de 6
    D = [D[0], D[1].replace('<div class="num">2/6</div>', '<div class="num">2/7</div>')] + D[2:]
    return {'A': A, 'B': [B1], 'C': C, 'D': D, 'S': [Sa, Sb, Sc]}

if __name__ == '__main__':
    b1.USED.clear()
    F = mk_final()
    exp = {}
    for k, title in [('A', 'Sáb 28 · Perfiles'), ('B', 'Lun 30 · Gastos'), ('C', 'Mar 1 · Cierre'), ('D', 'Jue 3 · Alertas'), ('S', 'Stories')]:
        b1.USED.clear()
        # se regeneran para registrar el texto de cada documento
        F = mk_final()
        before = len(b1.USED)
        html = doc('PazOS · ' + title, F[k])
        open(B + f'final_{k}.html', 'w').write(html)
    # registro limpio de textos por documento (orden de aparición en el HTML)
    for k in 'ABCDS':
        html = open(B + f'final_{k}.html').read()
        body = html[html.index('<body>'):]
        items = re.findall(r'<(\w+) class="t(?: [^"]*)?"(?: style="[^"]*")?>(.*?)</\1>', body, flags=re.S)
        exp[k] = [plain(x) for _, x in items]
    json.dump(exp, open(B + 'expected_final.json', 'w'), ensure_ascii=False, indent=1)
    src = (GUION + '\n' + BRIEF).replace('\n', ' ')
    allt = [x for v in exp.values() for x in v]
    miss = [x for x in allt if x not in src and x not in APROBADOS]
    print('textos', len(allt), '| no encontrados en guion/propuesta:', miss)
    print('texto viejo "de negocios cerraron" presente:', any('de negocios cerraron' in x for x in allt),
          '| nuevo presente:', any('de establecimientos cerraron' in x for x in allt))
