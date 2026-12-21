# Fiche du lot : Google Cogentic, une IA « revendique » des avancées en maths

Date du lot : 2026-12-21. Rubrique : Innovation. Type : annonce de recherche (billet de blog Google Research + article de prépublication), avec un geste de vérification applicable à toute « percée » annoncée par une IA.

## Sujet
Google Research présente Cogentic, un système multi-agents construit sur des modèles Gemini, qui revendique des résultats sur des problèmes ouverts de mathématiques et d'informatique théorique. Angle : « revendique » n'est pas « prouvé » ; comment vérifier une percée annoncée.

## Pourquoi aujourd'hui
Billet Google Research du 2026-12-18, relayé par la presse spécialisée les 18 à 20 décembre. Aucun lot ni brève existant (grep « cogentic » dans lots/, content/, veille/ : rien).

## Écart avec la demande
Le sujet annonçait « six problèmes ». Le billet primaire en liste HUIT (« a selected set of results ») ; les relais varient (cinq, six, huit selon les titres). Le lot dit « huit résultats listés par Google ». Ne pas dire « six ».

## Sources
| Nom | URL | Date | Consulté | Type |
|---|---|---|---|---|
| Google Research, « Mathematical proof discovery with Gemini » (Cogentic Team, auteur du billet : Aranyak Mehta) | https://research.google/blog/mathematical-proof-discovery-with-gemini/ | 2026-12-18 | 2026-12-21 | primaire |
| arXiv, « Cogentic: Multi-Agent Orchestration for Automated Proof Discovery » (7 auteurs) | https://arxiv.org/abs/2609.40324 | v1 2026-09-30, v2 2026-10-01 | 2026-12-21 | primaire (résumé lu) |
| OfficeChai, relais du billet | https://officechai.com/ai/googles-cogentic-multi-agent-system-uses-gemini-to-crack-decades-old-problems-in-number-theory-game-theory-and-complexity/ | 2026-12-18/19 | 2026-12-21 | secondaire |

Note de méthode : pages lues via l'outil de lecture (résumé détaillé, pas texte intégral mot à mot). Les PDF de chaque résultat (liens du billet vers GitHub) n'ont pas été lus.

## Ce que dit Google (revendications, pas faits établis)
- Cogentic : système multi-agents sur Gemini ; résultats en théorie des nombres, théorie des jeux, théorie de l'apprentissage, combinatoire, complexité. Huit résultats listés, « sélection ».
- Exemples cités par Google : un algorithme de factorisation d'entiers avec une complexité prouvée (très lent en pratique de l'aveu de Google) ; un équilibre de Nash approché à 1/5 pour deux joueurs (avant : 1/3) ; la conjecture log-rank : seul l'exposant est amélioré, pas la conjecture entière.
- Vérification annoncée par Google : « verified by human experts or formally machine-checked end-to-end in Lean 4 » ; des experts du domaine ont vérifié chaque étape et rédigé les exposés.
- Google crédite des travaux humains antérieurs ou simultanés (par exemple une preuve humaine pour les chemins d'Erdős–Hajnal, travaux concomitants sur le « fictitious play »).

## Ce qui est vérifié par nous
- Le billet existe, daté du 18/12/2026, avec ces affirmations. L'article arXiv existe et décrit le système (v1 du 30/09, v2 du 01/10).
- Le résumé arXiv mentionne des résultats vérifiés par des experts du domaine ; Lean n'y est pas mentionné.

## Non vérifié / incertain
- Aucune relecture par des pairs (revue scientifique) mentionnée. Aucun avis de mathématiciens extérieurs à Google trouvé dans les relais lus. Les résultats ne sont pas confirmés par un tiers à notre connaissance.
- Quels résultats sont formalisés en Lean et lesquels seulement relus par des humains : le billet dit « l'un ou l'autre », sans que nous ayons lu le détail par résultat.
- Les noms de vérificateurs cités dans le billet : non repris (pas de personnes nommées).
- Ne pas écrire « résolu », « prouvé » ni « une IA bat les mathématiciens » : écrire « Google revendique », « Google annonce ».
- Pas de disponibilité produit : Cogentic est un système de recherche, rien à utiliser.
