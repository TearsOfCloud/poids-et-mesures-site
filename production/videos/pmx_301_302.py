"""Helpers des plans 301/302 (copies adaptées de kit.py / _pmx.py ; n'altère pas pm_engine)."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _pmx import *
from PIL import Image, ImageDraw

YEL_PALE = (253, 241, 170); CORAL_PALE = (240, 200, 184); GREEN_DK = (62, 106, 72)
CX = 500

def surf(w, h): return Image.new('RGBA', (int(w), int(h)), (0, 0, 0, 0))
def rise(t, t0, d=0.3): return ease_out(prog(t, t0, d))

def tick(f, cx, cy, s, p=1.0, color=GREEN_DK, width=16):
    f.line([(cx - s * 0.5, cy), (cx - s * 0.12, cy + s * 0.4), (cx + s * 0.55, cy - s * 0.45)], color, width, p)

def typed_hl(f, cx, cy, text, size, t, appear, cps, maxw, fname='mono', color=INK):
    """Frappe lettre à lettre avec mots *surlignés* ; mise en page figée sur le texte complet (pas de saut de ligne)."""
    fnt = font(fname, size); tmp = ImageDraw.Draw(Image.new('RGBA', (4, 4)))
    lines = wrap(text, fnt, maxw, tmp)
    n = int(max(0, (t - appear) * cps))
    if n <= 0: return
    out = []; cnt = 0
    for ln in lines:
        vis = ''
        for ch in ln:
            if ch == '*': vis += ch; continue
            if cnt >= n: break
            vis += ch; cnt += 1
        if vis.count('*') % 2: vis += '*'
        out.append(vis)
        if cnt >= n: break
    S = text_surface('\n'.join(out), size, fname, color, maxw, 'left', hl_p=1.0)
    # ancre : coin haut-gauche de la mise en page complète
    full = text_surface(text, size, fname, color, maxw, 'left', hl_p=1.0)
    f.im.alpha_composite(S, (int(cx - full.width / 2), int(cy - full.height / 2)))

def gear(r, teeth=10, color=CORAL, rot=0.0):
    S = surf(r * 2 + 30, r * 2 + 30); d = ImageDraw.Draw(S); c = r + 15; pts = []
    for i in range(teeth * 4):
        a = rot + 2 * math.pi * i / (teeth * 4); rr = r if (i % 4) in (0, 1) else r * 0.8
        pts.append((c + math.cos(a) * rr, c + math.sin(a) * rr))
    d.polygon(pts, fill=color + (255,), outline=INK)
    d.line(pts + [pts[0]], fill=INK, width=6)
    d.ellipse([c - r * 0.35, c - r * 0.35, c + r * 0.35, c + r * 0.35], fill=CREAM + (255,), outline=INK, width=6)
    return S

def cube(size, ay, ax=-0.5, colors=(BLUE_PALE, CREAM, YEL_PALE, GREEN_PALE, CREAM, BLUE_PALE)):
    V = [(x, y, z) for x in (-1, 1) for y in (-1, 1) for z in (-1, 1)]
    P = []
    for x, y, z in V:
        x1, z1 = x * math.cos(ay) + z * math.sin(ay), -x * math.sin(ay) + z * math.cos(ay)
        y1, z2 = y * math.cos(ax) - z1 * math.sin(ax), y * math.sin(ax) + z1 * math.cos(ax)
        P.append((x1 * size, y1 * size, z2))
    idx = [[0, 1, 3, 2], [4, 5, 7, 6], [0, 1, 5, 4], [2, 3, 7, 6], [0, 2, 6, 4], [1, 3, 7, 5]]
    faces = sorted(zip(idx, colors), key=lambda fc: -sum(P[i][2] for i in fc[0]))
    w = int(size * 3.6); S = surf(w, w); sh = surf(w, w); d = ImageDraw.Draw(S); ds = ImageDraw.Draw(sh); c = w / 2
    for fi, col in faces:
        pts = [(c + P[i][0], c + P[i][1]) for i in fi]
        ds.polygon([(x + 14, y + 14) for x, y in pts], fill=INK + (150,))
        d.polygon(pts, fill=col + (255,)); d.line(pts + [pts[0]], fill=INK, width=8, joint='curve')
    out = surf(w, w); out.alpha_composite(sh); out.alpha_composite(S)
    return out

def loupe(f, cx, cy, r=110, p=1.0):
    """Loupe à centre transparent (le texte reste lisible dessous)."""
    S = surf(r * 4, r * 4); d = ImageDraw.Draw(S); c = r * 2
    d.line([(c + r * 0.7, c + r * 0.7), (c + r * 1.6, c + r * 1.6)], fill=INK + (255,), width=26)
    d.ellipse([c - r, c - r, c + r, c + r], outline=INK + (255,), width=14)
    f.put(S, cx, cy, 0, 1.0, 1.0, shadow=False)

def lines_bars(d, x0, y0, w, n, gap=40, h=16, color=(150, 148, 140), lens=None):
    for i in range(n):
        ww = w * (lens[i % len(lens)] if lens else 1.0)
        d.rounded_rectangle([x0, y0 + i * gap, x0 + ww, y0 + i * gap + h], 8, fill=color)

def mono_tag(f, t, cx, cy, text, appear=0.0, size=32, fill=INK, color=CREAM, rot=0): f.label(cx, cy, text, size=size, fill=fill, color=color, t=t, appear=appear, rot=rot)
