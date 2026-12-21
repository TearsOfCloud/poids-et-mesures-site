"""287 · Parler au lieu de taper. 8 plans, un par bloc de voix. Rien de calé au-delà de ~4 s : puis état statique + micro-mouvement."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from pm_illus import *
RUBRIC = 'bleu'
CX = 500

class P1(Scene):   # frame 0 : téléphone vierge, phrase qui s'écrit seule + onde
    block = 0; cues = [(0.1, 'S4'), (0.5, 'S3')]
    def draw(self, f, t, dur):
        f.card(CX, 200, 760, 150, 'Zéro *touche*.', 92, t=t, appear=-1, rot=-1.5, hl_delay=-1)
        place(f, phone_body(540, 1040), CX, 830, t, -1)
        d = D(f); sx, sy = CX - 250, 330
        d.rounded_rectangle([sx + 20, 420, sx + 480, 760], 36, fill=BLUE_PALE, outline=INK, width=5)
        tt(f, sx + 50, 450, "Ce message n'a pas été tapé.", 62, 'med', 400, t, -0.5, cps=12)
        n = min(1.0, max(0.0, (t + 0.5) / 2.5))
        g_wave(d, CX, 960, 330 * 1.0, INK, t) if False else None
        for i in range(-9, 10):
            h = 12 + (70 * n + 10) * abs(math.sin(t * 5 + i * .8)) * (1 - abs(i) / 11)
            d.rounded_rectangle([CX + i * 22 - 7, 960 - h, CX + i * 22 + 7, 960 + h], 6, fill=BLUE)
        place(f, memo('badge287', lambda: icon_disc(78, g_mic, CORAL)), CX, 1170, t, -1, shadow=True)
        f.label(CX, 1290, 'AUCUNE TOUCHE · EN PARLANT', 28, t=t, appear=-1)

class P2(Scene):   # gros doigt, minuscule clavier
    block = 1; cues = [(0.3, 'S1'), (1.3, 'S3')]
    def draw(self, f, t, dur):
        f.card(CX, 215, 820, 220, 'Petit clavier = gros doigts', 76, t=t, appear=0.0, rot=1)
        f.card(CX, 520, 700, 130, 'Je suis en ret*qr*d', 66, t=t, appear=0.35, rot=-1.5, hl_delay=1.5)
        f.label(790, 440, 'RATÉ', 34, fill=CORAL, t=t, appear=1.7, rot=4)
        kb, _ = keyboard(760, 480)
        place(f, kb, CX, 1000, t, 0.2, shadow=True)
        bob = 10 * math.sin(t * 2.2) + (20 * max(0, math.sin((t - 1.2) * 5)) if t > 1.2 else 0)
        fg = finger(250, 560)
        ft = ease_out(prog(t, 0.5, 0.6))
        f.put(fg, 470 + 140 * (1 - ft), 1110 + 200 * (1 - ft) + bob, 18, 1.0, 1.0, True, 12)

class P3(Scene):   # micro du clavier = dictée
    block = 2; cues = [(0.3, 'S1'), (1.6, 'S3')]
    def draw(self, f, t, dur):
        f.card(CX, 245, 840, 230, 'Le micro du clavier = la *dictée*', 76, t=t, appear=0.0, rot=-1)
        f.card(CX, 520, 780, 150, '', t=t, appear=0.5, border=INK, fill=WHITE)
        tt(f, CX - 350, 470, "Je passe te voir demain.", 56, 'med', 700, t, 3.0, cps=14)
        kb, mp = keyboard(840, 640); ky = 1020
        place(f, kb, CX, ky, t, 0.3)
        mx = CX - 420 + mp[0]; my = ky - 320 + mp[1]
        pr = prog(t, 1.4, 0.4)
        f.circle(mx, my, 62, 62, pr, CORAL, 10)
        if pr >= 1:
            for k in range(3):
                a = ((t * 1.2 + k / 3) % 1); d = D(f); r = 62 + 55 * a
                d.ellipse([mx - r, my - r, mx + r, my + r], outline=CORAL + (int(200 * (1 - a)),), width=6)
        f.label(CX, 1390, 'ILLUSTRATION · l’icône change de place selon le téléphone', 26, t=t, appear=0.8)

class P4(Scene):   # appli d'assistant : bouton micro / voix, selon l'offre
    block = 3; cues = [(0.3, 'S1'), (0.55, 'S1'), (0.8, 'S1'), (1.05, 'S1')]
    def draw(self, f, t, dur):
        f.card(CX, 215, 850, 230, "Appli d'assistant IA : bouton *micro*", 72, t=t, appear=0.0, rot=1)
        assistants_grid(f, t, 0.3, CX, 450, 410, 100, 22, 56)
        f.card(CX, 720, 840, 150, '', t=t, appear=1.4, border=INK, fill=WHITE)
        f.text(CX - 190, 720, 'Écris ici…', 52, 'med', (120, 118, 110), 360, 'left', t=t, appear=1.5)
        place(f, memo('m1', lambda: icon_disc(46, g_mic, INK)), CX + 220, 720, t, 1.6, shadow=False)
        place(f, memo('m2', lambda: icon_disc(46, g_wave, INK)), CX + 330, 720, t, 1.7, shadow=False)
        f.circle(CX + 220, 720, 62, 62, prog(t, 2.2, 0.4), CORAL, 10)
        f.card(CX, 1040, 840, 260, 'Selon l’appli et ton offre : un bouton… ou *non*.', 62, t=t, appear=2.8, rot=-1.5)
        f.label(CX, 830, 'ILLUSTRATION · pas de vrai écran', 26, t=t, appear=1.8)

class P5(Scene):   # ponctuation dite à voix haute
    block = 4; cues = [(0.3, 'S4'), (1.5, 'S1')]
    def draw(self, f, t, dur):
        f.card(CX, 215, 840, 170, 'Parle *normalement*.', 70, t=t, appear=0.0, rot=-1)
        f.card(CX, 520, 840, 280, '', t=t, appear=0.4, border=INK, fill=WHITE)
        tt(f, CX - 380, 420, "Bonjour Marie, on se voit demain.", 64, 'med', 740, t, 0.8, cps=14)
        for i, (w, ch, y) in enumerate((('« point »', '.', 880), ('« virgule »', ',', 1130))):
            a = 1.2 + 1.0 * i
            place(f, memo(('pl', w), lambda w=w: pill(w, 420, 130, 60, CREAM, INK, 'black')), 330, y, t, a, rot=-1.5 + i * 3)
            arrow(f, (560, y), (690, y), prog(t, a + .3, .3), CORAL, 12)
            place(f, memo(('tile', ch), lambda ch=ch: _tile(ch)), 800, y, t, a + .6)
def _tile(ch):
    S = Image.new('RGBA', (170, 170), (0, 0, 0, 0)); d = ImageDraw.Draw(S); d.rectangle([0, 0, 169, 169], fill=INK)
    d.ellipse([60, 95, 110, 145], fill=CREAM)
    if ch == ',': d.polygon([(95, 125), (112, 125), (88, 165)], fill=CREAM)
    return S

class P6(Scene):   # exemple : nom et heure à vérifier
    block = 5; cues = [(1.2, 'S3'), (2.2, 'S3'), (3.2, 'S2')]
    def draw(self, f, t, dur):
        f.label(CX, 190, 'EXEMPLE · ce que le téléphone a écrit', 34, fill=INK, t=t, appear=0.0, rot=-1)
        f.card(CX, 520, 860, 330, '', t=t, appear=0.1, border=INK, fill=WHITE, rot=-1)
        l1 = 'rendez-vous avec madame Durois'; l2 = 'mardi à 16 h'
        f.text(CX, 470, 'rendez-vous avec madame *Durois*', 58, 'black', INK, 800, t=t, appear=0.4, hl_delay=1.0)
        f.text(CX, 570, l2, 58, 'black', INK, 800, t=t, appear=0.5)
        fnt = font('black', 58); tmp = ImageDraw.Draw(Image.new('RGBA', (4, 4)))
        w2 = tmp.textlength(l2, font=fnt); w4 = tmp.textlength('16 h', font=fnt)
        f.circle(CX + w2 / 2 - w4 / 2 + 2, 566, w4 / 2 + 34, 42, prog(t, 2.2, .4), CORAL, 9)
        f.text(CX, 800, 'Tu avais dit : « madame Duroy, à quinze heures »', 52, 'med', GREY, 780, t=t, appear=1.6)
        arrow(f, (CX, 700), (CX, 790 - 0), prog(t, 1.9, .3), INK, 8) if False else None
        f.card(CX, 1130, 860, 250, 'madame Duroy\nmardi à 15 h', 68, t=t, appear=3.0, rot=1, fill=CREAM)
        f.stamp(780, 1010, 'CORRIGÉ', INK, t=t, appear=3.5, rot=-6, size=44)

class P7(Scene):   # bruit / accent : relis
    block = 6; cues = [(0.3, 'S1'), (3.0, 'S1')]
    def draw(self, f, t, dur):
        f.card(CX, 215, 860, 150, 'Noms et chiffres : *relis*', 62, t=t, appear=0.0, rot=-1)
        place(f, memo('tb', lambda: _tile_noise()), 290, 560, t, 0.4, rot=-2)
        place(f, memo('ta', lambda: _tile_accent()), 710, 560, t, 0.7, rot=2)
        d = D(f)
        for i in range(-4, 5):   # onde de bruit qui bouge
            h = 10 + 40 * abs(math.sin(t * 6 + i * 2.3))
            d.rounded_rectangle([290 + i * 30 - 6, 600 - h, 290 + i * 30 + 6, 600 + h], 5, fill=INK) if t > .4 else None
        f.text(290, 790, 'bruit', 56, 'black', INK, 380, t=t, appear=0.7)
        f.text(710, 790, 'accent', 56, 'black', INK, 380, t=t, appear=1.0)
        blink = 1.0 if (t % 3.2) < 3.0 else 0.1
        S = Image.new('RGBA', (300, 200), (0, 0, 0, 0)); g_eye(ImageDraw.Draw(S), 150, 100, 280, INK, WHITE, blink)
        place(f, S, CX, 1000, t, 1.6, shadow=False)
        f.card(CX, 1230, 840, 190, 'Relis toujours.', 90, t=t, appear=2.2, fill=CORAL, color=CREAM, rot=-1.5, hl_delay=9)
def _tile_noise():
    S = Image.new('RGBA', (400, 330), (0, 0, 0, 0)); d = ImageDraw.Draw(S); d.rectangle([0, 0, 399, 329], fill=CREAM, outline=INK, width=5); return S
def _tile_accent():
    S = Image.new('RGBA', (400, 330), (0, 0, 0, 0)); d = ImageDraw.Draw(S); d.rectangle([0, 0, 399, 329], fill=CREAM, outline=INK, width=5)
    d.rounded_rectangle([40, 40, 250, 120], 24, fill=BLUE_PALE, outline=INK, width=4); d.text((145, 80), 'Duroy', font=font('bold', 44), fill=INK, anchor='mm')
    d.rounded_rectangle([150, 160, 360, 240], 24, fill=WHITE, outline=INK, width=4); d.text((255, 200), 'Durois ?', font=font('bold', 44), fill=INK, anchor='mm')
    return S

class P8(Scene):
    block = 7; cues = [(0.2, 'S2')]
    def draw(self, f, t, dur):
        gesture_card(f, t, [(g_mic, 'Touche le micro'), (g_wave, 'Parle'), (g_eye_i, 'Relis noms et chiffres')], 0.0, coral=2)

SCENES = [P1(), P2(), P3(), P4(), P5(), P6(), P7(), P8()]
