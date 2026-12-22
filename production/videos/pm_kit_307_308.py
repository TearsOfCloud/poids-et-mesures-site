"""Helpers de dessin pour les vidéos 307 et 308 (réutilise le kit de 281 sans le modifier)."""
import importlib.util, math, os, random, sys
sys.path.insert(0, '/home/user/poids-et-mesures-site/production/engine')
_p = os.path.join(os.path.dirname(os.path.abspath(__file__)), '281', 'kit.py')
_s = importlib.util.spec_from_file_location('kit281_for_307_308', _p); _m = importlib.util.module_from_spec(_s); _s.loader.exec_module(_m)
from pm_engine import *
from PIL import Image, ImageDraw
for _k in dir(_m):
    if not _k.startswith('__'): globals()[_k] = getattr(_m, _k)

CX = 500
def rise(t, t0, d=0.35): return ease_out(prog(t, t0, d))

def doc_page(w, h, lines=7, seed=1, title='poids.bin'):
    """Fichier : page avec coin plié, lignes de nombres en mono (illustration)."""
    rng = random.Random(seed); S = surf(w, h); d = ImageDraw.Draw(S); c = int(w * 0.22)
    d.polygon([(0, 0), (w - c, 0), (w - 1, c), (w - 1, h - 1), (0, h - 1)], fill=WHITE + (255,), outline=INK)
    d.line([(0, 0), (w - c, 0), (w - 1, c), (w - 1, h - 1), (0, h - 1), (0, 0)], fill=INK, width=6)
    d.polygon([(w - c, 0), (w - c, c), (w - 1, c)], fill=CREAM + (255,), outline=INK)
    d.text((24, 26), title, font=font('mono', 28), fill=BLUE, anchor='lm')
    for i in range(lines):
        s = ' '.join('%+.2f' % rng.uniform(-1, 1) for _ in range(3))
        d.text((24, 84 + i * 40), s, font=font('monor', 26), fill=INK)
    return S

def tower(w, h):
    S = surf(w, h); d = ImageDraw.Draw(S)
    d.rectangle([0, 0, w - 1, h - 1], fill=INK + (255,))
    d.rectangle([16, 16, w - 17, h * 0.45], fill=(52, 54, 60, 255))
    for i in range(5): d.line([(30, 40 + i * 22), (w - 30, 40 + i * 22)], fill=(90, 92, 98, 255), width=4)
    d.ellipse([w / 2 - 34, h * 0.62 - 34, w / 2 + 34, h * 0.62 + 34], outline=YEL + (255,), width=8)
    d.ellipse([w / 2 - 8, h * 0.62 - 8, w / 2 + 8, h * 0.62 + 8], fill=YEL + (255,))
    d.rectangle([w * 0.2, h * 0.86, w * 0.8, h * 0.9], fill=(52, 54, 60, 255))
    return S

def hourglass(size, p=0.0):
    S = surf(size, int(size * 1.5)); d = ImageDraw.Draw(S); w = size; h = int(size * 1.5)
    d.rectangle([0, 0, w - 1, 16], fill=INK + (255,)); d.rectangle([0, h - 17, w - 1, h - 1], fill=INK + (255,))
    d.polygon([(10, 18), (w - 10, 18), (w / 2 + 8, h / 2), (w - 10, h - 18), (10, h - 18), (w / 2 - 8, h / 2)], fill=CREAM + (255,), outline=INK)
    d.line([(10, 18), (w - 10, 18), (w / 2 + 8, h / 2), (w - 10, h - 18), (10, h - 18), (w / 2 - 8, h / 2), (10, 18)], fill=INK, width=6)
    top = (1 - p); 
    if top > 0.02: d.polygon([(w / 2 - 36 * top, h / 2 - 90 * top), (w / 2 + 36 * top, h / 2 - 90 * top), (w / 2, h / 2 - 6)], fill=YEL + (255,))
    if p > 0.02: d.polygon([(w / 2 - 40 * p, h - 20), (w / 2 + 40 * p, h - 20), (w / 2, h - 20 - 80 * p)], fill=YEL + (255,))
    return S

def pastille(f, cx, cy, text, w, h=96, fill=CREAM, color=INK, size=36, t=99, appear=0.0, rot=0, border=INK, dashed=False, fname='mono'):
    """Pastille mono (étiquette large) avec texte centré."""
    s, p = f.glue(t, appear)
    if p <= 0: return
    S = surf(w, h); d = ImageDraw.Draw(S)
    d.rounded_rectangle([0, 0, w - 1, h - 1], h // 2, fill=fill + (255,), outline=border, width=5)
    d.text((w / 2, h / 2), text, font=font(fname, size), fill=color, anchor='mm')
    f.put(S, cx, cy, rot, s, ease_out(prog(t, appear, 0.08)), not dashed, 8)

def big_text_in(f, cx, cy, text, size, w, **kw):
    f.text(cx, cy, text, size=size, maxw=w, **kw)

def num_row(f, cx, cy, n, text, w=860, h=170, size=60, fill=CREAM, color=INK, t=99, appear=0.0, rot=0, seed=1, badge=BLUE):
    """Carte numérotée : pastille ronde + texte (aligné gauche)."""
    f.card(cx, cy, w, h, text, size=size, fname='black', fill=fill, color=color, rot=rot, appear=appear, t=t, align='left', seed=seed)
    s, p = f.glue(t, appear)
    if p > 0:
        d = ImageDraw.Draw(f.im); bx, by = cx - w / 2 - 78, cy - 32
        d.ellipse([bx, by, bx + 64, by + 64], fill=badge, outline=INK, width=4)
        d.text((bx + 32, by + 32), str(n), font=font('black', 44), fill=CREAM, anchor='mm')
