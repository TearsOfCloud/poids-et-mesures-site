"""Rend la voix off slide par slide (un bloc = toutes les phrases d'une slide, en une seule génération) avec une voix clonée Qwen3-TTS.
Pourquoi : rendre phrase par phrase casse l'intonation (chaque phrase repart « à neuf ») et les phrases courtes font parfois
fuiter la référence. En bloc, Qwen enchaîne les phrases et place lui-même les respirations.
Usage : python3 rendre_blocs_clone.py <kore|sulafat> <dossier_sortie> B1 M1 ...
Pour chaque bloc : jusqu'à 4 essais, contrôle Whisper (mots manquants ou ajoutés) et débit, on garde le meilleur.
Même référence, même texte, mêmes réglages que rendre_voix_clone.py."""
import hashlib, json, os, re, sys, wave, time, torch, numpy as np, soundfile as sf
from scipy.signal import resample_poly
from num2words import num2words
from qwen_tts import Qwen3TTSModel
from faster_whisper import WhisperModel
from qualite_voix import faux_departs, depuis_vrai_depart
HERE = os.path.dirname(os.path.abspath(__file__)); SON = os.path.abspath(os.path.join(HERE, '..'))
D = os.path.join(SON, 'test-voix') + '/'
REF_S = 11.2
REF_TEXT = ("Une vidéo de soixante secondes, à vingt-cinq images par seconde, ça fait mille cinq cents images. "
            "Quand un outil promet de toutes les corriger en un clic, on a envie de voir comment il s'y prend.")
LEX = {'iCloud': 'aïe Claoud', 'iPhone': 'aï faune', 'Android': 'Androïde', 'Google': 'Gougueul', 'haveibeenpwned': 'have aï bine pownd', 'passkey': 'passe kiie', 'prompt': 'prompte', 'e-mail': 'imèle', 'kilowattheure': 'kilowatt-heure', 'Luccioni': 'Lucioni', 'Claude': 'Claude', 'Wh': 'wattheures', 'Gemini 4': 'Jémini quatre', 'Gemini': 'Jémini', 'benchmarks': 'bènnchemarques', 'Vals Index': 'Valse Index', 'Anthropic': 'Anne-tropique', 'GPT-6': 'G P T six', 'Opus 5': 'Opus cinq', 'ChatGPT': 'Tchat G P T', 'GPT': 'G P T', 'OpenAI': 'Open A I', 'Mistral AI': 'Mistral A I', 'IA': 'I A', 'Qwen3-TTS': 'Quen trois T T S', 'Haiku': 'Aïkou', '5.5': 'cinq point cinq', 'PDF': 'P D F', 'Markdown': 'Marque daoune', 'Awitec': 'Awitek', 'API': 'A P I', 'PhotoCraft': 'Photo Craft', 'GitHub': 'Guit Hub', 'ArtCraft': 'Art Craft', 'Adobe': 'Adobé', 'Word': 'Ouerd', 'AI Act': 'A I Acte'}
GEN = dict(do_sample=True, temperature=0.6, top_p=0.85, top_k=30, repetition_penalty=1.05)
ESSAIS, BON = 4, 0.06  # on s'arrête dès qu'un essai a moins de 6 % d'écart
def lex(t):
    for k in sorted(LEX, key=len, reverse=True): t = t.replace(k, LEX[k])
    return t
def norm(s):
    s = re.sub(r'\d+', lambda m: num2words(int(m.group()), lang='fr'), s.lower().replace("'", ' ').replace('-', ' '))
    s = re.sub(r'\bi a\b', 'ia', s); s = re.sub(r'\bg p t\b', 'gpt', s); s = re.sub(r'\ba i\b', 'ai', s)
    return re.findall(r"[a-zàâçéèêëîïôûùüÿœ]+", s)
def wer(a, b):
    p = list(range(len(b) + 1))
    for i, x in enumerate(a, 1):
        c = [i]
        for j, y in enumerate(b, 1): c.append(min(p[j] + 1, c[j - 1] + 1, p[j - 1] + (x != y)))
        p = c
    return p[-1] / max(1, len(a))
def plus_long_silence(x, sr):
    act = np.convolve(np.abs(x) > 10 ** (-45 / 20), np.ones(int(.02 * sr)), 'same') > 0
    i = np.where(act)[0]
    return float(np.diff(i).max() / sr) if len(i) > 1 else 0.0

voix, out, vids = sys.argv[1], sys.argv[2], sys.argv[3:]; os.makedirs(out, exist_ok=True)
VO = json.load(open(os.path.join(HERE, 'voix-off-animes.json')))
blocs = []
for v in vids:
    for role, ls in VO['videos'][v]['blocks']:
        t = ' '.join(lex(l) for l in ls)
        if t not in blocs: blocs.append(t)
w = wave.open(D + f"google-{voix}-prise1.wav"); sr0 = w.getframerate()
ref = np.frombuffer(w.readframes(int(REF_S * sr0)), dtype=np.int16).astype(np.float32) / 32768
m = Qwen3TTSModel.from_pretrained("Qwen/Qwen3-TTS-12Hz-1.7B-Base", device_map="cpu", dtype=torch.float32)
prompt = m.create_voice_clone_prompt(ref_audio=(ref, sr0), ref_text=REF_TEXT)
asr = WhisperModel('small', device='cpu', compute_type='int8')
rapport = {}; t0 = time.time()
for bi, t in enumerate(blocs):
    h = hashlib.sha1(t.encode()).hexdigest()[:16]
    if os.path.exists(os.path.join(out, h + '.wav')): continue
    mots = len(norm(t)); attendu = mots / 2.5  # ~150 mots/min
    best = None; essais = []
    for k in range(0, ESSAIS, 2):  # deux essais du même bloc par génération
        torch.manual_seed(11 + 100 * bi + k)
        ws, sr = m.generate_voice_clone(text=[t, t], language=["French"] * 2, voice_clone_prompt=prompt,
                                        max_new_tokens=int(attendu * 12 * 1.8) + 60, **GEN)
        for x in ws:
            x = np.asarray(x, dtype=np.float32)
            y = resample_poly(x, 2, 3).astype(np.float32) if sr == 24000 else resample_poly(x, 16000, sr).astype(np.float32)
            segs, _ = asr.transcribe(y, language='fr'); txt = ' '.join(s.text for s in segs)
            e = wer(norm(t), norm(txt)); d = len(x) / sr; sil = plus_long_silence(x, sr)
            x2 = depuis_vrai_depart(x.astype(float), sr)  # même prise sans les parasites de tête : révèle les bégaiements
            y2 = resample_poly(x2, 2, 3).astype(np.float32) if sr == 24000 else resample_poly(x2, 16000, sr).astype(np.float32)
            segs2, _ = asr.transcribe(y2, language='fr'); e = max(e, wer(norm(t), norm(' '.join(s_.text for s_ in segs2))))
            # pénalités : débit anormal (fuite de la référence, bégaiement) et trou de plus d'une seconde
            fd = [f for f in faux_departs(x.astype(float), sr) if f[2] >= .03 and f[0] > .06]  # bégaiement : « tu tu t'en sers »
            score = e + max(0, d / attendu - 1.45) + max(0, 0.75 - d / attendu) + (0.1 if sil > 1.0 else 0) + 0.2 * len(fd)
            essais.append(dict(wer=round(e, 3), duree_s=round(d, 2), silence_max_s=round(sil, 2), faux_departs=fd, score=round(score, 3), asr=txt))
            if best is None or score < best[0]: best = (score, x, sr)
        if best[0] <= BON: break
    sf.write(os.path.join(out, h + '.wav'), best[1], best[2])
    rapport[h] = dict(texte=t, essais=essais, retenu=min(range(len(essais)), key=lambda i: essais[i]['score']))
    print(bi + 1, '/', len(blocs), 'essais', len(essais), 'score', round(best[0], 3), round(time.time() - t0), 's', flush=True)
    json.dump(rapport, open(os.path.join(out, 'controle-blocs.json'), 'w'), ensure_ascii=False, indent=1)
json.dump({hashlib.sha1(t.encode()).hexdigest()[:16]: t for t in blocs}, open(os.path.join(out, 'index.json'), 'w'), ensure_ascii=False, indent=1)
print("FIN", flush=True)
