"""289 - Menu en langue etrangere. Plans calés sur les blocs de voix (0..7). Texte etranger = pseudo-glyphes abstraits."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pmx import *
RUBRIC = 'bleu'

def pop_in(t, a):  # POP : echelle 85->100 %
    p = prog(t, a, 0.17); return 0.85 + 0.15 * ease_out(p), ease_out(p * 1.5)

class P0(Scene):
    block = 0; cues = [(0.1, 'S1'), (1.0, 'S4')]
    def draw(self, f, t, dur):
        menu = f.cached('menu', lambda: menu_surface(920, 1290, seed=5, rows=9))
        f.put(menu, 490, 775, 0, 1.0, 1.0, True, 12)
        # calque francais : bandes translucides, ligne par ligne (plats generiques, exemple)
        lines = ['Soupe du jour', 'Poulet grillé, riz', 'Poisson, légumes', 'Plat du chef', 'Dessert maison']
        ys = [330 + 110 * i + 28 for i in (0, 1, 2, 4, 5)]
        for i, (txt, y) in enumerate(zip(lines, ys)):
            a = 1.6 + i * 0.9; p = prog(t, a, 0.2)
            if p > 0:
                S = rrect(600, 92, CREAM, 14, INK, 4); ImageDraw.Draw(S).text((24, 46), txt, font=font('black', 56), fill=INK, anchor='lm')
                f.put(S, 350, y, 0, 1.0, ease_out(p) * 0.97, True, 8)
        f.label(790, 1370, 'EXEMPLE', 34, appear=2.4, t=t, rot=3)
        f.card(520, 215, 820, 150, text='Qu’est-ce que je *commande* ?', size=64, rot=1.2, appear=0.0, t=t, hl_delay=0.6)
        # point d'interrogation corail (pièce corail unique)
        s, p = f.glue(t, 0.4)
        if p > 0: f.text(790, 1180, '?', 300, 'black', CORAL, 300, 'center', t=t, appear=0.4, rot=8)

class P1(Scene):
    block = 1; cues = [(0.3, 'S1'), (0.8, 'S1'), (1.3, 'S1'), (1.8, 'S1')]
    def draw(self, f, t, dur):
        f.card(540, 215, 820, 190, text='Beaucoup savent lire une *photo*', size=60, rot=-1, appear=0.0, t=t, hl_delay=3.4)
        assistants(f, t, 540, 480, appear=0.3, step=0.5)
        ph = f.cached('ph', lambda: phone(420, 640))
        f.put(ph, 540, 1000, 2, 1.0, ease_out(prog(t, 2.4, 0.2)) if t > 2.4 else 0, True, 12) if t > 2.4 else None
        if t > 2.4:
            # ecran : viseur photo sur un menu abstrait
            V = f.cached('view', lambda: menu_surface(900, 1130, seed=9, rows=9).resize((330, 414), Image.LANCZOS))
            f.put(V, 540, 990, 2, 1.0, 1.0, False)
            d = ImageDraw.Draw(f.im)
            for sx, sy in ((-1, -1), (1, -1), (-1, 1), (1, 1)):
                x, y = 540 + sx * 175, 990 + sy * 225
                d.line([x, y, x - sx * 50, y], fill=CORAL, width=9); d.line([x, y, x, y - sy * 50], fill=CORAL, width=9)
            f.label(540, 1290, 'ILLUSTRATION', 30, appear=3.0, t=t, rot=-2)

class P2(Scene):
    block = 2; cues = [(0.2, 'S1'), (2.2, 'S4')]
    def draw(self, f, t, dur):
        menu = f.cached('menu2', lambda: menu_surface(900, 1130, seed=5, rows=9).resize((520, 653), Image.LANCZOS))
        s, p = f.glue(t, 0.0)
        f.put(menu, 330, 560, -4, s, ease_out(prog(t, 0, 0.1)), True, 12)
        f.label(330, 920, 'PHOTO DU MENU', 32, appear=0.5, t=t, rot=-3)
        # fleche qui se dessine vers la bulle
        # bulle de chat (prompt) : texte tape
        text = 'Traduis ce menu en français, plat par plat.'
        B = f.cached('b2', lambda: bubble(780, 250, BLUE, 'r'))
        sc, a = pop_in(t, 1.6)
        f.put(B, 500, 1140, 0, sc, a, True, 8)
        n = int(max(0, (t - 2.0) * 14))
        if n > 0:
            Sf, h = typed_surf(text, n, 60, 700, CREAM, 'bold'); f.put(Sf, 475, 1040 + Sf.height / 2, 0, 1, 1, False)
        f.label(790, 990, 'EXEMPLE', 32, appear=2.0, t=t, rot=3)
        f.text(540, 1350, 'Photo + une *phrase*', 64, 'black', INK, 800, 'center', t=t, appear=4.5, hl_delay=0.3)

class P3(Scene):
    block = 3; cues = [(0.3, 'S1'), (2.6, 'S3'), (3.4, 'S2')]
    def draw(self, f, t, dur):
        B = f.cached('b3', lambda: bubble(800, 250, BLUE, 'r'))
        sc, a = pop_in(t, 0.0); f.put(B, 480, 260, 0, sc, a, True, 8)
        n = int(max(0, (t - 0.3) * 14))
        if n > 0:
            Sf, h = typed_surf('Je n’aime pas le piquant. Qu’est-ce que je peux choisir ?', n, 46, 740, CREAM, 'bold'); f.put(Sf, 465, 150 + Sf.height / 2, 0, 1, 1, False)
        dishes = [('Soupe de légumes', 'doux, avec du pain', False), ('Plat du chef', 'très épicé', True), ('Poulet grillé, riz', 'doux, sans sauce', False)]
        for i, (nm, ex, hot) in enumerate(dishes):
            y = 600 + i * 250; a = 1.4 + i * 0.5
            f.card(500, y, 800, 210, text=nm + '\n', size=60, rot=(-1, 1, -0.8)[i], appear=a, t=t, align='left', hl_delay=99, seed=i + 2)
            s, p = f.glue(t, a)
            if p > 0 and t > a + 0.3:
                d = ImageDraw.Draw(f.im); d.text((126, y + 18), ex, font=font('med', 48), fill=GREY if not hot else INK, anchor='lm')
        # entourage jaune (SURLIGNE) autour du plat doux, plat epice barre
        pp = ease_out(prog(t, 2.6, 0.5))
        if pp > 0:
            d = ImageDraw.Draw(f.im, 'RGBA'); d.rounded_rectangle([86, 1090 - 105 - 6 + 0, 86 + 828 * pp, 1100 + 105 + 6], 20, outline=YEL, width=14)
        if t > 2.0:
            pc = ease_out(prog(t, 3.4, 0.35)); f.line([(120, 850 - 8), (120 + 380 * pc, 850 - 8)], CORAL, 14, 1.0) if pc > 0 else None
            f.label(790, 1245, 'EXEMPLE', 32, appear=2.2, t=t, rot=3)
        f.text(500, 1350, 'Un plat, une explication', 60, 'black', INK, 820, 'center', t=t, appear=5.0)

class P4(Scene):
    block = 4; cues = [(0.4, 'S1'), (3.0, 'S3')]
    def draw(self, f, t, dur):
        f.card(500, 220, 820, 130, text='La phrase, *à lire*', size=64, rot=-1, appear=0.0, t=t, hl_delay=0.5)
        # grosse carte : phrase etrangere abstraite + sens + prononciation
        def make():
            S = paper_piece(840, 780, CREAM, False, 1, INK); d = ImageDraw.Draw(S)
            glyph_line(d, 50, 70, 80, 740, 21); glyph_line(d, 50, 190, 80, 600, 22)
            d.line([50, 330, 790, 330], fill=INK, width=4)
            d.text((50, 360), 'Sens : un plat sans piquant,', font=font('med', 46), fill=INK); d.text((50, 420), 's’il vous plaît.', font=font('med', 46), fill=INK)
            return S
        S = f.cached('c4', make); s, p = f.glue(t, 0.5); f.put(S, 500, 690, 1, s, ease_out(prog(t, 0.5, 0.1)), True, 12)
        syl = ['pro', 'non', 'cia', 'tion']
        d = ImageDraw.Draw(f.im, 'RGBA'); k = int(max(-1, (t - 2.4) / 1.0)) if t > 2.4 else -1
        for i, sy in enumerate(syl):
            x = 150 + i * 195
            if t > 1.5:
                hot = (i == min(k, 3)) and t > 2.4
                d.rectangle([x, 905, x + 170, 975], fill=YEL) if hot else None
                d.text((x + 85, 940), sy, font=font('black', 64), fill=INK, anchor='mm')
        f.label(240, 1130, 'PRONONCIATION', 32, appear=1.5, t=t, rot=-2)
        f.label(780, 1130, 'EXEMPLE', 32, appear=1.7, t=t, rot=2)
        f.text(500, 1280, 'Tu n’as plus qu’à *lire*', 64, 'black', INK, 820, 'center', t=t, appear=5.5, hl_delay=0.4)

class P5(Scene):
    block = 5; cues = [(0.4, 'S1'), (3.6, 'S2')]
    def draw(self, f, t, dur):
        f.card(500, 220, 820, 150, text='Allergie : le *serveur* confirme', size=60, rot=-1, appear=0.0, t=t, hl_delay=1.0)
        # message a montrer (telephone) : pseudo-glyphes + sens
        ph = f.cached('ph5', lambda: phone(460, 620)); f.put(ph, 330, 760, -2, 1.0, ease_out(prog(t, 0.6, 0.2)), True, 12) if t > 0.6 else None
        if t > 0.8:
            def scr():
                S = blank(400, 560); d = ImageDraw.Draw(S)
                glyph_line(d, 10, 20, 40, 380, 31); glyph_line(d, 10, 90, 40, 300, 32)
                d.line([10, 160, 390, 160], fill=INK, width=3)
                d.text((10, 190), 'Allergie :', font=font('black', 50), fill=INK); d.text((10, 250), 'arachides', font=font('black', 50), fill=INK)
                # arachide dessinee (deux lobes)
                for bx in ((60, 360, 210, 450), (160, 385, 310, 475)): d.ellipse(bx, fill=INK)
                for bx in ((66, 366, 204, 444), (166, 391, 304, 469)): d.ellipse(bx, fill=(205, 196, 170, 255))
                d.ellipse([30, 345, 340, 490], outline=INK, width=8); d.line([50, 500, 320, 335], fill=INK, width=10)
                return S
            f.put(f.cached('scr5', scr), 330 - 2, 765, -2, 1.0, 1.0, False)
        f.label(330, 1110, 'EXEMPLE', 32, appear=1.0, t=t, rot=-3)
        # serveur : buste simple + bulle
        if t > 2.0:
            def waiter():
                S = blank(320, 420); d = ImageDraw.Draw(S)
                d.ellipse([100, 0, 220, 120], fill=(225, 218, 198, 255), outline=INK, width=6); d.rounded_rectangle([40, 140, 280, 420], 50, fill=INK + (255,)); d.polygon([(130, 140), (160, 200), (190, 140)], fill=CREAM + (255,))
                return S
            s, p = f.glue(t, 2.0); f.put(f.cached('w5', waiter), 770, 780, 2, s, ease_out(prog(t, 2.0, 0.1)), True, 10)
            f.label(770, 1040, 'LE SERVEUR', 32, appear=2.2, t=t, rot=2)
        f.stamp(560, 1260, 'CONFIRMÉ', CORAL, t=t, appear=3.6, rot=-6, size=76)

class P6(Scene):
    block = 6; cues = [(0.3, 'S1'), (3.0, 'S4')]
    def draw(self, f, t, dur):
        f.card(500, 220, 820, 150, text='Un plat *étrange* ?', size=68, rot=1, appear=0.0, t=t, hl_delay=0.8)
        def plate():
            S = blank(560, 560); d = ImageDraw.Draw(S)
            d.ellipse([0, 0, 559, 559], fill=WHITE + (255,), outline=INK, width=8); d.ellipse([70, 70, 490, 490], outline=GREY, width=4)
            for (x, y, r) in ((200, 220, 60), (300, 300, 70), (230, 340, 45)): d.ellipse([x - r, y - r, x + r, y + r], fill=(205, 196, 170, 255), outline=INK, width=4)
            return S
        s, p = f.glue(t, 0.6); f.put(f.cached('pl', plate), 400, 720, -3, s, ease_out(prog(t, 0.6, 0.1)), True, 12)
        f.label(400, 1030, 'PLAT RÉGIONAL (EXEMPLE)', 30, appear=1.0, t=t, rot=-2)
        f.text(710, 520, '?', 260, 'black', CORAL, 200, 'center', t=t, appear=1.4, rot=10)
        B = f.cached('b6', lambda: bubble(600, 170, CREAM, 'l', 30)); sc, a = pop_in(t, 3.0)
        f.put(B, 540, 1250, 0, sc, a, True, 8)
        if a > 0.5:
            ImageDraw.Draw(f.im).text((270, 1225), 'On vous explique !', font=font('black', 50), fill=INK)
            f.label(800, 1140, 'LE SERVEUR', 28, appear=3.2, t=t, rot=2)

class P7(Scene):
    block = 7; cues = [(0.3, 'S2')]
    def draw(self, f, t, dur):
        geste(f, t, ['Photo du menu', 'Traduction plat par plat', 'Allergie : le *serveur* confirme'], hl_row=2, appear=0.0)

SCENES = [P0(), P1(), P2(), P3(), P4(), P5(), P6(), P7()]
