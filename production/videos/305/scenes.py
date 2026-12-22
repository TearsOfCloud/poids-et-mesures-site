"""305 · GPT-6.2 Cyber (OpenAI, 21/12/2026) : pourquoi tu n'y auras sans doute pas accès. Un plan par paragraphe de paras.json."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from _kit_305_306 import *

RUBRIC = 'corail'
CX = 480

class A0(Scene):   # accroche : cadenas
    block = 0; cues = [(0.05, 'S2'), (1.4, 'S5')]
    def draw(self, f, t, dur):
        T = t + 0.3
        f.label(CX, 170, "ANNONCE D'OPENAI · 21/12/2026", 32, fill=INK, t=T, appear=0.0, rot=-1)
        piece(f, T, CX, 380, 860, 300, "Tu n'y auras\n*pas accès*", 112, rot=-1.5, seed=2, appear=0.0)
        lk = f.cached('lock', lambda: padlock(330, 0.0, CORAL))
        f.put(lk, CX + wob(t, 6, 1.1) * 0, 900 + 6 * math.sin(t * 1.8), wob(t, 3, 1.4), 1.0 * (0.9 + 0.1 * ease_out(prog(T, 0.3, 0.3))), shadow=True, off=12)
        f.text(CX, 1250, "GPT-6.2 Cyber", size=84, maxw=860, t=T, appear=0.3)
        f.label(CX, 1345, "ILLUSTRATION · PAS UNE CAPTURE", 28, fill=GREY, t=T, appear=0.6)

class A1(Scene):   # faille -> correctif -> vérification
    block = 1; cues = [(0.4, 'S1'), (3.0, 'S1'), (5.6, 'S1')]
    def draw(self, f, t, dur):
        f.text(CX, 230, "Trois étapes,\nselon *OpenAI*", size=84, maxw=860, t=t, appear=0.0)
        rows = [("faille", CORAL, CREAM, "un défaut qu'un pirate peut exploiter"), ("correctif", CREAM, INK, "le bug est corrigé"), ("test", CREAM, INK, "on vérifie que ça tient")]
        for i, (w, fl, co, ex) in enumerate(rows):
            y = 520 + i * 280; ap = 0.5 + i * 2.6
            piece(f, t, 270, y, 420, 170, w, 78, fill=fl, color=co, rot=[-2, 1.5, -1][i], appear=ap, seed=i + 3)
            f.text(740, y, ex, size=56, fname='med', maxw=360, align='left', t=t, appear=ap + 0.5, lead=1.08)
            if i < 2: arrow2(f, (270, y + 95), (270, y + 190), ease_out(prog(t, ap + 1.0, 0.25)), INK, 9, 28)
        f.label(CX, 1370, "SCHÉMA SIMPLIFIÉ · SELON OPENAI", 28, fill=INK, t=t, appear=1.0)

class A2(Scene):   # accès réservé
    block = 2; cues = [(0.4, 'S3'), (1.6, 'S1'), (3.2, 'S1')]
    def draw(self, f, t, dur):
        f.text(CX, 240, "Accès : *clients choisis*", size=76, maxw=860, t=t, appear=0.0)
        piece(f, t, CX, 480, 800, 170, "Daybreak Red", 88, fill=CORAL, color=CREAM, rot=-1.5, appear=0.4, seed=4)
        arrow2(f, (CX, 580), (CX, 650), ease_out(prog(t, 1.0, 0.2)), INK, 9, 26)
        piece(f, t, CX, 760, 780, 130, "ce qu'elles *testent*", 62, rot=1, appear=1.4, seed=5)
        piece(f, t, CX, 930, 780, 130, "qui les *autorise*", 62, rot=-1, appear=3.0, seed=6)
        f.label(CX, 1040, "SELON LA PAGE DU PROGRAMME", 28, fill=INK, t=t, appear=3.2)
        ip = f.cached('p', lambda: icon_person(130)); f.put(ip, 230, 1190, 0, 1.0, rise(t, 4.6), False)
        piece(f, t, 640, 1190, 560, 130, "toi : hors liste", 62, rot=-1.5, appear=4.6, seed=7)
        cross_mark(f, 230, 1190, 120, ease_out(prog(t, 5.0, 0.3)), CORAL, 16)

class A3(Scene):   # notre lecture + barrière
    block = 3; cues = [(0.4, 'S3'), (3.4, 'S2')]
    def draw(self, f, t, dur):
        f.label(300, 190, "NOTRE LECTURE", 36, fill=INK, t=t, appear=0.0, rot=-2)
        piece(f, t, CX, 420, 760, 170, "trouver des failles", 66, rot=-1, appear=0.2, seed=8)
        arrow2(f, (CX, 520), (CX, 860), ease_out(prog(t, 0.9, 0.5)), INK, 12, 36)
        piece(f, t, CX, 990, 760, 170, "…peut aussi *attaquer*", 62, rot=1, appear=1.4, seed=9)
        by = 690 - 150 * (1 - ease_out(prog(t, 3.2, 0.25)))
        if t > 3.0:
            bar = f.cached('bar', lambda: stripe_barrier(660, 96)); f.put(bar, CX, by, -2, 1.0, rise(t, 3.0, 0.1), True, 10)
        f.text(CX, 1230, "OpenAI dit bloquer\nles actions *à haut risque*", size=62, maxw=860, t=t, appear=3.6)
        f.label(CX, 1370, "MÊME POUR LES CLIENTS APPROUVÉS · SELON OPENAI", 28, fill=INK, t=t, appear=4.4)

class A4(Scene):   # chiffres : OpenAI seule
    block = 4; cues = [(0.3, 'S4'), (1.8, 'S1')]
    def draw(self, f, t, dur):
        piece(f, t, CX, 330, 760, 230, "OpenAI dit", 112, rot=-2, appear=0.0, seed=10)
        dashed_x = ImageDraw.Draw(f.im, 'RGBA')
        if prog(t, 0.4, 0.1) > 0:
            hard_rect(f, 130, 560, 830, 1000, fill=WHITE)
            for k in range(3):
                y = 650 + k * 120; dashed_x.rectangle([190, y, 190 + [480, 380, 560][k] * ease_out(prog(t, 0.6 + 0.2 * k, 0.4)), y + 40], fill=(205, 203, 196))
        f.text(CX, 1140, "performances : *non vérifiées*", size=62, maxw=860, t=t, appear=1.0)
        f.stamp(CX + 20, 780, "NON VÉRIFIÉ", CORAL, t=t, appear=1.8, rot=-8, size=84)
        f.label(CX, 1290, "AUCUN CHIFFRE REPRIS", 30, fill=INK, t=t, appear=2.4)

class A5(Scene):   # pour toi : mise à jour
    block = 5; cues = [(0.3, 'S3'), (3.5, 'S1'), (5.5, 'S3')]
    def draw(self, f, t, dur):
        f.label(280, 190, "NOTRE DÉDUCTION", 36, fill=INK, t=t, appear=0.0, rot=-2)
        piece(f, t, CX, 380, 560, 150, "correctif", 78, fill=CORAL, color=CREAM, rot=-1.5, appear=0.3, seed=11)
        ph = f.cached('ph', lambda: phone_copy(250, 460)); lp = f.cached('lp', lambda: laptop(330, 210))
        f.put(ph, 250, 880, -3, 1.0, rise(t, 1.0, 0.15), True, 12); f.put(lp, 680, 870, 2, 1.0, rise(t, 3.4, 0.15), True, 12)
        arrow2(f, (360, 470), (270, 640), ease_out(prog(t, 1.0, 0.35)), INK, 10, 30)
        arrow2(f, (600, 470), (680, 720), ease_out(prog(t, 3.4, 0.35)), INK, 10, 30)
        f.label(CX, 560, "MISE À JOUR", 36, fill=INK, t=t, appear=1.6)
        f.text(CX, 1230, "OpenAI ne le *promet* pas", size=66, maxw=860, t=t, appear=6.0)

class A6(Scene):   # application : 2 gestes
    block = 6; cues = [(0.3, 'S5'), (0.9, 'S3'), (5.0, 'S3')]
    def draw(self, f, t, dur):
        f.label(300, 190, "CONSEIL DE LA RÉDACTION", 34, fill=INK, t=t, appear=0.0, rot=-1.5)
        piece(f, t, CX, 370, 860, 200, "1. Mises à jour *auto*", 74, rot=-1, appear=0.2, seed=12)
        tg = f.cached('tg', lambda: toggle(180, 92, True, GREEN)); f.put(tg, 330, 560, 0, 1.0, rise(t, 1.4), True, 8)
        f.label(650, 560, "ACTIVÉ · EXEMPLE", 30, fill=INK, t=t, appear=1.6)
        piece(f, t, CX, 800, 860, 200, "2. *Double* authentification", 66, fill=CORAL, color=CREAM, rot=1, appear=4.4, seed=13)
        piece(f, t, 260, 1090, 380, 170, "mot de\npasse", 58, rot=-2, appear=5.2, seed=14)
        f.text(500, 1090, "+", size=96, maxw=100, t=t, appear=5.6)
        piece(f, t, 720, 1090, 380, 170, "code\nreçu", 58, rot=2, appear=6.0, seed=15)
        f.label(CX, 1260, "ILLUSTRATION · UN SECOND CODE EN PLUS", 28, fill=INK, t=t, appear=6.2)

class A7(Scene):   # fin : application + source
    block = 7; cues = [(0.2, 'S2')]; push = 0.02
    def draw(self, f, t, dur):
        piece(f, t, CX, 330, 860, 380, "Ce soir\n- mises à jour auto\n- double authentification", 60, fill=CORAL, color=CREAM, rot=-1, appear=0.0, seed=16, align='left')
        piece(f, t, CX, 720, 760, 130, "Prix : non annoncé", 60, rot=1, appear=0.8, seed=17)
        piece(f, t, CX, 890, 760, 130, "France : non précisée", 60, rot=-1, appear=1.6, seed=18)
        f.band(CX, 1160, 860, 200, BLUE, t=t, appear=2.2, seed=5)
        f.text(CX, 1160, "Source : OpenAI\n21/12/2026", size=64, color=CREAM, maxw=800, t=t, appear=2.7, lead=1.1)
        f.label(CX, 1330, "PAGE : INTRODUCING GPT-6.2 CYBER", 28, fill=INK, t=t, appear=3.0)

SCENES = [A0(), A1(), A2(), A3(), A4(), A5(), A6(), A7()]
