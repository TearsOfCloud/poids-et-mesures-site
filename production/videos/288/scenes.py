"""288 · Voyant, notice, photo. 8 plans, un par bloc de voix. Apparitions 0 à ~4 s puis état statique + micro-mouvement."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from pm_illus import *
RUBRIC = 'bleu'
CX = 500

def small_led_photo(w, h):
    def make():
        g = Image.new('L', (w, h), 225); d = ImageDraw.Draw(g); m = Image.new('L', (w, h), 0); ImageDraw.Draw(m).rounded_rectangle([12, 12, w - 13, h - 13], 18, fill=255)
        d.rectangle([0, h * .55, w, h], fill=170); d.rectangle([w * .15, h * .62, w * .6, h * .72], fill=60); d.rectangle([w * .15, h * .78, w * .45, h * .85], fill=110)
        for k in range(4): d.line([(0, h * .55 + k * 5), (w, h * .55 + k * 5)], fill=140, width=1)
        d.ellipse([w * .55, h * .08, w * .9, h * .08 + w * .35], fill=90)
        o = cutout(g, m, 8); dd = ImageDraw.Draw(o); cxx = w * .725; cyy = h * .08 + w * .175; r = w * .1
        dd.ellipse([cxx - r, cyy - r, cxx + r, cyy + r], fill=ORANGE, outline=INK, width=4); return o
    return memo(('ledph', w, h), make)

class P1(Scene):   # frame 0 : gros plan voyant orange qui clignote + tiroir à notice vide
    block = 0; cues = [(0.0, 'S4'), (0.5, 'S4'), (1.0, 'S4')]
    def draw(self, f, t, dur):
        f.card(CX, 200, 800, 150, 'Ça veut dire *quoi* ?', 80, t=t, appear=-1, rot=-1.5, hl_delay=-1)
        W_, H_ = 860, 700
        place(f, washer_crop(W_, H_), CX, 680, t, -1, rot=0)
        lx = CX - W_ / 2 + WASHER_LED[0]; ly = 680 - H_ / 2 + WASHER_LED[1]
        draw_led(f, lx, ly, 32, int(t * 4) % 2 == 0)
        f.label(lx, ly + 88, 'VOYANT', 28, fill=INK, t=t, appear=-1)
        # tiroir à notice vide
        f.card(CX, 1200, 760, 240, '', t=t, appear=-1, border=INK, fill=(222, 214, 192), rot=1)
        d = D(f)
        for k in range(16):
            x = CX - 300 + k * 38; d.line([(x, 1160), (x + 20, 1160)], fill=GREY, width=5); d.line([(x, 1260), (x + 20, 1260)], fill=GREY, width=5)
        f.text(CX, 1200, 'notice : introuvable', 56, 'black', GREY, 700, t=t, appear=-1)
        f.label(CX, 1100, 'TIROIR À NOTICE · VIDE', 28, t=t, appear=-1)

class P2(Scene):   # un assistant IA regarde les photos
    block = 1; cues = [(0.3, 'S1'), (0.55, 'S1'), (0.8, 'S1'), (1.05, 'S1')]
    def draw(self, f, t, dur):
        f.card(CX, 215, 860, 230, 'Un assistant IA *regarde* les photos', 72, t=t, appear=0.0, rot=1)
        S = Image.new('RGBA', (320, 260), (0, 0, 0, 0)); g_camera(ImageDraw.Draw(S), 160, 130, 280, CORAL)
        place(f, S, 240, 640, t, 0.3, rot=-4)
        arrow(f, (400, 640), (480, 640), prog(t, 0.6, .3), INK, 10)
        for i, name in enumerate(ASSIST):
            place(f, memo(('p', name), lambda n=name: pill(n, 380, 100, 54)), 700, 470 + i * 125, t, 0.8 + .25 * i, rot=(-2, 1.5, -1, 2)[i])
        f.card(CX, 1100, 840, 280, 'Un programme à qui tu écris ou tu parles.', 64, t=t, appear=2.2, rot=-1)

class P3(Scene):   # deux photos : voyant + étiquette (floue)
    block = 2; cues = [(0.4, 'S1'), (1.0, 'S1')]
    def draw(self, f, t, dur):
        f.card(CX, 215, 800, 150, 'Prends *deux* photos', 68, t=t, appear=0.0, rot=-1)
        # photo 1 : le voyant
        P1_ = Image.new('RGBA', (400, 480), (0, 0, 0, 0)); ImageDraw.Draw(P1_).rectangle([0, 0, 399, 479], fill=CREAM)
        P1_.alpha_composite(small_led_photo(360, 330), (20, 20))
        place(f, P1_, 290, 600, t, 0.3, rot=-3)
        # photo 2 : étiquette du modèle (floue)
        P2_ = Image.new('RGBA', (400, 480), (0, 0, 0, 0)); ImageDraw.Draw(P2_).rectangle([0, 0, 399, 479], fill=CREAM)
        P2_.alpha_composite(label_sticker(340, 300), (30, 30))
        place(f, P2_, 710, 620, t, 0.9, rot=3)
        if t > 1.1:
            f.circle(710, 600, 150, 80, prog(t, 1.8, .4), CORAL, 9)
        # légendes
        f.text(290, 890, '1 · Le voyant', 58, 'black', INK, 380, t=t, appear=0.5)
        f.text(710, 890, "2 · L'étiquette du modèle", 58, 'black', INK, 400, t=t, appear=1.1)
        f.card(CX, 1190, 840, 250, "Elle est souvent sur le côté ou à l'arrière.", 62, t=t, appear=2.6, rot=1)
        f.label(710, 395, 'FLOU · ILLUSTRATION', 26, t=t, appear=1.2, rot=3)

class P4(Scene):   # le message à envoyer
    block = 3; cues = [(1.2, 'S4')]
    def draw(self, f, t, dur):
        f.label(CX, 190, 'EXEMPLE · ce que tu écris', 36, t=t, appear=0.0, rot=-1)
        for i in range(2):   # photos jointes
            place(f, small_led_photo(190, 140) if i == 0 else label_sticker(190, 140), 320 + i * 220, 330, t, 0.2 + .2 * i, rot=(-3, 3)[i])
        f.text(800, 330, '+ 2 photos', 52, 'bold', GREY, 300, t=t, appear=0.6)
        place(f, bubble(840, 460, BLUE_PALE, 'right'), CX, 700, t, 0.7)
        tt(f, CX - 380, 520, "Explique-moi *simplement* ce que ça veut dire, et ce que je peux faire moi-même.", 64, 'med', 740, t, 1.2, words=True)
        place(f, memo('send', lambda: icon_disc(62, _g_up, CORAL)), 820, 1060, t, 3.4, shadow=True)
        f.label(CX - 20, 1060, 'ENVOYER', 34, t=t, appear=3.4)
def _g_up(d, cx, cy, s, color):
    d.line([(cx, cy + s * .3), (cx, cy - s * .3)], fill=color, width=int(s * .14)); d.line([(cx - s * .25, cy - s * .05), (cx, cy - s * .32), (cx + s * .25, cy - s * .05)], fill=color, width=int(s * .14), joint='curve')

class P5(Scene):   # réponse en étapes (exemple, floue) + relance
    block = 4; cues = [(1.5, 'S3'), (2.6, 'S4')]
    def draw(self, f, t, dur):
        f.label(CX, 190, 'RÉPONSE DE L’IA · EXEMPLE', 36, t=t, appear=0.0, rot=-1)
        f.card(CX, 600, 860, 600, '', t=t, appear=0.2, border=INK, fill=WHITE, rot=-0.5)
        hp = ease_out(prog(t, 1.4, .4))
        if hp > 0: D(f).rectangle([CX - 400, 600 - 100, CX - 400 + 800 * hp, 600 + 100], fill=YEL)
        for i in range(3):
            y = 440 + i * 200; a = 0.5 + .3 * i
            place(f, memo(('nb', i), lambda i=i: icon_disc(44, lambda d, cx, cy, s, c, i=i: d.text((cx, cy + 3), str(i + 1), font=font('black', 56), fill=c, anchor='mm'), INK)), CX - 340, y, t, a, shadow=False)
            place(f, blur_rows(600, 120, 3, 10 + i), CX + 60, y, t, a + .1, shadow=False)
        place(f, bubble(760, 230, BLUE_PALE, 'right'), 560, 1110, t, 2.5)
        tt(f, 205, 1035, "Je ne comprends pas l'étape 2.", 60, 'med', 640, t, 2.7, cps=30, caret=False)
        f.label(CX, 1330, 'TEXTE FLOUTÉ : ILLUSTRATION', 26, t=t, appear=0.8)

class P6(Scene):   # il peut se tromper : vérifier le modèle sur le site du fabricant
    block = 5; cues = [(1.2, 'S3')]
    def draw(self, f, t, dur):
        f.card(CX, 215, 860, 230, 'Il peut se *tromper* de modèle.', 74, t=t, appear=0.0, rot=-1)
        place(f, label_sticker(420, 260, 4), 300, 560, t, 0.3, rot=-3)
        f.label(300, 720, 'NOM DU MODÈLE (flou)', 28, t=t, appear=0.5)
        B = Image.new('RGBA', (780, 440), (0, 0, 0, 0)); d = ImageDraw.Draw(B)
        d.rectangle([0, 0, 779, 439], fill=WHITE, outline=INK, width=5); d.rectangle([0, 0, 779, 70], fill=BLUE)
        for k in range(3): d.ellipse([20 + k * 36, 22, 44 + k * 36, 46], fill=CREAM)
        d.rounded_rectangle([40, 100, 740, 170], 20, fill=CREAM, outline=INK, width=4); d.text((70, 135), 'site du fabricant', font=font('mono', 40), fill=INK, anchor='lm')
        B.alpha_composite(blur_rows(600, 200, 4, 21), (80, 210))
        place(f, B, 520, 1050, t, 0.7, rot=1)
        a = ease_io(prog(t, 1.2, 0.4)); lx = 300 + 300 * a; ly = 560 + 470 * a + 8 * math.sin(t * 2)
        f.put(loupe(90), lx + 40, ly + 40, 0, 1.0, 1.0, False)
        f.card(CX, 1350, 800, 110, 'Vérifie le modèle.', 66, t=t, appear=2.2, rot=0.8)

class P7(Scene):   # sécurité : gaz, électricité, médicament
    block = 6; cues = [(0.5, 'S2'), (1.1, 'S2'), (1.7, 'S2')]
    def draw(self, f, t, dur):
        f.card(CX, 215, 860, 150, 'Sécurité : n’essaie rien', 62, t=t, appear=0.0, rot=-1)
        for i, (g, name) in enumerate(((g_flame, 'Gaz'), (g_plug, 'Électricité'), (g_pills, 'Médicament'))):
            x = 210 + i * 290; a = 0.3 + .6 * i
            card = memo(('sc', i), lambda g=g: _sec_card(g))
            place(f, card, x, 640, t, a, rot=(-2, 1, 2)[i])
            f.text(x, 830, name, 40 if i == 2 else 46, 'black', INK, 280, t=t, appear=a + .1)
            stamp_cross(f, x + 40, 690, t, a + .5, 180, rot=(-6, 4, -3)[i])
        f.stamp(CX, 1010, 'APPELLE UN PRO', CORAL, t=t, appear=2.6, rot=-3, size=76)
        f.card(CX, 1250, 860, 200, 'Un *professionnel*, pas toi.', 76, t=t, appear=3.0, rot=1)
def _sec_card(g):
    S = Image.new('RGBA', (250, 330), (0, 0, 0, 0)); d = ImageDraw.Draw(S); d.rectangle([0, 0, 249, 329], fill=CREAM, outline=INK, width=5)
    g(d, 125, 150, 190, INK); return S

class P8(Scene):
    block = 7; cues = [(0.2, 'S2')]
    def draw(self, f, t, dur):
        gesture_card(f, t, [(g_camera, 'Une photo nette'), (g_tag, 'Le nom du modèle'), (g_bubble, 'Une question simple')], 0.0, coral=2)

SCENES = [P1(), P2(), P3(), P4(), P5(), P6(), P7(), P8()]
