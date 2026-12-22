"""Illustrations dessinées en code (Pillow) partagées par les plans 287 et 288. Aucun logo réel, aucune donnée réelle."""
import math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'engine'))
from pm_engine import *
from PIL import Image, ImageDraw, ImageFilter, ImageChops
import numpy as np

ORANGE = (255, 150, 28); ASSIST = ['ChatGPT', 'Claude', 'Gemini', 'Le Chat']
_c = {}
def memo(key, fn):
    if key not in _c: _c[key] = fn()
    return _c[key]
def D(f): return ImageDraw.Draw(f.im, 'RGBA')

def place(f, S, cx, cy, t, appear, rot=0, shadow=True, off=10, sc=1.0):
    """COLLE : échelle 92->100 %, rebond, ombre dure."""
    s, p = f.glue(t, appear)
    if p <= 0: return
    f.put(S, cx, cy, rot, s * sc, ease_out(prog(t, appear, 0.08)), shadow, off)

def tt(f, x, y, text, size, fname='med', maxw=700, t=99, appear=0.0, cps=15.0, words=False, color=INK, caret=True):
    """Texte tapé aligné en haut à gauche (x,y = coin), hauteur stable. words=True : 1 mot toutes les 3 images."""
    if t < appear: return
    n = (t - appear)
    if words:
        ws = text.split(' '); k = int(n * 10) + 1; shown = ' '.join(ws[:k]); done = k >= len(ws)
    else:
        k = int(n * cps); shown = text[:k]; done = k >= len(text)
    if shown.count('*') % 2: shown += '*'
    if caret and not done and int(t * 3) % 2 == 0: shown += '|'
    full = text_surface(text, size, fname, color, maxw, 'left'); S = text_surface(shown, size, fname, color, maxw, 'left')
    canvas = Image.new('RGBA', full.size, (0, 0, 0, 0)); canvas.alpha_composite(S, (0, 0))
    f.put(canvas, x + canvas.width / 2 - 12, y + canvas.height / 2, 0, 1.0, 1.0, shadow=False)

def rr(S, box, r, fill=None, outline=None, width=4):
    ImageDraw.Draw(S).rounded_rectangle(box, r, fill=fill, outline=outline, width=width)

def pill(text, w, h, size=56, fill=CREAM, color=INK, fname='black', border=INK):
    S = Image.new('RGBA', (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(S)
    d.rounded_rectangle([0, 0, w - 1, h - 1], h // 2, fill=fill, outline=border, width=5)
    d.text((w / 2, h / 2 + 2), text, font=font(fname, size), fill=color, anchor='mm'); return S

# ---------- glyphes (dessinés sur un ImageDraw) ----------
def g_mic(d, cx, cy, s, color):
    d.rounded_rectangle([cx - s * .2, cy - s * .5, cx + s * .2, cy + s * .08], int(s * .2), fill=color)
    d.arc([cx - s * .36, cy - s * .26, cx + s * .36, cy + s * .3], 0, 180, fill=color, width=max(3, int(s * .07)))
    d.line([(cx, cy + s * .3), (cx, cy + s * .48)], fill=color, width=max(3, int(s * .07)))
    d.line([(cx - s * .16, cy + s * .48), (cx + s * .16, cy + s * .48)], fill=color, width=max(3, int(s * .07)))
def g_wave(d, cx, cy, s, color, t=0.0):
    for i in range(-3, 4):
        h = s * (.12 + .28 * abs(math.sin(t * 4 + i * .9)) * (1 - abs(i) / 4.5)) + s * .05
        d.rounded_rectangle([cx + i * s * .15 - s * .045, cy - h, cx + i * s * .15 + s * .045, cy + h], 6, fill=color)
def g_eye(d, cx, cy, s, color, bg=CREAM, blink=1.0):
    n = 24; up = []; lo = []
    for k in range(n + 1):
        x = -1 + 2 * k / n; y = s * .34 * (1 - x * x) * max(.05, blink); up.append((cx + x * s * .55, cy - y)); lo.append((cx + x * s * .55, cy + y * .9))
    d.polygon(up + lo[::-1], fill=bg, outline=color)
    d.line(up + lo[::-1] + [up[0]], fill=color, width=max(3, int(s * .06)))
    if blink > .35: d.ellipse([cx - s * .17, cy - s * .17 * blink, cx + s * .17, cy + s * .17 * blink], fill=color)
def g_eye_i(d, cx, cy, s, color): g_eye(d, cx, cy, s, INK, CREAM)
def g_camera(d, cx, cy, s, color, lens=CREAM):
    d.rounded_rectangle([cx - s * .5, cy - s * .3, cx + s * .5, cy + s * .38], int(s * .1), fill=color)
    d.rounded_rectangle([cx - s * .22, cy - s * .42, cx + s * .08, cy - s * .26], int(s * .05), fill=color)
    d.ellipse([cx - s * .27, cy - s * .2, cx + s * .27, cy + s * .34], fill=lens); d.ellipse([cx - s * .19, cy - s * .12, cx + s * .19, cy + s * .26], fill=INK)
    d.ellipse([cx - s * .08, cy - s * .04, cx + s * .0, cy + s * .04], fill=lens)
    d.ellipse([cx + s * .3, cy - s * .2, cx + s * .4, cy - s * .1], fill=lens)
def g_tag(d, cx, cy, s, color):
    d.rounded_rectangle([cx - s * .5, cy - s * .32, cx + s * .5, cy + s * .32], int(s * .06), fill=color)
    for i, wv in enumerate([.8, .55, .7]): d.rectangle([cx - s * .4, cy - s * .2 + i * s * .15, cx - s * .4 + s * wv * .8, cy - s * .13 + i * s * .15], fill=INK)
def g_bubble(d, cx, cy, s, color, q=True):
    d.rounded_rectangle([cx - s * .5, cy - s * .38, cx + s * .5, cy + s * .24], int(s * .16), fill=color)
    d.polygon([(cx - s * .25, cy + s * .2), (cx - s * .38, cy + s * .46), (cx - s * .02, cy + s * .2)], fill=color)
    if q: d.text((cx, cy - s * .07), '?', font=font('black', int(s * .6)), fill=INK, anchor='mm')
def g_flame(d, cx, cy, s, color):
    P = [(0, -.55), (.12, -.3), (.3, -.1), (.36, .15), (.3, .38), (.15, .5), (0, .52), (-.15, .5), (-.3, .38), (-.36, .15), (-.28, -.05), (-.16, .02), (-.1, -.2)]
    d.polygon([(cx + x * s, cy + y * s) for x, y in P], fill=color)
    d.ellipse([cx - s * .14, cy + s * .14, cx + s * .14, cy + s * .42], fill=CREAM)
def g_plug(d, cx, cy, s, color):
    d.rounded_rectangle([cx - s * .3, cy - s * .12, cx + s * .3, cy + s * .34], int(s * .1), fill=color)
    d.rectangle([cx - s * .18, cy - s * .42, cx - s * .1, cy - s * .1], fill=color); d.rectangle([cx + s * .1, cy - s * .42, cx + s * .18, cy - s * .1], fill=color)
    d.rectangle([cx - s * .06, cy + s * .34, cx + s * .06, cy + s * .5], fill=color)
def g_pills(d, cx, cy, s, color):
    d.rounded_rectangle([cx - s * .32, cy - s * .38, cx + s * .32, cy + s * .42], int(s * .08), fill=color)
    d.rectangle([cx - s * .32, cy - s * .38, cx + s * .32, cy - s * .22], fill=INK)
    d.rectangle([cx - s * .06, cy - s * .08, cx + s * .06, cy + s * .26], fill=CREAM); d.rectangle([cx - s * .17, cy + s * .03, cx + s * .17, cy + s * .15], fill=CREAM)
def g_check(d, cx, cy, s, color): d.line([(cx - s * .3, cy), (cx - s * .08, cy + s * .24), (cx + s * .32, cy - s * .26)], fill=color, width=max(6, int(s * .12)), joint='curve')
def g_phone(d, cx, cy, s, color):
    d.rounded_rectangle([cx - s * .26, cy - s * .46, cx + s * .26, cy + s * .46], int(s * .08), fill=color)
    d.rectangle([cx - s * .2, cy - s * .36, cx + s * .2, cy + s * .3], fill=CREAM)

def icon_disc(r, glyph, fill=INK, color=CREAM, **kw):
    S = Image.new('RGBA', (2 * r + 4, 2 * r + 4), (0, 0, 0, 0)); d = ImageDraw.Draw(S)
    d.ellipse([2, 2, 2 * r + 2, 2 * r + 2], fill=fill); glyph(d, r + 2, r + 2, r * 1.15, color, **kw); return S

def arrow(f, p0, p1, p=1.0, color=INK, width=10):
    f.line([p0, p1], color, width, p)
    if p >= 1:
        a = math.atan2(p1[1] - p0[1], p1[0] - p0[0]); d = D(f)
        d.polygon([p1, (p1[0] - 34 * math.cos(a - .5), p1[1] - 34 * math.sin(a - .5)), (p1[0] - 34 * math.cos(a + .5), p1[1] - 34 * math.sin(a + .5))], fill=color)

def cross_surface(s=240, color=CORAL, w=26):
    S = Image.new('RGBA', (s, s), (0, 0, 0, 0)); d = ImageDraw.Draw(S)
    d.line([(24, 24), (s - 24, s - 24)], fill=color, width=w); d.line([(s - 24, 24), (24, s - 24)], fill=color, width=w); return S

def stamp_cross(f, cx, cy, t, appear, s=240, rot=0):
    p = prog(t, appear, 0.17)
    if p <= 0: return
    S = memo(('cross', s), lambda: cross_surface(s)); f.put(S, cx, cy, rot, 1.4 - .4 * ease_out(p), ease_out(p * 1.4), shadow=False)

# ---------- photo détourée photocopiée ----------
def cutout(gray, mask, outline=8):
    ph = photocopy(gray); ph.putalpha(ImageChops.multiply(ph.getchannel('A'), mask))
    big = mask.filter(ImageFilter.MaxFilter(2 * outline + 1))
    out = Image.new('RGBA', gray.size, (0, 0, 0, 0)); out.paste(CREAM + (255,), mask=big)
    out.paste(WHITE + (255,), mask=mask); out.alpha_composite(ph); return out

def washer_crop(w=860, h=700):
    def make():
        g = Image.new('L', (w, h), 235); d = ImageDraw.Draw(g); mask = Image.new('L', (w, h), 0)
        m = ImageDraw.Draw(mask); m.rounded_rectangle([14, 14, w - 15, h - 15], 40, fill=255)
        d.rectangle([0, 0, w, 250], fill=190)
        d.line([(0, 250), (w, 250)], fill=90, width=6)
        for r, v in ((82, 120), (68, 150), (46, 110)): d.ellipse([140 - r, 130 - r, 140 + r, 130 + r], fill=v)
        d.line([(140, 130), (140, 78)], fill=40, width=9)
        d.rectangle([320, 70, 590, 190], fill=50); d.rectangle([336, 90, 440, 112], fill=210); d.rectangle([336, 130, 520, 150], fill=170)
        d.ellipse([690 - 56, 130 - 56, 690 + 56, 130 + 56], fill=95)
        cx, cy = w // 2, 580
        for r, v in ((330, 130), (292, 220), (246, 60), (170, 100), (120, 45)): d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=v)
        d.arc([cx - 220, cy - 220, cx + 220, cy + 220], 200, 280, fill=200, width=14)
        return cutout(g, mask)
    return memo(('washer', w, h), make)
WASHER_LED = (690 + 0, 130)  # position du voyant dans washer_crop (coordonnées locales)

def draw_led(f, cx, cy, r, on):
    d = D(f)
    if on:
        for k, a in ((2.2, 35), (1.7, 60), (1.35, 100)): d.ellipse([cx - r * k, cy - r * k, cx + r * k, cy + r * k], fill=ORANGE + (a,))
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=ORANGE, outline=INK, width=5); d.ellipse([cx - r * .45, cy - r * .55, cx - r * .05, cy - r * .15], fill=(255, 226, 150))
    else:
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(150, 112, 70), outline=INK, width=5)

def label_sticker(w, h, seed=2, blur=7):
    """Étiquette de modèle FLOUE : aucun texte ni numéro lisible."""
    def make():
        rng = np.random.default_rng(seed); S = Image.new('RGBA', (w, h), WHITE + (255,)); d = ImageDraw.Draw(S)
        y = 26
        while y < h - 70:
            d.rectangle([24, y, 24 + int(rng.integers(w // 3, w - 90)), y + 20], fill=(40, 40, 44)); y += 40
        for x in range(24, w - 40, 11): d.rectangle([x, h - 62, x + int(rng.integers(3, 8)), h - 24], fill=INK)
        S = S.filter(ImageFilter.GaussianBlur(blur)); d = ImageDraw.Draw(S); d.rectangle([0, 0, w - 1, h - 1], outline=INK, width=5); return S
    return memo(('lab', w, h, seed), make)

def blur_rows(w, h, rows=3, seed=5):
    def make():
        rng = np.random.default_rng(seed); S = Image.new('RGBA', (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(S)
        for i in range(rows): d.rounded_rectangle([0, 10 + i * (h // rows), int(rng.integers(w // 2, w)), 10 + i * (h // rows) + 18], 8, fill=(60, 60, 66, 255))
        return S.filter(ImageFilter.GaussianBlur(4))
    return memo(('rows', w, h, rows, seed), make)

def loupe(r=90, color=CORAL):
    def make():
        S = Image.new('RGBA', (r * 3, r * 3), (0, 0, 0, 0)); d = ImageDraw.Draw(S); c = r + 10
        d.line([(c + r * .7, c + r * .7), (r * 2.7, r * 2.7)], fill=INK, width=26)
        d.ellipse([c - r, c - r, c + r, c + r], fill=(255, 255, 255, 70), outline=color, width=20); return S
    return memo(('loupe', r), make)

def phone_body(w, h):
    def make():
        S = Image.new('RGBA', (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(S)
        d.rounded_rectangle([0, 0, w - 1, h - 1], 74, fill=INK); d.rounded_rectangle([20, 20, w - 21, h - 21], 56, fill=WHITE)
        d.rounded_rectangle([w / 2 - 70, 34, w / 2 + 70, 58], 12, fill=INK); return S
    return memo(('phone', w, h), make)

def keyboard(w, h, mic=True, seed=0):
    """Clavier de téléphone dessiné. Retourne (surface, (cx, cy) du micro)."""
    def make():
        S = Image.new('RGBA', (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(S); d.rounded_rectangle([0, 0, w - 1, h - 1], 26, fill=(208, 206, 198), outline=INK, width=5)
        rows = ['AZERTYUIOP', 'QSDFGHJKLM', 'WXCVBN']; nrow = 4; rh = (h - 40) / nrow; mp = None
        for ri, row in enumerate(rows):
            n = len(row); kw = (w - 40) / 10 - 8; x0 = 20 + (w - 40 - n * (kw + 8)) / 2 + 4; y = 20 + ri * rh
            for i, ch in enumerate(row):
                x = x0 + i * (kw + 8); d.rounded_rectangle([x, y + 6, x + kw, y + rh - 10], 10, fill=WHITE, outline=INK, width=3)
                d.text((x + kw / 2, y + rh / 2 - 2), ch, font=font('bold', int(min(kw, rh) * .5)), fill=INK, anchor='mm')
        y = 20 + 3 * rh; kb = rh - 16
        d.rounded_rectangle([20, y + 6, 20 + (w - 40) * .2, y + rh - 10], 10, fill=(170, 168, 160), outline=INK, width=3)
        d.text((20 + (w - 40) * .1, y + rh / 2 - 2), '123', font=font('bold', int(rh * .4)), fill=INK, anchor='mm')
        sx0 = 20 + (w - 40) * .22; sx1 = 20 + (w - 40) * .76
        d.rounded_rectangle([sx0, y + 6, sx1, y + rh - 10], 10, fill=WHITE, outline=INK, width=3)
        d.rounded_rectangle([20 + (w - 40) * .78, y + 6, 20 + (w - 40) * .9, y + rh - 10], 10, fill=(170, 168, 160), outline=INK, width=3)
        if mic:
            mx = 20 + (w - 40) * .95 - 6; my = y + rh / 2 - 2; mp = (mx, my)
            g_mic(d, mx, my, rh * .62, INK)
        return S, mp
    return memo(('kb', w, h, mic), make)

def finger(w=250, h=760):
    """Gros doigt en photo N&B détourée, trame de photocopie."""
    def make():
        pad = 20; g = Image.new('L', (w, h), 255); mask = Image.new('L', (w, h), 0)
        for im, fill in ((mask, 255),):
            ImageDraw.Draw(im).rounded_rectangle([pad, pad, w - pad, h + 200], (w - 2 * pad) // 2, fill=fill)
        a = np.zeros((h, w), np.float32)
        xs = np.linspace(-1, 1, w)[None, :]; ys = np.linspace(0, 1, h)[:, None]
        a = 150 + 70 * np.abs(xs) ** 2 - 40 * (1 - ys) * (1 - np.abs(xs)) + 0 * ys
        g = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)); d = ImageDraw.Draw(g)
        d.ellipse([w * .22, pad + 40, w * .78, pad + 190], fill=120)           # ongle
        d.arc([w * .22, pad + 40, w * .78, pad + 190], 200, 340, fill=60, width=6)
        for k in range(3): d.line([(pad + 30, 330 + k * 8), (w - pad - 30, 330 + k * 8)], fill=100, width=3)
        return cutout(g, mask, 8)
    return memo(('finger', w, h), make)

def bubble(w, h, fill=BLUE_PALE, tail='left', border=INK):
    def make():
        S = Image.new('RGBA', (w, h + 36), (0, 0, 0, 0)); d = ImageDraw.Draw(S)
        d.rounded_rectangle([0, 0, w - 1, h - 1], 44, fill=fill, outline=border, width=5)
        if tail == 'left': pts = [(60, h - 4), (36, h + 34), (120, h - 4)]
        else: pts = [(w - 120, h - 4), (w - 36, h + 34), (w - 60, h - 4)]
        d.polygon(pts, fill=fill); d.line([pts[0], pts[1], pts[2]], fill=border, width=5)
        d.line([(pts[0][0] + 3, h - 3), (pts[2][0] - 3, h - 3)], fill=fill, width=8); return S
    return memo(('bub', w, h, fill, tail), make)

def assistants_grid(f, t, appear, cx, cy, pw=400, ph=110, gap=24, size=56):
    """Quatre pastilles, ordre fixe ChatGPT, Claude, Gemini, Le Chat (2x2)."""
    for i, name in enumerate(ASSIST):
        x = cx + (i % 2 - .5) * (pw + gap); y = cy + (i // 2 - .5) * (ph + gap)
        place(f, memo(('pill', name, pw, ph, size), lambda n=name: pill(n, pw, ph, size)), x, y, t, appear + .25 * i, rot=(-2, 1.5, 1, -1.5)[i])

def gesture_card(f, t, steps, appear=0.0, coral=2):
    """Carte « Le geste » : steps = [(glyph, texte)], 3 lignes."""
    f.band(500, 330, 560, 120, BLUE, t, appear, seed=4)
    if prog(t, appear + .15, .15) > 0: f.text(500, 330, 'LE GESTE', 76, 'black', CREAM, 520, t=t, appear=appear + .15)
    f.card(500, 880, 860, 860, '', t=t, appear=appear + .3, rot=0, border=INK)
    for i, (g, txt) in enumerate(steps):
        y = 640 + i * 270; a = appear + .7 + .6 * i
        place(f, memo(('gdisc', i, g.__name__, i == coral), lambda g=g, i=i: icon_disc(80, g, CORAL if i == coral else INK)), 215, y, t, a, shadow=False)
        place(f, memo(('gnum', i), lambda i=i: _numbadge(i + 1)), 160, y - 62, t, a + .05, shadow=False)
        f.text(620, y, txt, 70, 'black', INK, 560, 'left', t=t, appear=a + .1)

def _numbadge(n):
    S = Image.new('RGBA', (54, 54), (0, 0, 0, 0)); d = ImageDraw.Draw(S); d.rectangle([0, 0, 53, 53], fill=INK); d.text((27, 29), str(n), font=font('mono', 36), fill=YEL, anchor='mm'); return S
