"""283 · Image IA : l'énergie, les chiffres. Barres à l'échelle des valeurs de l'étude (Luccioni et al., arXiv 2311.16863)."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from _pmx import *

RUBRIC = 'bleu'
# --- valeurs de l'étude (kWh pour 1 000 demandes) et calculs montrés ---
TXT, IMG, CHARGE, WORST = 0.047, 2.907, 0.022, 11.49
RATIO = IMG / TXT                     # 61,9 -> « plus de 60 fois »
IMG_WH = IMG                          # 2,907 kWh / 1 000 images = 2,907 Wh par image
CH_WH = CHARGE * 1000                 # 22 Wh
FR_IMG = IMG_WH / CH_WH               # 0,132 ~ 1/8
FR_WORST = WORST / CH_WH              # 0,522 ~ 1/2
TEN = 10 * IMG_WH                     # 29,07 Wh
def fr(x, n=3): return f"{x:.{n}f}".replace('.', ',')

def hbars(f, t, x0, y_txt, y_img, wmax, appear=0.3, hl=False, bh=70):
    """Barres horizontales À L'ÉCHELLE : image = wmax px, texte = wmax*TXT/IMG px."""
    p = ease_out(prog(t, appear, 0.5)); wt = wmax * TXT / IMG
    ImageDraw.Draw(f.im, 'RGBA').rectangle([x0 + 8, y_img - bh / 2 + 8, x0 + wmax * p + 8, y_img + bh / 2 + 8], fill=INK + (150,))
    d = ImageDraw.Draw(f.im, 'RGBA')
    d.rectangle([x0, y_img - bh / 2, x0 + wmax * p, y_img + bh / 2], fill=BLUE)
    d.rectangle([x0 + 4, y_txt - bh / 2 + 6, x0 + 4 + max(wt * p, 2) + 8, y_txt + bh / 2 + 6 - 12], fill=INK + (0,))
    if hl:
        k = 0.5 + 0.5 * math.sin(max(0, t - appear - 0.5) * 6)
        d.rectangle([x0 - 14, y_txt - bh / 2 - 12, x0 + wt * p + 18, y_txt + bh / 2 + 12], fill=YEL + (int(255 * clamp(k * 2)),))
    d.rectangle([x0, y_txt - bh / 2 + 6, x0 + max(wt * p, 3), y_txt + bh / 2 - 6], fill=INK)

class S1(Scene):
    block = 0; cues = [(0.05, 'S2')]
    def draw(self, f, t, dur):
        base = 1340; hmax = 640; xt, xi = 200, 560
        g = ease_out(prog(t, 0.0, 0.33)); hi = hmax * (0.4 + 0.6 * g); ht = hmax * TXT / IMG
        d = ImageDraw.Draw(f.im, 'RGBA')
        d.line([(90, base), (950, base)], fill=INK, width=6)
        d.rectangle([xi + 10, base - hi + 10, xi + 260 + 10, base + 10], fill=INK + (150,)); d.rectangle([xi, base - hi, xi + 260, base], fill=BLUE)
        d.rectangle([xt, base - max(ht, 3), xt + 170, base], fill=INK)
        tx(f, xt + 85, base - ht - 70, fr(TXT) + "\nkWh", 56, 'black', INK, 300, 'center', anchor='c', lead=1.0)
        tx(f, xi + 130, base - hi + 120, fr(IMG) + "\nkWh", 64, 'black', CREAM, 300, 'center', anchor='c', lead=1.0)
        f.label(xt + 85, base + 45, 'TEXTE', 34); f.label(xi + 130, base + 45, 'IMAGE', 34)
        tx(f, 540, 215, "10 images pour *en garder 1* :\nça pèse quoi ?", 66, 'black', INK, 900, 'center', t=t, appear=-0.3, anchor='c')
        tx(f, 540, 520, "×60", 330, 'black', CORAL, 900, 'center', anchor='c', rot=-5 + wob(t, 1.2, 1.1))
        mono(f, 540, 770, "À L'ÉCHELLE · POUR 1 000 DEMANDES", 28, t, 0.5)

class S2(Scene):
    block = 1; cues = [(0.9, 'S1')]
    def draw(self, f, t, dur):
        tx(f, 540, 185, "Texte :", 64, 'black', INK, 800, 'center', t=t, appear=0.0, anchor='c')
        n = fr(TXT) + " kWh"; k = int(max(0, (t - 0.3) * 14)); 
        if k > 0: tx(f, 540, 345, n[:k] if k < len(n) else "*" + n + "*", 140, 'black', INK, 900, 'center', t=99 if k < len(n) else t - (len(n) / 14 + 0.3) + 0.0, appear=0.0, anchor='c')
        tx(f, 540, 480, "pour 1 000 demandes de texte", 52, 'med', INK, 860, 'center', t=t, appear=1.0, anchor='c')
        # 1 000 petits carrés = 1 000 demandes (50 x 20)
        gx, gy, pitch = 110, 590, 16; q = prog(t, 0.9, 1.2); nshow = int(1000 * q)
        d = ImageDraw.Draw(f.im, 'RGBA')
        for i in range(nshow):
            cx, cy = gx + (i % 50) * pitch, gy + (i // 50) * pitch
            d.rectangle([cx, cy, cx + 10, cy + 10], fill=BLUE)
        if nshow:
            mono(f, 540, 940, "1 000 DEMANDES = 1 000 CARRÉS", 28, t, 0.9)
        f.card(540, 1210, 760, 230, "1 kWh = l'unité de\nta facture d'électricité", 58, 'black', CREAM, INK, -2 + wob(t, .5), t, 3.0, torn=True, seed=5)
        f.label(340, 1085, "1 kWh", 34, CORAL, CREAM, t, 3.1, -4) 
        mono(f, 540, 1390, "LUCCIONI ET AL. · 2023 · MODÈLES OUVERTS", 26, t, 3.6)

class S3(Scene):
    block = 2; cues = [(0.35, 'S3'), (1.6, 'S5')]
    def draw(self, f, t, dur):
        tx(f, 540, 190, "Images : *" + fr(IMG) + " kWh*", 84, 'black', INK, 900, 'center', t=t, appear=0.0, anchor='c')
        tx(f, 540, 290, "pour 1 000 images", 50, 'med', INK, 860, 'center', t=t, appear=0.2, anchor='c')
        x0, wmax = 100, 800
        hbars(f, t, x0, 560, 760, wmax, 0.4, hl=False, bh=80)
        f.label(x0 + 100, 470, 'TEXTE ' + fr(TXT) + ' kWh', 32, t=t, appear=0.5)
        f.label(x0 + 300, 665, 'IMAGES ' + fr(IMG) + ' kWh', 32, t=t, appear=0.7)
        mono(f, 540, 880, "À L'ÉCHELLE (BARRES PROPORTIONNELLES)", 26, t, 0.9)
        f.stamp(540, 1090, "> 60 ×", CORAL, t, 1.8, -4 + wob(t, 1, 1.0), 170)
        tx(f, 540, 1265, fr(IMG) + " ÷ " + fr(TXT) + " ≈ " + fr(RATIO, 1), 52, 'monor', INK, 880, 'center', t=t, appear=2.4, anchor='c')

class S4(Scene):
    block = 3; cues = [(1.5, 'S3')]
    def draw(self, f, t, dur):
        tx(f, 540, 180, "1 charge de téléphone\n= *" + fr(CHARGE) + " kWh*", 72, 'black', INK, 900, 'center', t=t, appear=0.0, anchor='c')
        f.put(phone_surf(190, 340), 210, 640, -4 + wob(t, .6, 1.2), 1.0, ease_out(prog(t, 0.3, .3)), True, 10)
        bx, by, bw, bh = 640, 640, 560, 230
        battery(f, bx, by, bw, bh, FR_IMG * ease_out(prog(t, 1.2, 0.27)))
        f.label(bx, by - 175, "1 charge = 22 Wh", 34, INK, CREAM, t, 0.8)
        if t > 1.5: f.stamp(bx - bw / 2 + bw * FR_IMG / 2 + 20, by + 200, "≈ 1/8", CORAL, t, 1.6, -3, 70)
        f.card(540, 1060, 860, 230, "1 image ≈ *1/8* de charge", 70, 'black', CREAM, INK, -1.5 + wob(t, .4), t, 2.0, torn=True, seed=3)
        tx(f, 540, 1255, "2,9 Wh ÷ 22 Wh ≈ " + fr(FR_IMG, 2), 54, 'monor', INK, 900, 'center', t=t, appear=2.6, anchor='c')
        mono(f, 540, 1345, "SELON LA VERSION ACTUELLE DE L'ÉTUDE", 26, t, 3.0)

class S5(Scene):
    block = 4; cues = [(1.3, 'S2')]
    def draw(self, f, t, dur):
        tx(f, 540, 190, "Pire cas : *½ charge*\npour 1 image", 78, 'black', INK, 900, 'center', t=t, appear=0.0, anchor='c')
        bx, by, bw, bh = 560, 640, 640, 250
        j = prog(t, 1.0, 0.45); fr_ = FR_IMG + (FR_WORST - FR_IMG) * (back_out(j, 1.5) if j < 1 else 1.0)
        battery(f, bx, by, bw, bh, fr_)
        # repère de la moyenne (1/8)
        gx = bx - bw / 2 + 8 + (bw - 16) * FR_IMG
        ImageDraw.Draw(f.im).line([(gx, by - bh / 2 - 40), (gx, by + bh / 2)], fill=INK, width=4)
        f.label(gx + 40, by - bh / 2 - 66, "image moyenne", 28, INK, CREAM, t, 0.6)
        f.put(phone_surf(140, 250), 130, 640, -4 + wob(t, .6, 1.2), 1.0, ease_out(prog(t, 0.2, .3)), True, 8)
        f.stamp(bx + 40, by + 230, "PIRE CAS TESTÉ", CORAL, t, 1.5, -3 + wob(t, .8), 56)
        tx(f, 540, 1090, "modèle d'image le moins efficace", 50, 'med', INK, 880, 'center', t=t, appear=1.8, anchor='c')
        tx(f, 540, 1210, fr(WORST, 2) + " Wh ÷ 22 Wh ≈ " + fr(FR_WORST, 2), 54, 'monor', INK, 900, 'center', t=t, appear=2.2, anchor='c')
        mono(f, 540, 1330, "11,49 kWh POUR 1 000 IMAGES (ÉTUDE)", 26, t, 2.6)

class S6(Scene):
    block = 5; cues = [(0.9 + 0.067 * i, 'S1') for i in range(10)]
    def draw(self, f, t, dur):
        tx(f, 540, 175, "10 images ≈ *" + str(round(TEN)) + " Wh*", 96, 'black', INK, 900, 'center', t=t, appear=0.0, anchor='c')
        bx, by, bw, bh = 540, 830, 700, 250
        arrived = 0
        for i in range(10):
            gx0 = 540 + (i % 5 - 2) * 150; gy0 = 400 + (i // 5) * 150
            st = 0.9 + 0.067 * i; q = ease_io(prog(t, st, 0.45))
            if q >= 1: arrived += 1; continue
            x = gx0 + (bx - gx0) * q; y = gy0 + (by - gy0) * q
            f.put(thumb_surf(i, 128), x, y, 0, 1 - 0.55 * q, 1.0, True, 6)
        battery(f, bx, by, bw, bh, clamp(arrived * IMG_WH / CH_WH, 0, 1), segs=8)
        f.label(bx - 160, by + 175, "1 charge = 22 Wh", 30, INK, CREAM, t, 0.4)
        if arrived >= 10:
            f.label(bx + 250, by - 190, "+ " + str(round(TEN - CH_WH)) + " Wh en plus", 34, CORAL, CREAM, t, 0.9 + 0.067 * 9 + 0.5, 3)
        tx(f, 540, 1110, "10 × " + fr(IMG) + " Wh = " + fr(TEN, 2) + " Wh", 56, 'monor', INK, 900, 'center', t=t, appear=1.8, anchor='c')
        f.card(540, 1270, 560, 110, "calcul maison", 60, 'black', CREAM, INK, -3 + wob(t, .5), t, 2.2, torn=True, seed=8)

class S7(Scene):
    block = 6; cues = [(0.4, 'S3')]
    def draw(self, f, t, dur):
        tx(f, 540, 190, "Ordre de grandeur,\n*pas ton usage*", 84, 'black', INK, 900, 'center', t=t, appear=0.0, anchor='c')
        f.card(540, 480, 820, 150, "MESURÉ\nétude 2023 · modèles ouverts", 44, 'mono', BLUE_PALE, INK, 1 + wob(t, .4), t, 0.5)
        dashed_rect(f, 130, 650, 910, 1100, ease_out(prog(t, 1.0, 0.8)), INK, 7)
        f.label(540, 640, "images : aucun chiffre vérifié", 32, INK, CREAM, t, 1.8)
        f.card(330, 820, 340, 130, "ChatGPT", 56, 'mono', CREAM, INK, -2 + wob(t, .5), t, 1.9)
        f.card(730, 940, 340, 130, "Gemini", 56, 'mono', CREAM, INK, 2 + wob(t, .5, 1.1), t, 2.1)
        f.stamp(540, 1260, "NON VÉRIFIÉ", CORAL, t, 2.6, -4 + wob(t, .8), 80)

def lines_card(f, t, appear, active, y, h=330, w=860, icon=None, label='', hl_word=None, rot=0):
    s, p = f.glue(t, appear)
    if p <= 0: return
    S = paper_piece(w, h, CREAM); d = ImageDraw.Draw(S)
    d.rectangle([0, 0, 40, h], fill=BLUE)
    T = text_surface(label, 66, 'black', INK, w - 330, 'left', hl_p=ease_out(prog(t, appear + .25, .35)) if active else 0)
    S.alpha_composite(T, (230, (h - T.height) // 2))
    if icon: icon(d, S)
    f.put(S, 490, y, rot, s, ease_out(prog(t, appear, .08)))

def icon_pencil(d, S):
    d.polygon([(90, 230), (110, 250), (70, 262)], fill=INK); d.polygon([(110, 250), (90, 230), (170, 90), (190, 110)], fill=YEL, outline=INK); d.polygon([(170, 90), (190, 110), (205, 95), (185, 75)], fill=CORAL, outline=INK)
def icon_img(d, S):
    S.alpha_composite(thumb_surf(1, 130), (75, 100))
def icon_fix(d, S):
    d.arc([70, 90, 190, 210], 40, 300, fill=INK, width=14); d.polygon([(170, 70), (215, 120), (150, 125)], fill=INK)

class S8(Scene):
    block = 7; cues = [(0.3, 'S1'), (0.5, 'S1'), (0.7, 'S1')]
    def draw(self, f, t, dur):
        a = [0.3, max(2.5, dur * .32), max(5.0, dur * .6)]
        act = 0 if t < a[1] else (1 if t < a[2] else 2)
        f.band(540, 190, 900, 140, BLUE, t, 0.0)
        tx(f, 540, 190, "3 réflexes", 84, 'black', CREAM, 800, 'center', t=t, appear=0.2, anchor='c')
        lines_card(f, t, a[0], act == 0, 440, 300, icon=icon_pencil, label="1 · *Détaille*\nta demande", rot=-1 + wob(t, .3))
        lines_card(f, t, a[1], act == 1, 800, 300, icon=icon_img, label="2 · *Une* image,\npas quatre", rot=1 + wob(t, .3, 1.1))
        lines_card(f, t, a[2], act == 2, 1160, 300, icon=icon_fix, label="3 · *Corrige*\nen une phrase", rot=-1 + wob(t, .3, .9))

class S9(Scene):
    block = 8; cues = [(1.6, 'S3')]
    def draw(self, f, t, dur):
        tx(f, 540, 200, "Un schéma ou un\ntableau ? *En texte.*", 84, 'black', INK, 900, 'center', t=t, appear=0.0, anchor='c')
        # petit tableau (papier) et petite image barrée
        def table():
            S = paper_piece(340, 270, CREAM, border=INK); d = ImageDraw.Draw(S)
            for i in range(1, 3): d.line([(0, i * 90), (340, i * 90)], fill=INK, width=4)
            d.line([(170, 0), (170, 270)], fill=INK, width=4); d.line([(0, 0), (340, 0)], fill=BLUE, width=14)
            for r in range(3):
                d.rectangle([20, 24 + r * 90 + 20, 120, 32 + r * 90 + 20], fill=INK); d.rectangle([190, 24 + r * 90 + 20, 300, 32 + r * 90 + 20], fill=GREY)
            return S
        s, p = f.glue(t, 0.4)
        f.put(f.cached('tab', table), 300, 560, -2 + wob(t, .4), s, ease_out(prog(t, .4, .1)))
        f.put(f.cached('im', lambda: thumb_surf(2, 250)), 720, 560, 2 + wob(t, .4, 1.1), 1.0, ease_out(prog(t, .8, .1)))
        mono(f, 300, 740, "TABLEAU : EN TEXTE", 26, t, 0.6); mono(f, 720, 740, "IMAGE : PAS BESOIN", 26, t, 1.0)
        f.line([(600, 435), (840, 685)], CORAL, 12, ease_out(prog(t, 1.1, 0.3))); f.line([(840, 435), (600, 685)], CORAL, 12, ease_out(prog(t, 1.3, 0.3)))
        arrow(f, (300, 780), (230, 960), ease_out(prog(t, 1.6, .4)), INK, 9)
        hbars(f, t, 120, 1040, 1170, 780, 0.6, hl=t > 1.9, bh=60)
        f.label(330, 1105, "texte " + fr(TXT) + " kWh", 28, INK, CREAM, t, 1.9)
        f.label(520, 1250, "image " + fr(IMG) + " kWh", 28, INK, CREAM, t, 1.9)

def geste_card(f, t, appear, lines, y=640, hl_line=0):
    s, p = f.glue(t, appear)
    if p <= 0: return
    w, h = 860, 760
    S = paper_piece(w, h, CREAM, border=INK); d = ImageDraw.Draw(S)
    d.rectangle([0, 0, w, 120], fill=BLUE)
    d.text((40, 60), "LE GESTE", font=font('mono', 56), fill=CREAM, anchor='lm')
    for i, ln in enumerate(lines):
        T = text_surface(ln, 70, 'black', INK, w - 120, 'left', hl_p=ease_out(prog(t, appear + .3, .35)) if i == hl_line else 0)
        S.alpha_composite(T, (50, 170 + i * 190 + (130 - T.height) // 2))
        d.line([(50, 170 + i * 190 + 165), (w - 50, 170 + i * 190 + 165)], fill=INK + (60,), width=3) if i < len(lines) - 1 else None
    f.put(S, 490, y, -1.2 + wob(t, .3), s, ease_out(prog(t, appear, .08)))

class S10(Scene):
    block = 9; cues = [(0.3, 'S2')]
    def draw(self, f, t, dur):
        geste_card(f, t, 0.2, ["1 · Une demande\n*détaillée*", "2 · Une image", "3 · Une correction"], 600, 0)
        f.label(540, 1100, "SOURCE · arXiv 2311.16863", 40, YEL, INK, t, 1.0, -1.5)
        tx(f, 540, 1210, "Luccioni, Jernite, Strubell · 2023\nmodèles ouverts, mesures sur 1 000 demandes", 38, 'med', INK, 900, 'center', t=t, appear=1.4, anchor='c', lead=1.2)

SCENES = [S1(), S2(), S3(), S4(), S5(), S6(), S7(), S8(), S9(), S10()]
