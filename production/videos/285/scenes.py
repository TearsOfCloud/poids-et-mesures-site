import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from pmx_285_286 import *
RUBRIC = 'bleu'
CX = 480
PHRASE = "réponds court, en français, sans jargon"

class P1(Scene):   # 5 bulles identiques, barrées ; « une seule fois » surligné
    block = 0; cues = [(0.0, 'S4'), (0.12, 'S4'), (0.24, 'S4'), (0.36, 'S4'), (0.48, 'S4'), (0.9, 'S3')]
    def draw(self, f, t, dur):
        f.text(CX, 230, "Tu l'écris à chaque fois ?", size=66, maxw=860, t=t, appear=-1, hl_delay=99)
        for i in range(5):
            S = f.cached(('b', i), lambda: bubble(780, 150, PHRASE, 52, tail='l' if i % 2 == 0 else 'r'))
            x = CX - 30 + (40 if i % 2 else -40)
            pop(f, S, x, 385 + i * 182, t, -1 + i * 0.1, rot=(-1.2 if i % 2 else 1.2), bob=2, off=8)
        for i in range(5):
            y = 385 + i * 182 - 6
            f.line([(x0, y + dy) for x0, dy in ((CX - 340, 10), (CX + 340, -14))], CORAL, 11, prog(t, 0.4 + i * 0.18, 0.22))
        f.card(CX, 1330, 880, 170, "*Une seule fois.*", size=96, rot=-1.5, t=t, appear=1.7, hl_delay=0.3)

class P2(Scene):   # ChatGPT : instructions personnalisées
    block = 1; cues = [(0.1, 'S1'), (1.5, 'S3')]
    def draw(self, f, t, dur):
        f.label(300, 215, "ChatGPT", size=56, t=t, appear=0.0)
        f.label(700, 215, "illustration", size=34, fill=YEL, color=INK, t=t, appear=0.1, rot=3)
        W_ = window(800, 800, "réglages")
        d = ImageDraw.Draw(W_)
        T = text_surface("instructions\n*personnalisées*", 62, 'black', INK, 720, 'center', hl_p=ease_out(prog(t, 0.7, 0.4)))
        W_.alpha_composite(T, (40, 100))
        for i, tx in enumerate(["qui tu es", "le ton que tu veux", "la forme des réponses"]):
            y = 330 + i * 150
            d.rounded_rectangle([50, y, 750, y + 110], 16, fill=CREAM, outline=INK, width=4)
            d.text((80, y + 55), tx, font=font('bold', 52), fill=INK, anchor='lm')
        pop(f, W_, CX, 700, t, 0.0, rot=-1.5, bob=3)
        f.circle(CX, 458, 360, 95, p=prog(t, 1.4, 0.6), color=CORAL, width=10)
        f.band(CX, 1245, 880, 130, BLUE, t=t, appear=2.2)
        f.text(CX, 1238, "valable pour tes nouvelles conversations", size=50, color=CREAM, maxw=840, t=t, appear=2.5, hl_delay=9)
        f.label(CX, 1360, "d'après OpenAI", size=40, t=t, appear=3.0, rot=-2)

def typed_tl(f, x, y, text, t, appear, cps=26, size=56, maxw=740):
    n = int(max(0, (t - appear) * cps))
    if n <= 0: return
    shown = text[:n] + ('|' if n < len(text) and int(t * 3) % 2 == 0 else '')
    S = text_surface(shown, size, 'bold', INK, maxw, 'left')
    f.put(S, x + S.width / 2, y + S.height / 2, 0, 1.0, 1.0, shadow=False)

def _person(f, t):
    S = Image.new('RGBA', (240, 240), (0, 0, 0, 0)); d = ImageDraw.Draw(S)
    d.ellipse([75, 10, 165, 100], fill=CORAL, outline=INK, width=5); d.pieslice([20, 120, 220, 330], 180, 360, fill=CORAL, outline=INK, width=5)
    pop(f, S, CX - 260, 1090, t, 2.0, bob=3)
    f.text(CX + 120, 1090, "toi : *débutant*", size=60, maxw=500, t=t, appear=2.3, hl_delay=9)

def _short(f, t):
    S = Image.new('RGBA', (780, 220), (0, 0, 0, 0)); d = ImageDraw.Draw(S)
    d.rectangle([0, 0, 779, 219], fill=WHITE, outline=INK, width=5)
    d.rectangle([40, 50, 740, 72], fill=(190, 188, 180)); d.rectangle([40, 100, 700, 122], fill=(190, 188, 180))
    d.rectangle([40, 150, 460, 172], fill=BLUE)
    pop(f, S, CX, 1060, t, 2.0, rot=-1, bob=2)
    f.text(CX, 1225, "courtes, claires, expliquées", size=56, maxw=800, t=t, appear=2.4, hl_delay=9)

def _stop(f, t):    # panneau stop tenu par une main
    S = octagon(280)
    pop(f, S, 690, 1060, t, 1.9, rot=6, bob=3)
    H = Image.new('RGBA', (160, 120), (0, 0, 0, 0)); h = ImageDraw.Draw(H)
    h.rectangle([55, 0, 105, 40], fill=KRAFT, outline=INK, width=4)
    h.rounded_rectangle([20, 30, 140, 118], 30, fill=KRAFT, outline=INK, width=4)
    pop(f, H, 670, 1235, t, 2.0, rot=6, shadow=False)
    f.text(260, 1060, "pose-moi\nune question", size=60, maxw=400, t=t, appear=2.3, hl_delay=9)

def tracker(f, t, cur):
    for i, nm in enumerate(["1 rôle", "2 ton", "3 garde-fou"]):
        on = (i + 1 == cur)
        S = note([250,250,380][i], 100, nm, 46, fill=BLUE if on else CREAM, fname='mono')
        if on:
            S = Image.new('RGBA', S.size, BLUE + (255,)); T = text_surface(nm, 46, 'mono', CREAM, S.width - 30, 'center', hl_p=0); S.alpha_composite(T, ((S.width - T.width) // 2, (100 - T.height) // 2))
        pop(f, S, [165, 425, 740][i], 1345, t, 0.6 + 0.1 * i, rot=[-2, 1, -1][i], off=6)

def example_plan(block, head, num, field_label, ex, rot_card, extra=None):
    class P(Scene):
        cues = [(0.1, 'S1')] + ([(1.9, 'S2')] if num == 3 else [])
        def draw(self, f, t, dur):
            f.card(CX, 330, 800, 200, head, size=84, rot=rot_card, t=t, appear=0.0, border=INK)
            f.label(CX - 250, 205, "exemple", size=44, fill=YEL, color=INK, t=t, appear=0.35, rot=-4)
            f.text(CX + 270, 205, f"{num}/3", size=56, fname='mono', t=t, appear=0.3, hl_delay=9)
            S = f.cached(('field', num), lambda: self._field())
            pop(f, S, CX, 700, t, 0.3, rot=0.6, bob=2)
            typed_tl(f, CX - 380, 545, ex, t, 0.9)
            tracker(f, t, num)
            if extra: extra(f, t)
        def _field(self):
            S = Image.new('RGBA', (840, 440), (0, 0, 0, 0)); d = ImageDraw.Draw(S)
            d.rounded_rectangle([0, 0, 839, 439], 22, fill=WHITE, outline=INK, width=5)
            d.text((30, 36), field_label, font=font('mono', 34), fill=GREY, anchor='lm')
            d.line([(24, 70), (816, 70)], fill=(200, 196, 184), width=3)
            return S
    P.block = block
    return P

P3 = example_plan(2, "1 · Qui tu es", 1, "rôle", "Je suis débutant en informatique.", -1.5, extra=_person)
P4 = example_plan(3, "2 · Le *ton*", 2, "ton", "Phrases courtes, sans jargon, et chaque mot technique est expliqué en une phrase.", 1.2, extra=_short)
P5 = example_plan(4, "3 · Le garde-fou", 3, "garde-fou", "Si ma demande n'est pas claire, pose-moi une question avant de répondre.", -1.0, extra=_stop)

class P6(Scene):   # Claude : portée des instructions
    block = 5; cues = [(0.1, 'S3'), (2.2, 'S1')]
    def draw(self, f, t, dur):
        f.label(300, 215, "Claude", size=56, t=t, appear=0.0)
        f.label(700, 215, "illustration", size=34, fill=YEL, color=INK, t=t, appear=0.1, rot=3)
        f.circle(CX, 740, 410, 410, p=ease_io(prog(t, 0.2, 1.2)), color=BLUE, width=14)
        f.card(CX, 440, 640, 170, "réglages : *toutes* tes conversations", size=52, rot=-1, t=t, appear=1.3, hl_delay=0.3)
        D = Image.new('RGBA', (460, 460), (0, 0, 0, 0)); d = ImageDraw.Draw(D)
        d.ellipse([4, 4, 455, 455], fill=CORAL, outline=INK, width=6)
        T = text_surface("un projet :\nseulement\ndans ce projet", 54, 'black', CREAM, 400, 'center', hl_p=0)
        D.alpha_composite(T, ((460 - T.width) // 2, (460 - T.height) // 2))
        pop(f, D, CX, 880, t, 2.2, rot=0, bob=3)

class P7(Scene):   # deux colonnes
    block = 6; cues = [(0.4, 'S3'), (1.3, 'S3')]
    def draw(self, f, t, dur):
        f.stamp(CX, 215, "RÈGLE D'OPENAI", color=CORAL, t=t, appear=0.0, rot=-3, size=60)
        f.card(270, 700, 410, 600, "réglages\n\npréférences *stables*", size=56, rot=-1.5, t=t, appear=0.5, hl_delay=0.5, border=INK)
        f.card(700, 700, 410, 600, "message\n\nla *tâche* du moment", size=56, fill=NOTE, rot=1.5, t=t, appear=1.4, hl_delay=9, border=INK)
        f.label(270, 1130, "stable", size=50, t=t, appear=1.1, rot=-2)
        f.label(700, 1130, "du moment", size=50, t=t, appear=2.0, rot=2)

class P8(Scene):   # relire dans un mois
    block = 7; cues = [(0.2, 'S3'), (2.6, 'S2')]
    def draw(self, f, t, dur):
        f.card(CX, 330, 760, 200, "projet du jour\ndans les réglages", size=60, fill=NOTE, rot=-1.5, t=t, appear=0.0, hl_delay=9)
        a = prog(t, 0.7, 0.4)
        f.line([(CX - 360, 300), (CX + 340, 360)], CORAL, 13, a); f.line([(CX - 360, 380), (CX + 340, 290)], CORAL, 13, prog(t, 0.95, 0.3))
        C = f.cached('cal', lambda: calendar(760, 560, 5, head="calendrier"))
        pop(f, C, CX, 830, t, 1.3, rot=0.8, bob=2)
        cx0, cy0 = CX - 380 + 760 / 7 * 5.5, 830 - 280 + 90 + 112 * 3.5
        f.circle(CX - 380 + 760 / 7 * 5.5, 830 - 280 + 90 + (470 / 5) * 3.5, 62, 52, p=prog(t, 2.3, 0.6), color=INK, width=9)
        f.label(CX + 120, 1190, "dans 1 mois", size=44, fill=INK, t=t, appear=3.0, rot=-3)
        f.card(CX, 1320, 860, 130, "*Relis* tes trois lignes", size=64, t=t, appear=3.4, hl_delay=0.3)

class P9(Scene):   # carte Le geste
    block = 8; cues = [(0.1, 'S2')]
    def draw(self, f, t, dur):
        f.label(CX, 175, "LE GESTE", size=48, fill=CORAL, t=t, appear=0.0, rot=-2)
        f.card(CX, 700, 840, 900, "", t=t, appear=0.2, border=INK, rot=-0.8)
        f.text(CX, 380, "Le geste", size=110, maxw=780, t=t, appear=0.45, hl_delay=9, rot=-0.8)
        for i, (n, s) in enumerate([("1", "Ouvre les réglages"), ("2", "Copie les 3 lignes"), ("3", "*Adapte*-les")]):
            f.text(CX, 570 + i * 190, f"{n} · {s}", size=64, maxw=780, t=t, appear=0.9 + 0.35 * i, hl_delay=0.3, rot=-0.8)
        f.label(CX, 1230, "Source : OpenAI, Anthropic · déc. 2026", size=34, fill=INK, color=YEL, t=t, appear=2.0, rot=1)

SCENES = [P1(), P2(), P3(), P4(), P5(), P6(), P7(), P8(), P9()]
