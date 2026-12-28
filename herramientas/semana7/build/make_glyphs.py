"""Genera fonts/pazos-simbolos.ttf: solo ✓ (U+2713) y ✕ (U+2715), trazo redondeado, para que los chips
muestren el carácter real del guion con el mismo peso visual de Manrope 800 (Manrope latin no trae esos glifos)."""
import math
from fontTools.fontBuilder import FontBuilder
from fontTools.pens.ttGlyphPen import TTGlyphPen

W = 140  # grosor del trazo

def circle(pen, cx, cy, r, n=16):
    pts = [(cx + r * math.cos(-2 * math.pi * i / n), cy + r * math.sin(-2 * math.pi * i / n)) for i in range(n)]
    pen.moveTo(tuple(map(round, pts[0])))
    for p in pts[1:]: pen.lineTo(tuple(map(round, p)))
    pen.closePath()

def seg(pen, a, b, w=W):
    (x0, y0), (x1, y1) = a, b
    dx, dy = x1 - x0, y1 - y0; L = math.hypot(dx, dy); nx, ny = -dy / L * w / 2, dx / L * w / 2
    pts = [(x0 + nx, y0 + ny), (x0 - nx, y0 - ny), (x1 - nx, y1 - ny), (x1 + nx, y1 + ny)]
    pen.moveTo(tuple(map(round, pts[0])))
    for p in pts[1:]: pen.lineTo(tuple(map(round, p)))
    pen.closePath()

def poly(points):
    pen = TTGlyphPen(None)
    for a, b in zip(points, points[1:]): seg(pen, a, b)
    for p in points: circle(pen, *p, W / 2)
    return pen.glyph()

def xmark():
    pen = TTGlyphPen(None)
    for a, b in [((200, 60), (740, 600)), ((740, 60), (200, 600))]: seg(pen, a, b)
    for p in [(200, 60), (740, 600), (740, 60), (200, 600)]: circle(pen, *p, W / 2)
    return pen.glyph()

fb = FontBuilder(1000, isTTF=True)
names = ['.notdef', 'space', 'check', 'xmark']
fb.setupGlyphOrder(names)
fb.setupCharacterMap({0x20: 'space', 0x2713: 'check', 0x2715: 'xmark'})
empty = TTGlyphPen(None).glyph()
fb.setupGlyf({'.notdef': empty, 'space': empty, 'check': poly([(170, 360), (410, 110), (880, 640)]), 'xmark': xmark()})
fb.setupHorizontalMetrics({'.notdef': (500, 0), 'space': (260, 0), 'check': (1040, 100), 'xmark': (940, 130)})
fb.setupHorizontalHeader(ascent=1000, descent=-250)
fb.setupNameTable({'familyName': 'PazOS Simbolos', 'styleName': 'Regular'})
fb.setupOS2(sTypoAscender=1000, sTypoDescender=-250, usWinAscent=1000, usWinDescent=250)
fb.setupPost()
fb.save('/home/claude/pazos/semana7/build/fonts/pazos-simbolos.ttf')
print('ok')
