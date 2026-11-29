# Fil X (4 posts, texte seul, ≤ 280 caractères)

1/4
Dans une vidéo IA, le personnage change de visage d'un plan à l'autre. Hugging Face a publié le 27/11 un test de film IA (modèle LTX-2.5) qui explique pourquoi : selon eux, le texte seul ne garde pas un personnage d'un plan à l'autre.

2/4
Leur méthode : chaque plan démarre sur les dernières images du précédent. La dernière image garde l'apparence du sujet. Les 25 dernières images (1 s) prolongent aussi le mouvement.

3/4
Autres leçons du test : un plan = un seul lieu (un renard allant de la forêt au lac a fini en fondu vers un autre renard), et 4 prises par plan. Même consigne : cornes bizarres chez la chèvre dans 3 prises sur 4. L'équipe parle de brouillons.

4/4
À tester : si ton outil accepte une image de départ, utilise la dernière image du plan 1 comme première du plan 2. C'est notre déduction, pas un résultat du billet. Source : blog Hugging Face, 27/11/2026.
