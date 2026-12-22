"""301 · Ton agent IA prend des décisions sans toujours te le dire (étude OpenAI, 18/12/2026). Chiffres = ceux du script vérifié."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from pmx_301_302 import *

RUBRIC = 'bleu'

# 0 : accroche, flux tâche -> agent -> rendu + choix
class A0(Scene):
    block = 0; cues = [(0.05, 'S2'), (2.5, 'S1'), (3.0, 'S1')]
    def draw(self, f, t, dur):
        t = t + 0.2
        f.band(CX, 215, 860, 110, BLUE, t=t, appear=0.0, seed=4)
        tx(f, CX, 215, "ÉTUDE OPENAI · 18/12/2026", 42, 'mono', CREAM, 800, 'center', t=t, appear=0.1, anchor='c')
        f.card(CX, 570, 860, 520, "Ton agent IA\n*décide*\nsans toujours\nte le dire", size=92, rot=-1.5, appear=0.0, t=t, torn=True, seed=3, fill=CREAM)
        for i, (x, w_) in enumerate([(165, 290), (480, 290), (795, 290)]):
            f.card(x, 1000, w_, 130, ["Tâche", "Agent", "Rendu"][i], size=60, rot=[-2, 1, -1][i], appear=0.9 + 0.35 * i, t=t, fill=[CREAM, YEL_PALE, CREAM][i], seed=i + 5)
        for i, (a, b) in enumerate([((480, 1075), (170, 1185)), ((480, 1075), (480, 1185)), ((480, 1075), (790, 1185))]):
            arrow(f, a, b, ease_out(prog(t, 2.2 + 0.25 * i, 0.3)), INK, 8, 26)
        for i, x in enumerate((170, 480, 790)):
            f.card(x, 1250, 270, 110, "choix", size=60, rot=[-2, 1.5, -1][i], appear=2.5 + 0.25 * i, t=t, fill=CREAM, seed=i + 9)
        f.label(CX, 1365, 'DÉCISIONS PAS TOUJOURS SIGNALÉES', size=34, fill=CORAL, color=CREAM, t=t, appear=3.4, rot=-1)

# 1 : définition + escalier (agent = tâche en plusieurs étapes)
class A1(Scene):
    block = 1; cues = [(0.4, 'S3'), (3.0, 'S3'), (4.0, 'S3'), (5.0, 'S3')]
    def draw(self, f, t, dur):
        mono_tag(f, t, 210, 180, 'DÉFINITION', appear=0.0)
        tx(f, CX, 310, "Un *agent* IA", 100, 'black', INK, 860, 'center', t=t, appear=0.1, anchor='c')
        f.card(CX, 560, 860, 270, "Un programme qui mène seul une tâche en plusieurs étapes", size=58, fname='bold', rot=1, appear=0.5, t=t, fill=CREAM, seed=2)
        f.band(CX, 800, 860, 110, BLUE, t=t, appear=1.2, seed=6)
        tx(f, CX, 800, "Ici : Codex, agent de code d'OpenAI", 44, 'black', CREAM, 820, 'center', t=t, appear=1.5, anchor='c')
        d = ImageDraw.Draw(f.im, 'RGBA')
        for i in range(4):
            ap = 1.8 + 0.4 * i
            if prog(t, ap, 0.1) <= 0: continue
            top = 1290 - 85 * i * ease_out(prog(t, ap, 0.3)) ; x0 = 100 + 200 * i
            d.rectangle([x0 + 9, top + 9, x0 + 200 + 9, 1395 + 9], fill=INK + (150,))
            d.rectangle([x0, top, x0 + 200, 1395], fill=[CREAM, GREEN_PALE, YEL_PALE, BLUE_PALE][i], outline=INK, width=5)
            d.text((x0 + 100, top + 45), f"ÉTAPE {i + 1}", font=font('mono', 32), fill=INK, anchor='mm')
        k = ease_io(prog(t, 2.4, 3.6)); seg = min(2, int(k * 3)); fr = k * 3 - seg
        pos = [(200 + 200 * i, 1290 - 85 * i - 52) for i in range(4)]
        a, b = pos[seg], pos[min(3, seg + 1)]
        px, py = a[0] + (b[0] - a[0]) * fr, a[1] + (b[1] - a[1]) * fr - 30 * math.sin(math.pi * fr)
        if prog(t, 2.0, 0.1) > 0:
            d.ellipse([px - 34 + 8, py - 34 + 8, px + 34 + 8, py + 34 + 8], fill=INK + (150,))
            d.ellipse([px - 34, py - 34, px + 34, py + 34], fill=CORAL, outline=INK, width=5)
        f.label(330, 985, "À CHAQUE ÉTAPE, IL CHOISIT", size=34, fill=INK, t=t, appear=3.2, rot=-1)

# 2 : deux barres à l'échelle x16 / x8
class A2(Scene):
    block = 2; cues = [(0.6, 'S1'), (1.2, 'S1')]
    def draw(self, f, t, dur):
        mono_tag(f, t, 330, 170, 'AVRIL → NOVEMBRE · MESURES OPENAI', appear=0.0, size=30)
        base = 1290; hmax = 800
        d = ImageDraw.Draw(f.im, 'RGBA')
        d.line([(90, base), (930, base)], fill=INK, width=7)
        for (x0, v, col, lab, ap) in [(150, 16, CORAL, "décisions", 0.4), (560, 8, BLUE, "trafic", 1.2)]:
            h = hmax * v / 16 * ease_out(prog(t, ap, 0.9))
            if h < 2: continue
            d.rectangle([x0 + 12, base - h + 12, x0 + 290 + 12, base + 12], fill=INK + (150,))
            d.rectangle([x0, base - h, x0 + 290, base], fill=col, outline=INK, width=5)
            d.line([(x0, base - hmax * v / 16 / v), (x0 + 290, base - hmax * v / 16 / v)], fill=INK, width=6)
            tx(f, x0 + 145, base + 62, lab, 60, 'black', INK, 400, 'center', t=t, appear=ap + 0.3, anchor='c')
        tx(f, 295, 370, "*×16*", 150, 'black', INK, 400, 'center', t=t, appear=1.3, anchor='c', hl_delay=0.3)
        tx(f, 705, 590, "×8", 150, 'black', INK, 400, 'center', t=t, appear=2.0, anchor='c')
        f.label(CX + 130, 1175, "AVRIL = 1", size=30, fill=INK, t=t, appear=2.6, rot=0)
        f.label(CX, 245, "hors tâches lancées en masse", size=28, fill=GREY, color=CREAM, t=t, appear=3.0, rot=0)

# 3 : pastilles + grille 43 %
class A3(Scene):
    block = 3; cues = [(0.4, 'S4'), (1.2, 'S4'), (3.0, 'S3')]
    def draw(self, f, t, dur):
        f.card(230, 280, 340, 190, "94", size=120, rot=-2, appear=0.1, t=t, fill=CREAM, seed=3)
        f.label(230, 405, "CHERCHEURS OPENAI", size=28, fill=INK, t=t, appear=0.3, rot=-1)
        f.card(700, 280, 340, 190, "540", size=120, rot=2, appear=1.4, t=t, fill=CREAM, seed=4)
        f.label(700, 405, "QUESTIONS", size=28, fill=INK, t=t, appear=1.6, rot=1)
        d = ImageDraw.Draw(f.im, 'RGBA'); x0, y0 = 90, 540
        fill_n = int(43 * ease_io(prog(t, 3.0, 2.2)))
        d.rectangle([x0 - 10 + 10, y0 - 10 + 10, x0 + 500 + 10 + 10, y0 + 500 + 10 + 10], fill=INK + (150,))
        d.rectangle([x0 - 10, y0 - 10, x0 + 500 + 10, y0 + 500 + 10], fill=CREAM, outline=INK, width=5)
        for i in range(100):
            r, c = divmod(i, 10)
            on = i < fill_n and prog(t, 3.0, 0.1) > 0
            d.rectangle([x0 + c * 50 + 3, y0 + r * 50 + 3, x0 + c * 50 + 45, y0 + r * 50 + 45], fill=(CORAL if on else (226, 220, 204)) + (255,))
        tx(f, 805, 700, "*43 %*", 124, 'black', INK, 360, 'center', t=t, appear=3.4, anchor='c', hl_delay=0.3)
        tx(f, 790, 900, "disaient ne\npas savoir", 56, 'bold', INK, 360, 'center', t=t, appear=3.9, anchor='c')
        f.label(CX, 1180, "DÉCLARÉ PAR LES CHERCHEURS EUX-MÊMES", size=30, fill=INK, t=t, appear=4.6, rot=0)
        f.label(CX, 1260, "SUR 540 QUESTIONS · 100 CASES = 100 %", size=26, fill=GREY, color=CREAM, t=t, appear=5.0, rot=0)

# 4 : compte rendu, moins de la moitié signalé
class A4(Scene):
    block = 4; cues = [(0.5, 'S3'), (3.0, 'S5')]
    def draw(self, f, t, dur):
        mono_tag(f, t, 330, 175, 'RÉPONSE FINALE DE CODEX', appear=0.0)
        tx(f, CX, 285, "Moins de la *moitié*", 92, 'black', INK, 860, 'center', t=t, appear=0.1, anchor='c')
        sheet = f.cached('sheet4', lambda: paper_piece(780, 760, WHITE, False, 1, INK))
        f.put(sheet, CX - 10, 850, -1, 1.0, rise(t, 0.2, 0.15), True, 12)
        d = ImageDraw.Draw(f.im, 'RGBA')
        for i in range(10):
            ap = 0.7 + 0.28 * i
            if prog(t, ap, 0.1) <= 0: continue
            y = 520 + i * 70; flag = i < 4
            if flag:
                d.rectangle([150, y, 190, y + 40], outline=INK, width=4); tick(f, 170, y + 22, 34, 1.0, GREEN_DK, 8)
                d.rounded_rectangle([215, y + 6, 215 + 440 - 30 * (i % 3), y + 34], 8, fill=INK + (255,))
            else:
                d.rectangle([150, y, 190, y + 40], outline=(190, 186, 176), width=4)
                d.rounded_rectangle([215, y + 6, 215 + 440 - 30 * (i % 3), y + 34], 8, fill=(205, 200, 188, 255))
        f.label(790, 560, "SIGNALÉ", size=32, fill=INK, t=t, appear=1.8, rot=2)
        f.stamp(700, 1000, "PAS SIGNALÉ", CORAL, t=t, appear=3.6, rot=-7, size=64)
        f.label(CX, 1300, "ILLUSTRATION · PROPORTION APPROXIMATIVE", size=28, fill=INK, t=t, appear=0.9, rot=0)

# 5 : le geste, consigne à copier
class A5(Scene):
    block = 5; cues = [(0.3, 'S5'), (3.0, 'S4'), (11.0, 'S2')]
    def draw(self, f, t, dur):
        f.label(260, 190, "LE GESTE", size=48, fill=CORAL, color=CREAM, t=t, appear=0.0, rot=-3)
        tx(f, CX, 330, "À coller en *fin* de consigne", 76, 'black', INK, 860, 'center', t=t, appear=0.3, anchor='c')
        box = f.cached('box5', lambda: paper_piece(860, 420, WHITE, False, 1, INK))
        f.put(box, CX, 790, 0, 1.0, rise(t, 0.6, 0.15), True, 12)
        f.label(250, 600, "CONSIGNE À COPIER", size=30, fill=INK, t=t, appear=0.9, rot=-1)
        typed_hl(f, CX, 800, "Termine par la liste des décisions que tu as prises et des *hypothèses* que tu as faites.", 52, t, 3.3, 11, 780)
        f.card(CX, 1195, 860, 250, "Hypothèse = ce qu'il suppose sans te demander", size=62, rot=-1, appear=10.8, t=t, fill=YEL_PALE, seed=7)
        f.label(CX + 230, 1050, "DÉFINITION", size=28, fill=INK, t=t, appear=11.0, rot=2)

def table(f, t, ap, cx, y0, w=800, highlight_rows=()):
    if prog(t, ap, 0.1) <= 0: return
    hard_rect(f, cx - w / 2, y0, cx + w / 2, y0 + 340, WHITE, INK, 5, 10)
    d = ImageDraw.Draw(f.im, 'RGBA')
    d.rectangle([cx - w / 2 + 3, y0 + 3, cx + w / 2 - 3, y0 + 63], fill=BLUE_PALE + (255,))
    d.text((cx - w / 2 + 28, y0 + 33), "BUDGET DU MOIS (exemple)", font=font('mono', 30), fill=INK, anchor='lm')
    for i, lab in enumerate(["Loyer", "Courses", "Transport", "Loisirs"]):
        y = y0 + 63 + i * 68 + 34
        d.text((cx - w / 2 + 28, y), lab, font=font('monor', 38), fill=INK, anchor='lm')
        d.rounded_rectangle([cx + 40, y - 14, cx + w / 2 - 40 - 30 * i, y + 14], 8, fill=(190, 186, 176, 255))

# 6 : avant / après
class A6(Scene):
    block = 6; cues = [(5.4, 'S2'), (6.5, 'S5')]
    def draw(self, f, t, dur):
        mono_tag(f, t, 160, 180, 'AVANT', appear=0.0, size=36)
        mono_tag(f, t, 690, 180, 'EXEMPLE INVENTÉ · ILLUSTRATION', appear=0.2, size=24, fill=GREY)
        table(f, t, 0.3, CX, 230)
        f.text(CX, 640, "un beau tableau muet", size=56, fname='med', maxw=820, t=t, appear=2.8)
        mono_tag(f, t, 160, 700, 'APRÈS', appear=5.2, size=36)
        table(f, t, 5.2, CX, 745)
        f.card(CX, 1270, 820, 240, "J'ai *supposé* ton loyer, et ignoré tes dépenses en espèces", size=56, fname='bold', rot=-1, appear=6.4, t=t, fill=YEL_PALE, seed=8, hl_delay=0.5)
        f.label(250, 1140, "NOTES DE L'AGENT", size=30, fill=CORAL, color=CREAM, t=t, appear=6.6, rot=-2)

# 7 : clôture, le geste + source
class A7(Scene):
    block = 7; cues = [(0.1, 'S2'), (4.0, 'S1')]; push = 0.02
    def draw(self, f, t, dur):
        f.card(CX, 520, 860, 640, '', appear=0.0, t=t + 0.1, fill=YEL_PALE, seed=9, rot=-1, torn=True)
        f.label(CX - 230, 250, 'LE GESTE', size=48, fill=CORAL, color=CREAM, t=t + 0.1, appear=0.1, rot=-3)
        tx(f, CX, 470, "Termine par la liste des\n*décisions* et des hypothèses", 64, 'black', INK, 780, 'center', t=t, appear=0.5, anchor='c', hl_delay=0.3)
        tx(f, CX, 700, "Relis la liste\navant de t'y fier", 64, 'black', INK, 780, 'center', t=t, appear=2.4, anchor='c')
        f.band(CX, 1060, 860, 150, BLUE, t=t, appear=3.2, seed=4)
        tx(f, CX, 1060, "Mesures d'OpenAI sur ses équipes,\nle conseil est le nôtre", 46, 'black', CREAM, 820, 'center', t=t, appear=3.5, anchor='c', lead=1.15)
        f.label(CX, 1260, "Source : OpenAI, 18/12/2026", size=40, fill=INK, t=t, appear=4.2, rot=0)

SCENES = [A0(), A1(), A2(), A3(), A4(), A5(), A6(), A7()]
