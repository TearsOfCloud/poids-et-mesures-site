"""Helpers partagés des plans 283/284 (n'altère pas pm_engine)."""
import math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'engine'))
from pm_engine import *
from PIL import Image, ImageDraw, ImageFilter

def wob(t, a=0.5, p=1.3, ph=0.0): return a * math.sin(t * p + ph)

def tx(f, x, y, text, size=64, fname='black', color=INK, maxw=800, align='left', t=99, appear=0.0, alpha=1.0, rot=0, hl_delay=0.2, lead=1.12, anchor='tl'):
    """Texte posé avec *surlignage*. anchor 'tl' : (x,y)=coin haut-gauche du texte ; 'c' : centre."""
    p = prog(t, appear, 0.15)
    if p <= 0: return
    hp = ease_out(prog(t, appear + hl_delay, 0.35))
    S = text_surface(text, size, fname, color, maxw, align, lead=lead, hl_p=hp)
    if anchor == 'tl': cx, cy = x - 12 + S.width / 2, y - 8 + S.height / 2
    else: cx, cy = x, y
    f.put(S, cx, cy, rot, 1.0, p * alpha, shadow=False)

def arrow(f, a, b, p=1.0, color=INK, width=10, head=34):
    if p <= 0: return
    d = ImageDraw.Draw(f.im, 'RGBA'); L = math.dist(a, b); ux, uy = (b[0] - a[0]) / L, (b[1] - a[1]) / L
    q = (a[0] + (b[0] - a[0]) * p, a[1] + (b[1] - a[1]) * p)
    d.line([a, q], fill=color, width=width)
    if p > 0.2:
        nx, ny = -uy, ux
        d.polygon([q, (q[0] - ux * head + nx * head * .55, q[1] - uy * head + ny * head * .55), (q[0] - ux * head - nx * head * .55, q[1] - uy * head - ny * head * .55)], fill=color)

def dashed_rect(f, x0, y0, x1, y1, p=1.0, color=INK, width=6, dash=24, gap=14):
    d = ImageDraw.Draw(f.im, 'RGBA'); pts = [(x0, y0), (x1, y0), (x1, y1), (x0, y1), (x0, y0)]
    tot = sum(math.dist(a, b) for a, b in zip(pts[:-1], pts[1:])); lim = tot * p; run = 0.0
    for a, b in zip(pts[:-1], pts[1:]):
        L = math.dist(a, b); pos = 0.0
        while pos < L and run < lim:
            e = min(L, pos + dash, pos + (lim - run))
            d.line([(a[0] + (b[0] - a[0]) * pos / L, a[1] + (b[1] - a[1]) * pos / L), (a[0] + (b[0] - a[0]) * e / L, a[1] + (b[1] - a[1]) * e / L)], fill=color, width=width)
            run += e - pos + gap; pos = e + gap

def hard_rect(f, x0, y0, x1, y1, fill=CREAM, outline=INK, width=5, off=9):
    d = ImageDraw.Draw(f.im, 'RGBA')
    d.rectangle([x0 + off, y0 + off, x1 + off, y1 + off], fill=INK + (150,))
    d.rectangle([x0, y0, x1, y1], fill=fill, outline=outline, width=width)

def battery(f, cx, cy, w, h, frac, color=BLUE, segs=8, over=0.0):
    """Batterie horizontale ; frac 0..1 ; segs séparateurs (1/8)."""
    x0, y0, x1, y1 = cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2
    d = ImageDraw.Draw(f.im, 'RGBA')
    d.rectangle([x0 + 10, y0 + 10, x1 + 10, y1 + 10], fill=INK + (150,))
    d.rectangle([x1, cy - h * .2, x1 + 30, cy + h * .2], fill=INK)
    d.rectangle([x0, y0, x1, y1], fill=CREAM, outline=INK, width=8)
    if frac > 0: d.rectangle([x0 + 8, y0 + 8, x0 + 8 + (w - 16) * clamp(frac), y1 - 8], fill=color)
    for i in range(1, segs):
        xx = x0 + w * i / segs; d.line([(xx, y0 + 8), (xx, y1 - 8)], fill=INK + (120,), width=3)
    d.rectangle([x0, y0, x1, y1], outline=INK, width=8)

_ph = {}
def phone_surf(w=220, h=400):
    if (w, h) in _ph: return _ph[(w, h)]
    g = Image.new('L', (w, h), 255); d = ImageDraw.Draw(g)
    d.rounded_rectangle([0, 0, w - 1, h - 1], 34, fill=60)
    for y in range(26, h - 26):                       # écran : dégradé gris
        d.line([(16, y), (w - 17, y)], fill=int(120 + 90 * y / h))
    d.rounded_rectangle([w * .36, 10, w * .64, 20], 5, fill=20)
    d.ellipse([w / 2 - 22, h - 58, w / 2 + 22, h - 14], outline=30, width=5)
    mask = Image.new('L', (w, h), 0); ImageDraw.Draw(mask).rounded_rectangle([0, 0, w - 1, h - 1], 34, fill=255)
    big = mask.filter(ImageFilter.MaxFilter(15))
    S = Image.new('RGBA', (w + 14, h + 14), (0, 0, 0, 0)); pad = Image.new('L', (w + 14, h + 14), 0); pad.paste(big, (7, 7))
    S.paste(CREAM + (255,), (0, 0), pad)
    dots = photocopy(g, scale=1.0); S.alpha_composite(dots, (7, 7)); _ph[(w, h)] = S
    return S

def thumb_surf(n=0, s=128):
    """Petite 'image générée' (soleil + colline) pour vignettes."""
    S = Image.new('RGBA', (s, s), CREAM + (255,)); d = ImageDraw.Draw(S)
    d.rectangle([0, 0, s - 1, s - 1], fill=BLUE_PALE, outline=INK, width=4)
    d.ellipse([s * .58, s * .14, s * .84, s * .40], fill=YEL, outline=INK, width=3)
    d.polygon([(0, s - 1), (s * (.25 + .05 * (n % 3)), s * .5), (s * .55, s - 1)], fill=GREEN, outline=INK)
    d.polygon([(s * .4, s - 1), (s * .8, s * .58), (s - 1, s - 1)], fill=GREEN_PALE, outline=INK)
    d.rectangle([0, 0, s - 1, s - 1], outline=INK, width=4)
    return S

def bubble(f, cx, cy, w, h, text, size=56, mine=True, t=99, appear=0.0, rot=0, fname='bold', color=INK, fill=None, hl=True):
    p = prog(t, appear, 0.17)
    if p <= 0: return
    fill = fill or (BLUE_PALE if mine else CREAM)
    S = Image.new('RGBA', (w, h + 30), (0, 0, 0, 0)); d = ImageDraw.Draw(S)
    d.rounded_rectangle([0, 0, w - 1, h - 1], 36, fill=fill, outline=INK, width=5)
    tx0 = w - 90 if mine else 40
    d.polygon([(tx0, h - 3), (tx0 + 46, h - 3), (tx0 + (30 if mine else 6), h + 28)], fill=fill, outline=INK)
    d.line([(tx0 + 4, h - 3), (tx0 + 42, h - 3)], fill=fill, width=6)
    T = text_surface(text, size, fname, color, w - 60, 'center', hl_p=ease_out(prog(t, appear + .25, .35)) if hl else 0)
    S.alpha_composite(T, ((w - T.width) // 2, max(4, (h - T.height) // 2)))
    f.put(S, cx, cy, rot, 0.85 + 0.15 * ease_out(p), ease_out(p * 2))

def note_piece(f, cx, cy, w, h, text, size=56, fill=CREAM, rot=0, t=99, appear=0.0, torn=True, seed=2, color=INK, fname='black', align='center'):
    f.card(cx, cy, w, h, text, size, fname, fill, color, rot, t, appear, align, torn=torn, seed=seed)

def padlock(f, cx, cy, s=1.0, color=CORAL, t=99, appear=0.0, rot=0):
    p = prog(t, appear, 0.2)
    if p <= 0: return
    S = Image.new('RGBA', (220, 260), (0, 0, 0, 0)); d = ImageDraw.Draw(S)
    d.arc([50, 10, 170, 140], 180, 360, fill=INK, width=24); d.line([(62, 75), (62, 120)], fill=INK, width=24); d.line([(158, 75), (158, 120)], fill=INK, width=24)
    d.rounded_rectangle([20, 110, 200, 250], 22, fill=color, outline=INK, width=6)
    d.ellipse([92, 150, 128, 186], fill=INK); d.rectangle([104, 175, 116, 220], fill=INK)
    f.put(S, cx, cy, rot, s * (0.9 + 0.1 * back_out(p, 2.2)), ease_out(p * 2))

def folder(f, cx, cy, w, h, label, t=99, appear=0.0, rot=0, size=48):
    p = prog(t, appear, 0.2)
    if p <= 0: return
    S = Image.new('RGBA', (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(S)
    d.polygon([(0, 30), (w * .38, 30), (w * .38 + 30, 0), (w * .44, 0), (w * .44 + 24, 30), (w - 1, 30), (w - 1, h - 1), (0, h - 1)], fill=(222, 190, 110), outline=INK)
    d.rectangle([0, 56, w - 1, h - 1], fill=(236, 208, 134), outline=INK, width=5)
    fnt = font('mono', size); d.text((w / 2, 56 + (h - 56) / 2), label, font=fnt, fill=INK, anchor='mm')
    f.put(S, cx, cy, rot, 0.92 + 0.08 * back_out(p, 2.2), ease_out(p * 2))

def loupe(f, cx, cy, r=70, p=1.0):
    d = ImageDraw.Draw(f.im, 'RGBA')
    ang = math.radians(45); hx, hy = cx + math.cos(ang) * r, cy + math.sin(ang) * r
    d.line([(hx, hy), (hx + 90, hy + 90)], fill=INK, width=26)
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(255, 255, 255, 70), outline=INK, width=12)

def sweep_rect(f, x0, y0, x1, y1, p, color=YEL):
    """Surligneur : bande jaune de x0 vers x1 (progression p), sous le texte déjà posé -> multiplie."""
    if p <= 0: return
    ov = Image.new('RGBA', f.im.size, (0, 0, 0, 0)); ImageDraw.Draw(ov).rectangle([x0, y0, x0 + (x1 - x0) * p, y1], fill=color + (255,))
    f.im.alpha_composite(ov)

def mono(f, cx, cy, text, size=30, t=99, appear=0.0, rot=0, fill=INK, color=CREAM): f.label(cx, cy, text, size, fill, color, t, appear, rot)
