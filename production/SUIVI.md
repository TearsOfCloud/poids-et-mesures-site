# Suivi de production vidéo cloud (mis à jour 21/12/2026 22:10 UTC)

## État (22/12/2026 ~16:45 UTC) : 18 vidéos terminées, rien en cours
- **281 à 290** → `/mnt/project-files/lot-280-videos-rendues/<n>-*/` ; **301 à 308 (lot du 21/12)** → `/mnt/project-files/lot-2026-12-21-videos-rendues/<n>-*/`. Chaque dossier : mp4 + voix Kore wav + EXPORT.txt (titre, description, légende, hashtags, format, statut) + aperçu png.
- Contrôles : 1080×1920, 30 i/s, AAC 48 kHz, −15 LUFS (±0,3), pic −0,7 à −1,3 dBFS ; durées 54-78 s (max 90).
  | 281 | 71 s | 282 | 71 s | 283 | 78 s | 284 | 75 s | 285 | 72 s |
  |---|---|---|---|---|---|---|---|---|---|
  | 286 | 69 s | 287 | 65 s | 288 | 54 s | 289 | 58 s | 290 | 58 s |
  | 301 | 75 s | 302 | 78 s | 303 | 74 s | 304 | 74 s | 305 | 73 s |
  | 306 | 78 s | 307 | 69 s | 308 | 71 s | | | | |
- **Rien n'est publié.** Prochaine étape naturelle : programmer (Facebook seulement via Meta Business Suite si Tears l'a confirmé encore valable ; TikTok/YouTube/IG via Codex ou Tears), puis nouvelle veille et nouveau lot.
- **À écouter par Tears** (contrôle par transcription seulement) : « iCloud », « iPhone », « Anthropic », « Gemini », « OpenAI » (transcrit « open eyes » une fois), « PIRG », « CNIL », « Cogentic », « Helium », « Muse Glimmer ».
- **Fiabilité des textes (lot 21/12)** : textes dits corrigés avant la voix (voir `lots/2026-12-21-*/10-script-reel.md`) ; 70-export.txt, 40-legendes.md, 60-motion-plan.md et 20-carrousel.md de ces lots n'ont PAS tous été réalignés sur les textes corrigés (301 : « décide sans te le dire », « x16 » ; 302 : « vérifie mieux »). À relire avant toute publication des légendes.
- Les processus d'arrière-plan sont coupés quand la session s'arrête : relancer voix + worker (voir Reprise) et rester en ligne.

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
