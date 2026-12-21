# Lot du 14/12/2026 : ChatGPT écoute le son et regarde la vidéo directement (GPT-6.3 Astra)

## Sujet
Le 11 décembre 2026, OpenAI présente GPT-6.3 Astra. Pour le grand public, le point utile n'est pas le classement des modèles mais ceci : selon OpenAI, le modèle traite pour la première fois le son directement (« comme du texte et des images ») au lieu de passer par une transcription ou des images extraites. OpenAI dit qu'il capte ainsi un changement de ton ou des bruits de fond qu'une transcription manque, et des mouvements trop fins pour des images fixes. Mode d'emploi donné par OpenAI : « déposer une vidéo ou un enregistrement audio et poser une question dessus » dans ChatGPT.
Angle débutant : ce que change « écouter » plutôt que « lire une transcription », un essai simple, et les précautions (confidentialité, chiffres annoncés par OpenAI).

## Pourquoi aujourd'hui
Page publiée le 11/12/2026, déploiement « à partir d'aujourd'hui ». Sujet jamais traité : recherche « Astra », « 6.3 », « audio », « vidéo » dans `lots/` et `content/` : seul le lot du 27/11 parle de GPT-6.2 (quotas et erreur de facturation), pas de l'audio/vidéo. Pas le MacBook Pro. Pas une rumeur : page officielle de l'éditeur. Candidats du jour écartés : SynthID Detector et C2PA (déjà couvert par le lot du 03/11, et la source primaire n'a pas été lue), OpenAI et son modèle économique ou ses chiffres eau/électricité (analyses de presse, doutes de marchés), Nvidia/Megaspeed et Trump/audit cyber (politique, géopolitique), jeux vidéo contre cyberattaques IA (source primaire non lue), data centers chinois (presse seule), Claude Managed Agents sur Bedrock (trop pour développeurs).

## Sources
| Nom | URL | Date | Type |
|---|---|---|---|
| OpenAI, « Introducing GPT‑6.3 Astra » | https://openai.com/index/introducing-gpt-6-3-astra | 2026-12-11 (date du flux de veille ; la page ne l'affiche pas dans le texte extrait) | primaire (annonce de l'éditeur) |

Consultée le 2026-12-14, page lue en entier (texte extrait via curl). La fiche système (system card) et la page de tarifs n'ont pas été ouvertes. Aucun test indépendant lu.

## Faits utilisés (tous tirés de la page)
- Disponibilité : déploiement « à partir d'aujourd'hui » dans ChatGPT et Codex pour les abonnés Plus, Pro, Business, Edu et Enterprise, et dans l'API sous le nom `gpt-6.3-astra`. La page ne dit rien des comptes gratuits.
- Mode d'emploi : « déposer une vidéo ou un enregistrement audio et poser une question » (traduction libre de « simply drop in a video or audio recording and ask Astra a question about it »). Le déploiement de l'audio et de la vidéo se fait dans ChatGPT et Codex.
- Audio : « jusqu'ici, nos modèles passaient par des outils pour analyser les enregistrements, par exemple transcrire la parole ou extraire des images » ; Astra traite le son directement, comme des jetons (tokens), ce qui lui permet, selon OpenAI, de repérer des changements de ton de la personne qui parle et des bruits de fond qu'une transcription manquerait.
- Vidéo : repère, selon OpenAI, des mouvements trop subtils pour des images fixes, et comprend comment les sons s'alignent avec l'action. Il encode plusieurs images ensemble (compression, moins de jetons : analyse « plus rapide et moins chère »), et peut revoir quelques secondes d'une vidéo d'une heure avec plus d'images par seconde.
- Démo OpenAI : vidéo de tennis générée par IA, une seule caméra derrière le serveur. En écoutant chaque coup de raquette et en suivant joueurs et balle, le modèle a reconstitué la trajectoire de la balle en 3D (vue en perspective et vue de dessus).
- Sécurité : les contrôles d'OpenAI examinent les transcriptions des fichiers audio et vidéo envoyés, et des images sélectionnées, pour des risques biologiques et cyber.
- Témoignages de partenaires cités par OpenAI : Fin dit que, sur un test de prononciation à deux choix, l'audio d'Astra a coïncidé avec le jugement humain sur 204 clips sur 215, et a eu tout juste sur 30 clips compressés par téléphone. Ce sont des chiffres rapportés par OpenAI à partir d'un client, pas un test indépendant.
- Quotas : OpenAI dit multiplier par 3 l'usage de GPT-6.3 Astra par rapport à GPT-6.2 Astra pour Plus, Pro et Business.
- Prix API (par million de jetons, inchangés vs GPT-6.2 Astra) : 8 $ en entrée, 0,40 $ en entrée mise en cache, 40 $ en sortie. Non utilisés dans le Reel.
- Benchmarks (annoncés par OpenAI, comparaison avec Claude Opus 5.5, Claude Fable 5.2 et Gemini 4 Neon) : ex. Terminal-Bench 4.1 : 67,3 % (Astra) contre 65,8 % (Fable 5.2 et Opus 5.5) et 61,2 % (Gemini 4 Neon). Utilisés seulement au carrousel, avec « annoncé par OpenAI ».

## Points incertains / à ne pas dire
- Tout est annoncé par OpenAI. La page ne contient pas de test indépendant de l'audio/vidéo ; nous n'avons rien testé. Dire « selon OpenAI ».
- La démo du tennis est faite sur une vidéo générée par IA et choisie par OpenAI : ne pas dire que ça marche sur n'importe quelle vidéo.
- Ne pas dire « gratuit » ni « pour tout le monde » : la page cite seulement les offres payantes.
- Ne pas promettre qu'Astra « comprend les émotions » : la page parle de changements de ton repérés, sans mesure publiée.
- Nos questions d'essai (hésitation, bruit de fond) sont des idées de notre part, pas des exemples de la page.
- Le modèle peut se tromper : OpenAI ne donne pas de taux d'erreur grand public pour l'audio.
- La date de publication (11/12) vient du flux de veille ; elle correspond à « rolling out starting today » sur la page. À revérifier si doute.
- Ne pas citer les comparaisons de benchmarks dans le Reel (scores choisis par l'éditeur, sans lecture de la méthode).
