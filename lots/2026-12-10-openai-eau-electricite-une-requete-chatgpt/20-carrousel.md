# Carrousel 4:5, 8 slides (analyse, pas une copie du Reel)

1. **Titre : Une question à l'IA, c'est combien ?** Corps : OpenAI a publié le 9 décembre 2026 ses mesures d'eau et d'électricité pour ChatGPT et Codex (juillet 2026).
2. **Titre : Pourquoi les chiffres divergeaient.** Corps : Selon OpenAI, les études ne comptent pas la même chose : usage direct du centre de données, ou aussi indirect (l'eau des centrales électriques), avec des lieux et des sources d'énergie différents.
3. **Titre : Trois chiffres, pas un.** Corps : Médiane = la requête typique (la moitié en consomme moins). Moyenne. 90e percentile = inclut les plus grosses requêtes. Les médianes ne s'additionnent pas.
4. **Titre : Électricité.** Corps : Médiane 0,33 Wh (≈ 15 s de télé). Moyenne 2,9 Wh. Une minute de micro-ondes = 51 requêtes médianes.
5. **Titre : Eau.** Corps : Au centre de données : médiane 0,002 mL, moyenne 0,97 mL. Pour produire l'électricité (États-Unis seulement) : médiane 0,91 mL, moyenne 11 mL. Une bouteille de 0,5 L = environ 250 000 requêtes médianes (eau du centre de données seulement).
6. **Titre : Pourquoi la moyenne grimpe.** Corps : Quelques tâches très longues (OpenAI cite Codex choisissant un candidat médicament à partir de données de labo) pèsent beaucoup. OpenAI note que la moyenne dépasse même parfois le 90e percentile.
7. **Titre : Ce qui n'est pas compté.** Corps : L'entraînement des modèles, l'API, la construction des centres, la fabrication des puces. Un seul mois, un peu plus d'un quart de la capacité d'OpenAI, étude de l'entreprise elle-même.
8. **Titre : Annoncé et à surveiller.** Corps : OpenAI dit : −27 % d'électricité moyenne et −49 % d'eau moyenne par requête de mars à juillet. Notre déduction : une question simple pèse peu, les longues tâches davantage. Source : OpenAI, 09/12/2026.
