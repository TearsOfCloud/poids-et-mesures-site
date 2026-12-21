"""290 - Preparer son rendez-vous chez le medecin. Plans calés sur les blocs de voix (0..8)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pmx import *
RUBRIC = 'bleu'

def pop_in(t, a):
    p = prog(t, a, 0.17); return 0.85 + 0.15 * ease_out(p), ease_out(p * 1.5)

def list_lines(d, y0, rows, x=40, w=420, size=36, gap=70):
    for i, (lab, ph) in enumerate(rows):
        d.text((x, y0 + i * gap), lab, font=font('black', size), fill=INK)
        d.rectangle([x, y0 + i * gap + size + 8, x + int(w * ph), y0 + i * gap + size + 18], fill=BLUE_PALE)

class P0(Scene):
    block = 0; cues = [(0.1, 'S1'), (4.5, 'S5')]
    def draw(self, f, t, dur):
        # frame 0 : horloge murale + chaise vide de salle d'attente
        mins = -60 + 2.0 * t   # micro-mouvement lent
        f.put(f.cached('clk', lambda: clock_surface(620)) if t < 0 else clock_surface(560, mins, -100 + t / 6), 540, 640, 0, 1.0, 1.0, True, 12)
        f.put(f.cached('chair', lambda: chair_surface(300, 380)), 300, 1100, -2, 1.0, 1.0, True, 12)
        f.put(f.cached('chair2', lambda: chair_surface(300, 380)), 700, 1090, 2, 1.0, 1.0, True, 12)
        f.label(500, 1340, 'SALLE D’ATTENTE (ILLUSTRATION)', 30, appear=0.0, t=t, rot=-1)
        # texte : « Oublié la moitié ? » s'efface lettre a lettre puis le titre se colle
        q = 'Oublié la moitié ?'
        if t < 3.2:
            k = len(q) - int(prog(t, 2.4, 0.8) * len(q))
            if k > 0: f.card(540, 215, 820, 140, text=q[:k], size=72, rot=-1, appear=-0.3, t=t, hl_delay=99)
        else:
            f.card(540, 215, 820, 170, text='On oublie la *moitié*', size=72, rot=1, appear=3.2, t=t, hl_delay=0.5)
        # la moitie manquante : l'horloge reste, des points de suspension s'effacent
        for i in range(3):
            a = 1.0 - prog(t, 1.0 + i * 0.5, 0.6)
            if a > 0: f.text(380 + i * 80, 940, '.', 120, 'black', INK, 100, 'center', t=t, appear=0, alpha=a)

class P1(Scene):
    block = 1; cues = [(0.3, 'S1'), (0.8, 'S1'), (1.3, 'S1'), (1.8, 'S1'), (2.8, 'S4')]
    def draw(self, f, t, dur):
        f.card(540, 215, 820, 150, text='La veille, *prépare*', size=72, rot=-1, appear=0.0, t=t, hl_delay=3.0)
        assistants(f, t, 540, 480, appear=0.3, step=0.5)
        # calendrier simple : demain = rendez-vous (generique)
        def cal():
            S = paper_piece(300, 330, CREAM, False, 1, INK); d = ImageDraw.Draw(S)
            d.rectangle([0, 0, 299, 90], fill=BLUE); d.text((150, 46), 'DEMAIN', font=font('black', 52), fill=CREAM, anchor='mm')
            d.text((150, 200), 'RDV', font=font('black', 90), fill=INK, anchor='mm'); d.text((150, 285), 'médecin', font=font('med', 44), fill=INK, anchor='mm'); return S
        s, p = f.glue(t, 2.4); f.put(f.cached('cal', cal), 270, 1000, -3, s, ease_out(prog(t, 2.4, 0.1)), True, 10) if t > 2.4 else None
        B = f.cached('b1', lambda: bubble(480, 260, BLUE, 'r')); sc, a = pop_in(t, 2.9)
        f.put(B, 690, 1040, 0, sc, a, True, 8)
        if a > 0.6: ImageDraw.Draw(f.im).text((690 - 10, 1040), 'Bonjour ! Je', font=font('bold', 50), fill=CREAM, anchor='mm') if False else None
        if a > 0.6:
            d = ImageDraw.Draw(f.im); d.text((470, 990), 'Dis-moi tout…', font=font('bold', 52), fill=CREAM)
            for i in range(3): d.ellipse([480 + i * 44, 1075, 500 + i * 44, 1095], fill=CREAM if int(t * 2) % 3 != i else BLUE_PALE)
        f.label(690, 1190, 'EXEMPLE', 30, appear=3.2, t=t, rot=2)

class P2(Scene):
    block = 2; cues = [(0.3, 'S4'), (1.4, 'S3'), (2.6, 'S3'), (3.8, 'S3')]
    def draw(self, f, t, dur):
        f.card(540, 215, 820, 150, text='Parle en *vrac*', size=76, rot=1, appear=0.0, t=t, hl_delay=0.8)
        # micro simple
        def mic():
            S = blank(180, 340); d = ImageDraw.Draw(S)
            d.rounded_rectangle([40, 0, 140, 190], 50, fill=INK + (255,)); [d.line([50, 40 + i * 30, 130, 40 + i * 30], fill=GREY, width=4) for i in range(5)]
            d.arc([15, 90, 165, 240], 0, 180, fill=INK, width=12); d.line([90, 240, 90, 300], fill=INK, width=12); d.line([40, 305, 140, 305], fill=INK, width=14); return S
        s, p = f.glue(t, 0.3); f.put(f.cached('mic', mic), 160, 520, -3, s, ease_out(prog(t, .3, .1)), True, 10)
        words = [('quoi ?', 'Ce qui ne va pas', 620, 520, 3, 1.2), ('depuis quand ?', '', 560, 760, -2, 2.6), ('médicaments', '', 520, 1000, 2, 4.0)]
        labs = ['Ce qui ne va pas', 'Depuis quand', 'Les médicaments']
        for i, (w_, _, x, y, r, a) in enumerate(words):
            s, p = f.glue(t, a)
            if p > 0:
                f.card(x, y, 640 if i else 430, 140, text='', rot=r, appear=a, t=t, seed=i)
                n = int(max(0, (t - a) * 16)); shown = labs[i][:n]
                if n > 0: f.text(x - (320 if i else 215) + 20 + (330 if i else 215), y - 4, shown, 60, 'black', INK, 560 if i else 380, 'center', t=t, appear=a)
        f.label(780, 1180, 'EXEMPLE : DANS LE DÉSORDRE', 28, appear=4.0, t=t, rot=2)

class P3(Scene):
    block = 3; cues = [(0.2, 'S4'), (3.2, 'S1'), (3.7, 'S1'), (4.2, 'S1'), (4.7, 'S1'), (5.2, 'S1')]
    def draw(self, f, t, dur):
        B = f.cached('b3', lambda: bubble(800, 270, BLUE, 'r')); sc, a = pop_in(t, 0.0); f.put(B, 480, 280, 0, sc, a, True, 8)
        n = int(max(0, (t - 0.3) * 13))
        if n > 0:
            Sf, h = typed_surf('Fais-moi une liste courte de ce que je dois dire, et les questions à poser au médecin.', n, 48, 740, CREAM, 'bold'); f.put(Sf, 465, 160 + Sf.height / 2, 0, 1, 1, False)
        def sheet():
            S = paper_piece(780, 760, WHITE, False, 1, INK); return S
        if t > 2.6:
            s, p = f.glue(t, 2.6); f.put(f.cached('sh', sheet), 480, 920, -1, s, ease_out(prog(t, 2.6, 0.1)), True, 12)
            f.label(480, 520, 'LISTE EXEMPLE', 30, appear=2.7, t=t, rot=-2)
            rows = [('À dire : ce que je ressens', .6), ('À dire : depuis quand', .45), ('À dire : mes traitements', .55), ('Question : …', .7), ('Question : …', .5)]
            d = ImageDraw.Draw(f.im)
            for i, (lab, ph) in enumerate(rows):
                a = 3.2 + i * 0.5
                if t > a:
                    y = 590 + i * 135
                    d.rectangle([140, y, 170, y + 30], outline=INK, width=5)
                    d.text((196, y - 6), lab, font=font('black', 44) if i < 3 else font('med', 44), fill=INK)
                    d.rectangle([196, y + 52, 196 + int(520 * ph), y + 62], fill=BLUE_PALE)
        f.text(480, 1385, 'Quelques lignes, *pas un roman*', 56, 'black', INK, 840, 'center', t=t, appear=6.0, hl_delay=0.4) if False else None

class P4(Scene):
    block = 4; cues = [(0.3, 'S5'), (2.8, 'S1')]
    def draw(self, f, t, dur):
        f.card(540, 215, 840, 160, text='Imprime, ou *garde-la* sur ton téléphone', size=60, rot=-1, appear=0.0, t=t, hl_delay=3.5)
        rows = [('À dire', .6), ('Depuis quand', .45), ('Traitements', .55), ('Questions', .7)]
        # feuille imprimee
        def sheet():
            S = paper_piece(400, 560, WHITE, False, 1, INK); d = ImageDraw.Draw(S); list_lines(d, 40, rows, 36, 320, 40, 120); return S
        s, p = f.glue(t, 0.6); f.put(f.cached('s4', sheet), 280, 760, -3, s, ease_out(prog(t, .6, .1)), True, 12)
        f.label(280, 1100, 'IMPRIME', 34, appear=1.0, t=t, rot=-2)
        if t > 2.2:
            ph = f.cached('p4', lambda: phone(330, 560))
            sp, pp = f.glue(t, 2.2); f.put(ph, 730, 760, 3, sp, ease_out(prog(t, 2.2, .1)), True, 12)
            def scr():
                S = blank(270, 480); d = ImageDraw.Draw(S); list_lines(d, 30, [(a, b) for a, b in rows], 10, 220, 32, 100); return S
            f.put(f.cached('sc4', scr), 730, 780, 3, 1, 1, False)
            f.label(730, 1100, 'SUR LE TÉLÉPHONE', 34, appear=2.4, t=t, rot=2)
        # coche corail : la liste est prete
        if t > 4.0:
            C = blank(160, 160); d = ImageDraw.Draw(C); d.ellipse([4, 4, 156, 156], fill=CORAL + (255,)); check_icon(d, 42, 54, 76, CREAM, 18)
            s, p = f.glue(t, 4.0); f.put(C, 540, 1290, 0, s, ease_out(prog(t, 4.0, .1)), True, 8)
            f.text(540 + 0, 1290, '', 10, t=t)

class P5(Scene):
    block = 5; cues = [(0.4, 'S1'), (3.0, 'S2')]
    def draw(self, f, t, dur):
        f.card(540, 215, 840, 150, text='Garde pour toi *nom* et n° de sécu', size=60, rot=1, appear=0.0, t=t, hl_delay=1.0)
        def vcard():  # carte generique, inspiree de rien de reel : aucun logo, aucun numero
            S = paper_piece(700, 430, GREEN_PALE, False, 1, INK); d = ImageDraw.Draw(S)
            d.rectangle([0, 0, 699, 80], fill=GREEN); d.text((30, 40), 'CARTE (ILLUSTRATION)', font=font('mono', 34), fill=CREAM, anchor='lm')
            d.rounded_rectangle([40, 130, 170, 230], 12, fill=(214, 190, 110, 255), outline=INK, width=4)
            for i in range(3): d.line([60, 155 + i * 25, 150, 155 + i * 25], fill=INK, width=3)
            d.text((210, 130), 'NOM  ░░░░░░░░', font=font('mono', 38), fill=INK); d.text((210, 190), 'N°  ░ ░░ ░░ ░░░', font=font('mono', 38), fill=INK)
            d.rectangle([40, 300, 660, 390], outline=INK, width=3)
            for i in range(14): d.rectangle([60 + i * 42, 315, 80 + i * 42, 375], fill=GREY if i % 3 else INK)
            return S
        s, p = f.glue(t, 0.6); f.put(f.cached('vc', vcard), 500, 700, -3, s, ease_out(prog(t, .6, .1)), True, 12)
        f.stamp(500, 700, 'PAS BESOIN', CORAL, t=t, appear=3.0, rot=-10, size=96)
        # cadenas
        if t > 1.6:
            def lock():
                S = blank(200, 240); d = ImageDraw.Draw(S); d.arc([40, 0, 160, 130], 180, 360, fill=INK, width=20); d.line([46, 65, 46, 100], fill=INK, width=20); d.line([154, 65, 154, 100], fill=INK, width=20)
                d.rounded_rectangle([10, 100, 190, 235], 24, fill=INK + (255,)); d.ellipse([85, 140, 115, 170], fill=CREAM); d.rectangle([95, 160, 105, 205], fill=CREAM); return S
            s, p = f.glue(t, 1.6); f.put(f.cached('lock', lock), 500, 1130, 0, s, ease_out(prog(t, 1.6, .1)), True, 10)
            f.label(500, 1290, 'L’ASSISTANT N’EN A PAS BESOIN', 30, appear=2.0, t=t, rot=-1)

class P6(Scene):
    block = 6; cues = [(0.3, 'S1'), (2.8, 'S3')]
    def draw(self, f, t, dur):
        f.put(f.cached('st', lambda: stetho_surface(420, 520)), 300, 640, -4, 1.0, ease_out(prog(t, 0.0, 0.1)), True, 12)
        for i, (txt, y, a) in enumerate((('Ne soigne pas', 480, 0.8), ('Ne diagnostique pas', 640, 1.6))):
            f.card(740, y, 440, 130, text=txt, size=48, rot=(2, -2)[i], appear=a, t=t, hl_delay=99, seed=i + 7)
            pc = ease_out(prog(t, a + 0.5, 0.3))
            if pc > 0: f.line([(540, y + 4), (540 + 400 * pc, y + 4)], INK, 8, 1.0)
        hp = ease_out(prog(t, 3.0, 0.9))   # SURLIGNE lent (16 images environ)
        if t > 2.6:
            S = text_surface('Le médecin *décide*', 80, 'black', INK, 800, 'center', hl_p=hp)
            s, p = f.glue(t, 2.6); f.put(S, 520, 1050, -1, 1.0, prog(t, 2.6, .2), False)
        f.label(300, 960, 'ILLUSTRATION', 28, appear=0.5, t=t, rot=-2)
        f.band(520, 1230, 760, 90, BLUE, t=t, appear=3.6, seed=4)
        if t > 3.8: f.text(520, 1228, 'L’IA aide à préparer', 52, 'black', CREAM, 700, 'center', t=t, appear=3.8)

class P7(Scene):
    block = 7; cues = [(0.4, 'S2'), (3.6, 'S2')]
    def draw(self, f, t, dur):
        f.card(540, 215, 840, 150, text='Urgence : n’écris à *personne*', size=60, rot=-1, appear=0.0, t=t, hl_delay=1.0)
        f.stamp(520, 360, 'URGENCE', CORAL, t=t, appear=0.4, rot=-4, size=64)
        # deux tickets, l'un apres l'autre
        for i, (num, sub, x, a) in enumerate((('15', 'SAMU', 300, 1.6), ('112', '', 700, 3.6))):
            def tk(num=num, sub=sub):
                S = paper_piece(380, 470, CREAM, False, 1, INK); d = ImageDraw.Draw(S)
                for k in range(0, 380, 24): d.ellipse([k, -8, k + 12, 4], fill=PAPER)
                d.text((190, 190), num, font=font('black', 200), fill=INK, anchor='mm')
                d.text((190, 360), sub, font=font('black', 60), fill=INK, anchor='mm'); return S
            p = prog(t, a, 0.17)
            if p > 0:
                sc = 1.4 - 0.4 * ease_out(p); f.put(f.cached('tk%d' % i, tk), x, 800, (-3, 3)[i], sc, ease_out(p * 1.4), True, 12)
        ph = f.cached('ph7', lambda: phone(280, 470))
        if t > 2.6:
            s, p = f.glue(t, 2.6)
            f.put(ph, 300, 1260, -4, s * 0.62, ease_out(prog(t, 2.6, .1)), True, 8) if False else None
        f.label(500, 1100, 'APPELLE, ÉCRIS À PERSONNE', 30, appear=2.0, t=t, rot=0) if False else None
        f.text(520, 1210, 'Depuis n’importe quel *téléphone*', 60, 'black', INK, 820, 'center', t=t, appear=4.6, hl_delay=0.4)

class P8(Scene):
    block = 8; cues = [(0.3, 'S2')]
    def draw(self, f, t, dur):
        geste(f, t, ['Tout dire en vrac', 'Faire écrire la liste', 'La *lire* au rendez-vous'], hl_row=2, appear=0.0)

SCENES = [P0(), P1(), P2(), P3(), P4(), P5(), P6(), P7(), P8()]
