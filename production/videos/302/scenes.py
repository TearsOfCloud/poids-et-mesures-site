"""302 · Claude Opus 5.6 et Sonnet 5.6 (Anthropic, 21/12/2026). Aucun score de benchmark affiché."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from pmx_301_302 import *

RUBRIC = 'bleu'

# 0 : accroche
class B0(Scene):
    block = 0; cues = [(0.05, 'S2'), (2.0, 'S1'), (3.0, 'S1')]
    def draw(self, f, t, dur):
        t = t + 0.2
        f.label(330, 175, "ANTHROPIC · 21/12/2026", size=34, fill=INK, t=t, appear=0.0, rot=-1.5)
        f.card(CX, 470, 860, 470, "Claude\n*change*\naujourd'hui", size=116, rot=-1.5, appear=0.0, t=t, torn=True, seed=5)
        f.card(330, 880, 560, 150, "Sonnet 5.6", size=76, rot=-3, appear=1.3, t=t, fill=BLUE_PALE, seed=2)
        f.label(330, 985, "ANTHROPIC", size=28, fill=INK, t=t, appear=1.5, rot=-3)
        f.card(640, 1090, 560, 150, "Opus 5.6", size=76, rot=2.5, appear=2.2, t=t, fill=CREAM, seed=3)
        f.label(640, 1195, "ANTHROPIC", size=28, fill=INK, t=t, appear=2.4, rot=2.5)
        f.stamp(700, 1320, "GRATUIT ?", CORAL, t=t, appear=3.6, rot=-7, size=84)

# 1 : le modèle = le moteur
class B1(Scene):
    block = 1; cues = [(0.5, 'S3'), (3.5, 'S3'), (5.5, 'S3')]
    def draw(self, f, t, dur):
        tx(f, CX, 290, "Un modèle =\nle *moteur*", 100, 'black', INK, 860, 'center', t=t, appear=0.1, anchor='c')
        ang = t * 0.5
        gs = gear(150, 10, CORAL, ang)
        f.put(gs, 300, 700, 0, 1.0, rise(t, 0.4, 0.15), True, 12)
        arrow(f, (480, 700), (590, 700), ease_out(prog(t, 1.3, 0.3)), INK, 10, 30)
        f.card(750, 700, 300, 200, "réponse\ndu chat", size=56, rot=2, appear=1.6, t=t, fill=CREAM, seed=4)
        f.card(270, 1160, 400, 330, "Sonnet\ntous les\njours", size=66, rot=-2, appear=3.2, t=t, fill=BLUE_PALE, seed=5)
        f.card(730, 1160, 400, 330, "Opus\nle plus\ncostaud", size=66, rot=2, appear=5.2, t=t, fill=CREAM, seed=6)
        arrow(f, (300, 880), (270, 985), ease_out(prog(t, 3.0, 0.3)), INK, 8, 24)
        arrow(f, (360, 860), (700, 985), ease_out(prog(t, 5.0, 0.3)), INK, 8, 24)

# 2 : gratuit / payant
class B2(Scene):
    block = 2; cues = [(0.6, 'S3'), (4.0, 'S3'), (7.0, 'S5')]
    def draw(self, f, t, dur):
        for x, lab, ap in [(255, "GRATUIT", 0.1), (735, "PAYANT", 4.6)]:
            f.band(x, 250, 420, 110, BLUE, t=t, appear=ap, seed=3 if x < 500 else 7)
            tx(f, x, 250, lab, 60, 'black', CREAM, 400, 'center', t=t, appear=ap + 0.2, anchor='c')
        f.card(255, 470, 420, 170, "Sonnet 5.6", size=60, rot=-1.5, appear=0.8, t=t, fill=GREEN_PALE, seed=2)
        tick(f, 420, 410, 50, ease_out(prog(t, 1.2, 0.3)), GREEN_DK, 14)
        tx(f, 255, 640, "par *défaut*", 64, 'black', INK, 420, 'center', t=t, appear=1.8, anchor='c')
        f.card(255, 820, 420, 170, "Opus 5.6", size=60, rot=1.5, appear=3.0, t=t, fill=CREAM, border=CORAL, seed=3)
        f.label(255, 945, "PAS LISTÉ", size=36, fill=CORAL, color=CREAM, t=t, appear=3.4, rot=-2)
        f.card(735, 470, 420, 170, "Sonnet 5.6", size=60, rot=1.5, appear=5.0, t=t, fill=GREEN_PALE, seed=4)
        f.card(735, 820, 420, 170, "Opus 5.6", size=60, rot=-1.5, appear=5.6, t=t, fill=GREEN_PALE, seed=5)
        tick(f, 900, 410, 50, ease_out(prog(t, 5.4, 0.3)), GREEN_DK, 14)
        tick(f, 900, 760, 50, ease_out(prog(t, 6.0, 0.3)), GREEN_DK, 14)
        f.card(CX, 1180, 860, 150, "Limites d'usage du gratuit : non précisées", size=56, fname='bold', rot=0.5, appear=7.6, t=t, fill=CREAM, seed=8)
        f.label(CX, 1330, "SOURCE : ANTHROPIC (PAGE + CHANGELOG)", size=30, fill=INK, t=t, appear=8.4, rot=0)

# 3 : ce qu'Anthropic dit, loupe
class B3(Scene):
    block = 3; cues = [(0.5, 'S1'), (3.0, 'S2'), (6.5, 'S5')]
    def draw(self, f, t, dur):
        f.label(260, 185, "ANTHROPIC DIT", size=40, fill=INK, t=t, appear=0.0, rot=-2)
        f.card(CX, 440, 840, 250, "Opus : *vérifie* davantage son travail", size=62, rot=1, appear=0.8, t=t, fill=CREAM, seed=2)
        f.card(CX, 760, 840, 250, "Sonnet : plus fiable sur les tâches répétitives", size=62, rot=-1, appear=3.0, t=t, fill=CREAM, seed=3)
        k = ease_io(prog(t, 1.0, 4.5))
        lx = 250 + 450 * k; ly = 440 + 320 * ease_io(prog(t, 2.8, 1.2)) if k > 0 else 440
        if prog(t, 0.9, 0.2) > 0: loupe(f, lx, ly, 100)
        f.stamp(CX - 40, 1060, "NON VÉRIFIÉ", CORAL, t=t, appear=6.4, rot=-5, size=84)
        f.label(CX, 1200, "PAS UN TEST INDÉPENDANT", size=40, fill=INK, t=t, appear=6.7, rot=0)
        tx(f, CX, 1320, "Alors teste.", 84, 'black', INK, 800, 'center', t=t, appear=8.2, anchor='c')

# 4 : saisie
class B4(Scene):
    block = 4; cues = [(0.3, 'S5'), (5.2, 'S4'), (9.8, 'S2')]
    def draw(self, f, t, dur):
        sh = f.cached('doc4', lambda: paper_piece(500, 560, WHITE, False, 1, INK))
        f.put(sh, 320, 520, -3, 1.0, rise(t, 0.2, 0.15), True, 12)
        d = ImageDraw.Draw(f.im, 'RGBA')
        if prog(t, 0.4, 0.1) > 0:
            d.text((90, 290), "MAIL LONG OU CONTRAT", font=font('mono', 28), fill=INK, anchor='lm')
            lines_bars(d, 90, 340, 400, 10, 44, 18, lens=[1, 0.92, 0.97, 0.6, 1, 0.85, 0.95, 0.5, 0.9, 0.7])
        tx(f, 775, 470, "un vrai\ntexte", 66, 'black', INK, 300, 'center', t=t, appear=1.2, anchor='c')
        f.label(775, 620, "EXEMPLE", size=30, fill=INK, t=t, appear=1.8, rot=3)
        arrow(f, (CX, 840), (CX, 960), ease_out(prog(t, 3.2, 0.3)), INK, 10, 30)
        box = f.cached('box4', lambda: paper_piece(860, 340, WHITE, False, 1, INK))
        f.put(box, CX, 1150, 0, 1.0, rise(t, 3.0, 0.15), True, 12)
        f.label(330, 1000, "CE QUE TU ÉCRIS (ILLUSTRATION)", size=26, fill=INK, t=t, appear=3.4, rot=0)
        typed_hl(f, CX - 40, 1150, "Résume, puis liste ce dont tu n'es pas *sûr*.", 56, t, 5.3, 10, 700)
        if prog(t, 3.0, 0.1) > 0:
            d.ellipse([790 + 8, 1215 + 8, 790 + 100 + 8, 1215 + 100 + 8], fill=INK + (150,))
            d.ellipse([790, 1215, 890, 1315], fill=CORAL, outline=INK, width=5)
            d.polygon([(840, 1240), (815, 1275), (865, 1275)], fill=CREAM)

# 5 : trois vérifications
class B5(Scene):
    block = 5; cues = [(1.6, 'S1'), (3.0, 'S1'), (4.4, 'S1'), (6.0, 'S2')]
    def draw(self, f, t, dur):
        tx(f, CX, 270, "Vérifie *trois* points", 88, 'black', INK, 860, 'center', t=t, appear=0.1, anchor='c')
        f.label(250, 400, "RÉSUMÉ", size=34, fill=INK, t=t, appear=0.4, rot=-2)
        f.label(730, 400, "TEXTE D'ORIGINE", size=34, fill=INK, t=t, appear=0.6, rot=2)
        a = f.cached('pa', lambda: paper_piece(340, 700, WHITE, False, 1, INK)); b = f.cached('pb', lambda: paper_piece(340, 700, WHITE, False, 1, INK))
        f.put(a, 250, 790, -1.5, 1.0, rise(t, 0.3, 0.15), True, 10); f.put(b, 730, 790, 1.5, 1.0, rise(t, 0.5, 0.15), True, 10)
        d = ImageDraw.Draw(f.im, 'RGBA')
        for i in range(3):
            y = 560 + i * 200; ap = 1.4 + 1.4 * i
            for x0, col in ((110, (205, 200, 188)), (590, (205, 200, 188))):
                lines_bars(d, x0, y - 40, 270, 4, 34, 14, color=col, lens=[1, 0.85, 0.95, 0.6])
            if prog(t, ap, 0.1) > 0:
                d.rounded_rectangle([110, y - 46, 390, y + 24], 8, outline=INK, width=5); d.rounded_rectangle([590, y - 46, 870, y + 24], 8, outline=INK, width=5)
                arrow(f, (400, y - 6), (580, y - 6), ease_out(prog(t, ap, 0.3)), INK, 8, 22)
                tick(f, 490, y - 70, 54, ease_out(prog(t, ap + 0.3, 0.3)), GREEN_DK, 14)
                d.ellipse([60, y - 76, 108, y - 28], fill=INK + (255,)); d.text((84, y - 52), str(i + 1), font=font('black', 34), fill=CREAM, anchor='mm')
        f.label(CX, 1250, "NOTRE CONSEIL · PAS CELUI D'ANTHROPIC", size=34, fill=CORAL, color=CREAM, t=t, appear=6.2, rot=-1)

# 6 : 3D Builds
class B6(Scene):
    block = 6; cues = [(0.4, 'S3'), (5.5, 'S5')]
    def draw(self, f, t, dur):
        f.band(CX, 235, 860, 130, BLUE, t=t, appear=0.0, seed=8)
        tx(f, CX, 235, "3D Builds", 80, 'black', CREAM, 800, 'center', t=t, appear=0.2, anchor='c')
        cb = cube(190, t * 0.7 + 0.4)
        f.put(cb, CX, 740, 0, 1.0, rise(t, 0.5, 0.2), False)
        f.label(CX + 280, 450, "ILLUSTRATION", size=28, fill=INK, t=t, appear=0.9, rot=3)
        tx(f, CX, 1110, "décrire un objet,\nobtenir un modèle 3D", 60, 'bold', INK, 860, 'center', t=t, appear=2.4, anchor='c')
        f.label(CX, 1300, "GRATUIT : PAS PRÉCISÉ", size=48, fill=CORAL, color=CREAM, t=t, appear=5.0, rot=-2)

# 7 : clôture
class B7(Scene):
    block = 7; cues = [(0.1, 'S2'), (2.5, 'S3'), (4.5, 'S3'), (6.0, 'S3')]; push = 0.02
    def draw(self, f, t, dur):
        f.label(300, 190, "LE GESTE · CE SOIR", size=46, fill=CORAL, color=CREAM, t=t + 0.1, appear=0.0, rot=-3)
        rows = ["Un vrai texte", "La consigne", "*Trois* vérifications"]
        for i, r in enumerate(rows):
            y = 400 + i * 210; ap = 0.6 + 1.6 * i
            if prog(t, ap, 0.1) > 0:
                d = ImageDraw.Draw(f.im, 'RGBA'); s, p = f.glue(t, ap)
                d.ellipse([80 + 8, y - 62 + 8, 200 + 8, y + 58 + 8], fill=INK + (150,)); d.ellipse([80, y - 62, 200, y + 58], fill=INK)
                d.text((140, y - 2), str(i + 1), font=font('black', 80), fill=CREAM, anchor='mm')
            f.card(575, y, 660, 170, r, size=64, rot=[-1, 1, -1][i], appear=ap, t=t, fill=[CREAM, YEL_PALE, CREAM][i], seed=i + 3, hl_delay=0.4)
        tx(f, CX, 1060, "Pas disponible chez toi ?\nVérifie dans ton appli.", 56, 'bold', INK, 860, 'center', t=t, appear=4.8, anchor='c')
        f.band(CX, 1270, 860, 110, BLUE, t=t, appear=6.5, seed=2)
        tx(f, CX, 1270, "Source : Anthropic, 21/12/2026", 42, 'mono', CREAM, 820, 'center', t=t, appear=6.8, anchor='c')

SCENES = [B0(), B1(), B2(), B3(), B4(), B5(), B6(), B7()]
