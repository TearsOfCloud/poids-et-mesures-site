"""308 : Microsoft avance le post-quantique à fin 2027 (vigilance / sécurité = corail)."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from pm_kit_307_308 import *

RUBRIC = 'corail'

# ---- 0 : accroche ----
class P0(Scene):
    block = 0; cues = [(0.0, 'S5'), (0.3, 'S2')]
    def draw(self, f, t, dur):
        f.card(CX, 340, 860, 380, "Copié aujourd'hui,\n*lu plus tard ?*", size=104, rot=-1.5, appear=0.0, t=t + 0.2, hl_delay=0.0, seed=2)
        pl = f.cached('pl', lambda: padlock(300, 0.0, CORAL))
        f.put(pl, 300, 900 + 4 * math.sin(t * 2), -3, 1.0, rise(t + 0.2, 0.1, 0.15), True, 12)
        ev = f.cached('ev', lambda: envelope(300, 200))
        f.put(ev, 690, 780, 5, 1.0, rise(t, 0.8, 0.15), True, 10)
        f.put(ev, 740 + 10 * math.sin(t * 1.5), 960, -4, 1.0, rise(t, 1.3, 0.15), True, 10)
        f.label(700, 1100, 'MESSAGES CHIFFRÉS', size=34, fill=BLUE, t=t, appear=1.6, rot=-2)
        f.label(CX, 1350, 'ILLUSTRATION · OBJETS DESSINÉS', size=30, fill=INK, t=t, appear=2.0, rot=1)

# ---- 1 : récolter maintenant, déchiffrer plus tard ----
class P1(Scene):
    block = 1; cues = [(0.5, 'S3'), (3.2, 'S3'), (6.0, 'S3')]
    def draw(self, f, t, dur):
        f.band(CX, 230, 860, 150, BLUE, t=t, appear=0.0, seed=7)
        f.text(CX, 233, "Récolter maintenant", size=72, color=CREAM, maxw=820, t=t, appear=0.2)
        ev = f.cached('ev', lambda: envelope(220, 150))
        hg = f.cached('hg', lambda: hourglass(130, 0.0))
        f.card(CX + 20, 480, 860, 190, "1 · on copie", size=70, align='left', rot=-1, appear=0.5, t=t, seed=1)
        f.put(ev, 780, 480, 4, 1.0, rise(t, 0.7, 0.15), True, 8)
        f.card(CX + 20, 720, 860, 190, "2 · on garde", size=70, align='left', rot=1, appear=3.0, t=t, seed=2)
        box = f.cached('box', lambda: paper_piece(190, 130, GREY, False, 1, INK))
        f.put(box, 780, 720, -3, 1.0, rise(t, 3.2, 0.15), True, 8)
        f.card(CX + 20, 960, 860, 190, "3 · on ouvre *plus tard*", size=64, align='left', rot=-1, appear=5.6, t=t, seed=3, fill=YEL_PALE)
        f.card(CX, 1190, 860, 120, "« déchiffrer plus tard »", size=60, rot=0.5, appear=6.6, t=t, fill=CORAL, color=CREAM, seed=4)
        f.label(CX, 1330, 'DÉCRIT PAR MICROSOFT EN JUIN · SCHÉMA ILLUSTRATIF', size=28, fill=INK, t=t, appear=7.4)

# ---- 2 : frise 2029 -> fin 2027 ----
class P2(Scene):
    block = 2; cues = [(0.5, 'S1'), (4.5, 'S2'), (6.8, 'S3'), (9.2, 'S2')]
    def draw(self, f, t, dur):
        f.label(300, 170, 'ANNONCE DU 18 DÉCEMBRE', size=34, fill=BLUE, t=t, appear=0.0, rot=-1.5)
        y = 800; d = ImageDraw.Draw(f.im)
        f.line([(90, y), (900, y)], INK, 10, ease_out(prog(t, 0.2, 0.6)))
        for i, (yr, x) in enumerate([("2026", 140), ("2027", 360), ("2028", 580), ("2029", 800)]):
            if prog(t, 0.4 + 0.1 * i, 0.2) > 0:
                d.line([(x, y - 22), (x, y + 22)], fill=INK, width=8)
                d.text((x, y + 70), yr, font=font('mono', 40), fill=INK, anchor='mm')
        f.card(800, 560, 260, 130, "2029", size=80, rot=2, appear=1.5, t=t, fill=CREAM, seed=2)
        ps = ease_out(prog(t, 4.0, 0.3))
        if ps > 0: f.line([(690, 600), (910, 520)], CORAL, 14, ps)
        f.card(420, 520, 460, 150, "fin 2027", size=84, rot=-2, appear=6.0, t=t, fill=YEL, seed=3)
        arrow(f, (730, 560), (480, 580), ease_out(prog(t, 5.6, 0.4)), INK, 10, 28) if False else None
        f.stamp(CX, 1030, "OBJECTIF ANNONCÉ", CORAL, t=t, appear=7.2, rot=-5, size=84)
        f.text(CX, 1230, "produits critiques · plan mis à jour fin janvier", size=56, fname='med', maxw=860, t=t, appear=9.0)

# ---- 3 : hybride ----
class P3(Scene):
    block = 3; cues = [(0.4, 'S3'), (2.4, 'S3'), (5.0, 'S2')]
    def draw(self, f, t, dur):
        f.text(CX, 230, "L'*hybride* :\ndeux protections", size=84, maxw=860, t=t, appear=0.0)
        a = f.cached('pa', lambda: padlock(220, 0.0, YEL)); b = f.cached('pb', lambda: padlock(220, 0.0, CORAL))
        f.put(a, 250, 700, -3, 1.0, rise(t, 0.8, 0.15), True, 10)
        f.card(250, 930, 380, 100, "actuelle", size=56, fname='mono', rot=-2, appear=1.2, t=t, seed=1)
        f.text(CX, 710, "+", size=140, maxw=120, t=t, appear=2.6)
        f.put(b, 750, 700, 3, 1.0, rise(t, 3.0, 0.15), True, 10)
        f.card(730, 930, 400, 100, "post-quantique", size=44, fname='mono', rot=2, appear=3.4, t=t, seed=2)
        f.text(CX, 1130, "post-quantique =\npensée pour résister\naux ordinateurs quantiques", size=56, fname='med', maxw=860, t=t, appear=5.0)
        f.label(CX, 1330, 'HYBRIDE : DÉFINITION DE MICROSOFT, SIMPLIFIÉE', size=28, fill=INK, t=t, appear=7.0)

# ---- 4 : versions ----
class P4(Scene):
    block = 4; cues = [(0.5, 'S3'), (4.0, 'S3'), (8.0, 'S2')]
    def draw(self, f, t, dur):
        f.band(CX, 235, 860, 150, BLUE, t=t, appear=0.0, seed=4)
        f.text(CX, 238, "Selon Microsoft", size=80, color=CREAM, maxw=820, t=t, appear=0.2)
        f.card(CX, 520, 860, 230, "Windows 11\n24H2 ou plus récent", size=64, rot=-1, appear=0.8, t=t, seed=1)
        f.label(CX, 685, 'ALGORITHMES POST-QUANTIQUES · APPAREILS COMPATIBLES', size=26, fill=BLUE, t=t, appear=2.0, rot=1)
        f.card(CX, 860, 860, 230, "Edge 147 ou plus :\nprotection *par défaut*", size=62, rot=1, appear=4.4, t=t, seed=2)
        f.label(CX, 1025, 'CONNEXIONS COMPATIBLES', size=30, fill=BLUE, t=t, appear=5.4, rot=-1)
        f.card(CX, 1190, 860, 150, "À toi : vérifie tes versions", size=60, rot=0.5, appear=8.2, t=t, fill=CORAL, color=CREAM, seed=3)
        f.label(CX, 1340, 'LE CHEMIN DES MENUS : NON TESTÉ ICI', size=28, fill=INK, t=t, appear=9.0)

# ---- 5 : statuts ----
class P5(Scene):
    block = 5; cues = [(0.5, 'S3'), (4.6, 'S4'), (6.4, 'S4')]
    def draw(self, f, t, dur):
        f.text(CX, 230, "Et les *messageries* ?", size=84, maxw=860, t=t, appear=0.0)
        f.card(CX, 540, 860, 250, "Signal\nannoncé en 2025 :\ndéploiement progressif", size=58, rot=-1, appear=0.8, t=t, fill=CORAL, color=CREAM, seed=1)
        f.label(CX, 710, 'SOURCE : BLOG DE SIGNAL, 02/10/2025', size=28, fill=INK, t=t, appear=2.2, rot=1)
        f.card(CX, 930, 860, 170, "autres applis :\nnon vérifié", size=60, rot=1, appear=4.6, t=t, fill=(226, 224, 214), color=GREY, border=GREY, seed=2, shadow=False)
        f.card(CX, 1160, 860, 170, "gestionnaires de mots\nde passe : non vérifié", size=56, rot=-1, appear=6.4, t=t, fill=(226, 224, 214), color=GREY, border=GREY, seed=3, shadow=False)

# ---- 6 : récap + source ----
class P6(Scene):
    block = 6; cues = [(0.5, 'S4'), (3.5, 'S3'), (8.5, 'S2')]; push = 0.02
    def draw(self, f, t, dur):
        f.stamp(CX, 260, "PAS DE PANIQUE", CORAL, t=t + 0.2, appear=0.0, rot=-4, size=100)
        f.card(CX, 530, 860, 230, "aucun texte lu ne demande\nde changer tes mots de passe", size=56, rot=0.5, appear=2.0, t=t, seed=1)
        f.card(CX, 800, 860, 230, "pas de date pour le\nquantique, dans les\ntextes lus", size=56, rot=-0.5, appear=4.2, t=t, seed=2)
        f.card(CX, 1050, 860, 150, "Garde tes appareils *à jour*", size=60, rot=1, appear=6.4, t=t, fill=YEL_PALE, seed=3)
        f.card(CX, 1260, 860, 150, "Source : Microsoft, 18/12/2026", size=54, rot=-0.5, appear=8.4, t=t, fill=BLUE, color=CREAM, seed=4)

SCENES = [P0(), P1(), P2(), P3(), P4(), P5(), P6()]
