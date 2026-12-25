# Fiche : FrontierCutBench, une IA sait-elle monter une vidéo ?

**Sujet** : un banc d'essai (FrontierCutBench) a fait travailler 13 agents IA sur 225 tâches de montage et de création vidéo à partir de vrais rushes. Aucun n'atteint 60/100. Les IA réussissent mieux les vidéos fabriquées par du code que le montage fin sur de vraies images.
**Pourquoi aujourd'hui** : article de synthèse du 23/12/2026, étude postée le 17/12 et page projet vérifiée le 18/12 ; nombreux outils « monte ta vidéo avec l'IA » en circulation, peu de mesures indépendantes du produit fini. Angle absent de `lots/` et `content/` (recherches « montage », « benchmark vidéo », « FrontierCutBench » : rien de dédié ; les lots Gemini/Omni et METR parlent d'autre chose). Hors MacBook Pro, sujet non sensible.
**Catégorie** : Recherche / outils.

## Sources
| Nom | URL | Date | Type |
|---|---|---|---|
| Navers Lab (Einsia), page projet FrontierCutBench (classement, catégories, analyse des défauts) | https://lab.einsia.ai/frontiercutbench/ | page « vérifiée le 2026-12-18 » | primaire (lue en entier le 25/12) |
| arXiv 2612.29424, « FrontierCutBench: Benchmarking AI Agents for Professional Video Editing and Creation » (résumé) | https://arxiv.org/abs/2612.29424 | 2026-12-17 | primaire (page résumé lue ; PDF non lu) |
| ai.info, article de synthèse (détails méthode, licence) | https://ai.info/news/frontiercutbench-ai-agents-video-editing | 2026-12-23 | presse (recoupement) |

## Faits vérifiés dans les sources primaires
- 225 tâches, 9 catégories, 3 niveaux (90 déterministes, 90 guidées par une référence, 45 ouvertes), 13 agents évalués, scores sur 100. Images sources de 20 minutes à 4 heures (page projet).
- Aucun système n'atteint 60. Classement : Manus 2.0 56,82 ; GPT-6.3-astra 56,79 ; Gemini 4 Neon 55,87. Les trois premiers sont à moins d'un point.
- Les vidéos générées par du code (réplication de motion design) obtiennent en moyenne 69,82 ; l'extraction d'événements dans de vraies images obtient 23,50 en moyenne (la plus basse).
- Seulement 2,2 % des essais échouent complètement : la plupart des points perdus viennent de défauts dans des vidéos qui se génèrent bien. Défauts les plus fréquents : dégradation de l'image (75,8 % des essais concernés), erreurs de bornes temporelles ou de répétition (65,4 %), dérive de mise en page ou de timing (56,9 %), oublis ou dérive des faits (52,9 %), décalage son/image ou beat (43,3 %).
- Gemini 4 Neon coûte environ 5,43 $ par tâche contre 10,34 $ pour GPT-6.3-astra, pour un score voisin (page projet).
- Deux applis de montage spécialisées sont derrière les agents généralistes : ChatCut 32,48 ; CapCut EditPilot 4,03.

## Points incertains
- C'est un banc d'essai de chercheurs avec ses propres règles de notation : il ne dit pas qu'une IA « monte mal » dans tous les cas, ni ce qu'un client jugerait acceptable. Dire « selon cette étude ».
- Les pourcentages de défauts portent sur les essais « concernés » par chaque type de tâche (le détail de la définition est dans le PDF, non lu) : ne pas les présenter comme « X % des vidéos IA sont ratées ».
- Étude déposée sur arXiv, pas encore relue par des pairs (non précisé dans la source : écrire « étude déposée sur arXiv »).
- Les versions de modèles et de produits testés datent de l'étude ; ne pas extrapoler à une version sortie depuis.
- Aucun test personnel ici : ne jamais écrire « j'ai testé ».
- Coût par tâche : donné pour deux modèles seulement dans ma lecture ; ne citer que ces deux.
