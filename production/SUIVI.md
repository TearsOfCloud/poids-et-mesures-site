# Suivi de production vidéo cloud (mis à jour 21/12/2026 22:10 UTC)

## État (22/12/2026 ~11:20 UTC)
- **Terminées, rendues, contrôlées : 281 à 290** → `/mnt/project-files/lot-280-videos-rendues/<n>-*/` (mp4 + voix Kore wav + EXPORT.txt + aperçu png). Toutes 1080×1920, 30 i/s, 53 à 78 s, AAC 48 kHz, −15 LUFS (±0,3), pic −0,7 à −1,3 dBFS.
  | 281 | 71 s | 282 | 71 s | 283 | 78 s | 284 | 75 s | 285 | 72 s |
  |---|---|---|---|---|---|---|---|---|---|
  | 286 | 69 s | 287 | 65 s | 288 | 54 s | 289 | 58 s | 290 | 58 s |
- **En cours** : voix Kore du lot du 21/12 (301-308, scènes déjà écrites dans `production/videos/30x/`, textes corrigés après relecture des sources primaires). Le worker `production/tools/worker.py 301 … 308` assemble, rend et dépose automatiquement.
- Rien n'est publié.
- Important : les processus d'arrière-plan sont coupés quand la session s'arrête ; relancer voix + worker (voir Reprise) et rester en ligne tant que ça tourne.

## Reprise (nouvelle session)
1. `pip install --no-deps qwen-tts num2words && pip install transformers==4.57.3 accelerate==1.12.0 librosa soundfile onnxruntime einops faster-whisper pyloudnorm torch torchaudio scipy` ; module factice `sox.py` vide dans un dossier ajouté à PYTHONPATH ; `HF_HUB_DISABLE_XET=1`.
2. Recréer `/tmp/w/son/outils` = copie de `/mnt/project-files/strategie-medias/poids-et-mesures/son/outils` avec `production/voice/rendre_blocs_clone.py` (lexique enrichi) et `voix-off-animes.json`, plus `/tmp/w/son/test-voix/google-kore-prise1.wav` (référence Kore).
3. Voix : `python3 rendre_blocs_clone.py kore /tmp/w/blocs V282 … V290` (reprend où il s'est arrêté, les blocs faits sont ignorés).
4. Montage : `python3 production/tools/worker.py 282 283 …` (attend les blocs, nettoie, assemble, rend, mixe, dépose dans `/mnt/project-files/lot-280-videos-rendues/`). Chemins en dur /tmp/w : voir `prep_voice.sh`.
5. Moteur : `production/engine/` (`pm_engine.py` dessin, `pm_audio.py` voix/SFX/lit/mixage, `run_video.py` rendu d'une vidéo, `mock_voice.py`).

## Contrôles faits sur 281
1080×1920, 30 i/s, 71 s, AAC 48 kHz, −15 LUFS, pic −1,3 dBFS, sous-titres hors zone de sécurité, footer fixe.

## Limites connues
- Voix non écoutée par Claude (contrôle par transcription Whisper) : à écouter par Tears pour « iCloud », « iPhone ».
- Illustrations dessinées en code (pas de photos réalistes IA) ; captures d'interface recréées et marquées « illustration ».
- Mixage : voix très crêtée, −15 LUFS au lieu de −14.
- Publication : rien publié (outils de publication non utilisés ici).
