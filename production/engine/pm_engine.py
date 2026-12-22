"""Moteur de motion « Le surligneur » (collage fonctionnel) pour les vidéos 9:16 de Poids & Mesures.

Tout est dessiné avec Pillow + numpy, rendu image par image, envoyé à ffmpeg. Aucune dépendance réseau.
Règles de la DA reprises de 00-SPEC-COMMUNE.md : papier crème grainé + quadrillage, encre, jaune surligneur
(1 mot par écran), corail (1 pièce par écran), bleu acier, footer à graduation FIXE (jamais animée),
zone de sécurité : rien d'important sous y=1670 ni à droite de x=960.

API minimale pour écrire une vidéo (voir scenes_281.py comme modèle) :

    from pm_engine import *
    class Plan1(Scene):
        cues = [(0.0, 'S5'), (0.3, 'S2')]         # (secondes locales, effet sonore)
        def draw(self, f, t, dur):                # t = temps local en secondes, dur = durée du plan
            f.card(540, 700, 760, 300, text="Tes photos : *encore là ?*", size=84, rot=-2, appear=0.0, t=t)
    render_video(scenes, voice_json, out_mp4_silent, rubric='vert')
"""
import json, math, os, subprocess, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageChops

W, H, FPS = 1080, 1920, 30
INK = (18, 19, 22); PAPER = (241, 235, 218); YEL = (255, 214, 10); CORAL = (232, 80, 45)
BLUE = (45, 90, 126); GREEN = (96, 140, 104); GREEN_PALE = (196, 214, 190); BLUE_PALE = (190, 206, 218)
CREAM = (250, 246, 232); GREY = (120, 118, 110); WHITE = (252, 250, 244)
RUBRIC = {'bleu': BLUE, 'corail': CORAL, 'vert': GREEN}
SAFE_BOTTOM = 1670; SAFE_RIGHT = 960
HANDLE = '@poidsetmesuresia'

_FD = '/usr/share/fonts/opentype/inter/'; _FM = '/usr/share/fonts/truetype/jetbrains-mono/'
FONTS = {'black': _FD + 'InterDisplay-Black.otf', 'bold': _FD + 'Inter-Bold.otf', 'med': _FD + 'Inter-Medium.otf',
         'mono': _FM + 'JetBrainsMono-Bold.ttf', 'monor': _FM + 'JetBrainsMono-Medium.ttf',
         'serif': '/usr/share/fonts/truetype/liberation/LiberationSerif-BoldItalic.ttf'}
_fc = {}
def font(name, size):
    k = (name, int(size))
    if k not in _fc: _fc[k] = ImageFont.truetype(FONTS[name], int(size))
    return _fc[k]

# ---------- easing ----------
def clamp(x, a=0.0, b=1.0): return max(a, min(b, x))
def prog(t, t0, d): return clamp((t - t0) / d) if d > 0 else (1.0 if t >= t0 else 0.0)
def ease_out(x): return 1 - (1 - x) ** 3
def ease_io(x): return 3 * x * x - 2 * x ** 3
def back_out(x, s=1.7):
    x = x - 1; return 1 + (s + 1) * x ** 3 + s * x ** 2

# ---------- fond papier (mis en cache) + footer FIXE ----------
_bg = {}
def background():
    if 'bg' in _bg: return _bg['bg']
    rng = np.random.default_rng(7)
    a = np.zeros((H, W, 3), np.float32); a[:] = PAPER
    g = rng.normal(0, 4.2, (H, W)).astype(np.float32)             # grain
    fib = np.array(Image.fromarray(((rng.random((H // 3, W // 3)) * 255).astype(np.uint8))).resize((W, H), Image.BICUBIC), np.float32)
    a += g[..., None] + ((fib - 128) / 128 * 3.0)[..., None]
    img = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))
    d = ImageDraw.Draw(img, 'RGBA')
    for x in range(0, W, 54): d.line([(x, 0), (x, H)], fill=(18, 19, 22, 18), width=1)   # quadrillage 7 %
    for y in range(0, H, 54): d.line([(0, y), (W, y)], fill=(18, 19, 22, 18), width=1)
    _bg['bg'] = img
    return img

def footer_layer():
    """Bande encre + graduations jaunes + handle. FIXE : dessinée une seule fois, jamais animée."""
    if 'ft' in _bg: return _bg['ft']
    im = Image.new('RGBA', (W, 96), INK + (255,)); d = ImageDraw.Draw(im)
    for i, x in enumerate(range(0, W, 12)):
        h = 30 if i % 5 == 0 else 15
        d.line([(x, 0), (x, h)], fill=YEL, width=3 if i % 5 == 0 else 2)
    d.text((40, 54), HANDLE, font=font('mono', 30), fill=CREAM)
    d.text((W - 40, 54), 'POIDS & MESURES', font=font('mono', 26), fill=YEL, anchor='ra')
    _bg['ft'] = im
    return im

# ---------- texte ----------
def wrap(text, fnt, maxw, d):
    out = []
    for para in text.split('\n'):
        cur = ''
        for w in para.split(' '):
            tst = (cur + ' ' + w).strip()
            if d.textlength(tst.replace('*', ''), font=fnt) <= maxw or not cur: cur = tst
            else: out.append(cur); cur = w
        out.append(cur)
    return out

def text_surface(text, size=64, fname='black', color=INK, maxw=800, align='left', lead=1.12, hl=YEL, hl_p=1.0):
    """Texte avec mots surlignés entre *astérisques* (barre jaune derrière, progression hl_p 0..1)."""
    fnt = font(fname, size); tmp = ImageDraw.Draw(Image.new('RGBA', (4, 4)))
    lines = wrap(text, fnt, maxw, tmp); lh = int(size * lead)
    S = Image.new('RGBA', (maxw + 40, lh * len(lines) + 24), (0, 0, 0, 0)); d = ImageDraw.Draw(S)
    for li, line in enumerate(lines):
        plain = line.replace('*', ''); lw = d.textlength(plain, font=fnt)
        x0 = {'left': 12, 'center': (S.width - lw) / 2, 'right': S.width - 12 - lw}[align]
        y = 8 + li * lh
        parts = line.split('*'); x = x0
        for pi, part in enumerate(parts):
            if not part: continue
            pw = d.textlength(part, font=fnt)
            if pi % 2 == 1 and hl_p > 0:
                d.rectangle([x - 6, y + size * 0.46, x - 6 + (pw + 12) * hl_p, y + size * 1.02], fill=hl)
            x += pw
        x = x0
        for pi, part in enumerate(parts):
            if not part: continue
            d.text((x, y), part, font=fnt, fill=color); x += d.textlength(part, font=fnt)
    return S

# ---------- pièces de papier ----------
def torn_edges(w, h, seed=1, amp=7, top=True, bottom=True):
    rng = np.random.default_rng(seed)
    pts_t = [(x, (rng.random() * amp if top else 0)) for x in range(0, w + 1, 14)]
    pts_b = [(x, h - (rng.random() * amp if bottom else 0)) for x in range(w, -1, -14)]
    return pts_t + pts_b

def paper_piece(w, h, fill=CREAM, torn=False, seed=1, border=None):
    S = Image.new('RGBA', (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(S)
    if torn: d.polygon(torn_edges(w, h, seed), fill=fill + (255,))
    else: d.rectangle([0, 0, w - 1, h - 1], fill=fill + (255,))
    if border: d.rectangle([0, 0, w - 1, h - 1], outline=border, width=4)
    return S

def with_shadow(S, off=10, alpha=150):
    """Ombre dure (décalée, sans flou) sous une pièce RGBA."""
    pad = off + 4
    out = Image.new('RGBA', (S.width + pad, S.height + pad), (0, 0, 0, 0))
    sh = Image.new('RGBA', S.size, INK + (alpha,)); sh.putalpha(ImageChops.multiply(S.getchannel('A'), Image.new('L', S.size, alpha)))
    out.alpha_composite(sh, (off, off)); out.alpha_composite(S, (0, 0))
    return out

def photocopy(gray, ink=INK, scale=1.0, cell=6):
    """Trame de photocopie : image grise (L, 0=noir) -> points d'encre sur transparent (ordered dither)."""
    a = np.asarray(gray.convert('L'), np.float32) / 255.0
    n = 8; b = np.array([[0, 32, 8, 40, 2, 34, 10, 42], [48, 16, 56, 24, 50, 18, 58, 26], [12, 44, 4, 36, 14, 46, 6, 38],
                         [60, 28, 52, 20, 62, 30, 54, 22], [3, 35, 11, 43, 1, 33, 9, 41], [51, 19, 59, 27, 49, 17, 57, 25],
                         [15, 47, 7, 39, 13, 45, 5, 37], [63, 31, 55, 23, 61, 29, 53, 21]], np.float32) / 64.0
    th = np.tile(b, (a.shape[0] // n + 1, a.shape[1] // n + 1))[:a.shape[0], :a.shape[1]]
    m = (a < th).astype(np.uint8) * 255
    out = Image.new('RGBA', gray.size, ink + (0,)); out.putalpha(Image.fromarray(m))
    return out

def tear_band(w, h, color=BLUE, seed=3):
    return paper_piece(w, h, fill=color, torn=True, seed=seed)

# ---------- cadre de dessin ----------
class Frame:
    def __init__(self):
        self.im = background().copy().convert('RGBA'); self.cache = {}
        self.cues = []
    # --- pose d'une surface RGBA avec rotation / échelle / alpha / ombre ---
    def put(self, S, cx, cy, rot=0.0, scale=1.0, alpha=1.0, shadow=True, off=10):
        if alpha <= 0.01 or scale <= 0.01: return
        if shadow: S = with_shadow(S, off)
        if scale != 1.0: S = S.resize((max(1, int(S.width * scale)), max(1, int(S.height * scale))), Image.BILINEAR)
        if rot: S = S.rotate(rot, expand=True, resample=Image.BICUBIC)
        if alpha < 1.0:
            S = S.copy(); S.putalpha(S.getchannel('A').point(lambda v: int(v * alpha)))
        self.im.alpha_composite(S, (int(cx - S.width / 2), int(cy - S.height / 2)))
    def cached(self, key, fn):
        if key not in self.cache: self.cache[key] = fn()
        return self.cache[key]
    # --- anim COLLE : échelle 92->100 %, rebond, rotation ---
    def glue(self, t, t0):
        p = prog(t, t0, 0.2)
        return (0.92 + 0.08 * back_out(p, 2.2)) if p < 1 else 1.0, p
    def card(self, cx, cy, w, h, text='', size=64, fname='black', fill=CREAM, color=INK, rot=0.0, t=99, appear=0.0,
             align='center', torn=False, border=None, hl_delay=0.25, seed=1, shadow=True):
        s, p = self.glue(t, appear)
        if p <= 0: return
        hp = ease_out(prog(t, appear + hl_delay, 0.35))
        def make():
            S = paper_piece(w, h, fill, torn, seed, border)
            if text:
                T = text_surface(text, size, fname, color, w - 60, align, hl_p=hp)
                S.alpha_composite(T, ((w - T.width) // 2 if align == 'center' else 24, max(6, (h - T.height) // 2)))
            return S
        S = make() if text and '*' in text else self.cached(('card', cx, cy, w, h, text, size, fname, fill, color, align, torn, border, seed), make)
        self.put(S, cx, cy, rot, s, ease_out(prog(t, appear, 0.08)), shadow)
    def text(self, cx, cy, text, size=64, fname='black', color=INK, maxw=800, align='center', t=99, appear=0.0, rot=0, hl_delay=0.2, alpha=1.0, lead=1.12):
        p = prog(t, appear, 0.15)
        if p <= 0: return
        hp = ease_out(prog(t, appear + hl_delay, 0.35))
        S = text_surface(text, size, fname, color, maxw, align, lead=lead, hl_p=hp)
        self.put(S, cx, cy, rot, 1.0, p * alpha, shadow=False)
    def typed(self, cx, cy, text, size=48, fname='monor', color=INK, t=99, appear=0.0, cps=15, maxw=800, align='left', caret=True):
        n = int(max(0, (t - appear) * cps)); shown = text[:n]
        if n <= 0: return
        S = text_surface(shown + ('▌' if caret and n < len(text) + 8 and int(t * 3) % 2 == 0 else ''), size, fname, color, maxw, align)
        self.put(S, cx, cy, 0, 1.0, 1.0, shadow=False)
    def stamp(self, cx, cy, text, color=CORAL, t=99, appear=0.0, rot=-8, size=76, w=None):
        p = prog(t, appear, 0.17)
        if p <= 0: return
        sc = 1.4 - 0.4 * ease_out(p)
        fnt = font('black', size); tmp = ImageDraw.Draw(Image.new('RGBA', (4, 4))); tw = int(tmp.textlength(text, font=fnt))
        w = w or tw + 70; h = int(size * 1.5)
        S = Image.new('RGBA', (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(S)
        d.rectangle([3, 3, w - 4, h - 4], outline=color, width=9); d.text((w / 2, h / 2), text, font=fnt, fill=color, anchor='mm')
        self.put(S, cx, cy, rot, sc, ease_out(p * 1.4), shadow=False)
    def label(self, cx, cy, text, size=30, fill=INK, color=CREAM, t=99, appear=0.0, rot=0):
        fnt = font('mono', size); tmp = ImageDraw.Draw(Image.new('RGBA', (4, 4))); tw = int(tmp.textlength(text, font=fnt))
        S = Image.new('RGBA', (tw + 36, int(size * 1.7)), fill + (255,)); ImageDraw.Draw(S).text((18, S.height / 2), text, font=fnt, fill=color, anchor='lm')
        s, p = self.glue(t, appear)
        if p > 0: self.put(S, cx, cy, rot, s, ease_out(prog(t, appear, 0.08)), True, 6)
    def band(self, cx, cy, w, h, color=BLUE, t=99, appear=0.0, seed=3, from_x=None):
        p = ease_out(prog(t, appear, 0.33))   # DECHIRE : la bande se révèle de gauche à droite
        if p <= 0: return
        S = tear_band(w, h, color, seed); vis = max(1, int(w * p))
        S = S.crop((0, 0, vis, h)); self.put(S, cx - w / 2 + vis / 2, cy, 0, 1.0, 1.0, True, 8)
    def line(self, pts, color=CORAL, width=10, p=1.0):
        """Tracé progressif (DESSINE / BARRE) le long d'une polyligne."""
        d = ImageDraw.Draw(self.im); segs = list(zip(pts[:-1], pts[1:])); tot = sum(math.dist(a, b) for a, b in segs); run = p * tot
        for a, b in segs:
            L = math.dist(a, b)
            if run <= 0: break
            q = min(1, run / L) if L else 1
            d.line([a, (a[0] + (b[0] - a[0]) * q, a[1] + (b[1] - a[1]) * q)], fill=color, width=width, joint='curve'); run -= L
    def circle(self, cx, cy, rx, ry, p=1.0, color=CORAL, width=9):
        pts = [(cx + rx * math.cos(-math.pi / 2 + 2.1 * math.pi * k / 40), cy + ry * math.sin(-math.pi / 2 + 2.1 * math.pi * k / 40)) for k in range(41)]
        self.line(pts, color, width, p)
    def gauge(self, x, y, w, h, frac, color=BLUE, label='', t=99, appear=0.0, dur=0.5):
        """Jauge type règle graduée, FIXE hors remplissage (jamais sur la graduation du footer)."""
        p = ease_out(prog(t, appear, dur))
        if prog(t, appear, 0.1) <= 0: return
        d = ImageDraw.Draw(self.im, 'RGBA')
        d.rectangle([x + 8, y + 8, x + w + 8, y + h + 8], fill=INK + (150,))
        d.rectangle([x, y, x + w, y + h], fill=CREAM, outline=INK, width=5)
        d.rectangle([x + 5, y + 5, x + 5 + (w - 10) * frac * p, y + h - 5], fill=color)
        for i in range(0, 21):
            xx = x + w * i / 20; d.line([(xx, y + h), (xx, y + h + (22 if i % 5 == 0 else 11))], fill=INK, width=3)
        if label: d.text((x, y - 14), label, font=font('mono', 32), fill=INK, anchor='ld')
    def draw_img(self, S, cx, cy, **kw): self.put(S, cx, cy, **kw)

# ---------- plans ----------
class Scene:
    """Un plan = une plage de temps calée sur un bloc de la voix. Sous-classer et définir draw()."""
    cues = []         # [(secondes locales, 'S1'..'S5')]
    block = None      # index du bloc de voix auquel le plan est collé (début = début du bloc)
    push = 0.035      # push-in lent sur tout le plan (3,5 %)
    def draw(self, f, t, dur): raise NotImplementedError

# ---------- sous-titres ----------
def draw_subtitle(im, text, hl=None, y=1470):
    """Sous-titres : 2 lignes max, encre sur papier (bande crème translucide), mot clé surligné. Zone au-dessus des 250 px de sécurité."""
    d = ImageDraw.Draw(im, 'RGBA'); fnt = font('black', 64)
    lines = wrap(text, fnt, 900, d)[:2]; lh = 80
    bw = max(d.textlength(l, font=fnt) for l in lines) + 60; bh = lh * len(lines) + 30
    x0 = (W - SAFE_RIGHT_PAD) / 2 if False else (W - bw) / 2
    d.rectangle([x0, y - 15, x0 + bw, y - 15 + bh], fill=CREAM + (232,), outline=INK, width=4)
    for i, l in enumerate(lines):
        lw = d.textlength(l, font=fnt); x = (W - lw) / 2; yy = y + i * lh
        if hl:
            for w_ in l.split(' '):
                if w_.strip('.,;:!?«»"') .lower() == hl.lower():
                    pre = l[:l.index(w_)]; px = x + d.textlength(pre, font=fnt); ww = d.textlength(w_, font=fnt)
                    d.rectangle([px - 4, yy + 34, px + ww + 4, yy + 72], fill=YEL)
        d.text((x, yy), l, font=fnt, fill=INK)

def sub_at(subs, t):
    for s in subs:
        if s['t0'] <= t < s['t1']: return s
    return None

# ---------- rendu ----------
def render_video(scenes, voice, out_path, rubric='bleu', max_frames=None, stills=None, subtitles=True, crf=19):
    """voice : dict {duration, blocks:[{start,end}], subs:[{t0,t1,text,hl}]}.
    Chaque plan démarre au début de son bloc (scene.block) ; le plan suivant démarre quand le bloc suivant commence.
    stills : liste de temps (s) -> écrit des PNG au lieu de la vidéo (contrôle visuel)."""
    dur = voice['duration'] + 0.5
    starts = []
    for i, sc in enumerate(scenes):
        b = sc.block if sc.block is not None else i
        starts.append(0.0 if i == 0 else voice['blocks'][b]['start'] - 0.05)
    ends = starts[1:] + [dur]
    n = int(round(dur * FPS)); ft = footer_layer()
    proc = None
    if stills is None:
        proc = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS),
                                 '-i', '-', '-c:v', 'libx264', '-preset', 'medium', '-crf', str(crf), '-pix_fmt', 'yuv420p', '-movflags', '+faststart', out_path], stdin=subprocess.PIPE)
    frames = [int(round(s * FPS)) for s in stills] if stills is not None else range(n if max_frames is None else min(n, max_frames))
    caches = {}
    for fi in frames:
        T = fi / FPS
        k = max(i for i, s in enumerate(starts) if s <= T + 1e-6)
        sc = scenes[k]; lt = T - starts[k]; ld = ends[k] - starts[k]
        f = caches.setdefault(k, Frame()); f.im = background().copy().convert('RGBA')
        sc.draw(f, lt, ld)
        im = f.im
        if sc.push:                     # push-in lent (contenu seulement, avant footer et sous-titres)
            z = 1 + sc.push * clamp(lt / max(ld, 0.1)); cw, ch = W / z, H / z
            im = im.crop((int((W - cw) / 2), int((H - ch) / 2), int((W + cw) / 2), int((H + ch) / 2))).resize((W, H), Image.BILINEAR)
        im.alpha_composite(ft, (0, H - 96))   # footer FIXE
        if subtitles:
            s = sub_at(voice['subs'], T)
            if s: draw_subtitle(im, s['text'], s.get('hl'))
        rgb = im.convert('RGB')
        if stills is not None: rgb.save(f"{out_path}_{T:05.1f}.png")
        else: proc.stdin.write(rgb.tobytes())
    if proc: proc.stdin.close(); proc.wait()
    return dur

def cues_of(scenes, voice):
    out = []
    for i, sc in enumerate(scenes):
        b = sc.block if sc.block is not None else i
        t0 = 0.0 if i == 0 else voice['blocks'][b]['start'] - 0.05
        out += [(t0 + dt, name) for dt, name in sc.cues]
    return sorted(out)
