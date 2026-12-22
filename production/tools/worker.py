import json,re,hashlib,os,sys,time,subprocess,shutil,glob
sys.path.insert(0,'/home/user/poids-et-mesures-site/production/engine')
import pm_audio as A
lex=A.load_lex('/tmp/w/son/outils/rendre_blocs_clone.py'); paras=json.load(open('/tmp/w/paras.json'))
L='/mnt/project-files/00-A-ECOUTER/280-LOT-10-VIDEOS-MOTION/'; DEST='/mnt/project-files/lot-280-videos-rendues/'
def hashes(n):
    out=[]
    for p in paras[n]:
        sents=[s for s in re.split(r'(?<=[.?!:])\s+',p) if s]
        out.append(hashlib.sha1(' '.join(lex(s) for s in sents).encode()).hexdigest()[:16])
    return out
def ready(n): return all(os.path.exists(f'/tmp/w/blocs/{h}.wav') for h in hashes(n))
def deliver(n):
    v=json.load(open(f'/tmp/w/voice/{n}/voice.json'))
    if int(n)>=301:
        m=json.load(open('/tmp/w/lot21_map.json')); slug=os.path.basename(m[n].rstrip('/')); d='/home/user/poids-et-mesures-site/'+m[n]; name=f'{n}-{slug.replace("2026-12-21-","")}'
        dst='/mnt/project-files/lot-2026-12-21-videos-rendues/'+name; os.makedirs(dst,exist_ok=True); src=d+'70-export.txt'
    else:
        d=glob.glob(L+n+'-*')[0]; name=os.path.basename(d); dst=DEST+name; os.makedirs(dst,exist_ok=True); src=d+'/EXPORT.txt'
    shutil.copy(f'/tmp/w/out/{n}-final.mp4',f'{dst}/{name}.mp4')
    shutil.copy(f'/tmp/w/voice/{n}/voice.wav',f'{dst}/{name}-voix-kore.wav')
    t=open(src).read().rstrip()+f"\n\nFORMAT : 9:16 1080x1920, {v['duration']:.0f} s, voix Kore (clone Qwen3-TTS, rendu cloud), SFX et lit musical generes par code (libres de droits).\nSTATUT : video rendue et controlee (22/12/2026) ; non publiee. Texte dit corrige apres relecture des sources primaires : voir 10-script-reel.md du dossier lots/.\n"
    open(f'{dst}/{name}-EXPORT.txt','w').write(t)
    shutil.copy(f'/tmp/w/out/{n}-sheet.png',f'{dst}/{name}-apercu.png')
def sheet(n):
    v=json.load(open(f'/tmp/w/voice/{n}/voice.json')); ts=[0.5]+[b['start']+2.5 for b in v['blocks'][1:]]
    ims=[]
    from PIL import Image
    for t in ts:
        subprocess.run(['ffmpeg','-y','-loglevel','error','-ss',str(min(t,v['duration']-0.3)),'-i',f'/tmp/w/out/{n}-final.mp4','-frames:v','1','-vf','scale=270:-1',f'/tmp/w/out/t.png'])
        ims.append(Image.open('/tmp/w/out/t.png').copy())
    S=Image.new('RGB',(270*len(ims),480));[S.paste(im,(i*270,0)) for i,im in enumerate(ims)]; S.save(f'/tmp/w/out/{n}-sheet.png')
todo=sys.argv[1:] or [str(i) for i in range(281,291)]
for n in todo:
    while not ready(n): time.sleep(20)
    if not os.path.exists(f'/tmp/w/out/{n}-final.mp4'):
        if not os.path.exists(f'/tmp/w/voice/{n}/voice.json') or os.path.getmtime(f'/tmp/w/voice/{n}/voice.json')<os.path.getmtime('/tmp/w/paras.json')-86400: subprocess.run(['/tmp/w/prep_voice.sh',n],check=True)
        
        subprocess.run(['nice','-n','5','python3','/home/user/poids-et-mesures-site/production/engine/run_video.py',n,'--out','/tmp/w/out'],check=True)
    sheet(n); deliver(n); print('DELIVERED',n,flush=True)
