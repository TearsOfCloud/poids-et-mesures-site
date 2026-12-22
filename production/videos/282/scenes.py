import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit import *

RUBRIC = 'corail'
CX = 500
BLUE_P2 = (206, 222, 234)

def phone_ui(w, h, title, rows, on_row, accent=GREEN, android=False):
    S = surf(w, h); d = ImageDraw.Draw(S)
    d.rounded_rectangle([0, 0, w - 1, h - 1], 52, fill=INK + (255,))
    sx0, sy0, sx1, sy1 = 20, 22, w - 20, h - 22
    d.rounded_rectangle([sx0, sy0, sx1, sy1], 36, fill=(246, 244, 238, 255))
    d.rounded_rectangle([w // 2 - 50, sy0 + 10, w // 2 + 50, sy0 + 28], 9, fill=INK + (255,))
    d.text((w / 2, sy0 + 90), title, font=font('black', 40), fill=INK, anchor='mm')
    y = sy0 + 160
    for i, (txt, tog) in enumerate(rows):
        hi = (i == on_row)
        d.rounded_rectangle([sx0 + 16, y, sx1 - 16, y + 118], 18, fill=(WHITE if not hi else (232, 242, 232)) + (255,), outline=INK if hi else (200, 198, 190), width=4 if hi else 2)
        d.text((sx0 + 40, y + 59), txt, font=font('bold', 34), fill=INK, anchor='lm')
        if tog is not None:
            tg = toggle(98, 52, tog, accent); S.alpha_composite(tg, (sx1 - 16 - 118, y + 33))
        y += 140
    return S


def rise(t, t0, d=0.35): return ease_out(prog(t, t0, d))

# ---------- 0 : accroche, boîte mail + cadenas ouvert ----------
class P0(Scene):
    block = 0; cues = [(0.0, 'S2'), (0.3, 'S5')]
    def draw(self, f, t, dur):
        f.text(CX, 330, "Qui tient ton email\ntient *tout le reste*", size=90, maxw=880, t=t + 0.2, appear=0.0, hl_delay=0.1)
        env = f.cached('env', lambda: envelope(700, 460, CREAM))
        sh = f.cached('env_sh', lambda: Image.new('RGBA', env.size, CORAL + (255,)))
        sh = f.cached('env_sh2', lambda: (lambda m: (m.putalpha(env.getchannel('A')), m)[1])(Image.new('RGBA', env.size, CORAL + (255,))))
        f.put(sh, CX + 26, 940 + 26 + 3 * math.sin(t * 1.5), 2, 1.0, shadow=False)
        f.put(env, CX, 940 + 3 * math.sin(t * 1.5), 2, 1.0, shadow=False)
        d = ImageDraw.Draw(f.im)
        f.label(CX - 130, 1115, 'toi@exemple.fr', size=34, fill=INK, t=t, appear=0.2, rot=2)
        op = 0.55 + 0.45 * ease_out(prog(t, 0.0, 0.2))
        pl = padlock(230, op, YEL)
        f.put(pl, CX + 160, 865, 6, 1.0, 1.0, True, 12)
        f.label(CX + 20, 1250, 'ILLUSTRATION · BOÎTE MAIL', size=28, fill=INK, t=t, appear=0.4)

# ---------- 1 : mot de passe oublié -> email ----------
class P1(Scene):
    block = 1; cues = [(1.2, 'S3'), (1.7, 'S3'), (2.2, 'S3')]
    def draw(self, f, t, dur):
        f.text(CX, 260, "« Mot de passe\n*oublié* »", size=92, maxw=880, t=t, appear=0.0)
        env = f.cached('env1', lambda: envelope(420, 280, CREAM, lw=6))
        f.put(env, CX, 690, -1, 1.0, rise(t, 0.3, 0.15), True, 10)
        f.label(CX, 560, 'TA BOÎTE MAIL', size=32, fill=INK, t=t, appear=0.4)
        for i, (name, x) in enumerate([("Banque", 200), ("Réseaux", 500), ("Achats", 800)]):
            f.card(x, 1130, 280, 130, name, size=60, rot=[-2, 1, 2][i], appear=0.9 + 0.5 * i, t=t, seed=i + 2)
            a = (x + (CX - x) * 0.25, 1050); b = (CX + (x - CX) * 0.22, 850)
            arrow(f, a, b, ease_out(prog(t, 1.0 + 0.5 * i, 0.27)), CORAL, 12, 36)
        f.label(CX, 960, 'lien reçu dans la boîte mail', size=34, fill=CORAL, color=CREAM, t=t, appear=2.8, rot=-1)
        f.text(CX, 1300, "…et tout se réinitialise", size=64, fname='med', maxw=860, t=t, appear=3.3)

# ---------- 2 : AVANT / APRÈS (déchirure) ----------
def torn_edge(y0, y1, x=540, seed=3, step=16):
    rng = random.Random(seed); return [(x + rng.randint(-18, 18), y) for y in range(y0, y1 + 1, step)]

class P2(Scene):
    block = 2; cues = [(0.1, 'S5')]
    def draw(self, f, t, dur):
        p = ease_out(prog(t, 0.0, 0.4)); Y0, Y1 = 170, 1390
        if p > 0:
            edge = f.cached('edge', lambda: torn_edge(Y0, Y1))
            vis = int((Y1 - Y0) * p) + Y0
            e = [pt for pt in edge if pt[1] <= vis] or edge[:1]
            if e[-1][1] < vis: e.append((e[-1][0], vis))
            for side in (0, 1):
                S = surf(W, H); d = ImageDraw.Draw(S)
                if side == 0: poly = [(60, Y0), (e[0][0], Y0)] + e + [(60, e[-1][1])]; col = BLUE_P2
                else: poly = [(e[0][0] + 30, Y0), (960, Y0), (960, e[-1][1])] + [(x + 30, y) for x, y in reversed(e)]; col = CORAL_PALE
                d.polygon(poly, fill=col + (255,))
                f.put(S, W / 2, H / 2, 0, 1.0, 1.0, True, 10)
        f.text(285, 520, "AVANT", size=100, maxw=420, t=t, appear=0.5)
        f.text(745, 520, "APRÈS", size=100, maxw=420, t=t, appear=0.9)
        f.text(285, 760, "prévenir", size=64, fname='serif', maxw=420, t=t, appear=1.4)
        f.text(745, 760, "réagir", size=64, fname='serif', maxw=420, t=t, appear=1.8)
        f.card(285, 1000, 340, 170, "2 gestes", size=70, rot=-2, appear=2.2, t=t, fill=CREAM, seed=4, hl_delay=0.3)
        f.card(745, 1000, 340, 170, "2 gestes", size=70, rot=2, appear=2.6, t=t, fill=CREAM, seed=5, hl_delay=0.3)

def tabbar(f, t, text, fill, appear=0.0, cy=190, cx=310):
    f.label(cx, cy, text, size=36, fill=fill, color=INK if fill in (BLUE_P2, YEL) else CREAM, t=t, appear=appear, rot=-1.5)

# ---------- 3 : AVANT 1 : haveibeenpwned ----------
class P3(Scene):
    block = 3; cues = [(0.3, 'S1'), (1.8, 'S3')]
    def draw(self, f, t, dur):
        tabbar(f, t, 'AVANT · GESTE 1', BLUE, 0.0, 170, 280)
        def mk():
            S = browser(840, 560, 'haveibeenpwned.com', 36)
            d = ImageDraw.Draw(S)
            d.text((60, 160), 'Ton adresse est-elle dans une fuite ?', font=font('bold', 34), fill=INK)
            d.rounded_rectangle([60, 220, 600, 300], 16, fill=WHITE + (255,), outline=INK, width=4)
            d.text((84, 260), 'toi@exemple.fr', font=font('monor', 40), fill=INK, anchor='lm')
            d.rounded_rectangle([630, 220, 790, 300], 16, fill=BLUE + (255,)); d.text((710, 260), 'Vérifier', font=font('bold', 32), fill=CREAM, anchor='mm')
            d.rectangle([60, 350, 780, 500], fill=(236, 214, 206, 255), outline=INK, width=4)
            d.text((84, 400), 'Résultat (exemple) :', font=font('mono', 30), fill=INK, anchor='lm')
            d.text((84, 455), 'trouvée dans 2 fuites', font=font('black', 44), fill=INK, anchor='lm')
            return S
        win = f.cached('hibp', mk)
        sl = (1 - ease_out(prog(t, 0.0, 0.3))) * -500
        f.put(win, CX + sl, 520, -1, 1.0, 1.0, True, 12)
        f.label(CX + 250, 250, 'EXEMPLE', size=34, fill=CORAL, color=CREAM, t=t, appear=0.9, rot=3)
        f.text(CX, 920, "Ton adresse, *jamais*\nton mot de passe", size=76, maxw=880, t=t, appear=1.0)
        f.card(285, 1180, 400, 130, "adresse : oui", size=50, rot=-2, appear=1.9, t=t, fill=GREEN_PALE, seed=3)
        f.card(715, 1180, 400, 130, "mot de passe : non", size=40, rot=2, appear=2.4, t=t, fill=CREAM, seed=4)
        cross_mark(f, 905, 1115, 44, ease_out(prog(t, 2.8, 0.2)), INK, 12)
        f.card(CX, 1330, 820, 100, "Absente ≠ à l'abri", size=64, rot=-1, appear=3.4, t=t, fill=CREAM, seed=6)

# ---------- 4 : AVANT 2 : validation en deux étapes + passkey ----------
class P4(Scene):
    block = 4; cues = [(0.3, 'S1'), (1.2, 'S1'), (3.0, 'S4')]
    def draw(self, f, t, dur):
        tabbar(f, t, 'AVANT · GESTE 2', BLUE, 0.0, 165, 280)
        f.card(270, 350, 400, 150, "mot de passe", size=54, rot=-3, appear=0.2, t=t, fill=CREAM, seed=2)
        f.text(CX + 10, 345, "+", size=100, maxw=100, t=t, appear=0.6)
        f.card(730, 380, 380, 150, "2e contrôle", size=54, rot=3, appear=1.0, t=t, fill=YEL_PALE, seed=3)
        f.text(CX, 560, "*2 étapes* = 2 contrôles", size=70, maxw=880, t=t, appear=1.5)
        def mk():
            S = surf(820, 330); d = ImageDraw.Draw(S)
            d.rectangle([0, 0, 819, 329], fill=WHITE + (255,), outline=INK, width=5); d.rectangle([3, 3, 816, 66], fill=BLUE_P2 + (255,))
            d.text((24, 36), 'SÉCURITÉ DU COMPTE (exemple)', font=font('mono', 28), fill=INK, anchor='lm')
            d.text((30, 130), 'Validation en 2 étapes', font=font('bold', 38), fill=INK, anchor='lm')
            S.alpha_composite(toggle(110, 58, True, GREEN), (680, 101))
            d.line([(20, 180), (800, 180)], fill=(200, 198, 190, 255), width=3)
            d.text((30, 240), 'Passkey', font=font('bold', 38), fill=INK, anchor='lm')
            d.rounded_rectangle([560, 205, 800, 275], 16, fill=INK + (255,)); d.text((680, 240), 'Configurer', font=font('bold', 30), fill=CREAM, anchor='mm')
            return S
        win = f.cached('sec', mk); f.put(win, CX, 850, 1, 1.0, rise(t, 2.0, 0.15), True, 12)
        f.card(CX - 30, 1160, 800, 190, "Passkey : une clé qui remplace le mot de passe", size=52, rot=-1, appear=3.0, t=t, fill=CREAM, seed=5)
        f.label(380, 1340, "D'APRÈS GOOGLE, MICROSOFT", size=32, fill=YEL, color=INK, t=t, appear=3.6)

# ---------- 5 : un code ne se donne à personne ----------
class P5(Scene):
    block = 5; cues = [(2.0, 'S2')]
    def draw(self, f, t, dur):
        f.text(CX, 260, "Un code ne se donne\n*à personne*", size=86, maxw=880, t=t, appear=0.0)
        ph = f.cached('ph5', lambda: phone_ui(430, 700, 'Messages', [], -1))
        f.put(ph, CX - 20, 850, -3, 1.0, rise(t, 0.1, 0.15), True, 14)
        def mk():
            S = surf(340, 190); d = ImageDraw.Draw(S)
            d.rounded_rectangle([0, 0, 339, 189], 26, fill=(222, 232, 222, 255), outline=INK, width=4)
            d.text((24, 40), 'Ton code (exemple) :', font=font('mono', 24), fill=INK, anchor='lm')
            d.text((24, 112), '4 8 2 9 1 7', font=font('black', 58), fill=INK, anchor='lm'); return S
        f.put(f.cached('sms', mk), CX - 20, 820, -3, 1.0, rise(t, 0.4, 0.15), True, 8)
        f.line([(CX - 175, 835), (CX + 120, 795)], CORAL, 22, ease_out(prog(t, 1.0, 0.2)))
        f.stamp(CX + 20, 1140, 'JAMAIS', INK, t=t, appear=2.0, rot=-7, size=110)

# ---------- 6 : APRÈS : page de récupération ----------
class P6(Scene):
    block = 6; cues = [(0.5, 'S1'), (1.0, 'S1'), (1.5, 'S1')]; push = 0.04
    def draw(self, f, t, dur):
        tabbar(f, t, 'APRÈS UN PIRATAGE', CORAL, 0.0, 165, 300)
        f.text(CX, 300, "Page de récupération\n*officielle*", size=82, maxw=880, t=t, appear=0.1)
        win = f.cached('rec', lambda: browser(760, 560, 'récupérer-mon-compte', 32, CORAL_PALE))
        f.put(win, CX, 800, 1, 1.0, rise(t, 0.2, 0.15), True, 12)
        d = ImageDraw.Draw(f.im)
        if prog(t, 0.3, 0.1) > 0: d.text((CX - 340, 650), 'Choisis ton service (exemple) :', font=font('bold', 32), fill=INK, anchor='lm')
        for i, name in enumerate(['Google', 'Microsoft', 'Apple']):
            f.label(CX - 70 + (i == 1) * 10, 770 + i * 110, name, size=54, fill=INK, t=t, appear=0.5 + 0.5 * i, rot=[-1, 1, -1][i])
        f.label(CX, 1180, 'ÉTIQUETTES · PAS DE LOGOS', size=28, fill=GREY, t=t, appear=1.6)
        f.text(CX, 1290, "pas un lien reçu par message", size=58, fname='med', maxw=880, t=t, appear=2.4)

# ---------- 7 : moyens de récupération à jour ----------
class P7(Scene):
    block = 7; cues = [(1.4, 'S3'), (3.0, 'S2')]
    def draw(self, f, t, dur):
        f.text(CX, 250, "Moyens de\nrécupération à jour ?", size=80, maxw=880, t=t, appear=0.0)
        for i, (txt, ap) in enumerate([("téléphone de secours", 0.5), ("adresse de secours", 1.4)]):
            y = 560 + i * 240
            f.card(CX, y, 800, 180, '', appear=ap, t=t, fill=CREAM, seed=i + 1, rot=[-1, 1][i])
            if prog(t, ap, 0.2) > 0:
                d = ImageDraw.Draw(f.im); d.rounded_rectangle([160, y - 45, 250, y + 45], 12, fill=WHITE, outline=INK, width=6)
                d.text((290, y), txt, font=font('black', 52), fill=INK, anchor='lm')
            hp = ease_out(prog(t, ap + 0.5, 0.3))
            if hp > 0:
                d = ImageDraw.Draw(f.im, 'RGBA'); d.rectangle([150, y - 55, 150 + 120 * hp, y + 55], fill=YEL + (130,))
                check_mark(f, 205, y, 70, hp, GREEN_DK, 16)
        f.card(CX, 1050, 800, 220, "Chez Microsoft, sans eux :\n*pas de récupération*", size=54, rot=1, appear=2.6, t=t, fill=CORAL_PALE, seed=8, hl_delay=0.35)
        f.label(CX - 150, 1260, "D'APRÈS MICROSOFT", size=34, fill=YEL, color=INK, t=t, appear=3.2)

# ---------- 8 : le geste ----------
class P8(Scene):
    block = 8; cues = [(0.1, 'S2')]; push = 0.025
    def draw(self, f, t, dur):
        f.card(CX, 540, 840, 520, '', appear=0.0, t=t, fill=YEL_PALE, seed=9, rot=-1, torn=True)
        f.label(CX - 250, 285, 'LE GESTE', size=44, fill=CORAL, color=CREAM, t=t, appear=0.1, rot=-3)
        f.text(CX, 530, "Active la validation en deux étapes sur ton *email*", size=76, maxw=780, align='left', t=t, appear=0.5, hl_delay=0.4)
        env = f.cached('env8', lambda: envelope(330, 220, CREAM, lw=6)); pl = padlock(130, 0.0, YEL)
        f.put(env, 380, 1030, -3, 1.0, rise(t, 1.5, 0.15), True, 10)
        f.put(pl, 540, 1035, 4, 1.0, rise(t, 2.0, 0.15), True, 10)
        f.text(CX, 1250, "un second contrôle, en plus du mot de passe", size=56, fname='med', maxw=860, t=t, appear=3.0)

SCENES = [P0(), P1(), P2(), P3(), P4(), P5(), P6(), P7(), P8()]
