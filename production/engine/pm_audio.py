"""Audio Poids & Mesures : assemblage de la voix (blocs Kore), sous-titres mot à mot, SFX synthétisés, lit musical généré, mixage -14 LUFS.
Tout est généré par code (aucune musique tierce) : libre de droits par construction.
Usage voix : python3 pm_audio.py voice <n> <dossier_blocs_nettoyes> <paras.json> <dossier_sortie>
Usage mix  : python3 pm_audio.py mix <voice.wav> <cues.json> <sortie_audio.wav>"""
import difflib, json, os, re, sys, hashlib
import numpy as np, soundfile as sf
from scipy.signal import resample_poly

SR = 48000

# ---------- SFX synthétisés (très bas niveau, sobres) ----------
def _env(n, a=0.002, d=0.06):
    t = np.arange(n) / SR; return np.minimum(t / a, 1) * np.exp(-t / d)
def sfx(name):
    rng = np.random.default_rng(abs(hash(name)) % 1000 + 1)
    if name == 'S1':   # clic de papier léger
        n = int(.06 * SR); x = rng.normal(0, 1, n) * _env(n, .001, .012); x = np.diff(x, prepend=0) * 1.5; return x * .30
    if name == 'S2':   # tampon sourd
        n = int(.28 * SR); t = np.arange(n) / SR; x = np.sin(2 * np.pi * 62 * t * (1 - .4 * t)) * _env(n, .002, .08) + rng.normal(0, .25, n) * _env(n, .001, .02); return x * .55
    if name == 'S3':   # trait de surligneur : bruit filtré qui glisse
        n = int(.35 * SR); x = rng.normal(0, 1, n); k = np.ones(40) / 40; x = np.convolve(x, k, 'same'); x = np.diff(x, prepend=0) * 9
        e = np.minimum(np.arange(n) / (.05 * SR), 1) * np.minimum((n - np.arange(n)) / (.08 * SR), 1); return x * e * .30
    if name == 'S4':   # pop doux
        n = int(.12 * SR); t = np.arange(n) / SR; return np.sin(2 * np.pi * (420 + 500 * np.exp(-t * 40)) * t) * _env(n, .002, .03) * .35
    if name == 'S5':   # whoosh de papier court
        n = int(.30 * SR); x = rng.normal(0, 1, n); k = np.ones(25) / 25; x = np.convolve(x, k, 'same')
        e = np.sin(np.pi * np.arange(n) / n) ** 2; return x * e * 2.2 * .30
    raise KeyError(name)

def music_bed(dur, seed=5):
    """Lit discret généré : accords de sinus lents (La mineur / Fa), tremolo doux. Pas d'échantillon externe."""
    t = np.arange(int(dur * SR)) / SR; x = np.zeros_like(t)
    chords = [(110.0, 164.8, 220.0, 261.6), (87.3, 130.8, 174.6, 220.0), (98.0, 146.8, 196.0, 246.9), (110.0, 164.8, 220.0, 329.6)]
    seg = 8.0
    for i, ch in enumerate(chords * int(dur / (seg * 4) + 2)):
        a, b = i * seg, (i + 1) * seg
        if a >= dur: break
        m = (t >= a - 1) & (t < b + 1); tt = t[m]
        env = np.clip((tt - (a - 1)) / 1.0, 0, 1) * np.clip(((b + 1) - tt) / 1.0, 0, 1)
        for f in ch: x[m] += np.sin(2 * np.pi * f * tt + f) * env * (0.5 if f < 150 else 0.3)
    x *= 0.6 + 0.4 * np.sin(2 * np.pi * 0.11 * t)
    return x / (np.abs(x).max() + 1e-9) * 0.25

def mix(voice_wav, cues, out_wav, music=True):
    v, sr = sf.read(voice_wav); v = v if v.ndim == 1 else v.mean(1)
    if sr != SR: v = resample_poly(v, SR, sr)
    n = len(v) + int(0.5 * SR); y = np.zeros(n); y[:len(v)] += v
    rms_v = np.sqrt(np.mean(v ** 2) + 1e-12)
    if music:
        m = music_bed(n / SR + 1); m = m[:n]; m = np.pad(m, (0, n - len(m)))
        # lit à -20 dB sous la voix, coupé au dernier plan (fondu 1,5 s avant la fin de la voix)
        m *= rms_v / (np.sqrt(np.mean(m ** 2)) + 1e-12) * 0.10
        end = len(v) - int(1.0 * SR); fade = int(1.5 * SR); m[max(0, end):] *= 0
        if end > fade: m[end - fade:end] *= np.linspace(1, 0, fade)
        m[:int(.8 * SR)] *= np.linspace(0, 1, int(.8 * SR)); y += m
    for t, name in cues:
        s = sfx(name) * rms_v * 1.4; i = int(t * SR)
        if 0 <= i < n: y[i:i + len(s)] += s[:n - i]
    sf.write(out_wav, np.clip(y, -1, 1).astype(np.float32), SR)

# ---------- voix ----------
def _norm(s):
    s = s.lower().replace("'", ' ').replace('-', ' ').replace('’', ' ')
    return re.findall(r"[a-zàâçéèêëîïôûùüÿœ0-9]+", s)

def _trim(x, sr, thr_db=-45, keep=0.06):
    a = np.abs(x) > 10 ** (thr_db / 20); idx = np.where(np.convolve(a, np.ones(int(.02 * sr)), 'same') > 0)[0]
    if len(idx) == 0: return x
    return x[max(0, idx[0] - int(keep * sr)): idx[-1] + int(keep * sr)]

def chunk_subs(words, maxc=22):
    """words: [(texte_affiché, t0, t1)] -> sous-titres de 2 lignes max (~44 car.)."""
    subs, cur = [], []
    def flush():
        if cur: subs.append(dict(t0=cur[0][1], t1=cur[-1][2], text=' '.join(w[0] for w in cur)))
    for w in words:
        tentative = ' '.join(x[0] for x in cur + [w])
        if cur and (len(tentative) > maxc * 2 or cur[-1][0][-1:] in '.?!:' and len(' '.join(x[0] for x in cur)) > 12):
            flush(); cur.clear()
        cur.append(w)
    flush()
    for i, s in enumerate(subs):  # tenir le sous-titre jusqu'au suivant (max 0,3 s)
        nxt = subs[i + 1]['t0'] if i + 1 < len(subs) else s['t1'] + .3
        s['t1'] = min(nxt, s['t1'] + .3)
        ws = [w for w in re.findall(r"[^\s]+", s['text']) if len(re.sub(r'\W', '', w)) >= 6]
        s['hl'] = re.sub(r'[^\wàâçéèêëîïôûùüÿœ-]', '', max(ws, key=len)) if ws else None
    return subs

def assemble(n, blocs_dir, paras_json, out_dir, lex, pause=0.55):
    from faster_whisper import WhisperModel
    import pyloudnorm as pyln
    os.makedirs(out_dir, exist_ok=True)
    paras = json.load(open(paras_json))[str(n)]
    asr = WhisperModel('small', device='cpu', compute_type='int8'); meter = pyln.Meter(SR)
    pieces, blocks, words_all, t = [], [], [], 0.0
    for i, p in enumerate(paras):
        sents = [s for s in re.split(r'(?<=[.?!:])\s+', p) if s]
        h = hashlib.sha1(' '.join(lex(s) for s in sents).encode()).hexdigest()[:16]
        # même découpage/lexique que rendre_blocs_clone.py : lex appliqué phrase par phrase puis jointure
        f = os.path.join(blocs_dir, h + '.wav')
        if not os.path.exists(f): raise SystemExit(f'bloc manquant {n}/{i}: {f}')
        x, sr = sf.read(f); x = x if x.ndim == 1 else x.mean(1)
        x = resample_poly(x, SR, sr) if sr != SR else x; x = _trim(x, SR)
        l = meter.integrated_loudness(x); x = pyln.normalize.loudness(x, l, -20.0)
        x = np.clip(x, -0.98, 0.98); fi = int(.012 * SR); x[:fi] *= np.linspace(0, 1, fi); x[-fi:] *= np.linspace(1, 0, fi)
        segs, _ = asr.transcribe(resample_poly(x, 1, 3).astype(np.float32), language='fr', word_timestamps=True)
        W = [(w.word.strip(), w.start, w.end) for s in segs for w in s.words]
        known = p.split(); kn = [_norm(w) for w in known]; wn = [_norm(w[0]) for w in W]
        flat_k = [(j, tok) for j, ts in enumerate(kn) for tok in ts]; flat_w = [(j, tok) for j, ts in enumerate(wn) for tok in ts]
        sm = difflib.SequenceMatcher(None, [a[1] for a in flat_k], [b[1] for b in flat_w], autojunk=False); tm = {}
        for a, b, size in sm.get_matching_blocks():
            for q in range(size): tm.setdefault(flat_k[a + q][0], flat_w[b + q][0])
        dur_b = len(x) / SR; kw = []
        for j, w in enumerate(known):   # temps des mots du texte connu : appariés ou interpolés
            if j in tm: kw.append([w, W[tm[j]][1], W[tm[j]][2]])
            else: kw.append([w, None, None])
        for j in range(len(kw)):
            if kw[j][1] is None:
                a = next((k for k in range(j - 1, -1, -1) if kw[k][1] is not None), None); b = next((k for k in range(j + 1, len(kw)) if kw[k][1] is not None), None)
                lo = kw[a][2] if a is not None else 0.0; hi = kw[b][1] if b is not None else dur_b
                gap = [k for k in range(a + 1 if a is not None else 0, b if b is not None else len(kw)) if kw[k][1] is None]
                step = (hi - lo) / (len(gap) + 0); pos = gap.index(j); kw[j][1] = lo + step * pos; kw[j][2] = lo + step * (pos + 1)
        start = t + (0.15 if i == 0 else 0.0)
        pieces.append((start, x)); blocks.append(dict(i=i, start=round(start, 3), end=round(start + dur_b, 3), text=p))
        words_all += [(w, start + a, start + b) for w, a, b in kw]
        t = start + dur_b + pause
    total = blocks[-1]['end']; y = np.zeros(int((total + .2) * SR))
    for s, x in pieces: y[int(s * SR): int(s * SR) + len(x)] += x
    sf.write(os.path.join(out_dir, 'voice.wav'), y.astype(np.float32), SR)
    info = dict(n=n, duration=round(total + .2, 3), blocks=blocks, subs=chunk_subs(words_all),
                words=[[w, round(a, 3), round(b, 3)] for w, a, b in words_all])
    json.dump(info, open(os.path.join(out_dir, 'voice.json'), 'w'), ensure_ascii=False, indent=1)
    print(n, 'durée', info['duration'], 's', len(blocks), 'blocs')

def load_lex(path):
    import ast
    src = open(path).read(); tree = ast.parse(src)
    for node in tree.body:
        if isinstance(node, ast.Assign) and getattr(node.targets[0], 'id', '') == 'LEX': LEX = ast.literal_eval(node.value)
    def lex(t):
        for k in sorted(LEX, key=len, reverse=True): t = t.replace(k, LEX[k])
        return t
    return lex

if __name__ == '__main__':
    if sys.argv[1] == 'voice':
        assemble(int(sys.argv[2]), sys.argv[3], sys.argv[4], sys.argv[5], load_lex(os.environ.get('PM_RENDRE_BLOCS', '/tmp/w/son/outils/rendre_blocs_clone.py')))
    elif sys.argv[1] == 'mix':
        mix(sys.argv[2], [tuple(c) for c in json.load(open(sys.argv[3]))], sys.argv[4])
