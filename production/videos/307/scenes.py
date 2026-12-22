"""307 : Meta Muse Glimmer 1.5 : une IA qui tourne chez soi ? (rubrique actualité IA = bleu)."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from pm_kit_307_308 import *

RUBRIC = 'bleu'

# ---- 0 : accroche ----
class P0(Scene):
    block = 0; cues = [(0.0, 'S5'), (0.3, 'S2')]
    def draw(self, f, t, dur):
        f.card(CX, 330, 840, 330, "Une IA\n*chez toi ?*", size=128, rot=-1.5, appear=0.0, t=t + 0.2, hl_delay=0.0, seed=2)
        tw = f.cached('tower', lambda: tower(300, 520))
        f.put(tw, 330, 920 + 5 * math.sin(t * 2), -2, 1.0, rise(t + 0.2, 0.1, 0.15), True, 12)
        f.stamp(700, 880 + 6 * math.sin(t * 3), '?', CORAL, t=t, appear=0.7, rot=8, size=300, w=230)
        f.label(CX, 1260, 'SANS ABONNEMENT ?', size=44, fill=BLUE, t=t, appear=1.2, rot=-1.5)
        f.label(CX, 1350, 'ILLUSTRATION · PC DESSINÉ', size=30, fill=INK, t=t, appear=1.6, rot=1)

# ---- 1 : poids ouverts + Apache ----
class P1(Scene):
    block = 1; cues = [(0.4, 'S3'), (3.6, 'S2'), (7.5, 'S5')]
    def draw(self, f, t, dur):
        f.band(CX, 235, 860, 150, BLUE, t=t, appear=0.0, seed=5)
        f.text(CX, 238, "Poids ouverts", size=84, color=CREAM, maxw=820, t=t, appear=0.2)
        dp = f.cached('doc', lambda: doc_page(330, 400, 7, 3, 'poids.bin'))
        fall = 140 * (1 - ease_out(prog(t, 0.6, 1.2)))
        f.put(dp, 300, 640 + 0 - fall + 4 * math.sin(t * 2), -3, 1.0, rise(t, 0.6, 0.15), True, 12)
        f.card(715, 560, 380, 250, "*poids* =\nnombres appris", size=60, rot=2, appear=1.8, t=t, fill=CREAM, seed=3)
        arrow(f, (300, 850), (300, 940), ease_out(prog(t, 2.6, 0.4)), INK, 12, 34)
        f.card(300, 1040, 380, 160, "ton PC", size=64, rot=-1.5, appear=2.6, t=t, fill=GREEN_PALE, seed=4)
        f.card(715, 880, 440, 150, "Apache 2.0", size=60, rot=-3, appear=4.2, t=t, fill=CORAL, color=CREAM, seed=6)
        f.text(CX, 1230, "usage, modification, partage :\npermis, en gros", size=58, fname='med', maxw=860, t=t, appear=5.4)
        f.label(CX, 1370, 'ILLUSTRATION · LICENCE SIMPLIFIÉE', size=30, fill=INK, t=t, appear=6.0, rot=1)

# ---- 2 : paramètres + quantification ----
class P2(Scene):
    block = 2; cues = [(0.4, 'S1'), (4.8, 'S3'), (8.2, 'S2')]
    def draw(self, f, t, dur):
        f.text(CX, 230, "30 milliards\nde paramètres", size=84, maxw=860, t=t, appear=0.1)
        f.card(CX, 600, 800, 190, '', appear=0.8, t=t, fill=WHITE, border=INK, seed=3)
        m = prog(t, 4.2, 0.5)
        a, b = '3,14159', '3,14'
        d = ImageDraw.Draw(f.im)
        if prog(t, 0.9, 0.1) > 0:
            fa = font('mono', 112)
            if m < 1: 
                S = surf(760, 150); ImageDraw.Draw(S).text((380, 75), a, font=fa, fill=INK, anchor='mm')
                f.put(S, CX, 600, 0, 1.0, (1 - m) * rise(t, 0.9, 0.2), False)
            if m > 0:
                S = surf(760, 150); ImageDraw.Draw(S).text((380, 75), b, font=fa, fill=BLUE, anchor='mm')
                f.put(S, CX, 600, 0, 1.0, m, False)
        f.label(CX, 745, "EXEMPLE : UN NOMBRE ARRONDI", size=30, fill=INK, t=t, appear=1.2)
        f.text(CX, 870, "*quantifier* = arrondir\npour alléger le fichier", size=62, maxw=860, t=t, appear=5.0, hl_delay=0.3)
        f.card(CX - 90, 1150, 620, 190, "2 % perdus,\nselon Meta", size=70, rot=-2, appear=7.0, t=t, fill=CORAL, color=CREAM, seed=8)
        f.label(CX + 40, 1305, 'MOYENNE SUR LES TESTS DE META', size=32, fill=INK, t=t, appear=7.6, rot=1.5)

# ---- 3 : mémoire ----
class P3(Scene):
    block = 3; cues = [(0.5, 'S3'), (3.5, 'S2'), (7.4, 'S2')]
    def draw(self, f, t, dur):
        f.label(420, 165, 'SELON META · VERSION 4 BITS', size=34, fill=BLUE, t=t, appear=0.0, rot=-1.5)
        f.text(CX, 300, "*22 Go*\n+ de la marge", size=88, maxw=860, t=t, appear=0.1)
        # jauge : 22 Go (bleu) + marge (hachurée)
        x, y, w, h = 90, 520, 800, 90
        f.gauge(x, y, w, h, 22.1 / 24 * 0.92, BLUE, '', t=t, appear=0.6, dur=1.6)
        if prog(t, 2.2, 0.1) > 0:
            d = ImageDraw.Draw(f.im); fx = x + 5 + (w - 10) * 0.92 * 22.1 / 24
            d.text((x, y + h + 60), "22 Go : le modèle", font=font('mono', 34), fill=BLUE)
        f.card(275, 900, 400, 280, "carte\ngraphique\n24 Go", size=64, rot=-2, appear=3.4, t=t, fill=CREAM, seed=3)
        f.text(CX, 900, "ou", size=60, fname='serif', color=GREY, maxw=100, t=t, appear=4.2)
        f.card(730, 900, 340, 280, "mémoire\nvive\n32 Go", size=64, rot=2, appear=4.6, t=t, fill=CREAM, seed=5)
        f.card(CX - 30, 1230, 800, 200, "Notre lecture :\npas un petit portable", size=60, rot=-1, appear=7.4, t=t, fill=YEL_PALE, seed=9)

# ---- 4 : le geste ----
class P4(Scene):
    block = 4; cues = [(0.6, 'S2'), (3.5, 'S2'), (7.5, 'S2')]
    def draw(self, f, t, dur):
        f.band(CX, 235, 860, 150, BLUE, t=t, appear=0.0, seed=2)
        f.text(CX, 238, "À essayer chez toi", size=80, color=CREAM, maxw=820, t=t, appear=0.2)
        num_row(f, 555, 490, 1, "Installe LM Studio", w=780, t=t, appear=0.6, rot=-1, seed=1)
        num_row(f, 555, 720, 2, "Onglet Discover :\nun *petit modèle*", w=780, h=200, t=t, appear=3.6, rot=1, seed=2)
        num_row(f, 555, 960, 3, "Charge-le et discute", w=780, t=t, appear=7.0, rot=-1, seed=3)
        f.card(CX + 55, 1190, 780, 180, "adapté à la mémoire\nde ton PC", size=56, rot=0.5, appear=5.2, t=t, fill=YEL_PALE, seed=4)
        f.label(CX, 1330, 'LE NOM DES MENUS PEUT VARIER · ILLUSTRATION', size=28, fill=INK, t=t, appear=8.4)

# ---- 5 : non vérifié ----
class P5(Scene):
    block = 5; cues = [(0.5, 'S4'), (3.2, 'S1')]
    def draw(self, f, t, dur):
        f.text(CX, 260, "Glimmer 1.5\ndans ces outils ?", size=90, maxw=860, t=t, appear=0.0)
        for i, (name, cx) in enumerate([("LM Studio", 290), ("Ollama", 710)]):
            f.card(cx, 650, 380, 300, name + "\n?", size=68, rot=[-2, 2][i], appear=0.6 + 0.3 * i, t=t, fill=CREAM, seed=i + 1, border=GREY)
        f.stamp(CX, 1020, "PAS VÉRIFIÉ", CORAL, t=t, appear=1.8, rot=-6, size=110)
        f.text(CX, 1240, "la page de Meta ne les cite pas", size=58, fname='med', maxw=860, t=t, appear=2.8)
        f.label(CX, 1340, 'ELLE CITE : HUGGING FACE · MUSE-INFERENCE', size=28, fill=INK, t=t, appear=3.6)

# ---- 6 : récap + source ----
class P6(Scene):
    block = 6; cues = [(0.4, 'S3'), (2.6, 'S2'), (5.0, 'S1')]; push = 0.02
    def draw(self, f, t, dur):
        f.card(CX, 330, 860, 270, "Les scores :\nchiffres de Meta", size=84, rot=-1, appear=0.0, t=t + 0.2, hl_delay=0.1, seed=3)
        f.label(CX, 515, 'PAS DE TESTS INDÉPENDANTS', size=34, fill=BLUE, t=t, appear=0.5, rot=1)
        f.card(CX, 790, 860, 230, "Vérifie ta mémoire,\npuis un *petit modèle*", size=76, rot=1, appear=2.2, t=t, fill=YEL_PALE, seed=4)
        arrow(f, (CX, 925), (CX, 1000), ease_out(prog(t, 3.0, 0.2)), INK, 8, 22)
        f.card(CX, 1130, 860, 200, "Source : Meta\n18/12/2026", size=70, rot=-0.5, appear=4.8, t=t, fill=BLUE, color=CREAM, seed=6)
        f.label(CX, 1300, 'POIDS & MESURES · NOTRE LECTURE', size=30, fill=INK, t=t, appear=5.6)

SCENES = [P0(), P1(), P2(), P3(), P4(), P5(), P6()]
