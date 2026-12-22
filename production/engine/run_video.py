"""Rend une vidéo complète : python3 run_video.py <n> [--voice voice.json] [--stills t1,t2,..] [--out dossier] [--nomusic]
Cherche production/videos/<n>/scenes.py exposant SCENES (liste d'instances Scene), RUBRIC ('bleu'|'corail'|'vert').
Produit <out>/<n>-silent.mp4, <n>-cues.json, <n>-audio.wav et le final <n>-final.mp4 (voix + SFX + lit, -14 LUFS)."""
import argparse, importlib.util, json, os, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import pm_engine as E, pm_audio as A
ap = argparse.ArgumentParser(); ap.add_argument('n'); ap.add_argument('--voice'); ap.add_argument('--stills'); ap.add_argument('--out', default='/tmp/w/out'); ap.add_argument('--nomusic', action='store_true')
a = ap.parse_args(); os.makedirs(a.out, exist_ok=True)
spec = importlib.util.spec_from_file_location('scenes_' + a.n, os.path.join(HERE, '..', 'videos', a.n, 'scenes.py')); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
voice = json.load(open(a.voice or f'/tmp/w/voice/{a.n}/voice.json')); scenes = m.SCENES
for i, s in enumerate(scenes):
    if s.block is None: s.block = i
if a.stills:
    E.render_video(scenes, voice, os.path.join(a.out, f'{a.n}-still'), stills=[float(x) for x in a.stills.split(',')]); sys.exit()
sil = os.path.join(a.out, f'{a.n}-silent.mp4'); vj = a.voice or f'/tmp/w/voice/{a.n}/voice.json'
if os.path.exists(sil) and os.path.getmtime(sil) > os.path.getmtime(vj): dur = voice['duration'] + 0.5   # rendu déjà fait pour cette voix
else: dur = E.render_video(scenes, voice, sil, getattr(m, 'RUBRIC', 'bleu'))
cues = E.cues_of(scenes, voice); json.dump(cues, open(os.path.join(a.out, f'{a.n}-cues.json'), 'w'))
vw = os.path.join(os.path.dirname(a.voice or f'/tmp/w/voice/{a.n}/voice.json'), 'voice.wav')
if os.path.exists(vw) and not voice.get('mock'):
    aw = os.path.join(a.out, f'{a.n}-audio.wav'); A.mix(vw, cues, aw, music=not a.nomusic)
    fin = os.path.join(a.out, f'{a.n}-final.mp4')
    # niveau : mesure EBU R128, gain linéaire vers -14 LUFS puis limiteur à -1,5 dBTP
    r = subprocess.run(['ffmpeg', '-hide_banner', '-i', aw, '-af', 'ebur128', '-f', 'null', '-'], capture_output=True, text=True)
    meas = float(r.stderr[r.stderr.rindex('I:') + 2:].split('LUFS')[0]); gain = -14.0 - meas
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', sil, '-i', aw, '-filter_complex', f'[1:a]volume={gain:.2f}dB,alimiter=limit=0.84:attack=3:release=60:level=false[a]', '-map', '0:v', '-map', '[a]',
                    '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-ar', '48000', '-shortest', fin], check=True); print('FINAL', fin, round(dur, 1), 's', 'gain', round(gain, 1))
else: print('silent only', sil, round(dur, 1), 's (voix réelle absente)')
