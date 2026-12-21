# Lot du 12/12/2026 : ChatGPT peut maintenant écouter un audio et regarder une vidéo directement

## Sujet
Le 11 décembre 2026, OpenAI présente GPT-6.3 Astra. Selon la page de présentation, c'est la première fois que ses modèles « perçoivent le mouvement et le son directement » : jusqu'ici, ils passaient par des outils (transcrire la parole, extraire des images fixes). Désormais le son est traité directement, comme le texte et les images, ce qui permet (selon OpenAI) de capter le ton d'une voix ou des bruits de fond qu'un texte transcrit ne contient pas, et, en vidéo, des mouvements trop fins pour des images fixes et le lien entre ce qu'on entend et ce qu'on voit.
Angle débutant : tu peux déposer un audio ou une vidéo dans ChatGPT et poser une question dessus ; ce que ça change par rapport à une simple transcription ; un test simple à faire soi-même pour vérifier, et un réflexe de vie privée.

## Pourquoi aujourd'hui
Page publiée le 11/12/2026 (déploiement « à partir d'aujourd'hui »). Sujet jamais traité : recherche « Astra », « audio », « vidéo » dans `lots/` et `content/` : seul le lot du 27/11 mentionne GPT-6.2 (quotas et erreur de facturation), autre sujet. Pas le MacBook Pro. Pas de rumeur : annonce officielle de l'éditeur. Candidats écartés : GitLab et consignes cachées aux agents IA (outil de développeur, source primaire GitLab non lue, article Numerama seul), SynthID Detector et C2PA (sujet déjà traité le 03/11), Gemini Notebook « 93 % de fausses réponses en moins » (chiffre de l'éditeur, source primaire non lue), Nvidia et Congrès (géopolitique, personne nommée), Mozilla et 146 bugs (étude de cas client).

## Sources
| Nom | URL | Date | Type |
|---|---|---|---|
| OpenAI, « Introducing GPT-6.3 Astra » | https://openai.com/index/introducing-gpt-6-3-astra | 2026-12-11 | primaire (annonce de l'éditeur) |

Consultée le 2026-12-12, page lue en entier via curl (texte extrait). La fiche système (system card) et la documentation de l'API n'ont pas été ouvertes. Aucune source indépendante lue : tous les résultats ci-dessous sont des affirmations d'OpenAI ou de ses clients cités par OpenAI.

## Faits utilisés (tous tirés de la page)
- Disponibilité : « rolling out starting today » dans ChatGPT et Codex pour les offres Plus, Pro, Business, Edu et Enterprise, et dans l'API sous le nom `gpt-6.3-astra`. La page ne cite pas l'offre gratuite (ne pas dire qu'elle est exclue, ni incluse).
- Audio et vidéo : « To get started, simply drop in a video or audio recording and ask Astra a question about it » (ChatGPT et Codex). Développeurs : API Responses et API Agents.
- Avant : les modèles d'OpenAI « relied on tools » : transcription de la parole, extraction d'images. Maintenant : le son est traité « directement comme des jetons (tokens), comme le texte et les images » ; peut relever les changements de ton d'un locuteur et des bruits de fond qu'un texte transcrit rate ; en vidéo, des mouvements trop fins pour des images fixes et l'alignement son/action.
- Vidéo longue : encode plusieurs images ensemble (compression, moins de jetons, plus rapide et moins cher) ; peut revenir sur quelques secondes d'une vidéo d'une heure avec plus d'images par seconde, ou réécouter un court échange.
- Exemple d'OpenAI : une vidéo de tennis générée par IA, une seule caméra ; en écoutant chaque coup de raquette et en suivant joueurs et balle, Astra a reconstitué la trajectoire de la balle en 3D (vue de côté, vue du dessus).
- Témoignage cité par OpenAI (Fin, éditeur de service client) : test de prononciation à deux choix, en anglais, accord avec les jugements humains sur 204 clips sur 215, et les 30 clips compressés façon téléphone tous justes.
- Témoignage cité (LiveKit) : évaluer des agents vocaux sur l'audio plutôt que sur la transcription, qui peut rater « chevauchements de voix, longs silences, ton inadapté, problèmes de fond sonore ».
- Sécurité (page) : les contrôles d'OpenAI examinent les transcriptions des audios et vidéos envoyés, et des images choisies, pour des risques biologiques et de cybersécurité. La page ne détaille rien d'autre sur la conservation des fichiers.
- Aussi annoncé (non utilisé dans le lot) : usage ×3 par rapport à GPT-6.2 Astra pour Plus, Pro, Business ; prix API inchangés (8 $ / 0,40 $ en cache / 40 $ par million de jetons) ; mode « persistant » dans Codex ; résultats de benchmarks.

## Points incertains / à ne pas dire
- Nous n'avons rien testé. Tout est « selon OpenAI ». Ne pas dire « ça marche » ni « c'est fiable ».
- Aucun chiffre de précision pour un usage grand public : les 204/215 concernent un test de prononciation anglaise d'un client, pas la compréhension d'une réunion en français. Ne pas généraliser. La page ne dit rien du français.
- Pas de limite de durée ou de taille de fichier dans la page : ne pas en annoncer.
- Disponibilité « en cours de déploiement » : dire « d'après OpenAI, ça arrive pour les offres Plus, Pro, Business, Edu, Enterprise ; vérifie chez toi ».
- Les conseils (test ton de voix, vérifier les moments cités, vie privée) sont des déductions de la rédaction, à signaler comme telles.
- Le tennis est une vidéo générée par IA avec le son qui l'accompagne : ne pas dire que ça marche sur un vrai match.
