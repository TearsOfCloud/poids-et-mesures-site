# Carrousel 4:5, 8 slides (analyse, pas une copie du Reel)

1. **Titre : Lire le nom d'une IA ouverte.** Corps : Qwen4-35B-A3B est sorti le 4 décembre 2026 (Alibaba, via Hugging Face). Chaque morceau du nom a un sens.
2. **Titre : Ce que « ouvert » veut dire ici.** Corps : Les fichiers sont publiés avec une licence Apache-2.0 (indiquée par le billet). Entrées : texte, image, vidéo. Sortie : texte.
3. **Titre : 35B, c'est la taille.** Corps : Environ 35 milliards de paramètres principaux, plus environ 20,5 milliards dans une table à part, soit environ 56 milliards au total (selon le billet).
4. **Titre : A3B, c'est le travail réel.** Corps : Un mélange d'experts : 256 experts, 8 plus un partagé par mot. Environ 3,8 milliards de paramètres actifs par mot (le nom dit 3).
5. **Titre : Q4, Q6, Q8.** Corps : Trois versions allégées du fichier (4, 6, 8 bits). Règle générale, hors billet : moins de bits = fichier plus léger, un peu moins fidèle.
6. **Titre : Un curseur de réflexion.** Corps : Quatre niveaux : xhigh, high, low, off. « high » par défaut. Une réponse plus courte à une question simple est une idée à tester, pas un résultat du billet.
7. **Titre : Annoncé et mesuré.** Corps : Mesuré par l'équipe du billet : environ 330 mots-morceaux (tokens) par seconde pour une requête, sur une carte H200 de 141 Go, avec vLLM. Environ 22 % plus rapide sur un Apple M5 en Q4 avec la prédiction MTP. Aucun score de qualité chiffré dans le texte.
8. **Titre : Avant de télécharger.** Corps : Trois contrôles : taille du fichier, licence, mémoire disponible. Le billet ne donne pas la mémoire nécessaire : ne pas supposer. Source : Hugging Face, 4/12/2026.
