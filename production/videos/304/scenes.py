"""304 · Google Cogentic : revendiqué n'est pas prouvé. Sources : billet Google Research (18/12/2026), arXiv 2609.40324.
Aucun score ; 8 résultats listés par Google (2 nombres, 2 jeux, 4 apprentissage/combinatoire/complexité)."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from _pmx import *

RUBRIC = 'corail'
def sh_rect(f, x0, y0, x1, y1, fill, outline=INK, w=5, off=9):
    d = ImageDraw.Draw(f.im, 'RGBA'); d.rectangle([x0 + off, y0 + off, x1 + off, y1 + off], fill=INK + (150,))
    d.rectangle([x0, y0, x1, y1], fill=fill, outline=outline, width=w)
def head(f, t, text, y=215, color=BLUE, seed=4, appear=0.0):
    f.band(540, y, 860, 130, color, t=t, appear=appear, seed=seed)
    tx(f, 540, y + 2, text, 56, 'black', CREAM, 800, 'center', t=t, appear=appear + 0.2, anchor='c')
def box(f, t, cx, cy, w, h, ap, fill=CREAM, rot=0, border=INK, dashed=False):
    p = prog(t, ap, 0.2)
    if p <= 0: return
    s = 0.92 + 0.08 * back_out(p, 2.0); ww, hh = w * s, h * s
    if dashed: dashed_rect(f, cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2, ease_out(prog(t, ap, 0.6)), GREY, 6)
    else: sh_rect(f, cx - ww / 2, cy - hh / 2, cx + ww / 2, cy + hh / 2, fill, border, 5, 9)

class S1(Scene):
    block = 0; cues = [(0.05, 'S2'), (1.6, 'S4')]
    def draw(self, f, t, dur):
        tt = t + 0.9
        f.label(430, 190, 'ANNONCE GOOGLE RESEARCH · 18/12/2026', 30, CORAL, CREAM, t=tt, appear=0.0, rot=-1.5)
        f.card(540, 470, 860, 200, "*Revendiqué*", 130, rot=-1.5, appear=0.0, t=tt, hl_delay=0.1, seed=2)
        tx(f, 540, 760, "≠", 260, 'black', CORAL, 400, 'center', t=tt, appear=0.3, anchor='c', rot=wob(t, 3, 1.2))
        f.card(540, 1040, 860, 200, "prouvé", 130, rot=1.5, appear=0.6, t=tt, seed=4)
        f.line([(150, 1040), (930, 1040)], CORAL, 14, ease_out(prog(t, 1.8, 0.5)))
        f.label(540, 1260, "HUIT PROBLÈMES DE MATHS · ILLUSTRATION", 28, INK, CREAM, t=tt, appear=1.0)

class S2(Scene):
    block = 1; cues = [(0.5, 'S3'), (2.0, 'S3'), (3.5, 'S3')]
    def draw(self, f, t, dur):
        head(f, t, "un système d'*agents*", 215)
        # rangée de 3 agents -> contrôleurs -> résultat
        d = ImageDraw.Draw(f.im, 'RGBA')
        for i in range(3):
            x = 260 + i * 270; ap = 0.4 + 0.2 * i
            box(f, t, x, 480, 230, 130, ap, BLUE_PALE, rot=0)
            if prog(t, ap, .2) > 0: tx(f, x, 480, "agent", 56, 'black', INK, 220, 'center', t=t, appear=ap, anchor='c')
        f.label(540, 590, "CHERCHENT DES PREUVES", 30, BLUE, CREAM, t=t, appear=0.8)
        for i in range(3): arrow(f, (260 + i * 270, 650), (400 + i * 140, 760), ease_out(prog(t, 1.4, .4)), INK, 8, 24)
        box(f, t, 540, 840, 800, 150, 1.6, GREEN_PALE)
        tx(f, 540, 840, "agents *contrôleurs*", 64, 'black', INK, 780, 'center', t=t, appear=1.6, anchor='c')
        arrow(f, (540, 930), (540, 1030), ease_out(prog(t, 2.6, .4)), INK, 8, 24)
        f.card(540, 1150, 800, 170, "résultat revendiqué", 64, rot=-1.5, appear=3.0, t=t, fill=CREAM, seed=5, border=CORAL)
        f.label(540, 1300, "ILLUSTRATION SIMPLIFIÉE · PRÉSENTÉ LE 18/12", 28, INK, CREAM, t=t, appear=3.5)

class S3(Scene):
    block = 2; cues = [(0.4, 'S1'), (3.0, 'S3'), (4.0, 'S3'), (5.0, 'S3')]
    def draw(self, f, t, dur):
        f.card(540, 330, 880, 260, "problème ouvert =\nquestion de maths\n*sans réponse connue*", 56, rot=-1, appear=0.0, t=t + 0.3, seed=3, hl_delay=0.3)
        groups = [("théorie des nombres", 2, 300), ("théorie des jeux", 2, 300), ("apprentissage, combinatoire, complexité", 4, 300)]
        d = ImageDraw.Draw(f.im, 'RGBA'); k = 0
        ys = [650, 860, 1070]
        for gi, (lab, n, _) in enumerate(groups):
            ap = 2.4 + gi * 1.0
            f.text(540, ys[gi] - 55, lab, 44 if gi == 2 else 56, 'black', INK, 880, 'center', t=t, appear=ap)
            for j in range(n):
                p = ease_out(prog(t, ap + 0.1 * j, 0.25)); x = 540 + (j - (n - 1) / 2) * 110
                if p > 0: sh_rect(f, x - 42, ys[gi] + 15 - 20 * (1 - p), x + 42, ys[gi] + 85 - 20 * (1 - p), YEL if (gi == 0 and j == 0) else CREAM, w=5, off=6); k += 1
        f.text(540, 1270, "*8* résultats listés par Google", 60, 'black', INK, 880, 'center', t=t, appear=5.2)
        f.label(540, 1370, "SELON LE BILLET · UNE SÉLECTION", 28, INK, CREAM, t=t, appear=5.6)

class S4(Scene):
    block = 3; cues = [(0.4, 'S4'), (2.0, 'S3'), (4.5, 'S3')]
    def draw(self, f, t, dur):
        f.stamp(540, 230, "SELON GOOGLE", CORAL, t=t + 0.3, appear=0.0, rot=-2, size=90, w=840)
        f.card(540, 540, 860, 250, "*experts humains*", 80, rot=-1.5, appear=0.8, t=t, fill=CREAM, seed=4)
        f.label(540, 700, "ONT VÉRIFIÉ LES ÉTAPES", 28, BLUE, CREAM, t=t, appear=1.3)
        tx(f, 540, 820, "OU", 90, 'black', INK, 400, 'center', t=t, appear=2.0, anchor='c')
        f.card(540, 1030, 860, 240, "Lean", 100, rot=1.2, appear=2.4, t=t, fill=BLUE_PALE, seed=6)
        d = ImageDraw.Draw(f.im, 'RGBA')
        for i in range(3):
            y = 1130 + i * 0; x = 250 + i * 290
        # lignes de preuve cochées une à une
        for i in range(4):
            y = 1170 + i * 0
        for i in range(3):
            ap = 3.6 + i * 0.5; xx = 200 + i * 250
            d.rectangle([xx, 1200, xx + 190, 1220], fill=INK + (int(255 * ease_out(prog(t, ap, .2))),))
            f.line([(xx + 60, 1265), (xx + 95, 1300), (xx + 150, 1240)], GREEN, 14, ease_out(prog(t, ap + .1, .3)))
        f.label(540, 1375, "LOGICIEL QUI VÉRIFIE UNE PREUVE LIGNE À LIGNE", 26, INK, CREAM, t=t, appear=2.8)

class S5(Scene):
    block = 4; cues = [(0.4, 'S3'), (2.5, 'S1'), (6.0, 'S3')]
    def draw(self, f, t, dur):
        head(f, t, "ce qu'on n'a pas trouvé", 215, CORAL, 4)
        # case vide pointillée avec loupe
        box(f, t, 540, 620, 860, 300, 0.6, dashed=True)
        tx(f, 540, 590, "relecture *indépendante*", 64, 'black', INK, 820, 'center', t=t, appear=0.8, anchor='c', hl_delay=0.6)
        tx(f, 540, 690, "introuvable", 56, 'med', CORAL, 700, 'center', t=t, appear=1.4, anchor='c')
        loupe(f, 780 + wob(t, 20, 1.3), 790 + wob(t, 12, 1.7, 1), 60) if t > 1.0 else None
        f.card(540, 1090, 860, 250, "factorisation : *plus lente*\nque les méthodes actuelles", 58, rot=-1.2, appear=6.0 - 3.0, t=t, fill=CREAM, seed=5)
        f.label(540, 1260, "AVEU DE GOOGLE · EN PRATIQUE", 28, INK, CREAM, t=t, appear=3.6)

class S6(Scene):
    block = 5; cues = [(0.4, 'S1'), (2.6, 'S1'), (6.0, 'S3')]
    def draw(self, f, t, dur):
        head(f, t, "ton réflexe", 215, BLUE, 4)
        items = [("1", "l'*article complet*,\npas que le billet", 3.0), ("2", "l'avis de gens\n*extérieurs* à l'équipe", 6.0)]
        for i, (n, txt, ap) in enumerate(items):
            y = 520 + i * 330; ap = 0.6 + i * 2.6
            f.card(590, y, 690, 250, txt, 56, rot=[-1, 1][i], appear=ap, t=t, fill=CREAM, seed=i + 2, align='left', border=CORAL if i == 1 else None)
            sh_rect(f, 90, y - 70, 230 - 20, y + 70, YEL if False else CREAM, w=6, off=7) if prog(t, ap, .1) > 0 else None
            tx(f, 150, y, n, 100, 'black', INK, 100, 'center', t=t, appear=ap, anchor='c')
            check_mark(f, 150, y + 6, 70, ease_out(prog(t, ap + 1.2, 0.35)), GREEN_DK, 16) if False else None
        f.stamp(540, 1260, "OÙ EST L'ARTICLE ?", CORAL, t=t, appear=5.5, rot=-2, size=64, w=700) if False else None
        f.label(540, 1320, "ARXIV : L'ARTICLE EXISTE · V1 DU 30/09/2026", 28, INK, CREAM, t=t, appear=1.4)

class S7(Scene):
    block = 6; cues = [(0.4, 'S1'), (3.5, 'S3'), (6.0, 'S4')]
    def draw(self, f, t, dur):
        f.card(150 + 20, 330, 150, 150, "3", 110, rot=-2, appear=0.0, t=t + 0.3, fill=CREAM, seed=2)
        tx(f, 570, 330, "la publication\nrelue par les *pairs*", 64, 'black', INK, 700, 'left', t=t + 0.3, appear=0.0, anchor='c', hl_delay=0.5)
        f.card(540, 640, 860, 210, "pairs = d'autres spécialistes\nqui la jugent avant parution", 52, rot=1, appear=1.4, t=t, fill=BLUE_PALE, seed=6)
        # remplacement du mot
        f.card(300, 980, 400, 150, "prouvé", 70, rot=-2, appear=3.0, t=t, seed=3)
        f.line([(130, 985), (470, 985)], CORAL, 14, ease_out(prog(t, 4.0, .35)))
        arrow(f, (520, 980), (600, 980), ease_out(prog(t, 4.4, .3)), INK, 8, 24)
        f.card(790, 980, 360, 150, "annoncé", 64, rot=2, appear=4.7, t=t, fill=YEL_PALE if False else CREAM, seed=8)
        f.label(540, 1180, "TANT QUE LA RELECTURE MANQUE", 30, INK, CREAM, t=t, appear=3.4)

class S8(Scene):
    block = 7; cues = [(0.4, 'S3'), (1.5, 'S3'), (2.7, 'S3'), (3.6, 'S4')]
    def draw(self, f, t, dur):
        head(f, t, "Cogentic : le bilan", 215, CORAL, 4)
        rows = [("revendiqué", "des avancées", BLUE_PALE, 0.5), ("annoncé", "vérification (experts ou Lean)", CREAM, 1.5), ("pas trouvé", "relecture indépendante", CREAM, 2.7)]
        for i, (a, b, fill, ap) in enumerate(rows):
            y = 440 + i * 230
            box(f, t, 540, y, 860, 190, ap, fill, border=CORAL if i == 2 else INK)
            tx(f, 140, y - 50, a.upper() if False else a, 64 if i != 2 else 64, 'black', CORAL if i == 2 else INK, 700, 'left', t=t, appear=ap, anchor='tl')
            tx(f, 140, y + 20, b, 44 if i == 1 else 56, 'med', INK, 800, 'left', t=t, appear=ap + 0.1, anchor='tl')
        f.text(540, 1180, "Ton réflexe : *article, avis, pairs*", 56, 'black', INK, 880, 'center', t=t, appear=3.6)
        f.label(540, 1330, "SOURCE · GOOGLE RESEARCH · 18/12/2026", 30, YEL, INK, t=t, appear=4.0, rot=-1)

SCENES = [S1(), S2(), S3(), S4(), S5(), S6(), S7(), S8()]
