# Lot du 05/12/2026 : lire le nom d'un modèle d'IA ouvert (exemple : Qwen4-35B-A3B)

## Sujet
Le 4 décembre 2026, Hugging Face publie, avec l'équipe Qwen d'Alibaba, la sortie du modèle Qwen4-35B-A3B (licence Apache-2.0, texte + image + vidéo en entrée, texte en sortie, fenêtre de 1 million de tokens). Pour un débutant, le vrai intérêt est de savoir lire ce qu'on voit sur la page d'un modèle ouvert : « 35B », « A3B » (le billet dit environ 3,8 milliards de paramètres actifs), « Mixture-of-Experts », les versions Q4/Q6/Q8, et un réglage utile : l'effort de réflexion (`reasoning_effort` : xhigh, high, low, off ; high par défaut).
Angle débutant : « 35B-A3B, ça veut dire quoi ? », puis comment choisir un fichier et ce que le billet ne dit pas (la mémoire nécessaire).

## Pourquoi aujourd'hui
Billet du 04/12/2026, sortie de la veille de ce lot. Jamais traité : « Qwen4 », « mixture », « quantification », « GGUF » absents de `lots/` et `content/` hors une mention de Qwen3.8 27B dans le lot du 02/11 (autre sujet) et un mot dans le glossaire (35 mots). Pas le MacBook Pro. Pas de rumeur : sortie documentée, poids publics, licence indiquée. Écartés : Nvidia / Jensen Huang (personne nommée, enquête, géopolitique), NSA et cryptographie (rumeur ; source primaire introuvable), deepfake et élection (élections), jouets IA Amazon (contenu sensible pour des enfants), mid-conversation Gemini API (outil de développeur, pas pour débutant), revenus OpenAI (rumeur « reportedly »), billet Google « novembre » (déjà couvert en partie par des lots Gemini ; bilan de 16 annonces).

## Sources
| Nom | URL | Date | Type |
|---|---|---|---|
| Hugging Face, blog, « Welcome Qwen 4: Cutting-edge intelligence on-device » (équipe Hugging Face avec l'équipe Qwen d'Alibaba) | https://huggingface.co/blog/qwen4 | 2026-12-04 | primaire (annonce de sortie par l'éditeur du hub, avec fiche modèle) |

Consultée le 2026-12-05 via WebFetch (deux lectures, résumé du texte par l'outil, pas le HTML brut ; les chiffres ci-dessous sont ceux rapportés par l'outil, à recontrôler contre la page avant la voix). La fiche modèle complète (model card) n'a pas été ouverte.

## Faits utilisés (tous tirés du billet)
- Modèle Qwen4-35B-A3B, équipe Qwen d'Alibaba ; licence Apache-2.0 ; entrées texte, image, vidéo ; sortie texte ; contexte natif de 1 million de tokens.
- Architecture Mixture-of-Experts : environ 35 milliards de paramètres « principaux », environ 3,8 milliards actifs par token, environ 20,5 milliards dans une table d'embeddings par couche (PLE), environ 56 milliards au total. 256 experts ; 8 experts + 1 expert partagé traitent chaque token.
- Versions fournies : BF16, FP8, OMLX, GGUF ; GGUF en Q4_K_M (4 bits), Q6_K (6 bits), Q8_0 (8 bits).
- Effort de réflexion : « xhigh », « high », « low », « off » ; « high » par défaut.
- Compatibilité le jour de sortie : transformers, llama.cpp, vLLM, SGLang, MLX, etc. Exemple llama.cpp : `llama serve -hf ggml-org/Qwen4-35B-A3B-GGUF:Q6_K`.
- Mesure rapportée : génération environ 22 % plus rapide avec la prédiction MTP, version Q4, sur un Apple Silicon M5.
- Perf serveur (une carte H200 141 Go) : environ 330 tokens/s pour une requête (vLLM). Réservé au carrousel, avec « mesuré par l'équipe du billet ».
- Le billet qualifie le modèle de « modèle de taille moyenne de bonne qualité pour un usage local ». Aucun score chiffré de benchmark dans le texte (seulement un graphique) : n'en citer aucun.

## Points incertains / à ne pas dire
- Le billet ne donne ni mémoire minimale ni taille de fichier pour les versions GGUF. Ne pas dire « tourne sur ton PC / ton téléphone ». Dire : « le billet ne le dit pas, regarde la taille du fichier sur la page ».
- « A3B » : le nom dit 3, le billet dit environ 3,8 milliards actifs. Dire « environ 3 à 4 milliards ».
- Explications générales (hors billet, à signaler comme repères généraux, pas comme faits du billet) : un paramètre = un réglage interne du modèle ; plus de bits = fichier plus lourd et plus fidèle ; Apache-2.0 = licence permissive (usage, y compris commercial, avec conditions à lire). À relire avant diffusion.
- Aucune comparaison avec ChatGPT, Claude, Gemini ou Le Chat : le billet n'en fait pas. Pas de classement.
- Rien testé par nous.
