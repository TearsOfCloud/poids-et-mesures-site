#!/bin/bash
# usage: prep_voice.sh N  -> /tmp/w/voice/N/voice.wav + voice.json
N=$1; export PYTHONPATH=/tmp/w/fakesox HF_HUB_DISABLE_XET=1
cd /tmp/w/son/outils
rm -rf /tmp/w/b/$N; mkdir -p /tmp/w/b/$N/raw
python3 - $N <<'P'
import sys,json,re,hashlib,shutil
idx={}
sys.path.insert(0,'/home/user/poids-et-mesures-site/production/engine')
import pm_audio as A
n=sys.argv[1]; lex=A.load_lex('/tmp/w/son/outils/rendre_blocs_clone.py')
for p in json.load(open('/tmp/w/paras.json'))[n]:
    sents=[s for s in re.split(r'(?<=[.?!:])\s+',p) if s]
    h=hashlib.sha1(' '.join(lex(s) for s in sents).encode()).hexdigest()[:16]
    idx[h]=' '.join(lex(s) for s in sents)
    shutil.copy(f'/tmp/w/blocs/{h}.wav',f'/tmp/w/b/{n}/raw/{h}.wav')
json.dump(idx,open(f'/tmp/w/b/{n}/raw/index.json','w'),ensure_ascii=False)
P
python3 nettoyer_debut_blocs.py /tmp/w/b/$N/raw /tmp/w/b/$N/clean >/tmp/w/b/$N/n.log 2>&1
python3 deplop.py /tmp/w/b/$N/clean /tmp/w/b/$N/final >/tmp/w/b/$N/d.log 2>&1
python3 /home/user/poids-et-mesures-site/production/engine/pm_audio.py voice $N /tmp/w/b/$N/final /tmp/w/paras.json /tmp/w/voice/$N
