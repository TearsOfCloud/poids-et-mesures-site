"""303 · Gemini Helium : 1 million de tokens, pages et prix. Prix annoncés par Google (blog, 18/12/2026) ; pages et coûts = ESTIMATIONS.
Barres proportionnelles : 0,75 vs 0,6 mot/token ; 1,50 $ vs 7,50 $."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from _pmx import *

RUBRIC = 'bleu'
def fr(x, n=2): return f"{x:.{n}f}".replace('.', ',')
def sh_rect(f, x0, y0, x1, y1, fill, outline=INK, w=5, off=9):
    d = ImageDraw.Draw(f.im, 'RGBA'); d.rectangle([x0 + off, y0 + off, x1 + off, y1 + off], fill=INK + (150,))
    d.rectangle([x0, y0, x1, y1], fill=fill, outline=outline, width=w)
def head(f, t, text, y=215, color=BLUE, seed=4, appear=0.0):
    f.band(540, y, 860, 130, color, t=t, appear=appear, seed=seed)
    tx(f, 540, y + 2, text, 56, 'black', CREAM, 800, 'center', t=t, appear=appear + 0.2, anchor='c')

class S1(Scene):
    block = 0; cues = [(0.05, 'S2'), (1.2, 'S1')]
    def draw(self, f, t, dur):
        tt = t + 0.4
        f.label(300, 190, 'ANNONCE GOOGLE · 18/12/2026', 32, BLUE, CREAM, t=tt, appear=0.0, rot=-1.5)
        f.card(540, 520, 860, 420, "*1 million*\nde tokens", 150, rot=-1.5 + wob(t, .4), appear=0.0, t=tt, hl_delay=0.1, seed=2)
        tx(f, 540, 930, "=", 150, 'black', INK, 400, 'center', t=tt, appear=0.3, anchor='c')
        f.stamp(540, 1150, "? pages ? $", CORAL, t=tt, appear=0.5, rot=-3 + wob(t, .8, 1.5), size=120, w=760)
        f.label(540, 1340, 'GEMINI HELIUM · PRIX DE BASE ANNONCÉ', 30, INK, CREAM, t=tt, appear=0.9, rot=1)

TOK = ["Un", " token", ", c'", "est", " un", " pe", "tit", " mor", "ceau", " de", " texte"]
class S2(Scene):
    block = 1; cues = [(0.6, 'S3'), (1.4, 'S3'), (2.2, 'S3')]
    def draw(self, f, t, dur):
        head(f, t, "L'IA lit des *morceaux*", 215)
        sep = 14 * ease_out(prog(t, 1.2, 1.0)); d = ImageDraw.Draw(f.im, 'RGBA'); fnt = font('black', 58)
        # flux sur lignes de 3-4 morceaux
        lines = [TOK[0:3], TOK[3:6], TOK[6:9], TOK[9:11]]
        for li, ln in enumerate(lines):
            ws = [d.textlength(s.replace(' ', '\u00a0'), font=fnt) + 36 for s in ln]; tot = sum(ws) + sep * (len(ln) - 1)
            x = 540 - tot / 2; y = 460 + li * 150
            for k, (s, w) in enumerate(zip(ln, ws)):
                idx = TOK.index(s) if TOK.count(s) == 1 else li * 3 + k
                a = ease_out(prog(t, 0.2 + 0.15 * (li * 3 + k), 0.2))
                if a > 0:
                    hl = (li * 3 + k) in (1, 7)
                    col = YEL if hl else CREAM
                    sh_rect(f, x, y - 55 + (1 - a) * 20, x + w, y + 55 + (1 - a) * 20, col, w=4, off=7)
                    d.text((x + w / 2, y + (1 - a) * 20), s.strip() if s.strip() else s, font=fnt, fill=INK, anchor='mm')
                x += w + sep
        f.card(540, 1130, 820, 190, "token = petit *morceau*\nde texte", 60, rot=1.2, appear=1.6, t=t, fill=CREAM, seed=5)
        f.label(540, 1330, "ILLUSTRATION · DÉCOUPAGE SIMPLIFIÉ", 30, INK, CREAM, t=t, appear=1.0)

class S3(Scene):
    block = 2; cues = [(0.4, 'S1'), (1.4, 'S1')]
    def draw(self, f, t, dur):
        head(f, t, "mots par token", 215)
        vals = [("ANGLAIS", 0.75, BLUE, 430), ("FRANÇAIS", 0.6, GREEN, 700)]; wmax = 640
        for lab, v, col, y in vals:
            f.text(260, y - 100, lab, 56, 'black', INK, 400, 'left', t=t, appear=0.3 + (y - 430) / 700)
            p = ease_out(prog(t, 0.5 + (y - 430) / 600, 0.6)); sh_rect(f, 100, y - 50, 100 + max(4, wmax * v / 0.75 * p), y + 50, col, w=5)
            tx(f, 100 + wmax * v / 0.75 + 190, y, "≈ " + fr(v).rstrip('0'), 80, 'black', INK, 300, 'center', t=t, appear=1.0 + (y - 430) / 700, anchor='c')
        f.text(540, 960, "moins de mots par token", 56, 'med', INK, 800, 'center', t=t, appear=1.8)
        f.card(540, 1150, 800, 180, "en français : *plus de tokens*\npour le même texte", 56, rot=-1.5, appear=2.2, t=t, seed=7)
        f.stamp(740, 600, "ESTIMATION", CORAL, t=t, appear=0.9, rot=5 + wob(t, 1, 1.6), size=56)
        f.label(540, 1340, "RÈGLE EMPIRIQUE, PAS UN CHIFFRE GOOGLE", 30, INK, CREAM, t=t, appear=2.5)

class S4(Scene):
    block = 3; cues = [(0.3, 'S3'), (1.0, 'S3'), (2.0, 'S3'), (3.0, 'S3')]
    def draw(self, f, t, dur):
        head(f, t, "1 million de tokens en *pages*", 215, GREEN, 5)
        f.label(540, 370, "× 0,6 mot  ÷ 500 mots par page", 34, INK, CREAM, t=t, appear=0.4, rot=0)
        n = 12; q = prog(t, 0.5, 3.3); d = ImageDraw.Draw(f.im, 'RGBA')
        for i in range(n):
            if q * n < i: break
            a = ease_out(clamp(q * n - i)); c, r = i % 4, i // 4
            x0 = 130 + c * 200 + r * 6; y0 = 480 + r * 190 - 18 * (1 - a) - c * 0
            sh_rect(f, x0, y0, x0 + 160, y0 + 160, CREAM, w=4, off=7)
            for k in range(5): d.line([(x0 + 20, y0 + 30 + k * 26), (x0 + 140 - (30 if k == 4 else 0), y0 + 30 + k * 26)], fill=INK + (130,), width=5)
        cnt = int(1200 * ease_io(q))
        f.label(740, 432, "1 FEUILLE = 100 PAGES", 28, INK, CREAM, t=t, appear=1.0, rot=0)
        tx(f, 540, 1130, f"*{cnt:,}*".replace(',', ' ') + " pages", 130, 'black', INK, 860, 'center', t=t, appear=0.2, anchor='c', hl_delay=2.8)
        f.stamp(540, 1290, "ESTIMATION · FRANÇAIS", CORAL, t=t, appear=3.0, rot=-2, size=50)

class S5(Scene):
    block = 4; cues = [(0.4, 'S1'), (1.5, 'S1'), (2.6, 'S4')]
    def draw(self, f, t, dur):
        f.label(400, 180, "PRIX ANNONCÉ PAR GOOGLE · 18/12", 32, BLUE, CREAM, t=t, appear=0.0, rot=-1.5)
        base = 1000; hmax = 440; cols = [(260, "ENTRÉE", 1.5, BLUE, "ce que tu envoies"), (700, "SORTIE", 7.5, INK, "ce que l'IA écrit")]
        d = ImageDraw.Draw(f.im, 'RGBA'); d.line([(100, base), (900, base)], fill=INK, width=6)
        for x, lab, v, col, sub in cols:
            p = ease_out(prog(t, 0.3 + (x > 400) * 0.6, 0.6)); h = hmax * v / 7.5 * p
            sh_rect(f, x - 110, base - h, x + 110, base, col, w=5)
            f.text(x, 390, lab, 64, 'black', INK, 420, 'center', t=t, appear=0.2)
            tx(f, x, base - hmax * v / 7.5 - 70, ("*" if x < 400 else "") + fr(v) + (" $" if x > 400 else " $*"), 80, 'black', INK, 400, 'center', t=t, appear=1.0 + (x > 400) * 0.6, anchor='c', hl_delay=0.3)
            f.label(x, base + 55, sub.upper(), 26, INK, CREAM, t=t, appear=1.2)
        f.text(540, 290, "par million de tokens", 56, 'med', INK, 800, 'center', t=t, appear=0.5)
        f.card(540, 1230, 860, 190, "sortie = *5 fois* plus chère\nque l'entrée", 56, rot=1.2, appear=2.4, t=t, fill=CORAL_PALE if False else CREAM, seed=4)
        f.stamp(540, 1375, "NON RETROUVÉ SUR LA PAGE TARIFS", CORAL, t=t, appear=3.2, rot=-1, size=38, w=880)

class S6(Scene):
    block = 5; cues = [(0.5, 'S1'), (2.5, 'S3'), (5.0, 'S3'), (7.5, 'S3'), (9.5, 'S4')]
    def draw(self, f, t, dur):
        head(f, t, "résumer un livre", 215, BLUE, 4)
        bk = f.cached('bk', lambda: paper_piece(230, 300, CREAM, False, 1, INK)); f.put(bk, 220, 520, -3, 1.0, ease_out(prog(t, 0.2, .15)))
        tx(f, 220, 520, "300\np.", 70, 'black', INK, 200, 'center', t=t, appear=0.3, anchor='c', lead=1.0)
        arrow(f, (360, 520), (620, 520), ease_out(prog(t, 0.8, 0.4)), CORAL, 12, 34)
        sm = f.cached('sm', lambda: paper_piece(170, 220, CREAM, True, 3)); f.put(sm, 760, 520, 3, 1.0, ease_out(prog(t, 1.2, .15)))
        tx(f, 760, 520, "1 000\nmots", 48, 'black', INK, 170, 'center', t=t, appear=1.3, anchor='c', lead=1.0)
        f.label(500, 690, "EXEMPLE · ESTIMATION", 30, INK, CREAM, t=t, appear=1.0)
        lines = [("ENTRÉE · LECTURE", "0,25 M × 1,50 $ = 0,375 $", 3.0), ("SORTIE · RÉSUMÉ", "0,0017 M × 7,50 $ = 0,013 $", 5.6)]
        for i, (a, b, ap) in enumerate(lines):
            y = 860 + i * 190
            f.card(540, y, 860, 150, "", appear=ap, t=t, seed=i + 2)
            f.label(290, y - 62, a, 26, INK, CREAM, t=t, appear=ap + 0.05)
            f.typed(540, y + 14, b, 46, 'monor', INK, t=t, appear=ap + 0.1, cps=22, maxw=800)
        f.card(540, 1230, 760, 190, "total ≈ *0,39 $*", 100, rot=-1.5, appear=8.0, t=t, fill=YEL_PALE if False else CREAM, seed=8, hl_delay=0.1)
        f.label(540, 1370, "250 000 TOKENS LUS · ~1 700 ÉCRITS", 28, INK, CREAM, t=t, appear=8.4)

class S7(Scene):
    block = 6; cues = [(0.4, 'S2'), (3.2, 'S3'), (7.0, 'S1')]
    def draw(self, f, t, dur):
        tx(f, 540, 300, "*pages* × prix", 150, 'black', INK, 900, 'center', t=t + 0.3, appear=0.0, anchor='c', hl_delay=0.1)
        f.text(540, 480, "pages → tokens → dollars", 56, 'med', INK, 800, 'center', t=t, appear=0.8)
        f.card(540, 760, 860, 300, "1 000 petites demandes\n≈ *3,75 $*", 84, rot=-1.5 + wob(t, .3), appear=3.0, t=t, seed=6, hl_delay=0.2)
        f.label(540, 960, "HYPOTHÈSE : 500 TOKENS LUS + 400 ÉCRITS PAR DEMANDE", 26, INK, CREAM, t=t, appear=3.5)
        f.typed(540, 1060, "0,5 M × 1,50 $ + 0,4 M × 7,50 $", 40, 'monor', INK, t=t, appear=3.8, cps=24, maxw=860, align='center')
        f.stamp(540, 1240, "VÉRIFIE LE PRIX", CORAL, t=t, appear=7.0, rot=-2, size=84)
        f.label(540, 1350, "SUR LA PAGE DE TARIFS DE GOOGLE", 30, INK, CREAM, t=t, appear=7.4)

class S8(Scene):
    block = 7; cues = [(0.4, 'S2'), (2.2, 'S3'), (3.4, 'S1')]
    def draw(self, f, t, dur):
        head(f, t, "valable pour l'*API*", 215, BLUE, 4)
        f.card(540, 470, 860, 220, "API = porte d'accès pour\nutiliser l'IA dans un programme", 54, rot=-1, appear=0.6, t=t, seed=3)
        f.card(300, 780, 400, 230, "API\ndéveloppeurs", 56, rot=2, appear=1.5, t=t, fill=GREEN_PALE, seed=5)
        check_mark(f, 300, 940, 90, ease_out(prog(t, 2.0, 0.4))) if False else None
        f.card(740, 780, 400, 230, "appli Gemini\nnon facturée\nau token", 52, rot=-2, appear=2.4, t=t, fill=CREAM, seed=6)
        d = ImageDraw.Draw(f.im, 'RGBA')
        p = ease_out(prog(t, 2.0, 0.4)); f.line([(250, 960), (290, 1000), (370, 920)], GREEN, 16, p)
        f.line([(690, 920), (790, 1010)], CORAL, 16, ease_out(prog(t, 3.0, 0.2))); f.line([(790, 920), (690, 1010)], CORAL, 16, ease_out(prog(t, 3.1, 0.2)))
        f.card(540, 1220, 860, 150, "Ton réflexe : *pages × prix*", 60, rot=1, appear=4.0, t=t, seed=7, hl_delay=0.1)
        f.label(540, 1370, "SOURCE · GOOGLE · 18/12/2026 · PRIX ANNONCÉ", 28, YEL, INK, t=t, appear=4.6, rot=-1)

SCENES = [S1(), S2(), S3(), S4(), S5(), S6(), S7(), S8()]
