# Lot du 13/12/2026 : « 93 % d'hallucinations en moins » dans Gemini Notebook, que veut dire ce chiffre ?

## Sujet
Le 9 décembre 2026, Google publie sur son blog une mise à jour de Gemini Notebook (le nouveau nom de NotebookLM, l'outil où l'on dépose ses propres documents pour poser des questions à l'IA). Avec les modèles Gemini 4, Google écrit que « le total des hallucinations a baissé de 93 % » et que la précision des citations s'améliore. Le billet donne aussi un réglage utile à tous : une commande qui coupe complètement la recherche sur le web dans le chat, pour que l'IA ne réponde qu'à partir des sources fournies.
Angle débutant : lire un chiffre annoncé (« 93 % de moins » n'est pas « 93 % de réponses justes »), puis deux réflexes applicables dans l'outil : couper le web, vérifier la citation.

## Pourquoi aujourd'hui
Billet publié le 9/12/2026 (flux RSS du blog Google : 9 déc. 23:00 UTC ; 9to5Google daté du 9 déc., heure du Pacifique) ; repris par la presse le 10/12. Sujet jamais traité : recherche « notebook », « NotebookLM », « hallucination » dans `lots/` et `content/` ; seul le lot 2026-11-14 cite la « Gemini Decisions API » dans une autre brève, pas Notebook. Pas le MacBook Pro. Pas de rumeur : annonce de l'éditeur, relue en entier. Sujet « hallucination » déjà abordé côté Reels (mécanisme, faux livre) : ici l'angle est différent (lire un chiffre annoncé + réglage concret). Candidats du jour écartés : GPT-6.3 Astra (page OpenAI renvoie du code sans texte lisible avec curl, source primaire non lue), SynthID Detector/C2PA (sujet déjà couvert le 03/11), Mozilla/146 bogues Firefox (étude de cas client), OpenAI eau/électricité (article d'opinion), Trump/audit cyber (politique).

## Sources
| Nom | URL | Date | Type |
|---|---|---|---|
| Google, blog, « Raising the bar on quality in Gemini Notebook » | https://blog.google/innovation-and-ai/products/gemini-notebook/better-quality-speed-gemini-notebook/ | 2026-12-09 | primaire (annonce de l'éditeur) |
| Google, blog, « NotebookLM is now Gemini Notebook » (J. Woodward) | https://blog.google/innovation-and-ai/products/gemini-notebook/notebooklm-gemini-notebook/ | 2026-07-16 | primaire (explique le changement de nom) |
| 9to5Google, « Gemini Notebook getting Gemini 4 upgrade, toggle to fully disable web search » | https://9to5google.com/2026/12/09/gemini-4-notebook/ | 2026-12-09 | presse (recoupe les chiffres) |

Consultées le 2026-12-13, pages lues en entier (texte extrait via curl). Ars Technica (« promises 93% fewer hallucinations ») : page bloquée (403), non lue.

## Faits utilisés (tous tirés du billet Google du 9/12 sauf mention)
- Mises à jour menées par les modèles « Gemini 4 », « disponibles pour tous les abonnés Google AI ».
- Test « NotebookBench », décrit comme « un cadre d'évaluation couvrant des scénarios de travail et d'étude courants » : les réponses de Gemini 4 sont préférées « près de 9 fois sur 10 » à celles de Gemini 3.
- « Le total des hallucinations a baissé de 93 % », la précision des citations s'améliore, la fréquence des citations augmente de 21 %.
- Recherche dans de grandes bibliothèques (jusqu'à 600 sources par notebook) : les réponses jugées « pas utiles » par les utilisateurs baissent de 33 %.
- Calculs : l'outil écrit et exécute du code « environ deux fois plus fiablement » pour totaux, moyennes, tendances à partir des sources.
- Vitesse : réponses 13 % plus rapides, requêtes complexes plus de 33 % plus rapides ; « Gemini Decisions API » dans les semaines à venir (jusqu'à 40 % plus rapide pour la première réponse, test interne).
- Contrôle : un nouveau réglage permet de « désactiver complètement » la recherche web dans le chat ; même activée, l'outil ne cherche sur le web que si on le lui demande explicitement. « Disponible pour tous ».
- Autre ajout : « Expert Intelligence » référence 300 manuels ouverts (algèbre à histoire du monde).
- Changement de nom : NotebookLM est devenu Gemini Notebook le 16/07/2026 (Google).

## Points incertains / à ne pas dire
- Le billet ne donne ni le taux d'hallucinations de départ, ni la définition exacte d'une « hallucination », ni le contenu de NotebookBench, ni qui l'a mené (rien n'indique un test indépendant). « 93 % de moins » est donc une baisse relative annoncée par Google, pas un taux d'erreurs. Dire « selon Google ».
- Ne jamais écrire « 93 % de réponses justes » ni « l'IA n'invente plus ».
- Le billet ne dit pas où se trouve le réglage dans l'interface : ne pas inventer de chemin de menu. Ne pas dire que le réglage supprime les erreurs : il limite les sources.
- Les améliorations de qualité arrivent « pour les abonnés Google AI » ; le réglage web est « pour tous » : ne pas promettre que tout le monde a Gemini 4 dans Notebook.
- Nous n'avons rien testé nous-mêmes. Le Reel est une explication + un réflexe, pas un test.
- Le billet est « 9 déc. » ; certaines sources datent du 10/12 (fuseau horaire). Date retenue : 9 décembre.
