# Lot du 10/12/2026 : combien d'eau et d'électricité pour une question à ChatGPT ? OpenAI a mesuré

## Sujet
Le 9 décembre 2026, OpenAI publie « How much water and electricity does AI use? » et un rapport technique (PDF). L'entreprise dit avoir estimé, pour juillet 2026, l'eau et l'électricité utilisées pour répondre à des requêtes ChatGPT et Codex, « à partir de vraies requêtes et des relevés des centres de données ». Elle donne trois chiffres par mesure : médiane (requête typique), moyenne, 90e percentile. Elle explique l'écart entre les estimations connues (« une bouteille d'eau pour un mail », « cinq gouttes pour un prompt ») par ce que chaque étude compte (usage direct du centre de données ou aussi indirect, via les centrales électriques).
Angle débutant : mettre des ordres de grandeur sur la question du quotidien, dire d'où viennent les chiffres (OpenAI sur ses propres services, pas un tiers) et ce qu'ils ne comptent pas.

## Pourquoi aujourd'hui
Page publiée le 09/12/2026, repérée dans les candidats du 10/12. Sujet voisin mais différent de l'article du site « Une image IA consomme plus de 60 fois plus qu'un texte » (27/11, autre étude, texte contre image) : ici, mesure d'un fournisseur sur ses requêtes réelles, eau + électricité + émissions. Aucun lot ni brève n'a traité ce billet. Pas le MacBook Pro, pas de rumeur, pas de sujet sensible. Candidats écartés : OpenAI et interventions « risque de violence » (sensible), Tumbler Ridge (sensible, personnes), Nvidia/Megaspeed (justice), Jensen Huang salaire (personne nommée, anecdote), Gemini minis (reprise presse, source primaire non lue), Presight AI (surveillance, sensible).

## Sources
| Nom | URL | Date | Type |
|---|---|---|---|
| OpenAI, « How much water and electricity does AI use? » | https://openai.com/index/how-much-water-and-electricity-does-ai-use | 2026-12-09 | primaire (étude de l'entreprise sur ses propres services) |
| OpenAI, rapport technique « inference-energy-and-water-use.pdf » | https://cdn.openai.com/pdf/inference-energy-and-water-use.pdf | 2026-12-09 (lié depuis la page) | primaire (méthode) |

Consultées le 2026-12-10. Page lue en entier (texte extrait via curl). PDF téléchargé et parcouru : méthode d'attribution de l'énergie par « jetons actifs », confirmation de la baisse de 27 % de l'énergie moyenne par requête ; je n'ai pas relu les 829 lignes en détail. Article du Monde sur le sujet : bloqué à la lecture, non utilisé.

## Faits utilisés (tous tirés de la page OpenAI)
- Période : juillet 2026 ; ChatGPT et Codex ; couvre « un peu plus d'un quart » de la capacité d'inférence d'OpenAI ; une requête = tout ce qu'il faut pour répondre (plusieurs étapes, recherches web, images, audio) + refroidissement + équipements de secours.
- Électricité : médiane 0,33 Wh (≈ 15 s de TV) ; moyenne 2,9 Wh (≈ un peu plus de 2 min de TV) ; 90e percentile 2,7 Wh. OpenAI explique que la moyenne peut dépasser le 90e percentile à cause de rares tâches très longues (ex. : demander à Codex de choisir un candidat médicament à partir de données de labo).
- Eau consommée au centre de données : médiane 0,002 mL (≈ une graine de sésame) ; moyenne 0,97 mL (≈ un cinquième de cuillère à café) ; 90e percentile 1,0 mL.
- Eau consommée pour produire l'électricité (sites américains seulement) : médiane 0,91 mL ; moyenne 11 mL (≈ un peu plus de 2 cuillères à café) ; 90e percentile 11 mL.
- Émissions (sites américains seulement) : médiane 0,15 g CO₂e ; moyenne 1,5 g.
- Équivalences d'OpenAI : 1 min de micro-ondes 1 000 W = 51 requêtes médianes (≈ 6 en moyenne) ; une cafetière = 364 médianes (≈ 40 en moyenne) ; un séchage au sèche-linge = 9 700 médianes (≈ 1 100 en moyenne) ; une bouteille de 0,5 L d'eau = environ 250 000 requêtes médianes (500 au 90e percentile), eau du centre de données seulement.
- « Les médianes ne s'additionnent pas » (chaque médiane est calculée séparément).
- Un milliard de requêtes du même profil : moins de 3 % de l'électricité que les TV des foyers américains consomment un jour moyen (EIA 2020).
- Baisse de mars à juillet : −27 % d'électricité moyenne par requête, −49 % d'eau moyenne au centre de données, malgré plus de jetons par requête ; « surtout grâce aux logiciels ».
- Limites annoncées par OpenAI : échantillon, eau indirecte et émissions États-Unis seulement, émissions du réseau local (pas les achats d'énergie propre), un mois seulement, hors entraînement (≈ 2,43 Wh par requête pour un modèle récent, en baisse), hors API, hors construction des centres et fabrication des puces, mesure des requêtes et non de l'impact sur une commune.

## Points incertains / à ne pas dire
- C'est une étude d'OpenAI sur ses propres services : aucune vérification par un tiers à notre connaissance. Dire « OpenAI dit / a mesuré ».
- Ne pas dire « l'IA consomme peu » : l'étude exclut l'entraînement, la construction, les puces, et ne mesure pas l'effet d'ailleurs sur une région. Ne pas généraliser aux autres fournisseurs.
- Le 90e percentile (2,7 Wh) est inférieur à la moyenne (2,9 Wh) : c'est dit par OpenAI, ne pas le « corriger ». Ne pas additionner eau directe et indirecte de médianes.
- Les équivalences (TV, micro-ondes) sont celles d'OpenAI, calcul vérifié : 1 000 W × 1 min = 16,7 Wh ; 16,7 / 0,33 ≈ 51.
- Aucun test maison. « Geste du jour » = déduction à partir des chiffres, pas un résultat de l'étude.
