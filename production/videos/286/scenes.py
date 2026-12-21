import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from pmx_285_286 import *
RUBRIC = 'bleu'
CX = 480

def typed_tl(f, x, y, text, t, appear, cps=24, size=56, maxw=740, fname='bold'):
    n = int(max(0, (t - appear) * cps))
    if n <= 0: return
    shown = text[:n] + ('|' if n < len(text) and int(t * 3) % 2 == 0 else '')
    S = text_surface(shown, size, fname, INK, maxw, 'left')
    f.put(S, x + S.width / 2, y + S.height / 2, 0, 1.0, 1.0, shadow=False)

class P1(Scene):   # colis vide + lettre qui s'écrit
    block = 0; cues = [(0.0, 'S1'), (0.3, 'S2')]
    def draw(self, f, t, dur):
        f.card(CX, 260, 860, 190, "Colis *jamais* arrivé.", size=70, rot=-1.5, t=t, appear=-1, hl_delay=0.5, border=INK)
        B = f.cached('box', box_surface)
        shake = 6 * math.sin(t * 40) * clamp(1 - t / 0.25) if t < 0.25 else 0
        pop(f, B, 330 + shake, 800, t, -1, rot=-3, bob=3)
        L = letter(400, 560, 5, p=ease_out(prog(t, 0.2, 3.0)))
        pop(f, L, 745, 790, t, -1, rot=4, bob=2)
        f.label(745, 1100, "lettre · exemple", size=36, fill=YEL, color=INK, t=t, appear=-1, rot=3)
        f.stamp(300, 1010, "VIDE", t=t, appear=0.8, rot=-9, size=80)
        f.text(CX, 1290, "Et maintenant ?", size=72, maxw=800, t=t, appear=1.8, hl_delay=9)

class P2(Scene):   # 4 pastilles dans l'ordre + bulle
    block = 1; cues = [(0.5, 'S1'), (0.8, 'S1'), (1.1, 'S1'), (1.4, 'S1'), (1.9, 'S4')]
    def draw(self, f, t, dur):
        f.card(CX, 260, 860, 200, "Un assistant IA = un programme *à qui tu écris*", size=62, rot=1, t=t, appear=0.0, border=INK)
        for i, nm in enumerate(["ChatGPT", "Claude", "Gemini", "Le Chat"]):
            x = 270 if i % 2 == 0 else 690; y = 560 + (i // 2) * 130
            f.label(x, y, nm, size=58, t=t, appear=0.5 + 0.13 * i, rot=[-2, 2, 1.5, -1.5][i])
        f.label(CX, 800, "exemples d'assistants", size=36, fill=YEL, color=INK, t=t, appear=1.3)
        f.line([(CX, 850), (CX, 950)], INK, 8, prog(t, 1.6, 0.3))
        S = f.cached('b', lambda: bubble(760, 220, "écris ou parle…", 64, fill=CORAL, color=CREAM))
        pop(f, S, CX, 1120, t, 1.9, rot=-1, bob=3)

class P3(Scene):   # bulle barrée + ticket 3 faits
    block = 2; cues = [(0.3, 'S3'), (2.3, 'S2')]
    def draw(self, f, t, dur):
        S = f.cached('b', lambda: bubble(800, 200, "écris une lettre de réclamation", 56))
        pop(f, S, CX, 380, t, 0.0, rot=-1.5, bob=2)
        f.line([(CX - 380, 400), (CX + 380, 350)], CORAL, 14, prog(t, 0.8, 0.45))
        f.text(CX, 640, "→ lettre *vague*", size=66, maxw=700, t=t, appear=1.4, hl_delay=0.3)
        T = f.cached('t', lambda: self._ticket())
        pop(f, T, CX, 1040, t, 2.3, rot=2, bob=2)
    def _ticket(self):
        S = Image.new('RGBA', (760, 360), (0, 0, 0, 0)); d = ImageDraw.Draw(S)
        d.rectangle([0, 0, 759, 359], fill=CREAM, outline=INK, width=5)
        for x in (0, 759):
            for y in range(20, 360, 40): d.ellipse([x - 12, y, x + 12, y + 24], fill=PAPER)
        d.text((380, 70), "3 faits", font=font('black', 100), fill=INK, anchor='mm')
        for i in range(3):
            cx = 190 + i * 190; d.ellipse([cx - 50, 190, cx + 50, 290], fill=BLUE); d.text((cx, 240), str(i + 1), font=font('black', 64), fill=CREAM, anchor='mm')
        return S

def note_plan(block, head, ex, num, extra, cues):
    class P(Scene):
        def draw(self, f, t, dur):
            f.card(CX, 300, 820, 200, head, size=78, fill=NOTE, rot=-1.5, t=t, appear=0.0, hl_delay=9)
            f.label(CX - 250, 175, "exemple", size=44, fill=YEL, color=INK, t=t, appear=0.4, rot=-4)
            f.text(CX + 280, 175, f"{num}/3", size=56, fname='mono', t=t, appear=0.3, hl_delay=9)
            F = f.cached('field', lambda: self._field())
            pop(f, F, CX, 640, t, 0.3, rot=0.6, bob=2)
            typed_tl(f, CX - 380, 510, ex, t, 0.9)
            extra(f, t)
        def _field(self):
            S = Image.new('RGBA', (840, 380), (0, 0, 0, 0)); d = ImageDraw.Draw(S)
            d.rounded_rectangle([0, 0, 839, 379], 22, fill=WHITE, outline=INK, width=5)
            d.text((30, 36), "exemple", font=font('mono', 32), fill=GREY, anchor='lm')
            d.line([(24, 70), (816, 70)], fill=(200, 196, 184), width=3)
            return S
    P.block = block; P.cues = cues
    return P

def _x4(f, t):
    L = f.cached('lamp', lambda: lamp(260, CORAL))
    pop(f, L, 250, 1090, t, 2.0, bob=3)
    C = f.cached('cal', lambda: calendar(420, 300, 5, head="le mois"))
    pop(f, C, 680, 1090, t, 2.3, rot=2)
    f.circle(680 - 210 + 420 / 7 * 2.5, 1090 - 150 + 90 + 42 * 1.5 + 6, 36, 28, p=prog(t, 3.0, 0.5), color=INK, width=8)
    f.text(CX, 1290, "le *10*", size=76, maxw=500, t=t, appear=3.4, hl_delay=0.2)

def _x5(f, t):
    pts = [200, 400, 600, 800]
    f.line([(pts[0], 1060), (pts[3], 1060)], GREY, 12)
    f.line([(pts[0], 1060), (pts[1], 1060)], BLUE, 12, prog(t, 1.8, 0.5))
    for i, x in enumerate(pts):
        d = ImageDraw.Draw(f.im); on = i < 2 and prog(t, 1.8 + 0.4 * i, 0.2) > 0
        d.ellipse([x - 24, 1036, x + 24, 1084], fill=BLUE if on else CREAM, outline=INK, width=6)
    f.label(CX, 1180, "suivi du colis", size=40, t=t, appear=1.8, rot=-1)
    f.stamp(CX + 110, 1000 - 20, "BLOQUÉ", t=t, appear=3.0, rot=-6, size=72)
    f.text(CX, 1320, "depuis *une semaine*", size=64, maxw=800, t=t, appear=3.6, hl_delay=0.3)

def _x6(f, t):
    S = Image.new('RGBA', (780, 300), (0, 0, 0, 0)); d = ImageDraw.Draw(S)
    d.rectangle([0, 0, 779, 299], fill=WHITE, outline=INK, width=5)
    for i, tx in enumerate(["remboursement", "nouvel envoi"]):
        checkbox_ = (40, 40 + i * 130)
        d.rectangle([40, 45 + i * 130, 120, 125 + i * 130], fill=WHITE, outline=INK, width=6)
        d.text((160, 85 + i * 130), tx, font=font('black', 62), fill=INK, anchor='lm')
    pop(f, S, CX, 1010, t, 1.6, rot=-1, bob=2)
    f.circle(CX + 330, 1010, 52, 52, p=prog(t, 2.0, 0.3), color=CORAL, width=1) if False else None
    f.label(CX + 330, 1010, "ou", size=48, fill=CORAL, t=t, appear=2.0, rot=-4)
    T = prog(t, 3.0, 0.4)
    f.card(CX, 1330 - 40 * (1 - ease_out(T)) if T > 0 else 1330, 820, 130, "ton : poli mais *ferme*", size=64, t=t, appear=3.0, hl_delay=0.5, border=INK)

N4 = note_plan(3, "1 · Quoi + quand", "Une lampe, commandée le 10 du mois.", 1, _x4, [(0.1, 'S1'), (3.0, 'S3')])
N5 = note_plan(4, "2 · Ce qui s'est passé", "Le suivi est bloqué depuis une semaine, et le colis n'est pas là.", 2, _x5, [(0.1, 'S1')])
N6 = note_plan(5, "3 · Ce que je veux", "Un remboursement, ou un nouvel envoi.", 3, _x6, [(0.1, 'S1'), (3.0, 'S1')])

class P7(Scene):   # lettre + relire
    block = 6; cues = [(0.9, 'S3'), (1.9, 'S3'), (2.9, 'S3')]
    def draw(self, f, t, dur):
        f.label(CX - 210, 175, "exemple", size=44, fill=YEL, color=INK, t=t, appear=0.0, rot=-4)
        hl = {0: (0.0, 0.55, ease_out(prog(t, 0.9, 0.35))), 2: (0.1, 0.6, ease_out(prog(t, 1.9, 0.35))), 4: (0.2, 0.7, ease_out(prog(t, 2.9, 0.35)))}
        L = letter(560, 700, 5, 1.0, hl)
        pop(f, L, 340, 620, t, 0.0, rot=-2, bob=2)
        gap = (700 - 190) / 5
        for i, (li, nm, t0) in enumerate([(0, "date", 0.9), (2, "montant", 1.9), (4, "n° commande", 2.9)]):
            y = 620 - 350 + 110 + li * gap + 9
            f.label(760, y, nm, size=44, fill=INK, t=t, appear=t0, rot=2)
        k = min(2, max(0, int((t - 0.9) / 1.0)))
        gy = 620 - 350 + 110 + [0, 2, 4][k] * gap + 9
        M = f.cached('mag', lambda: mag(260))
        f.put(M, 300 + 120 * k, gy + 60, 8, 1.0, ease_out(prog(t, 0.5, 0.3)), shadow=False)
        f.card(CX, 1230, 880, 190, "*Relis* : date · montant · n° de commande", size=60, t=t, appear=0.3, hl_delay=0.4, border=INK)

class P8(Scene):   # carte bancaire + mot de passe, croix
    block = 7; cues = [(0.2, 'S2'), (1.6, 'S2')]
    def draw(self, f, t, dur):
        f.text(CX, 220, "*Jamais*", size=110, maxw=800, t=t, appear=0.0, hl_delay=0.5)
        C = f.cached('card', bank_card)
        pop(f, C, CX - 60, 560, t, 0.3, rot=-5, bob=2)
        f.line([(CX - 260, 420), (CX + 180, 720)], CORAL, 18, prog(t, 1.2, 0.3)); f.line([(CX + 180, 420), (CX - 260, 720)], CORAL, 18, prog(t, 1.45, 0.3))
        P = Image.new('RGBA', (720, 130), (0, 0, 0, 0)); d = ImageDraw.Draw(P)
        d.rounded_rectangle([0, 0, 719, 129], 20, fill=WHITE, outline=INK, width=5)
        d.text((40, 65), "••••••••", font=font('black', 70), fill=INK, anchor='lm')
        pop(f, P, CX - 40, 960, t, 0.9, rot=1.5, bob=2)
        Lk = f.cached('lock', lambda: padlock(150))
        pop(f, Lk, CX + 250, 960, t, 1.0, bob=2)
        f.line([(CX - 340, 900), (CX + 330, 1020)], CORAL, 18, prog(t, 2.0, 0.35))
        f.text(CX, 1190, "carte bancaire\nmot de passe", size=66, maxw=800, t=t, appear=0.6, hl_delay=9)

class P9(Scene):   # pancarte
    block = 8; cues = [(0.3, 'S1')]
    def draw(self, f, t, dur):
        stick = Image.new('RGBA', (30, 330), KRAFT + (255,))
        pop(f, stick, CX, 1000, t, 0.0, rot=0, off=6)
        f.card(CX, 600, 800, 560, "association de *consommateurs*", size=80, fill=CREAM, rot=-2, t=t, appear=0.2, hl_delay=0.6, border=INK)
        f.label(CX, 960, "litige important", size=52, fill=CORAL, t=t, appear=1.3, rot=2)
        f.text(CX, 1300, "demande conseil", size=70, maxw=800, t=t, appear=1.9, hl_delay=9)

class P10(Scene):
    block = 9; cues = [(0.1, 'S2')]
    def draw(self, f, t, dur):
        f.label(CX, 175, "LE GESTE", size=48, fill=CORAL, t=t, appear=0.0, rot=-2)
        f.card(CX, 700, 840, 900, "", t=t, appear=0.2, border=INK, rot=-0.8)
        f.text(CX, 380, "Le geste", size=110, maxw=780, t=t, appear=0.45, hl_delay=9, rot=-0.8)
        for i, (n, s) in enumerate([("1", "3 faits"), ("2", "Ton poli mais ferme"), ("3", "*Relis* avant d'envoyer")]):
            f.text(CX, 570 + i * 190, f"{n} · {s}", size=62, maxw=780, t=t, appear=0.9 + 0.35 * i, hl_delay=0.3, rot=-0.8)
        f.label(CX, 1230, "exemple de lettre : illustration", size=34, fill=INK, color=YEL, t=t, appear=2.0, rot=1)

SCENES = [P1(), P2(), P3(), N4(), N5(), N6(), P7(), P8(), P9(), P10()]
