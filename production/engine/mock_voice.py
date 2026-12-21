"""Voix factice (durées estimées) pour développer les plans avant que la vraie voix Kore existe. Usage: python3 mock_voice.py <n> <paras.json> <sortie.json>"""
import json, sys, re
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from pm_audio import chunk_subs
n, paras, out = sys.argv[1], json.load(open(sys.argv[2]))[sys.argv[1]], sys.argv[3]
t = 0.15; blocks = []; words = []
for i, p in enumerate(paras):
    ws = p.split(); d = len(ws) / 2.45; blocks.append(dict(i=i, start=round(t, 3), end=round(t + d, 3), text=p))
    for j, w in enumerate(ws): words.append((w, t + d * j / len(ws), t + d * (j + 1) / len(ws)))
    t += d + 0.55
json.dump(dict(n=int(n), duration=round(blocks[-1]['end'] + .2, 3), blocks=blocks, subs=chunk_subs(words), words=[[w, a, b] for w, a, b in words], mock=True), open(out, 'w'), ensure_ascii=False, indent=1)
