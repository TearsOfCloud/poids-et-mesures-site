# Fiche du lot : 1 million de tokens, ça coûte quoi ? (le prix annoncé de Gemini Helium)

Date du lot : 2026-12-21. Rubrique : Comprendre l'IA (comparatif écarté, voir plus bas). Type : explication pédagogique (token, prix) autour d'une annonce Google.

## Sujet
Gemini Helium (Google, 18/12/2026) est annoncé à 1,50 $ par million de tokens en entrée et 7,50 $ en sortie. Le lot explique ce qu'est un token, ce que représente « 1 million de tokens » en pages, et donne deux exemples de coût pour un usage de particulier, présentés comme estimations.

## Pourquoi aujourd'hui
Annonce du 2026-12-18. La brève du 20/12 (content/breves/2026-12-20-gemini-helium-modele-leger.json) traite l'annonce et les performances ; ce lot ne la reprend pas : il traite la lecture d'une grille de prix, sujet distinct et durable. Aucun lot existant (grep « helium » dans lots/ : rien).

## Sources
| Nom | URL | Date | Consulté | Type |
|---|---|---|---|---|
| Google, « Introducing Gemini Helium » | https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-helium/ | 2026-12-18 | 2026-12-21 | primaire |
| Google AI for Developers, page tarifs API | https://ai.google.dev/gemini-api/docs/pricing | copie non datée | 2026-12-21 | primaire (ne liste PAS Helium) |
| Brève Poids & Mesures + Ars Technica (recoupement) | content/breves/2026-12-20-gemini-helium-modele-leger.json | 2026-12-20 | 2026-12-21 | interne / presse |

Note de méthode : pages lues via l'outil de lecture (résumé détaillé).

## Faits vérifiés dans la source primaire (annonces de Google)
- Prix annoncé dans le billet : 1,50 $ par million de tokens en entrée, 7,50 $ par million en sortie. Fenêtre de contexte : 1 million de tokens.
- Disponibilité annoncée : déploiement mondial ; API Gemini, Google AI Studio, Google Antigravity ; appli Gemini (les comptes gratuits y accèdent par sélection automatique du modèle) ; mode IA de la recherche pour les abonnés AI Pro et Ultra.
- Google dit que Helium égale le meilleur score de Gemini Hydrogen en produisant plus de 40 % de tokens de sortie en moins (test interne, réglage par défaut).

## Incertitudes
- La page tarifs API lue aujourd'hui ne liste pas Helium (copie non datée, probablement antérieure) : le prix repose donc sur le seul billet Google, à re-vérifier sur la page tarifs avant publication.
- Le billet ne précise pas dans ce que j'ai lu les paliers (lots, mise en cache, tarifs par taille de requête). Dire « prix annoncé de base ».
- L'usage dans l'appli Gemini n'est pas facturé au token : ne pas confondre avec l'API.
- Si les « tokens de réflexion » comptent côté sortie : non vérifié, dire « à vérifier dans la doc ».
- Aucun prix de ChatGPT, Claude ni Le Chat lu aujourd'hui : AUCUNE comparaison de prix dans ce lot. Le comparatif est donc écarté ; l'angle est « comprendre ». Si besoin d'un comparatif : lire les pages tarifs officielles d'OpenAI, Anthropic, Google, Mistral, dans cet ordre.
- Ratio mots par token : règle empirique courante (≈ 0,75 mot par token en anglais), pas un chiffre du billet. En français, plus de tokens par mot : hypothèse retenue ≈ 0,6 mot par token, à présenter comme estimation. Page de 500 mots : convention de Poids & Mesures.

## Calculs (estimations)
- 1 M de tokens ≈ 750 000 mots en anglais ≈ 1 500 pages de 500 mots ; en français ≈ 600 000 mots ≈ 1 200 pages.
- Résumer un livre de 300 pages (150 000 mots ≈ 250 000 tokens en français) en 1 000 mots (≈ 1 700 tokens) : entrée 0,25 × 1,50 = 0,375 $ ; sortie 0,0017 × 7,50 ≈ 0,013 $ ; total ≈ 0,39 $.
- 1 000 petites demandes (≈ 500 tokens en entrée, 400 en sortie) : entrée 0,5 M × 1,50 = 0,75 $ ; sortie 0,4 M × 7,50 = 3,00 $ ; total 3,75 $.
