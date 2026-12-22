import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit import *

RUBRIC = 'vert'
CX = 500   # centre de composition (contenu entre x=60 et x=960)

def rise(t, t0, d=0.35): return ease_out(prog(t, t0, d))

# ---------- 0 : téléphone dans l'eau ----------
class P0(Scene):
    block = 0; cues = [(0.0, 'S5'), (0.25, 'S2')]
    def draw(self, f, t, dur):
        fall = 60 * (1 - ease_out(prog(t, 0, 0.27)))                 # chute de 60 px en 8 images
        sp = f.cached('splash', lambda: splash(760, 330, 5, BLUE_PALE)); sp2 = f.cached('splash2', lambda: splash(560, 250, 9, BLUE))
        f.put(sp, CX, 950, 0, 1.0 + 0.03 * math.sin(t * 3), shadow=True, off=8)
        f.put(sp2, CX + 30, 965, 0, 1.0, shadow=False)
        ph = f.cached('phone', lambda: phone_copy(300, 560))
        f.put(ph, CX + 10, 830 - fall + 4 * math.sin(t * 2.2), -24, 1.0, shadow=True, off=12)
        wt = f.cached('water', lambda: water(1200, 330, 3))
        f.put(wt, 540, 1110 + 3 * math.sin(t * 1.7), 0, 1.0, shadow=True, off=8)
        for i, (bx, by, br) in enumerate([(300, 900, 22), (360, 830, 14), (700, 860, 18), (650, 760, 10)]):
            yy = by - ((t * 40 + i * 30) % 120); d = ImageDraw.Draw(f.im)
            d.ellipse([bx - br, yy - br, bx + br, yy + br], outline=INK, width=4)
        f.card(CX, 330, 800, 340, "Tes photos :\n*encore là ?*", size=116, rot=-1.5, appear=0.0, t=t + 0.2, hl_delay=0.1, seed=2)
        f.label(CX, 1330, 'ILLUSTRATION · PHOTO DÉTOURÉE', size=30, fill=INK, t=t, appear=0.3, rot=1)

# ---------- 1 : tout s'éteint ----------
class P1(Scene):
    block = 1; cues = [(1.0, 'S1'), (1.3, 'S1'), (1.6, 'S1'), (3.0, 'S2')]
    def draw(self, f, t, dur):
        kicker(f, t, 'SI LE TÉLÉPHONE EST LA SEULE COPIE', cx=430, cy=165, fill=GREEN)
        f.text(CX, 300, "Rien *d'autre part*", size=96, maxw=860, t=t, appear=0.1)
        k = 0
        for r in range(2):
            for c in range(3):
                x = 220 + c * 280; y = 540 + r * 290; off = 1.0 + (r * 3 + c) * 0.17
                f.cached(('th', k), lambda: None)
                th = f.cached(('thumb', k), lambda k=k: photo_thumb(190, 190, k * 7 + 2))
                a = 1 - prog(t, off, 0.13 * 4 / 4 + 0.2)
                if prog(t, 0.0, 0.01) > 0 and prog(t, 0.2 + 0.05 * k, 0.1) > 0:
                    if a < 0.98: dashed_rect(f, (x - 107, y - 107, x + 107, y + 107), GREY, 4)
                    f.put(th, x, y, [-2, 1.5, -1, 2, -1.5, 1][k], 1.0, max(0, a), True, 8)
                k += 1
        # contacts
        cp = f.cached('contacts', lambda: paper_piece(760, 300, WHITE, False, 1, INK))
        f.put(cp, CX, 1190, -1, 1.0, rise(t, 0.4, 0.15), True)
        ImageDraw.Draw(f.im)
        d = ImageDraw.Draw(f.im)
        d.text((150, 1068), 'CONTACTS', font=font('mono', 30), fill=GREY)
        for i in range(3):
            y = 1130 + i * 66; a = 1 - prog(t, 2.0 + 0.3 * i, 0.3)
            if a > 0.02 and t > 0.5:
                col = tuple(int(v + (255 - v) * (1 - a)) for v in (150, 148, 140))
                d.ellipse([150, y, 196, y + 46], fill=col); d.rounded_rectangle([216, y + 8, 216 + 300 - 40 * i, y + 38], 10, fill=col)
        f.stamp(CX + 90, 1000, 'PERDU', CORAL, t=t, appear=3.0, rot=-9, size=104)

# ---------- 2 : 2 minutes / test 30 s ----------
class P2(Scene):
    block = 2; cues = [(0.5, 'S1'), (1.4, 'S1')]
    def draw(self, f, t, dur):
        f.band(CX, 250, 840, 170, BLUE, t=t, appear=0.0, seed=4)
        f.text(CX, 252, "Bonne nouvelle", size=88, color=CREAM, maxw=800, t=t, appear=0.25)
        hand = 360 * ease_io(prog(t, 0.6, 2.0)); pie = 180 * ease_out(prog(t, 2.2, 0.5))
        ch = chrono(440, hand, pie)
        f.put(ch, 330, 760, -5, 1.0, rise(t, 0.3, 0.15), True, 12)
        f.card(730, 560, 360, 160, "2 min", size=100, rot=3, appear=0.8, t=t, fill=GREEN_PALE, seed=5)
        f.card(715, 960, 400, 250, "test :\n*30 s*", size=96, rot=-3, appear=1.8, t=t, fill=CREAM, seed=6)
        f.text(CX, 1230, "pour régler la sauvegarde", size=60, fname='med', maxw=860, t=t, appear=1.0)
        f.label(CX - 20, 1340, 'LE TEST : JUSTE APRÈS LES 2 GESTES', size=32, fill=INK, t=t, appear=2.4, rot=1)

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

# ---------- 3 : iPhone ----------
class P3(Scene):
    block = 3; cues = [(0.5, 'S5'), (1.4, 'S3')]
    def draw(self, f, t, dur):
        kicker(f, t, 'IPHONE', cx=210, cy=165, fill=GREEN, size=34)
        path = "Réglages › ton nom › *iCloud* › Photos"
        p = prog(t, 0.2, 1.8)
        f.text(CX + 20, 300, words_upto(path, p), size=70, fname='black', maxw=860, align='left', t=t, appear=0.1, hl_delay=0.2)
        slide = (1 - ease_out(prog(t, 0.1, 0.4))) * -700
        ph = f.cached('ph_ios', lambda: phone_ui(470, 880, 'iCloud', [('Photos', True), ('Sauvegarde', False), ('Mail', False)], 0, GREEN))
        f.put(ph, CX + slide, 910, -2, 1.0, 1.0, True, 14)
        f.circle(CX + 118 + slide, 910 - 880 / 2 + 22 + 160 + 59, 92, 62, ease_out(prog(t, 1.3, 0.27)), CORAL, 10)
        f.label(CX, 1400, 'ILLUSTRATION · LES MOTS DU MENU PEUVENT CHANGER', size=28, fill=INK, t=t, appear=0.9, rot=0)

# ---------- 4 : Android ----------
class P4(Scene):
    block = 4; cues = [(0.4, 'S5'), (1.0, 'S3'), (2.0, 'S3')]
    def draw(self, f, t, dur):
        kicker(f, t, 'ANDROID', cx=760, cy=165, fill=GREEN, size=34)
        slide = (1 - ease_out(prog(t, 0.1, 0.4))) * 700
        ph = f.cached('ph_and', lambda: phone_ui(440, 880, 'Google Photos', [('Sauvegarde', True), ('Qualité', None), ('Appareils', None)], 0, GREEN))
        f.put(ph, 300 + slide, 840, 2, 1.0, 1.0, True, 14)
        f.circle(300 + 108 + slide, 840 - 440 + 22 + 160 + 59, 88, 60, ease_out(prog(t, 2.8, 0.27)), CORAL, 10)
        steps = ["Google Photos", "ta photo", "Réglages", "*Sauvegarde*"]
        for i, s in enumerate(steps):
            y = 420 + i * 215; ap = 0.5 + i * 0.6
            f.card(735, y, 400, 130, s, size=50, rot=[2, -2, 1.5, -1.5][i], appear=ap, t=t, fill=CREAM if i < 3 else YEL_PALE, seed=i + 3)
            if i < 3: arrow(f, (735, y + 70), (735, y + 145), ease_out(prog(t, ap + 0.2, 0.2)), INK, 8, 22)
        f.label(CX, 1390, 'ILLUSTRATION · LES MOTS DU MENU PEUVENT CHANGER', size=28, fill=INK, t=t, appear=0.9)

# ---------- 5 : le vrai test depuis un ordinateur ----------
class P5(Scene):
    block = 5; cues = [(0.4, 'S4'), (2.4, 'S4')]
    def draw(self, f, t, dur):
        f.text(CX, 235, "Le vrai test :\n*un ordinateur*", size=92, maxw=860, t=t, appear=0.0)
        def scr(d, box):
            x0, y0, x1, y1 = box
            d.rectangle([x0, y0, x1, y0 + 46], fill=BLUE_PALE); d.text((x0 + 16, y0 + 23), 'MES PHOTOS (exemple)', font=font('mono', 22), fill=INK, anchor='lm')
            k = 0
            for r in range(2):
                for c in range(4):
                    g = photo_gray(130, 110, k + 3); sm = Image.new('RGBA', g.size, CREAM + (255,)); sm.alpha_composite(photocopy(g))
                    d._image.alpha_composite(sm, (int(x0 + 20 + c * 156), int(y0 + 70 + r * 130))); k += 1
        lp = f.cached('laptop', lambda: laptop(720, 400, scr))
        f.put(lp, CX, 710, -1.5, 1.0, rise(t, 0.2, 0.15), True, 12)
        for i, (url, ap) in enumerate([("icloud.com/photos", 0.8), ("photos.google.com", 2.4)]):
            y = 1120 + i * 170
            bw = f.cached(('bw', i), lambda: browser(860, 130, '', 40, BLUE_PALE if i == 0 else GREEN_PALE))
            f.card(CX, y, 860, 130, '', appear=ap, t=t, fill=WHITE, border=INK, seed=i)
            f.typed(CX + 5, y, url, size=60, fname='mono', t=t, appear=ap + 0.2, cps=17, maxw=800)
        f.text(CX, 1020, "ou", size=60, fname='serif', color=GREY, maxw=200, t=t, appear=1.9)

# ---------- 6 : là / pas là ----------
class P6(Scene):
    block = 6; cues = [(1.0, 'S2'), (2.2, 'S2')]
    def draw(self, f, t, dur):
        kicker(f, t, 'TES DERNIÈRES PHOTOS', cx=CX - 80, cy=165, fill=INK)
        for side, (cx, lab, fill, ap) in enumerate([(285, "Là =\nça *marche*", GREEN_PALE, 0.15), (715, "Pas là =\npas encore", CREAM, 1.3)]):
            f.card(cx, 400, 410, 270, lab, size=68, rot=[-1.5, 1.5][side], appear=ap, t=t, fill=fill, seed=side + 1)
            pg = f.cached(('pg', side), lambda: paper_piece(380, 470, WHITE, False, 1, INK))
            f.put(pg, cx, 830, [1, -1][side], 1.0, rise(t, ap + 0.1, 0.15), True, 10)
            if side == 0:
                for k in range(6):
                    th = f.cached(('t6', k), lambda k=k: photo_thumb(106, 106, k + 20))
                    f.put(th, 220 + (k % 2) * 140, 690 + (k // 2) * 140, 0, 1.0, rise(t, ap + 0.2 + 0.05 * k, 0.1), False)
                f.stamp(cx + 20, 1150, 'OUI', GREEN_DK, t=t, appear=ap + 0.5, rot=-7, size=84)
                check_mark(f, cx + 130, 620, 70, ease_out(prog(t, ap + 0.5, 0.2)), GREEN_DK, 16)
            else:
                d = ImageDraw.Draw(f.im)
                if prog(t, ap, 0.1) > 0:
                    d.text((cx, 770), 'aucune photo', font=font('mono', 32), fill=GREY, anchor='mm')
                    d.text((cx, 830), 'depuis ce matin', font=font('mono', 32), fill=GREY, anchor='mm')
                    tg = f.cached('tg6', lambda: toggle(120, 62, True, GREEN)); f.put(tg, cx + 40, 960, 0, 1.0, 1.0, False)
                    d.text((cx - 100, 991), 'sync', font=font('mono', 32), fill=INK, anchor='rm')
                f.stamp(cx, 1150, 'PAS ENCORE', CORAL, t=t, appear=ap + 0.5, rot=6, size=60)
                cross_mark(f, cx + 130, 620, 60, ease_out(prog(t, ap + 0.5, 0.2)), INK, 16)
        f.text(CX, 1330, "même si l'interrupteur est vert", size=58, fname='med', maxw=860, t=t, appear=2.4)

# ---------- 7 : 5 Go / 15 Go ----------
class P7(Scene):
    block = 7; cues = [(1.0, 'S3'), (2.2, 'S3')]
    def draw(self, f, t, dur):
        kicker(f, t, 'GRATUIT JUSQU\'À', cx=250, cy=165, fill=GREEN)
        f.text(CX, 300, "5 Go iCloud", size=88, maxw=860, t=t, appear=0.1)
        f.gauge(100, 410, 780, 70, 1/3, GREEN, '', t=t, appear=0.4, dur=0.5)
        f.text(CX, 640, "15 Go Google", size=88, maxw=860, t=t, appear=1.4)
        f.gauge(100, 750, 780, 70, 1.0, BLUE, '', t=t, appear=1.7, dur=0.5)
        f.text(CX, 920, "*(partagés)*", size=62, fname='serif', color=INK, maxw=500, t=t, appear=2.2)
        for i, (s, x) in enumerate([("messagerie", 215), ("disque en ligne", 560), ]):
            f.label(x, 1010, s, size=34, fill=INK, t=t, appear=2.4 + 0.2 * i, rot=[-2, 2][i])
        f.card(CX - 40, 1170, 760, 130, "Au-delà : trier ou payer", size=62, rot=-1, appear=3.0, t=t, fill=CREAM, seed=7)
        f.label(330, 1330, "D'APRÈS APPLE ET GOOGLE", size=32, fill=YEL, color=INK, t=t, appear=3.4, rot=0)

# ---------- 8 : le geste ----------
class P8(Scene):
    block = 8; cues = [(0.1, 'S2')]; push = 0.025
    def draw(self, f, t, dur):
        f.card(CX, 540, 840, 560, '', appear=0.0, t=t, fill=YEL_PALE, seed=9, rot=-1, torn=True)
        f.label(CX - 230, 275, 'LE GESTE', size=44, fill=CORAL, color=CREAM, t=t, appear=0.1, rot=-3)
        f.text(CX, 430, "1 · Active la sauvegarde", size=70, maxw=760, align='left', t=t, appear=0.5, hl_delay=0.3)
        f.text(CX, 620, "2 · *Teste* sur un ordinateur", size=70, maxw=760, align='left', t=t, appear=1.6, hl_delay=0.3)
        ph = f.cached('ph_s', lambda: phone_ui(150, 280, '', [], -1)); lp = f.cached('lp_s', lambda: laptop(300, 190))
        f.put(ph, 250, 1010, -4, 1.0, rise(t, 1.0, 0.15), True, 8)
        arrow(f, (360, 1010), (500, 1010), ease_out(prog(t, 2.0, 0.4)), INK, 10, 30)
        f.put(lp, 730, 1010, 2, 1.0, rise(t, 2.3, 0.15), True, 8)
        check_mark(f, 820, 900, 56, ease_out(prog(t, 3.0, 0.3)), GREEN_DK, 14)
        f.text(CX, 1250, "tes photos ne dépendent plus d'un seul téléphone", size=56, fname='med', maxw=800, t=t, appear=3.6)

SCENES = [P0(), P1(), P2(), P3(), P4(), P5(), P6(), P7(), P8()]
