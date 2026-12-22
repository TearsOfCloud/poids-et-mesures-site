"""Helpers de dessin (Pillow) pour les vidéos 281/282 : objets simples en papier. N'étend pas pm_engine."""
import sys, os, math, random
sys.path.insert(0, '/home/user/poids-et-mesures-site/production/engine')
from pm_engine import *
from PIL import Image, ImageDraw, ImageFilter, ImageChops
import numpy as np

YEL_PALE = (253, 241, 170); CORAL_PALE = (240, 200, 184); GREEN_DK = (62, 106, 72)

def surf(w, h): return Image.new('RGBA', (int(w), int(h)), (0, 0, 0, 0))

def words_upto(text, p):
    """Révèle un texte mot à mot (p 0..1) en gardant les * équilibrés."""
    ws = text.split(' '); n = int(math.ceil(len(ws) * clamp(p)))
    s = ' '.join(ws[:n])
    if s.count('*') % 2: s += '*'
    return s

# ---------- photo grise -> trame photocopie ----------
def photo_gray(w, h, seed=0):
    rng = random.Random(seed); im = Image.new('L', (w, h)); d = ImageDraw.Draw(im)
    for y in range(h): d.line([(0, y), (w, y)], fill=int(236 - 70 * y / h))
    sx, sy, sr = rng.randint(w // 4, 3 * w // 4), rng.randint(h // 6, h // 3), rng.randint(h // 9, h // 6)
    d.ellipse([sx - sr, sy - sr, sx + sr, sy + sr], fill=255)
    for k, tone in enumerate((130, 70)):
        base = h * (0.62 + 0.14 * k); pts = [(0, h)]
        for x in range(0, w + 1, max(4, w // 12)): pts.append((x, base - rng.randint(0, int(h * 0.2)) - 10 * math.sin(x / 40 + k)))
        pts.append((w, h)); d.polygon(pts, fill=tone)
    return im.filter(ImageFilter.GaussianBlur(1.0))

def photocopy_obj(gray, mask, pad=9, contour=CREAM):
    w, h = gray.size; W2, H2 = w + 2 * pad, h + 2 * pad
    g = Image.new('L', (W2, H2), 255); g.paste(gray, (pad, pad))
    m = Image.new('L', (W2, H2), 0); m.paste(mask, (pad, pad))
    grown = m.filter(ImageFilter.MaxFilter(2 * pad + 1))
    out = Image.new('RGBA', (W2, H2), contour + (0,)); out.putalpha(grown)
    dots = photocopy(g); dots.putalpha(ImageChops.multiply(dots.getchannel('A'), m))
    out.alpha_composite(dots)
    return out

def photo_thumb(w, h, seed=0, border=INK):
    g = photo_gray(w, h, seed); S = Image.new('RGBA', (w + 24, h + 24), CREAM + (255,))
    S.alpha_composite(photocopy(g), (12, 12)); d = ImageDraw.Draw(S); d.rectangle([0, 0, S.width - 1, S.height - 1], outline=border, width=4)
    return S

def phone_copy(w, h, tilt_glare=True):
    """Téléphone en photo N&B photocopiée, contour crème."""
    g = Image.new('L', (w, h), 255); d = ImageDraw.Draw(g); m = Image.new('L', (w, h), 0); md = ImageDraw.Draw(m)
    md.rounded_rectangle([0, 0, w - 1, h - 1], int(w * 0.14), fill=255)
    d.rounded_rectangle([0, 0, w - 1, h - 1], int(w * 0.14), fill=70)
    ins = int(w * 0.07)
    for y in range(ins, h - ins): d.line([(ins, y), (w - ins, y)], fill=int(215 - 80 * (y / h)))
    sw = w - 2 * ins
    d.ellipse([w // 2 - 70, ins + 90, w // 2 + 70, ins + 230], fill=250)   # une "photo" : soleil
    d.polygon([(ins, h - ins), (ins, h * 0.68), (w * 0.4, h * 0.55), (w * 0.7, h * 0.7), (w - ins, h * 0.6), (w - ins, h - ins)], fill=90)
    if tilt_glare: d.polygon([(ins, ins), (ins + sw * 0.5, ins), (ins, ins + sw * 0.9)], fill=245)
    d.rounded_rectangle([w // 2 - 40, 14, w // 2 + 40, 26], 6, fill=30)
    return photocopy_obj(g.filter(ImageFilter.GaussianBlur(0.8)), m)

# ---------- objets en papier ----------
def splash(w, h, seed=1, color=BLUE, spikes=18):
    rng = random.Random(seed); S = surf(w, h); d = ImageDraw.Draw(S); cx, cy = w / 2, h * 0.92
    pts = []
    for i in range(spikes * 2 + 1):
        a = math.pi + math.pi * i / (spikes * 2); r = (0.5 if i % 2 else 1.0) * rng.uniform(0.65, 1.0)
        pts.append((cx + math.cos(a) * r * w / 2, cy + math.sin(a) * r * h * 0.9))
    d.polygon(pts + [(w * 0.9, h), (w * 0.1, h)], fill=color + (255,))
    for _ in range(7):
        a = rng.uniform(math.pi * 1.1, math.pi * 1.9); r = rng.uniform(0.85, 1.05); s = rng.randint(10, 26)
        x, y = cx + math.cos(a) * r * w / 2, cy + math.sin(a) * r * h * 0.95
        d.polygon([(x, y - s * 1.6), (x + s, y), (x, y + s * 0.8), (x - s, y)], fill=color + (255,))
    return S

def water(w, h, seed=2, color=BLUE):
    rng = random.Random(seed); S = surf(w, h); d = ImageDraw.Draw(S)
    pts = [(x, 16 + rng.random() * 22 + 10 * math.sin(x / 55)) for x in range(0, w + 1, 18)]
    d.polygon(pts + [(w, h), (0, h)], fill=color + (255,))
    for k in range(3):
        y = 120 + k * 70; d.line([(60 + k * 90, y), (w - 200 + k * 60, y)], fill=BLUE_PALE + (255,), width=6)
    return S

def chrono(size, hand_deg=0.0, pie_deg=0.0):
    S = surf(size, size + 40); d = ImageDraw.Draw(S); c = size / 2; cy = c + 40; r = size / 2 - 14
    d.rectangle([c - 28, 0, c + 28, 44], fill=INK)
    d.ellipse([c - r, cy - r, c + r, cy + r], fill=CREAM, outline=INK, width=12)
    if pie_deg > 0: d.pieslice([c - r + 40, cy - r + 40, c + r - 40, cy + r - 40], -90, -90 + pie_deg, fill=CORAL)
    for i in range(60):
        a = math.radians(i * 6 - 90); l = 26 if i % 5 == 0 else 12
        d.line([(c + math.cos(a) * (r - 14), cy + math.sin(a) * (r - 14)), (c + math.cos(a) * (r - 14 - l), cy + math.sin(a) * (r - 14 - l))], fill=INK, width=5 if i % 5 == 0 else 3)
    a = math.radians(hand_deg - 90)
    d.line([(c, cy), (c + math.cos(a) * (r - 40), cy + math.sin(a) * (r - 40))], fill=INK, width=10)
    d.ellipse([c - 14, cy - 14, c + 14, cy + 14], fill=INK)
    return S

def browser(w, h, url, url_size=38, bar=BLUE_PALE, body=WHITE, url_text=None, caret=False):
    S = surf(w, h); d = ImageDraw.Draw(S)
    d.rectangle([0, 0, w - 1, h - 1], fill=body + (255,), outline=INK, width=6)
    d.rectangle([3, 3, w - 4, 92], fill=bar + (255,)); d.line([(3, 92), (w - 4, 92)], fill=INK, width=4)
    for i, c in enumerate((CORAL, YEL, GREEN)): d.ellipse([24 + i * 36, 34, 24 + i * 36 + 22, 56], fill=c, outline=INK, width=3)
    d.rounded_rectangle([150, 18, w - 24, 76], 24, fill=WHITE + (255,), outline=INK, width=3)
    d.text((172, 47), url if url_text is None else url_text, font=font('mono', url_size), fill=INK, anchor='lm')
    return S

def laptop(w, h, screen_fn=None):
    S = surf(int(w * 1.14), h + 56); d = ImageDraw.Draw(S); ox = (S.width - w) // 2
    d.rounded_rectangle([ox, 0, ox + w, h], 22, fill=INK + (255,))
    d.rectangle([ox + 20, 20, ox + w - 20, h - 20], fill=CREAM + (255,))
    if screen_fn: screen_fn(d, (ox + 20, 20, ox + w - 20, h - 20))
    d.polygon([(0, h + 2), (S.width, h + 2), (S.width - 26, h + 50), (26, h + 50)], fill=GREY + (255,), outline=INK)
    d.rectangle([S.width / 2 - 70, h + 2, S.width / 2 + 70, h + 14], fill=(90, 88, 82, 255))
    return S

def envelope(w, h, fill=CREAM, seed=4, lw=7):
    S = surf(w, h); d = ImageDraw.Draw(S)
    d.rectangle([0, 0, w - 1, h - 1], fill=fill + (255,), outline=INK, width=lw)
    d.line([(0, 0), (w / 2, h * 0.58), (w, 0)], fill=INK, width=lw)
    d.line([(0, h - 1), (w * 0.38, h * 0.46)], fill=INK, width=lw - 2); d.line([(w, h - 1), (w * 0.62, h * 0.46)], fill=INK, width=lw - 2)
    return S

def padlock(size, open_p=0.0, body=YEL):
    S = surf(size, int(size * 1.3)); d = ImageDraw.Draw(S); w = size; bt = int(size * 0.5); lw = int(size * 0.13)
    lift = int(size * 0.22 * open_p); cx = w / 2; r = size * 0.28
    top = bt - r - lift
    d.arc([cx - r, top - r + r, cx + r, top + r + r], 180, 360, fill=INK, width=lw)
    d.line([(cx + r, top + r), (cx + r, bt)], fill=INK, width=lw)
    d.line([(cx - r, top + r), (cx - r, bt - lift * 0.9 - 2)], fill=INK, width=lw)
    d.rounded_rectangle([size * 0.08, bt, size * 0.92, size * 1.28], 22, fill=body + (255,), outline=INK, width=8)
    d.ellipse([cx - 16, bt + size * 0.2, cx + 16, bt + size * 0.2 + 32], fill=INK); d.polygon([(cx - 8, bt + size * 0.2 + 26), (cx + 8, bt + size * 0.2 + 26), (cx + 12, bt + size * 0.2 + 72), (cx - 12, bt + size * 0.2 + 72)], fill=INK)
    return S

def toggle(w, h, on=True, color=GREEN):
    S = surf(w, h); d = ImageDraw.Draw(S)
    d.rounded_rectangle([0, 0, w - 1, h - 1], h // 2, fill=(color if on else (190, 188, 180)) + (255,), outline=INK, width=4)
    k = h - 12; x = w - 6 - k if on else 6
    d.ellipse([x, 6, x + k, 6 + k], fill=WHITE + (255,), outline=INK, width=3)
    return S

def check_mark(f, cx, cy, s, p=1.0, color=GREEN_DK, width=18):
    f.line([(cx - s * 0.5, cy), (cx - s * 0.12, cy + s * 0.4), (cx + s * 0.55, cy - s * 0.45)], color, width, p)

def cross_mark(f, cx, cy, s, p=1.0, color=CORAL, width=18):
    f.line([(cx - s / 2, cy - s / 2), (cx + s / 2, cy + s / 2)], color, width, clamp(p * 2))
    if p > 0.5: f.line([(cx + s / 2, cy - s / 2), (cx - s / 2, cy + s / 2)], color, width, clamp(p * 2 - 1))

def arrow(f, a, b, p=1.0, color=CORAL, width=12, head=34):
    f.line([a, b], color, width, p)
    if p >= 0.98:
        ang = math.atan2(b[1] - a[1], b[0] - a[0]); d = ImageDraw.Draw(f.im)
        pts = [b, (b[0] - head * math.cos(ang - 0.45), b[1] - head * math.sin(ang - 0.45)), (b[0] - head * math.cos(ang + 0.45), b[1] - head * math.sin(ang + 0.45))]
        d.polygon(pts, fill=color)

def kicker(f, t, text, cx=300, cy=170, fill=GREEN, appear=0.0, color=CREAM, size=32):
    f.label(cx, cy, text, size=size, fill=fill, color=color, t=t, appear=appear, rot=-1.5)

def dashed_rect(f, box, color=GREY, width=4, dash=18):
    d = ImageDraw.Draw(f.im); x0, y0, x1, y1 = box
    for x in range(int(x0), int(x1), dash * 2):
        d.line([(x, y0), (min(x + dash, x1), y0)], fill=color, width=width); d.line([(x, y1), (min(x + dash, x1), y1)], fill=color, width=width)
    for y in range(int(y0), int(y1), dash * 2):
        d.line([(x0, y), (x0, min(y + dash, y1))], fill=color, width=width); d.line([(x1, y), (x1, min(y + dash, y1))], fill=color, width=width)
