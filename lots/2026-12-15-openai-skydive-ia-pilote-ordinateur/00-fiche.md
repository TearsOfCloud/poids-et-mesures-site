# Lot du 15/12/2026 : une IA qui prend la souris à ta place (OpenAI Skydive), et les garde-fous à repérer

## Sujet
Le 14 décembre 2026, OpenAI présente Skydive, une nouvelle façon de piloter son ordinateur avec ChatGPT : on dit ou on tape ce qu'on veut, et l'IA clique, tape et navigue dans les applications à notre place, en direct sous nos yeux. Skydive est dans l'application ChatGPT pour Mac. Selon OpenAI, la nouveauté technique est que le modèle reçoit un flux vidéo en direct de l'écran (et la voix directement), au lieu d'une suite de captures d'écran. Angle débutant : comprendre ce qu'est une IA qui « utilise l'ordinateur », ce qui change avec la vidéo en direct, et surtout les garde-fous qu'OpenAI décrit (arrêt immédiat, pause avant les actions sensibles, ce qui est conservé), à repérer avant de laisser n'importe quelle IA prendre la main. Honnêteté : l'outil n'est pas disponible en France pour l'instant (hors Espace économique européen, Royaume-Uni et Suisse), et réservé à certains abonnements payants.

## Pourquoi aujourd'hui
Annonce publiée le 14/12/2026, couverte le même jour par The Verge et TechCrunch (page TechCrunch bloquée à la lecture). Sujet jamais traité : recherche « skydive » dans `lots/` et `content/` sans résultat (seulement dans `veille/candidats.json`). Pas le MacBook Pro. Pas de rumeur : annonce officielle de l'éditeur. Candidats écartés : Gemini Agent gratuit (déployé aux États-Unis, Canada, Australie, Corée du Sud selon Ars Technica ; page Google primaire non lue, donc pas de sujet), Oracle et Perplexity (financement), Apple Siri Recap (retard, peu utile), OpenAI et Meta (données énergie, livres : déjà proche de lots précédents ou procédure), Meta et lecture du cerveau (sensible, source Le Monde seule), cyberattaques et jeux vidéo (niche).

## Sources
| Nom | URL | Date | Type |
|---|---|---|---|
| OpenAI, « Meet Skydive » | https://openai.com/index/meet-skydive | 2026-12-14 | primaire (annonce de l'éditeur) |
| The Verge, « OpenAI claims ChatGPT will use your computer faster than you can with Skydive » (Emma Roth) | https://www.theverge.com/ai-artificial-intelligence/1055846/openai-skydive-chatgpt-computer-use | 2026-12-14 | presse (recoupe l'annonce, sans test indépendant) |

Consultées le 2026-12-15, pages lues en entier via curl (texte extrait). La page d'aide OpenAI, l'annexe Skydive de la fiche système GPT-6.1 Terra et le benchmark OSWorld 2.1 n'ont pas été ouverts. La page TechCrunch du même jour n'a pas pu être lue (accès refusé).

## Faits utilisés (tous tirés de la page OpenAI, sauf mention)
- Skydive : interface qui « transforme les mots en actions », par la voix ou au clavier ; accessible dans l'application ChatGPT pour macOS. Il voit l'écran, clique, tape et navigue dans les applications ; on regarde ce qu'il fait, on donne un retour, on change de direction.
- Vitesse (mesurée par OpenAI, pas par un tiers) : temps de réaction (voir une nouvelle information puis cliquer) 17 fois plus rapide en niveau « Default », 26 fois en « Fastest », par rapport à l'ancienne fonction d'utilisation de l'ordinateur de ChatGPT avec le même modèle (GPT-6.1 Terra, niveau Fast).
- Benchmark OSWorld 2.1 (tâches dans des logiciels de bureau) : précision « similaire » à l'ancienne fonction ; environ 2 minutes par tâche contre 11 minutes avant ; OpenAI indique un temps humain médian rapporté de 1,6 heure par tâche.
- Méthode : avant, une boucle « demander une capture d'écran, l'envoyer au modèle, en redemander une » ; maintenant un flux vidéo en direct de tout le bureau, et la voix envoyée directement au modèle sous forme de flux audio.
- Garde-fous décrits : bouton d'arrêt à l'écran, deux appuis sur Échap, ou le même raccourci clavier que pour démarrer ; les actions de l'utilisateur (déplacer la souris) priment sur celles de l'IA ; pause de quelques secondes et demande de relecture avant certaines actions comme envoyer un message ou supprimer définitivement des fichiers ; vitesse du curseur réglable ; des garde-fous vérifient en temps réel ce qu'il va dire ou faire et peuvent bloquer.
- Données : images, vidéos et audio de l'application « jamais stockés ni conservés ». OpenAI peut conserver une transcription de ce qui a été dit ou demandé, un résumé texte de ce qui était à l'écran, et un journal des actions de Skydive si les contrôles de sécurité signalent un problème.
- Disponibilité : application ChatGPT pour Mac, pour tous les abonnés Pro hors Espace économique européen, Suisse et Royaume-Uni, et pour tous les abonnés Business Premium dans le monde ; OpenAI travaille à l'amener aux abonnés Pro de ces zones et à Windows « bientôt ».
- Temps d'usage si on dépense tout son quota dans Skydive (selon OpenAI) : Pro 100 : 5 h/semaine ; Pro 200 : 10 h ; Pro 500 (Default) : 25 h ; Pro 500 (Fastest) : 2,7 h ; Business Premium : 5 h. Skydive puise dans les limites existantes de ChatGPT et Codex.
- Limites reconnues : Skydive doit attendre le chargement des pages et des applications comme nous ; certaines applications limitent la vitesse d'utilisation.

## Points incertains / à ne pas dire
- Tous les chiffres de vitesse viennent d'OpenAI. The Verge les reprend sans test indépendant. Toujours dire « selon OpenAI ».
- « Précision similaire » : OpenAI ne donne pas de pourcentage dans la page lue. Ne pas inventer de taux de réussite.
- Aucun prix d'abonnement dans la source : ne pas citer de prix.
- Pas disponible en France (Espace économique européen exclu) : ne pas laisser croire que le spectateur peut l'essayer. Aucun délai annoncé pour l'Europe, seulement « nous y travaillons ».
- Nous n'avons rien testé. Pas de jugement sur la fiabilité réelle ni sur la sécurité : seulement ce qu'OpenAI décrit. Le réflexe final (repérer l'arrêt et les actions soumises à accord avant de donner la main à une IA) est notre déduction, pas un conseil d'OpenAI.
- « Jamais stocké » est la déclaration d'OpenAI, non vérifiée.
- Ne pas confondre avec les fonctions d'utilisation de l'ordinateur d'autres entreprises : la page lue n'en détaille aucune ; The Verge cite seulement qu'Anthropic, Perplexity, Google et Microsoft ont aussi sorti des fonctions de ce type.
