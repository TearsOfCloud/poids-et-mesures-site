# Fil X (4 posts, texte seul, ≤ 280 caractères)

1/4
Qwen4-35B-A3B, c'est quoi ces codes ? Hugging Face a publié le 4/12 la sortie du modèle d'Alibaba (licence Apache-2.0). 35B = environ 35 milliards de paramètres, ses réglages internes.

2/4
A3B : c'est un mélange d'experts. Selon le billet, 256 experts, dont 8 plus un partagé travaillent sur chaque mot : environ 3,8 milliards de paramètres actifs, pas les 35 d'un coup.

3/4
Q4, Q6, Q8 : le fichier existe en 4, 6 ou 8 bits. Règle générale (pas dans le billet) : plus de bits, plus lourd et plus fidèle. Et un réglage de réflexion à 4 niveaux : xhigh, high, low, off.

4/4
Le billet ne dit pas la mémoire nécessaire. Avant de télécharger : taille du fichier, licence, mémoire. Aucun test fait par nous. Source : blog Hugging Face, 4/12/2026.
