"""Módulo base reconstruido (equivale a /home/claude/pazos/semana1/build/build.py, que ya no existe en el entorno).

build2.py hace `import build as b1` y usa: t, top, plain, LOGO, ARROW, section, doc, foot, USED.
build4.py registra este módulo como sys.modules['build'] antes de importar build2/build_final/build3,
así que los ayudantes de semana 2 y 3 se reutilizan sin tocarlos.
Los valores de los tokens salen del kit de marca y de los colores medidos en las piezas publicadas de la semana 3.
"""
import html as _html
import re

USED = []

TOKENS = """
:root{
  --paper:#F8FAFC; --surface:#FFFFFF; --surface-2:#F1F5F9; --line:#E2E8F0; --line-strong:#CBD5E1;
  --ink:#0F172A; --ink-2:#334155; --ink-3:#475569;
  --brand:#0B1B3A; --brand-hover:#16305F; --brand-soft:#E7EEFB; --on-brand:#FFFFFF;
  --accent:#0A66FF; --accent-soft:#E6F0FF; --cobalto:#0A4BD6; --portada-cielo:#38BDF8;
  --radius-sm:8px; --radius-md:12px; --radius-lg:18px; --radius-xl:24px; --radius-pill:999px;
  --shadow-md:0 8px 20px rgba(11,27,58,.08); --shadow-lg:0 18px 40px rgba(11,27,58,.14);
  --shadow-glass:0 22px 50px rgba(11,27,58,.18); --glass:rgba(255,255,255,.95); --glass-borde:rgba(255,255,255,.75);
  --font-sans:"Manrope",system-ui,sans-serif; --font-display:"Manrope",system-ui,sans-serif; --font-serif:"Instrument Serif",Georgia,serif;
  --ig-margen:120px;
}
"""

# base.css de semana 2, con las fuentes apuntando a ../../semana2/build/fonts (el HTML vive en semana4/build/)
BASE = open('/home/claude/pazos/semana2/build/base.css').read().replace('url(fonts/', 'url(../../semana2/build/fonts/')

EXTRA = r"""
/* ---------- stories 1080×1920 ---------- */
.st{width:1080px;height:1920px;position:relative;overflow:hidden;padding:332px 90px 250px;display:flex;flex-direction:column;justify-content:center;
    background-size:cover;background-position:center}
.st + .st,.s + .st,.st + .s{margin-top:40px}
.st .top{top:250px;left:90px;right:90px}
.st-c{display:flex;flex-direction:column}
.hole{flex:none;display:block}
.content{position:relative}
.etq{align-self:flex-start;display:inline-block;font-size:30px;font-weight:800;letter-spacing:1px;border-radius:var(--radius-pill);padding:10px 24px;line-height:1.2}
"""

LOGO = '<img src="../../kit/assets/pazos-isotipo.svg" alt="">'
ARROW = ('<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" '
         'stroke-linejoin="round"><path d="M4 12h16M14 6l6 6-6 6"/></svg>')


def plain(x):
    x = re.sub(r'<br\s*/?>', ' ', x)
    x = re.sub(r'<svg.*?</svg>', '', x, flags=re.S)
    x = re.sub(r'<[^>]+>', '', x)
    return re.sub(r'\s+', ' ', _html.unescape(x)).strip()


def t(tag, cls, text, style=None):
    c = 't' + (' ' + cls if cls else '')
    s = f' style="{style}"' if style else ''
    USED.append(plain(text))
    return f'<{tag} class="{c}"{s}>{text}</{tag}>'


def top(n, total=6):
    num = f'<div class="num">{n}/{total}</div>' if n else ''
    return f'<div class="top"><div class="logo">{LOGO}<span>Paz<span class="os">OS</span></span></div>{num}</div>'


def foot():
    return '<div class="foot"><span>@paz.os_mx</span></div>'


def section(cls, sid, inner, style=''):
    st = f' style="{style}"' if style else ''
    return f'<section class="{cls}" id="{sid}"{st}>\n{inner}\n</section>'


def doc(title, sections):
    return ('<!DOCTYPE html><html lang="es"><head><meta charset="utf-8">'
            f'<title>{title}</title><style>{TOKENS}{BASE}{EXTRA}</style></head><body>\n'
            + '\n'.join(sections) + '\n</body></html>')
