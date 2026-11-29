# Carrousel 4:5, 8 slides (analyse, pas une copie du Reel)

1. **Titre : Ton personnage IA change de visage ?** Corps : Un test publié le 27 novembre 2026 par Hugging Face constate le problème et essaie une méthode pour le réduire.
2. **Titre : Un film, c'est des plans.** Corps : Dans ce test, chaque plan est généré à partir d'un texte. Selon le billet, rien ne garde le héros du plan 1 identique dans le plan 2 si on n'ajoute rien.
3. **Titre : Ce que constate le test.** Corps : Selon l'auteur, les consignes seules ne gardent pas un personnage, ni un décor, d'un plan à l'autre (paraphrase, modèle LTX-2.5 de Lightricks).
4. **Titre : La méthode : le relais.** Corps : Le plan suivant démarre sur les dernières images du précédent. Dernière image : même apparence. Dernière seconde (25 images) : même mouvement aussi.
5. **Titre : Un plan, un lieu.** Corps : Un plan menant un renard de la forêt au lac s'est terminé par un fondu vers un autre renard. Leur règle : un plan reste dans un seul lieu.
6. **Titre : Plusieurs prises.** Corps : Quatre prises par plan, une choisie. La même consigne a donné des cornes bizarres à la chèvre dans 3 prises sur 4. Ils parlent de brouillons.
7. **Titre : Annoncé et mesuré.** Corps : Mesuré par l'auteur, sur une puce AWS Trainium3 : 22 à 23 s pour un clip de 10 s avec son (2048×1024), modèles déjà chargés, sur la moitié de la machine. LTX annonce 23,7 s en 1080p avec sa propre API. L'auteur n'a pas trouvé de mesure CUDA comparable.
8. **Titre : À tester chez toi.** Corps : Outil avec image de départ ? Dernière image du plan 1 = première image du plan 2, un lieu par plan, 4 essais. C'est notre déduction, pas un résultat du billet. Source : Hugging Face, 27/11/2026.
