"""Helpers dessin (Pillow) partagés par les plans 285/286. Ne modifie pas pm_engine."""
import os, sys, math
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'engine'))
from pm_engine import *
from PIL import Image, ImageDraw, ImageFilter
import numpy as np

NOTE = (255, 236, 150)
KRAFT = (214, 186, 140)

def pop(f, S, cx, cy, t, appear, rot=0.0, shadow=True, bob=0.0, off=10):
    s, p = f.glue(t, appear)
    if p > 0:
        f.put(S, cx, cy + bob * math.sin(t * 1.6 + cx * 0.01), rot, s, ease_out(prog(t, appear, 0.08)), shadow, off)

def hdr(f, t, text, y=205, appear=0.0, color=BLUE, size=56):
    f.band(480, y, 900, 120, color, t=t, appear=appear)
    f.text(480, y - 6, text, size=size, fname='black', color=CREAM, maxw=840, t=t, appear=appear + 0.25, hl_delay=9)

def bubble(w, h, text, size=56, fill=WHITE, color=INK, tail='l', border=INK, hlp=1.0):
    S = Image.new('RGBA', (w, h + 40), (0, 0, 0, 0)); d = ImageDraw.Draw(S)
    d.rounded_rectangle([0, 0, w - 1, h - 1], 34, fill=fill, outline=border, width=5)
    tx = 70 if tail == 'l' else w - 70
    d.polygon([(tx - 30, h - 6), (tx + 30, h - 6), (tx + (-25 if tail == 'l' else 25), h + 36)], fill=fill, outline=border)
    d.line([(tx - 26, h - 4), (tx + 26, h - 4)], fill=fill, width=8)
    T = text_surface(text, size, 'bold', color, w - 60, 'center', hl_p=hlp)
    S.alpha_composite(T, ((w - T.width) // 2, max(4, (h - T.height) // 2)))
    return S

def window(w, h, title='illustration'):
    S = Image.new('RGBA', (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(S)
    d.rounded_rectangle([0, 0, w - 1, h - 1], 22, fill=WHITE, outline=INK, width=5)
    d.rounded_rectangle([0, 0, w - 1, 70], 22, fill=INK); d.rectangle([0, 40, w - 1, 70], fill=INK)
    for i, c in enumerate([CORAL, YEL, GREEN]): d.ellipse([24 + i * 40, 24, 48 + i * 40, 48], fill=c)
    d.text((w - 24, 36), title, font=font('mono', 28), fill=CREAM, anchor='rm')
    return S

def box_surface(w=600, h=460):
    g = Image.new('L', (w, h), 255); d = ImageDraw.Draw(g)
    d.polygon([(110, 150), (490, 150), (470, 40), (130, 40)], fill=205)
    d.polygon([(40, 300), (110, 150), (40, 120), (0, 260)], fill=185)
    d.polygon([(560, 300), (490, 150), (560, 120), (599, 260)], fill=185)
    for y in range(150, 301):
        v = int(55 + (y - 150) / 150 * 85); x0 = 110 - (y - 150) * 70 / 150; x1 = 490 + (y - 150) * 70 / 150
        d.line([(x0, y), (x1, y)], fill=v)
    d.rectangle([40, 300, 560, 440], fill=170); d.rectangle([250, 300, 350, 440], fill=120)
    mask = g.point(lambda v: 255 if v < 250 else 0)
    base = Image.new('RGBA', (w, h), KRAFT + (0,)); base.putalpha(mask)
    base.alpha_composite(photocopy(g, ink=INK))
    d2 = ImageDraw.Draw(base)
    d2.polygon([(110, 150), (490, 150), (560, 300), (40, 300)], outline=INK)
    d2.rectangle([40, 300, 560, 440], outline=INK, width=4)
    return base

def letter(w, h, lines=5, p=1.0, hl=None):
    """Lettre en papier ; lignes = barres grises (texte illustratif non lisible). p = progression d'écriture 0..1.
    hl = {index_ligne: (x0frac, x1frac, progression)} surligneur jaune."""
    S = Image.new('RGBA', (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(S)
    d.rectangle([0, 0, w - 1, h - 1], fill=WHITE, outline=INK, width=4)
    d.rectangle([34, 40, 34 + w * 0.34, 54], fill=(60, 60, 58))
    gap = (h - 190) / lines
    for i in range(lines):
        y = 110 + i * gap; q = clamp(p * lines - i)
        ww = (w - 68) * (0.96 if i % 2 == 0 else 0.84) * q
        if hl and i in hl:
            a, b, hp = hl[i]; d.rectangle([34 + (w - 68) * a - 6, y - 8, 34 + (w - 68) * (a + (b - a) * hp), y + 26], fill=YEL)
        if ww > 2: d.rectangle([34, y, 34 + ww, y + 14], fill=(95, 93, 88))
    d.rectangle([34, h - 60, 34 + w * 0.22, h - 46], fill=(60, 60, 58))
    return S

def lamp(size=240, shade=CORAL):
    S = Image.new('RGBA', (size, size), (0, 0, 0, 0)); d = ImageDraw.Draw(S); s = size / 240
    d.polygon([(70 * s, 120 * s), (170 * s, 120 * s), (150 * s, 30 * s), (90 * s, 30 * s)], fill=shade, outline=INK)
    d.rectangle([114 * s, 120 * s, 126 * s, 205 * s], fill=INK)
    d.rounded_rectangle([75 * s, 200 * s, 165 * s, 222 * s], 8, fill=INK)
    return S

def calendar(w, h, rows=5, head=''):
    S = Image.new('RGBA', (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(S)
    d.rectangle([0, 0, w - 1, h - 1], fill=WHITE, outline=INK, width=5)
    d.rectangle([0, 0, w - 1, 80], fill=BLUE)
    if head: d.text((w / 2, 40), head, font=font('mono', 34), fill=CREAM, anchor='mm')
    cw = w / 7; ch = (h - 90) / rows
    for r in range(rows):
        for c in range(7):
            x, y = c * cw, 90 + r * ch
            d.rectangle([x, y, x + cw, y + ch], outline=(150, 148, 140), width=2)
            if r * 7 + c < 31: d.text((x + 10, y + 8), str(r * 7 + c + 1), font=font('mono', 24), fill=GREY)
    return S

def padlock(size=200, color=INK):
    S = Image.new('RGBA', (size, size), (0, 0, 0, 0)); d = ImageDraw.Draw(S); s = size / 200
    d.arc([50 * s, 10 * s, 150 * s, 120 * s], 180, 360, fill=color, width=int(16 * s))
    d.rounded_rectangle([30 * s, 80 * s, 170 * s, 190 * s], 18, fill=YEL, outline=color, width=int(6 * s))
    d.ellipse([88 * s, 112 * s, 112 * s, 136 * s], fill=color); d.rectangle([97 * s, 130 * s, 103 * s, 164 * s], fill=color)
    return S

def bank_card(w=520, h=320):
    S = Image.new('RGBA', (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(S)
    d.rounded_rectangle([0, 0, w - 1, h - 1], 28, fill=BLUE, outline=INK, width=5)
    d.rectangle([0, 50, w, 100], fill=INK)
    d.rounded_rectangle([40, 130, 120, 190], 10, fill=YEL, outline=INK, width=3)
    for i in range(4): d.rectangle([40 + i * 115, 225, 125 + i * 115, 245], fill=CREAM)
    d.text((40, 285), 'CARTE · exemple', font=font('mono', 28), fill=CREAM, anchor='lm')
    return S

def mag(size=300, handle=CORAL):
    S = Image.new('RGBA', (size, size), (0, 0, 0, 0)); d = ImageDraw.Draw(S); s = size / 300
    d.line([(190 * s, 190 * s), (280 * s, 280 * s)], fill=handle, width=int(34 * s))
    d.ellipse([20 * s, 20 * s, 210 * s, 210 * s], fill=(255, 255, 255, 60), outline=INK, width=int(12 * s))
    return S

def octagon(size=300, color=CORAL, text='STOP'):
    S = Image.new('RGBA', (size, size), (0, 0, 0, 0)); d = ImageDraw.Draw(S); c = size / 2; r = size / 2 - 6
    pts = [(c + r * math.cos(math.radians(22.5 + 45 * i)), c + r * math.sin(math.radians(22.5 + 45 * i))) for i in range(8)]
    d.polygon(pts, fill=color, outline=INK)
    d.line(pts + [pts[0]], fill=CREAM, width=6)
    d.text((c, c), text, font=font('black', int(size * .27)), fill=CREAM, anchor='mm')
    return S

def note(w, h, text, size=60, fill=NOTE, hlp=1.0, align='center', fname='black'):
    S = Image.new('RGBA', (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(S)
    d.rectangle([0, 0, w - 1, h - 1], fill=fill)
    T = text_surface(text, size, fname, INK, w - 50, align, hl_p=hlp)
    S.alpha_composite(T, ((w - T.width) // 2, (h - T.height) // 2))
    return S
