"""306 · Jouets avec IA retirés de la vente aux États-Unis (PIRG, AP/CBS) : ce qu'il y a dedans, quoi vérifier. Un plan par paragraphe."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from _kit_305_306 import *

RUBRIC = 'corail'
CX = 480

class J0(Scene):   # accroche : peluche générique
    block = 0; cues = [(0.05, 'S2'), (1.2, 'S5')]
    def draw(self, f, t, dur):
        T = t + 0.3
        piece(f, T, CX, 330, 860, 330, "Jouet avec IA :\n*que vérifier ?*", 100, rot=-1.5, seed=2, appear=0.0)
        bear = f.cached('bear', lambda: teddy(430))
        f.put(bear, 400, 930 + 6 * math.sin(t * 1.8), wob(t, 2.5, 1.3), 1.0 * (0.9 + 0.1 * ease_out(prog(T, 0.3, 0.3))), shadow=True, off=12)
        piece(f, T, 760, 700, 300, 130, "…?", 84, fill=CORAL, color=CREAM, rot=6, appear=1.0, seed=3)
        f.label(CX, 1330, "ILLUSTRATION · PELUCHE GÉNÉRIQUE", 28, fill=GREY, t=T, appear=0.5)

class J1(Scene):   # schéma : micro -> internet -> modèle -> haut-parleur
    block = 1; cues = [(0.5, 'S1'), (2.7, 'S1'), (5.0, 'S1'), (7.2, 'S1')]
    def draw(self, f, t, dur):
        items = [("micro", icon_mic, CREAM, INK), ("internet", icon_cloud, CREAM, INK), ("modèle de *langage*", icon_chip, CORAL, CREAM), ("haut-parleur", icon_speaker, CREAM, INK)]
        for i, (txt, ic, fl, co) in enumerate(items):
            y = 290 + i * 245; ap = 0.4 + i * 2.2
            piece(f, t, 430, y, 600, 165, txt, 56 if i != 2 else 52, fill=fl, color=co, rot=[-1, 1, -1, 1][i], appear=ap, seed=i + 2, align='left')
            I = f.cached(('ic', i), lambda ic=ic: ic(100)); 
            f.put(I, 800, y, 0, 1.0, rise(t, ap + 0.2, 0.15), False)
            if i < 3: arrow2(f, (430, y + 90), (430, y + 150), ease_out(prog(t, ap + 1.0, 0.25)), INK, 9, 26)
        f.text(CX, 1255, "modèle de langage =\nIA qui écrit du texte", size=58, fname='med', maxw=860, t=t, appear=6.5, lead=1.08)
        f.label(CX, 1405, "SCHÉMA SIMPLIFIÉ · SELON PIRG", 28, fill=INK, t=t, appear=1.0)

class J2(Scene):   # le test PIRG
    block = 2; cues = [(0.4, 'S3'), (2.5, 'S1'), (4.5, 'S1'), (6.5, 'S2')]
    def draw(self, f, t, dur):
        f.text(CX, 240, "PIRG a testé\n*sept jouets*", size=84, maxw=860, t=t, appear=0.0)
        rows = [("contenus pour adultes", CREAM, INK), ("objets dangereux", CREAM, INK), ("garde-fous qui *lâchent*", CORAL, CREAM)]
        for i, (txt, fl, co) in enumerate(rows):
            piece(f, t, CX, 560 + i * 220, 800, 160, txt, 58, fill=fl, color=co, rot=[-1.5, 1.2, -1][i], appear=1.2 + i * 2.4, seed=i + 4)
        f.text(CX, 1260, "sur *certains* jouets, pas tous", size=58, fname='med', maxw=860, t=t, appear=7.0)
        f.label(CX, 1370, "SOURCE : PIRG, 17/11/2026", 32, fill=INK, t=t, appear=0.6)

class J3(Scene):   # tableau d'état des retraits
    block = 3; cues = [(0.3, 'S4'), (2.0, 'S1'), (3.5, 'S1'), (5.0, 'S1'), (6.6, 'S1')]
    def draw(self, f, t, dur):
        piece(f, t, CX, 215, 560, 110, "ÉTATS-UNIS", 62, fill=CORAL, color=CREAM, rot=-2, appear=0.0, seed=2)
        f.text(CX, 340, "annonces retirées, selon PIRG", size=56, fname='med', maxw=860, t=t, appear=0.4)
        rows = [("Amazon", "confirme"), ("Macy's", "confirme"), ("Walmart", "confirme,\nsans détail"), ("eBay", "annonce,\nselon AP")]
        for i, (a, b) in enumerate(rows):
            y = 530 + i * 215; ap = 1.3 + i * 1.6
            piece(f, t, 270, y, 420, 170, a, 66, rot=[-1, 1, -1, 1][i], appear=ap, seed=i + 5)
            piece(f, t, 700, y, 410, 170, "*" + b.split('\n')[0] + "*" + ('\n' + b.split('\n')[1] if '\n' in b else ''), 56, fill=YEL_PALE if i == 3 else CREAM, rot=[1, -1, 1, -1][i], appear=ap + 0.5, seed=i + 9)
        f.label(CX, 1400, "ANNONCES RETIRÉES FIN NOVEMBRE · SELON AP", 26, fill=INK, t=t, appear=5.0)

class J4(Scene):   # geste 1 : où va la voix
    block = 4; cues = [(0.3, 'S3'), (3.0, 'S2'), (6.0, 'S1')]
    def draw(self, f, t, dur):
        f.label(300, 180, "CONSEIL DE PIRG", 34, fill=INK, t=t, appear=0.0, rot=-2)
        piece(f, t, CX, 340, 860, 190, "1. Où va la *voix* ?", 74, fill=CORAL, color=CREAM, rot=-1, appear=0.2, seed=6)
        doc = f.cached('doc', lambda: doc_lines(660, 560)); f.put(doc, CX - 20, 850, 1.5, 1.0, rise(t, 1.0, 0.15), True, 12)
        f.label(CX - 20, 1155, "EXEMPLE · TEXTE INVENTÉ", 28, fill=INK, t=t, appear=1.2)
        lp = f.cached('lp', lambda: loupe(240)); x = 380 + 220 * ease_io(prog(t, 3.0, 2.0)); y = 760 + 40 * ease_io(prog(t, 3.0, 2.0)) + 6 * math.sin(t * 3)
        f.put(lp, x, y, 0, 1.0, rise(t, 2.8, 0.2), True, 10)
        f.text(CX, 1265, "cherche « données » :\nqui reçoit la voix ?", size=58, fname='med', maxw=860, t=t, appear=5.5, lead=1.08)
        f.label(CX, 1408, "EN FRANCE : RIEN NE DIT QU'ILS SONT VENDUS", 26, fill=GREY, t=t, appear=0.8)

class J5(Scene):   # partenaires barré
    block = 5; cues = [(0.4, 'S1'), (1.8, 'S2')]
    def draw(self, f, t, dur):
        piece(f, t, CX, 430, 800, 220, "« partenaires »", 90, rot=-1.5, appear=0.0, seed=7)
        f.line([(130, 440), (840, 420)], CORAL, 14, ease_out(prog(t, 0.9, 0.4)))
        f.text(CX, 700, "aucune entreprise nommée =\n*suspect*, selon PIRG", size=60, maxw=860, t=t, appear=0.5)
        piece(f, t, CX, 1000, 800, 190, "pas clair = on évite", 70, fill=CORAL, color=CREAM, rot=1.5, appear=2.4, seed=8)
        f.label(CX, 1140, "NOTRE CONSEIL", 32, fill=INK, t=t, appear=3.0)

class J6(Scene):   # geste 2 : chrono 30 min
    block = 6; cues = [(0.3, 'S3'), (1.0, 'S1'), (4.0, 'S4')]
    def draw(self, f, t, dur):
        f.label(300, 180, "CONSEIL DE PIRG", 34, fill=INK, t=t, appear=0.0, rot=-2)
        piece(f, t, CX, 340, 860, 190, "2. Tu testes d'abord", 70, rot=-1, appear=0.2, seed=9)
        p = ease_io(prog(t, 1.0, 5.0))
        ch = chrono(440, 360 * p * 0.5 * 2 % 360 if p < 1 else 0, 180 * p)
        f.put(ch, CX, 790, -2, 1.0, rise(t, 0.6, 0.15), True, 12)
        f.text(CX, 1160, "%d min" % round(30 * p), size=120, maxw=700, t=t, appear=1.0)
        f.text(CX, 1300, "au moins, pour voir si les\ngarde-fous *faiblissent*", size=56, fname='med', maxw=860, t=t, appear=2.0, lead=1.08)

class J7(Scene):   # fin : geste 3 + sources
    block = 7; cues = [(0.2, 'S2')]; push = 0.02
    def draw(self, f, t, dur):
        piece(f, t, CX, 290, 860, 190, "3. Éteint = *micro coupé*", 66, fill=CORAL, color=CREAM, rot=-1, appear=0.0, seed=10)
        tg = f.cached('tg', lambda: toggle(170, 88, False, GREEN)); f.put(tg, 250, 470, 0, 1.0, rise(t, 0.8), True, 8)
        f.label(600, 470, "ÉTEINT · EXEMPLE", 30, fill=INK, t=t, appear=1.0)
        for i, s in enumerate(["1. où va la voix ?", "2. tu le testes", "3. tu l'éteins"]):
            piece(f, t, CX, 680 + i * 140, 760, 112, s, 56, rot=[1, -1, 1][i], appear=1.4 + i * 0.5, seed=i + 11)
        f.band(CX, 1180, 860, 230, BLUE, t=t, appear=3.0, seed=6)
        f.text(CX, 1180, "Sources : PIRG, AP,\nCNIL (conseil général)", size=60, color=CREAM, maxw=820, t=t, appear=3.4, lead=1.1)
        f.label(CX, 1340, "TOUT EST AMÉRICAIN · PIRG 17/11 · AP 18/12/2026", 26, fill=INK, t=t, appear=3.8)

SCENES = [J0(), J1(), J2(), J3(), J4(), J5(), J6(), J7()]
