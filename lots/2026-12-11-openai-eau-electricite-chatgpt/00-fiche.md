# Lot du 11/12/2026 : combien d'eau et d'électricité consomme une question à ChatGPT ?

## Sujet
Le 9 décembre 2026, OpenAI publie « How much water and electricity does AI use? » (page explicative + rapport technique PDF). Première fois qu'OpenAI donne des chiffres par requête, mesurés sur des données de juillet 2026 (ChatGPT et Codex). Résultats principaux (médiane / moyenne / 90e centile) :
- Électricité : 0,33 Wh / 2,9 Wh / 2,7 Wh. La médiane équivaut, selon OpenAI, à environ 15 secondes de télévision ; la moyenne à « un peu plus de deux minutes ».
- Eau sur site (centre de données) : 0,002 mL / 0,97 mL / 1,0 mL. La médiane = « un grain de sésame » d'eau, selon OpenAI.
- Eau liée à la production d'électricité (sites américains seulement) : 0,91 mL / 11 mL / 11 mL.
- Émissions (sites américains seulement) : 0,15 g CO₂e / 1,5 g / 1,5 g.
- Repères donnés par OpenAI : une bouteille de 50 cl d'eau = environ 250 000 requêtes médianes ; une minute de micro-ondes = environ 51 requêtes médianes ; une charge de sèche-linge électrique = environ 9 700 requêtes médianes.
- Tendance : de mars à juillet 2026, l'électricité moyenne par requête a baissé de 27 % et l'eau moyenne sur site de 49 %, alors que la requête moyenne utilisait plus de jetons (tokens). OpenAI l'attribue surtout à des améliorations logicielles.
Angle débutant : « une question normale coûte très peu ; ce sont les tâches longues qui font monter la moyenne ». Cette phrase d'OpenAI (« une petite part de tâches longues et exigeantes consomme beaucoup plus qu'une requête typique ») est le mécanisme à expliquer : médiane contre moyenne.

## Pourquoi aujourd'hui
Publié le 09/12/2026, couvert par la presse le 10/12 (Le Monde, etc.). Sujet non traité : recherche « eau », « empreinte », « électricité » dans `lots/` et `content/` : seule l'énergie d'une image IA est traitée (article `image-ia-energie-texte-image`), rien sur les chiffres OpenAI. Pas le MacBook Pro. Pas une rumeur : publication de l'éditeur. Format chiffré = ce qui marche le mieux sur les comptes (Shorts « électricité ChatGPT »).
Candidats écartés : Gemini Notebook « 93 % de moins d'hallucinations » (annonce non mesurée par un tiers, source primaire non lue), Jensen Huang au Congrès (politique, géopolitique), Instinct/WhatsApp (niche), SynthID (déjà traité le 03/11), Jouets IA et enfants (sujet sensible), Time/Amodei (personne nommée).

## Sources
| Nom | URL | Date | Type |
|---|---|---|---|
| OpenAI, « How much water and electricity does AI use? » | https://openai.com/index/how-much-water-and-electricity-does-ai-use/ | 2026-12-09 | primaire |
| OpenAI, rapport technique (PDF) | https://cdn.openai.com/pdf/inference-energy-and-water-use.pdf | 2026-12-09 | primaire (non ouvert, voir ci-dessous) |
| ITdaily, analyse du rapport | https://itdaily.com/blogs/datacenter/chatgpt-openai-energy-water-consumption/ | 2026-12-10 | presse (recoupement) |
| Ground Truth, résumé du rapport | https://groundtruth.day/news/openai-publishes-july-per-query-water-and-electricity-estimates.html | 2026-12-10 | presse (recoupement) |

Consultées le 2026-12-11. La page explicative d'OpenAI a été lue en entier (texte extrait par WebFetch, qui résume : les citations exactes à relire dans la page avant la voix). Le PDF technique n'a pas été ouvert : les détails de méthode viennent de la presse et sont marqués comme tels.

## Faits utilisés (page OpenAI, sauf mention)
Voir liste ci-dessus. Calculs à nous (vérifiés) : 0,5 L = 500 mL ÷ 0,002 mL = 250 000 (cohérent avec OpenAI). Rapport moyenne/médiane électricité : 2,9 ÷ 0,33 ≈ 8,8, soit « presque neuf fois » (la presse dit « nearly nine times »).
Limites listées par OpenAI : échantillon (un peu plus d'un quart de la capacité d'inférence) ; eau « réseau » et émissions : États-Unis seulement ; instantané d'un seul mois ; exclus : entraînement (2,43 Wh par requête pour un modèle phare à ce jour, hors comptage), API, construction des centres, fabrication des puces ; mesure par requête, pas l'impact local sur l'eau ou le réseau (OpenAI loue sa capacité, dit ne pas avoir ces données).
Précisions venues de la presse (non relues dans le PDF) : 76 % des données d'eau sur site sont des moyennes régionales ; données et code non publiés (reproduction indépendante impossible) ; comparaison avec les chiffres de Google pour Gemini (0,24 Wh, 0,26 mL, août 2025) non directement comparable.

## Points incertains / à ne pas dire
- Ce sont des chiffres **annoncés par OpenAI**, non vérifiés par un tiers (données non publiées). Dire « selon OpenAI ».
- Ne pas additionner médiane, moyenne et 90e centile (OpenAI le dit). Ne pas additionner eau sur site et eau réseau médianes.
- Ne pas dire que ChatGPT « consomme peu » au total : OpenAI ne donne ni total, ni nombre de requêtes par jour. Le total est une question ouverte. Ne pas citer l'estimation de 7 GWh/jour d'ITdaily (calcul d'ITdaily, pas d'OpenAI).
- Les émissions et l'eau « réseau » sont américaines : ne pas les appliquer à la France.
- Ne pas comparer à Claude/Gemini : Anthropic n'a pas publié de chiffres comparables (selon la presse) ; Google a mesuré autrement.
- Le 0,1 % d'échantillon cité par la presse n'est pas dans la page OpenAI lue : ne pas l'utiliser.
- « Un grain de sésame » et « 15 secondes de télé » sont des images d'OpenAI : les attribuer.
