"""Helpers de dessin (Pillow) partages par les plans 289 / 290. Ne modifie pas pm_engine."""
import math, random, sys
sys.path.insert(0, '/home/user/poids-et-mesures-site/production/engine')
from pm_engine import *
from PIL import Image, ImageDraw, ImageFilter

def blank(w, h): return Image.new('RGBA', (w, h), (0, 0, 0, 0))

def glyph_line(d, x, y, h, wmax, seed, color=INK):
    """Pseudo-glyphes : blocs, barres, crochets. Aucune ecriture reelle."""
    rnd = random.Random(seed); x0 = x; lw = max(3, int(h * .13))
    while x < x0 + wmax - h * 1.2:
        cw = int(h * rnd.uniform(.6, 1.0)); k = rnd.randint(0, 5)
        if k == 0: d.rectangle([x, y, x + cw, y + h], outline=color, width=lw); d.line([x + cw // 2, y, x + cw // 2, y + h], fill=color, width=lw)
        elif k == 1: d.line([x, y + h * .2, x + cw, y + h * .2], fill=color, width=lw); d.line([x + cw * .5, y, x + cw * .5, y + h], fill=color, width=lw); d.line([x, y + h, x + cw, y + h * .75], fill=color, width=lw)
        elif k == 2: d.rectangle([x, y + h * .4, x + cw, y + h], fill=color); d.ellipse([x + cw * .3, y, x + cw * .7, y + h * .3], fill=color)
        elif k == 3: d.arc([x, y, x + cw, y + h], 200, 90, fill=color, width=lw); d.line([x + cw, y + h * .5, x + cw, y + h], fill=color, width=lw)
        elif k == 4: [d.line([x, y + h * i / 3, x + cw, y + h * i / 3], fill=color, width=lw) for i in range(4)]
        else: d.line([x, y, x + cw, y + h], fill=color, width=lw); d.line([x + cw, y, x, y + h], fill=color, width=lw)
        x += cw + int(h * .28)
        if rnd.random() < .16: x += int(h * .5)
    return x

def menu_surface(w, h, seed=5, rows=None):
    S = Image.new('RGBA', (w, h), (247, 240, 220, 255)); d = ImageDraw.Draw(S)
    d.rectangle([0, 0, w - 1, h - 1], outline=INK, width=6); d.rectangle([22, 22, w - 23, h - 23], outline=INK, width=2)
    gh = 64
    x = glyph_line(d, 70, 60, gh, w - 140, seed + 1); d.rectangle([70, 150, w - 70, 156], fill=INK)
    rows = rows or 9; y = 200; rh = (h - 300) // rows
    for i in range(rows):
        if i in (3, 6):
            d.rectangle([70, y + 6, 70 + int(w * .38), y + 54], fill=INK); glyph_line(d, 82, y + 14, 28, int(w * .36), seed + 40 + i, CREAM); y += rh; continue
        glyph_line(d, 70, y, 40, int(w * .52), seed + i * 3)
        for xx in range(int(w * .60), w - 230, 16): d.ellipse([xx, y + 34, xx + 4, y + 38], fill=GREY)
        for j in range(3): d.rectangle([w - 200 + j * 44, y + 6, w - 170 + j * 44, y + 40], outline=INK, width=4)
        glyph_line(d, 70, y + 56, 20, int(w * .4), seed + 99 + i, GREY)
        y += rh
    return S

def rrect(w, h, fill, r=24, outline=None, ow=0):
    S = blank(w, h); ImageDraw.Draw(S).rounded_rectangle([0, 0, w - 1, h - 1], r, fill=fill + (255,), outline=outline, width=ow); return S

def phone(w, h):
    S = blank(w, h); d = ImageDraw.Draw(S)
    d.rounded_rectangle([0, 0, w - 1, h - 1], 46, fill=INK + (255,)); d.rounded_rectangle([16, 16, w - 17, h - 17], 34, fill=WHITE + (255,))
    d.rounded_rectangle([w // 2 - 50, 26, w // 2 + 50, 40], 7, fill=INK + (255,)); return S

def bubble(w, h, fill=BLUE, tail='l', r=34):
    S = blank(w + 30, h); d = ImageDraw.Draw(S); ox = 30 if tail == 'l' else 0
    d.rounded_rectangle([ox, 0, ox + w - 1, h - 1], r, fill=fill + (255,))
    if tail == 'l': d.polygon([(ox + 4, h - 70), (0, h - 22), (ox + 60, h - 30)], fill=fill + (255,))
    else: d.polygon([(w - 4, h - 70), (w + 29, h - 22), (w - 60, h - 30)], fill=fill + (255,))
    return S

def typed_surf(text, n, size, maxw, color=INK, fname='med', lead=1.22, hl=None):
    """Texte tape caractere par caractere, mise en page fixee sur le texte complet (pas de saut de ligne)."""
    fnt = font(fname, size); tmp = ImageDraw.Draw(Image.new('RGBA', (4, 4))); lines = wrap(text, fnt, maxw, tmp)
    lh = int(size * lead); Sf = blank(maxw + 30, lh * len(lines) + 16); d = ImageDraw.Draw(Sf); k = 0
    for i, l in enumerate(lines):
        if k >= n: break
        part = l[:max(0, n - k)]; d.text((10, 6 + i * lh), part, font=fnt, fill=color); k += len(l) + 1
    return Sf, lh * len(lines) + 16

def caret_ok(t): return int(t * 2) % 2 == 0

def halftone(w, h, paint, shade_noise=True):
    """Photo detouree photocopiee : paint(draw) dessine des gris sur fond 255. Retour RGBA : contour creme + trame."""
    g = Image.new('L', (w, h), 255); paint(ImageDraw.Draw(g))
    mask = g.point(lambda v: 255 if v < 250 else 0)
    big = mask.filter(ImageFilter.MaxFilter(17)); out = Image.new('RGBA', (w, h), (0, 0, 0, 0))
    out.paste(Image.new('RGBA', (w, h), CREAM + (255,)), (0, 0), big)
    out.paste(Image.new('RGBA', (w, h), (225, 218, 198, 255)), (0, 0), mask)
    dots = photocopy(g.filter(ImageFilter.GaussianBlur(1.2)).point(lambda v: min(255, int(v * 1.0))))
    out.alpha_composite(dots)
    return out

def radial(d, box, c0, c1, steps=26):
    x0, y0, x1, y1 = box
    for i in range(steps):
        k = i / (steps - 1); sh = int(c0 + (c1 - c0) * k); e = (1 - k) * .45
        d.ellipse([x0 + (x1 - x0) * e * .5 + (x1 - x0) * .08 * k, y0 + (y1 - y0) * e * .5 + (y1 - y0) * .0, x1 - (x1 - x0) * e * .5, y1 - (y1 - y0) * e * .5], fill=max(0, sh)) if False else None
    # degrade simple : cercles concentriques de l'exterieur vers le centre
    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2; rx, ry = (x1 - x0) / 2, (y1 - y0) / 2
    for i in range(steps):
        k = i / (steps - 1); s = 1 - k
        d.ellipse([cx - rx * s, cy - ry * s, cx + rx * s, cy + ry * s], fill=int(c0 + (c1 - c0) * k))

def clock_surface(size, minute_ang=-60, hour_ang=-100):
    """Horloge murale : anneau en trame photocopie + cadran creme + aiguilles."""
    def paint(d):
        radial(d, (0, 0, size, size), 70, 215)
    ring = halftone(size, size, paint)
    S = blank(size, size); S.alpha_composite(ring); d = ImageDraw.Draw(S); c = size / 2; r = size * .36
    d.ellipse([c - r - 14, c - r - 14, c + r + 14, c + r + 14], fill=INK + (255,)); d.ellipse([c - r, c - r, c + r, c + r], fill=WHITE + (255,))
    for i in range(60):
        a = math.radians(i * 6 - 90); l = 26 if i % 5 == 0 else 10
        d.line([c + math.cos(a) * (r - 8), c + math.sin(a) * (r - 8), c + math.cos(a) * (r - 8 - l), c + math.sin(a) * (r - 8 - l)], fill=INK, width=6 if i % 5 == 0 else 3)
    for hr in (12, 3, 6, 9):
        a = math.radians(hr * 30 - 90); d.text((c + math.cos(a) * (r - 66), c + math.sin(a) * (r - 66)), str(hr), font=font('black', 46), fill=INK, anchor='mm')
    for ang, ln, wd, col in ((hour_ang, .5, 14, INK), (minute_ang, .74, 9, INK)):
        a = math.radians(ang); d.line([c, c, c + math.cos(a) * r * ln, c + math.sin(a) * r * ln], fill=col, width=wd)
    d.ellipse([c - 13, c - 13, c + 13, c + 13], fill=INK); return S

def chair_surface(w=300, h=380):
    def paint(d):
        d.rounded_rectangle([40, 10, w - 40, 190], 22, fill=120); d.rounded_rectangle([60, 30, w - 60, 170], 14, fill=170)
        d.rounded_rectangle([20, 200, w - 20, 250], 16, fill=90)
        for x in (50, w - 66): d.rectangle([x, 250, x + 16, h - 10], fill=60)
        d.rectangle([40, 190, 70, 215], fill=70); d.rectangle([w - 70, 190, w - 40, 215], fill=70)
    return halftone(w, h, paint)

def stetho_surface(w=420, h=520):
    def paint(d):
        d.arc([60, 20, w - 60, 330], 0, 180, fill=70, width=26)
        d.line([60, 175, 70, 40], fill=70, width=24); d.line([w - 60, 175, w - 70, 40], fill=70, width=24)
        d.ellipse([46, 10, 94, 52], fill=120); d.ellipse([w - 94, 10, w - 46, 52], fill=120)
        d.line([w // 2, 330, w // 2, 380], fill=70, width=24); d.arc([w // 2 - 20, 300, w // 2 + 120, 440], 90, 270, fill=70, width=22)
        radial(d, (w // 2 - 20, 380, w // 2 + 150, 520), 40, 200)
    return halftone(w, h, paint)

def tag(text, size=56, fill=CREAM, color=INK, pad=34, border=None):
    fnt = font('black', size); tmp = ImageDraw.Draw(Image.new('RGBA', (4, 4))); tw = int(tmp.textlength(text, font=fnt))
    Sf = paper_piece(tw + pad * 2, int(size * 1.7), fill, False, 1, border); ImageDraw.Draw(Sf).text((Sf.width / 2, Sf.height / 2), text, font=fnt, fill=color, anchor='mm'); return Sf

def assistants(f, t, cx, cy, appear=0.0, step=0.45, size=56):
    """Pastilles dans l'ordre fixe : ChatGPT, Claude, Gemini, Le Chat (grille 2x2)."""
    names = ['ChatGPT', 'Claude', 'Gemini', 'Le Chat']; pos = [(-215, -60), (215, -60), (-215, 70), (215, 70)]; rots = [-2, 2, 2, -2]
    for i, (n, (dx, dy)) in enumerate(zip(names, pos)):
        f.card(cx + dx, cy + dy, 400, 110, text=n, size=size, rot=rots[i], appear=appear + i * step, t=t, hl_delay=9)

def check_icon(d, x, y, s, color=INK, w=14):
    d.line([x, y + s * .5, x + s * .38, y + s * .9, x + s, y], fill=color, width=w, joint='curve')

def geste(f, t, title_rows, hl_row=2, appear=0.0):
    """Carte « Le geste » : bande bleue dechiree + 3 lignes numerotees."""
    f.band(540, 400, 860, 150, BLUE, t=t, appear=appear, seed=11)
    if t > appear + 0.2: f.text(480, 400, 'LE GESTE', 96, 'black', CREAM, 700, 'center', t=t, appear=appear + 0.2)
    for i, txt in enumerate(title_rows):
        y = 700 + i * 250; a = appear + 0.8 + i * 0.7
        f.card(530, y, 780, 200, text='', rot=(-1.5, 1.2, -0.8)[i], appear=a, t=t, seed=i + 3)
        if t > a + 0.1: f.text(534, y - 2, txt.replace('*', '') if i != hl_row else txt, 64, 'black', INK, 680, 'left', t=t, appear=a + 0.1, hl_delay=0.6)
        s, p = f.glue(t, a)
        if p > 0:
            N = blank(100, 100); dd = ImageDraw.Draw(N); dd.ellipse([4, 4, 96, 96], fill=INK + (255,)); dd.text((50, 50), str(i + 1), font=font('black', 64), fill=CREAM, anchor='mm')
            f.put(N, 100, y, 0, s, 1, True, 6)
