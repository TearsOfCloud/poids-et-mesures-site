"""Helpers des plans 305/306 (dessins en code, pièces de papier). N'altère ni pm_engine ni les kits existants."""
import os, sys, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', 'engine'))
from pm_engine import *
from PIL import Image, ImageDraw
import importlib.util as _iu
def _load(name, path):
    s = _iu.spec_from_file_location(name, path); m = _iu.module_from_spec(s); s.loader.exec_module(m); return m
_k = _load('kit_281_for_305', os.path.join(HERE, '281', 'kit.py'))
_x = _load('pmx_for_305', os.path.join(HERE, '_pmx.py'))
surf, phone_copy, laptop, toggle, padlock, chrono, photo_thumb = _k.surf, _k.phone_copy, _k.laptop, _k.toggle, _k.padlock, _k.chrono, _k.photo_thumb
check_mark, cross_mark, YEL_PALE, CORAL_PALE = _k.check_mark, _k.cross_mark, _k.YEL_PALE, _k.CORAL_PALE
tx, wob, hard_rect = _x.tx, _x.wob, _x.hard_rect

def rise(t, t0, d=0.3): return ease_out(prog(t, t0, d))

def arrow2(f, a, b, p=1.0, color=INK, width=10, head=34):
    if p <= 0: return
    d = ImageDraw.Draw(f.im, 'RGBA'); L = math.dist(a, b); ux, uy = (b[0]-a[0])/L, (b[1]-a[1])/L
    q = (a[0]+(b[0]-a[0])*p, a[1]+(b[1]-a[1])*p); d.line([a, q], fill=color, width=width)
    if p > 0.2:
        nx, ny = -uy, ux
        d.polygon([q, (q[0]-ux*head+nx*head*.55, q[1]-uy*head+ny*head*.55), (q[0]-ux*head-nx*head*.55, q[1]-uy*head-ny*head*.55)], fill=color)

def piece(f, t, cx, cy, w, h, text, size=60, fill=CREAM, color=INK, rot=0, appear=0.0, seed=1, torn=False, align='center'):
    f.card(cx, cy, w, h, text, size=size, fill=fill, color=color, rot=rot, appear=appear, t=t, seed=seed, torn=torn, align=align)

def stripe_barrier(w, h, a=CORAL, b=CREAM):
    S = surf(w, h); d = ImageDraw.Draw(S); d.rectangle([0, 0, w-1, h-1], fill=b+(255,))
    for x in range(-h, w, 70): d.polygon([(x, h), (x+35, h), (x+35+h, 0), (x+h, 0)], fill=a+(255,))
    d.rectangle([0, 0, w-1, h-1], outline=INK, width=7); return S

# ---------- icônes en papier ----------
def icon_mic(s=110):
    S = surf(s, s); d = ImageDraw.Draw(S)
    d.rounded_rectangle([s*.34, s*.05, s*.66, s*.58], s*.16, fill=INK+(255,))
    d.arc([s*.2, s*.3, s*.8, s*.78], 0, 180, fill=INK+(255,), width=8); d.line([(s/2, s*.78), (s/2, s*.95)], fill=INK+(255,), width=8)
    d.line([(s*.3, s*.95), (s*.7, s*.95)], fill=INK+(255,), width=8); return S
def icon_cloud(s=110):
    S = surf(s, s); d = ImageDraw.Draw(S)
    for (x, y, r) in [(.33, .55, .22), (.55, .42, .28), (.75, .6, .19)]: d.ellipse([s*(x-r), s*(y-r), s*(x+r), s*(y+r)], fill=BLUE_PALE+(255,), outline=INK+(255,), width=6)
    d.rectangle([s*.2, s*.6, s*.85, s*.78], fill=BLUE_PALE+(255,)); d.line([(s*.2, s*.78), (s*.85, s*.78)], fill=INK+(255,), width=6); return S
def icon_chip(s=110):
    S = surf(s, s); d = ImageDraw.Draw(S)
    for i in range(4):
        p = s*(.28+.15*i); d.line([(p, s*.08), (p, s*.92)], fill=INK+(255,), width=6); d.line([(s*.08, p), (s*.92, p)], fill=INK+(255,), width=6)
    d.rectangle([s*.2, s*.2, s*.8, s*.8], fill=YEL+(255,), outline=INK+(255,), width=7); d.text((s/2, s/2), 'IA', font=font('black', int(s*.32)), fill=INK, anchor='mm'); return S
def icon_speaker(s=110):
    S = surf(s, s); d = ImageDraw.Draw(S)
    d.polygon([(s*.1, s*.38), (s*.3, s*.38), (s*.52, s*.15), (s*.52, s*.85), (s*.3, s*.62), (s*.1, s*.62)], fill=INK+(255,))
    for r in (.2, .34): d.arc([s*(.55-r*.2), s*(.5-r), s*(.55+r*1.1), s*(.5+r)], -50, 50, fill=INK+(255,), width=7)
    return S
def icon_person(s=120, color=GREY):
    S = surf(s, s); d = ImageDraw.Draw(S)
    d.ellipse([s*.3, s*.05, s*.7, s*.45], fill=color+(255,)); d.pieslice([s*.1, s*.48, s*.9, s*1.3], 180, 360, fill=color+(255,)); return S

def teddy(s=420):
    """Peluche générique en papier (ours) : aucune marque."""
    S = surf(s, int(s*1.15)); d = ImageDraw.Draw(S); tan = (214, 178, 130); dk = (176, 138, 92)
    def el(b, fill=tan): d.ellipse([s*b[0], s*b[1], s*b[2], s*b[3]], fill=fill+(255,), outline=INK+(255,), width=7)
    el((.1, .05, .36, .31)); el((.64, .05, .9, .31)); el((.17, .12, .3, .25), dk); el((.7, .12, .83, .25), dk)
    el((.18, .78, .42, 1.1)); el((.58, .78, .82, 1.1)); el((.2, .5, .8, 1.0)); el((.14, .08, .86, .66)); el((.3, .38, .7, .6), CREAM)
    d.ellipse([s*.3, s*.3, s*.4, s*.4], fill=INK+(255,)); d.ellipse([s*.6, s*.3, s*.7, s*.4], fill=INK+(255,)); d.ellipse([s*.45, s*.42, s*.55, s*.5], fill=INK+(255,))
    d.arc([s*.4, s*.46, s*.6, s*.58], 20, 160, fill=INK+(255,), width=6)
    d.polygon([(s*.5, s*.7), (s*.36, s*.64), (s*.36, s*.78)], fill=CORAL+(255,), outline=INK+(255,)); d.polygon([(s*.5, s*.7), (s*.64, s*.64), (s*.64, s*.78)], fill=CORAL+(255,), outline=INK+(255,))
    d.ellipse([s*.46, s*.66, s*.54, s*.74], fill=CORAL+(255,), outline=INK+(255,), width=4); return S

def loupe(s=220):
    S = surf(s, s); d = ImageDraw.Draw(S); r = s*.34
    d.line([(s*.62, s*.62), (s*.94, s*.94)], fill=INK+(255,), width=22)
    d.ellipse([s*.04, s*.04, s*.04+2*r, s*.04+2*r], fill=(255, 255, 255, 70), outline=INK+(255,), width=12); return S

def doc_lines(w, h, hot=2, seed=3):
    """Page de texte inventée : barres grises (exemple)."""
    S = paper_piece(w, h, WHITE, False, 1, INK); d = ImageDraw.Draw(S)
    d.rectangle([30, 30, w*.6, 62], fill=INK+(255,))
    n = 7
    for i in range(n):
        y = 110 + i*(h-170)//n; ww = [0.9, 0.82, 0.88, 0.7, 0.86, 0.6, 0.8][i]
        if i == hot: d.rectangle([22, y-10, w-22, y+30], fill=YEL+(255,))
        d.rectangle([34, y, 34+(w-68)*ww, y+16], fill=(150, 148, 140, 255))
    return S
