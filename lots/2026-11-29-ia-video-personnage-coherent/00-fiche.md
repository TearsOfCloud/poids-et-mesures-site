# Lot du 29/11/2026 : comment garder le même personnage d'un plan à l'autre dans une vidéo IA

## Sujet
Le 27 novembre 2026, l'équipe Hugging Face publie un billet de blog : l'un des trois auteurs (billet écrit à la première personne) a généré de petits films avec le modèle vidéo LTX-2.5 (société Lightricks) sur une machine AWS Trainium3, avec la bibliothèque diffusers. Le billet est technique, mais il contient une réponse claire à un problème que tout le monde voit en vidéo IA : le personnage change d'un plan à l'autre. Selon l'auteur, les consignes seules ne gardent pas un personnage, ni une montagne, d'un plan à l'autre (traduction libre de « Prompts alone do not keep a character, or a mountain, from one shot to the next »). Sa méthode : un film = une liste de plans (comme un storyboard, un fichier JSON), chaque plan démarre sur les dernières images du plan précédent (« from ») ou se termine sur les premières images du plan suivant (« to »). Autres règles tirées de ses essais : un plan reste dans un seul lieu (sinon le modèle enchaîne par un fondu vers un autre renard), et on fait plusieurs prises de chaque plan (4 prises, la même consigne a donné des cornes bizarres à la chèvre dans 3 prises sur 4).
Angle débutant : pourquoi un film IA « change de visage », et le réflexe à tester dans un outil qui accepte une image de départ.

## Pourquoi aujourd'hui
Billet publié le 27/11/2026 (commentaire le plus récent le 28/11). Sujet jamais traité : recherche « LTX », « Trainium », « Hugging Face » vidéo dans `lots/` et `content/` sans résultat. Pas le MacBook Pro. Pas de rumeur : c'est un compte rendu d'essais signé, avec code et fichiers publics. Candidats du jour écartés : Samsung « Recompose » (fonction repérée dans le code d'une bêta, non annoncée : rumeur), Anthropic et « sabotage » (accusation et démenti, source primaire introuvable, page presse bloquée), OpenAI contre Apple (procédure judiciaire), Palantir et armée (sujet sensible), Nvidia et Chine (géopolitique, page presse bloquée), llama.cpp sur AMD (trop niche).

## Sources
| Nom | URL | Date | Type |
|---|---|---|---|
| Hugging Face, blog, « Taking Trainium3 to the Track: Generating Videos with LTX-2.5 » (D. Corvoysier, J. Huang, S. Paul) | https://huggingface.co/blog/video-trainium3 | 2026-11-27 | primaire (compte rendu d'essais de l'équipe, avec code) |

Consultée le 2026-11-29, page lue en entier via curl (texte extrait). Le dépôt de code (dacorvo/video-generation) et les fichiers de films cités par le billet n'ont pas été ouverts.

## Faits utilisés (tous tirés du billet)
- Machine : trn3.48xlarge, 64 NeuronCores, prêtée un mois via le partenariat Hugging Face–AWS.
- Modèle : LTX-2.5 de Lightricks, génère vidéo et son ensemble. Entrée : liste JSON de plans (nom, consigne, graine optionnelle). Consigne conseillée : un paragraphe (style, sujet, mouvement, caméra, lumière, son).
- « from » : le plan démarre sur les dernières images d'un plan précédent ; la dernière image garde l'apparence du sujet à travers la coupe ; les 25 dernières images (1 s) prolongent aussi le mouvement. « to » : le plan se termine sur les premières images d'un plan suivant.
- Film du phoque : 4 plans ; le plan clé (l'iceberg qui se retourne) est fait en premier, le plan d'avant se termine sur ses 9 premières images, le plan d'après démarre sur ses 25 dernières.
- Un plan = un lieu : dans une première version du film du renard, un plan menait le renard de la forêt au lac ; le modèle a fait un fondu enchaîné vers un autre renard.
- Prises : « 4 prises de chaque nouveau plan, j'en ai choisi une ». Même consigne : cornes bizarres chez la chèvre dans 3 prises sur 4.
- Limites annoncées : détails parfois faux, chaque plan fait son propre son (le son ne se prolonge pas d'un plan à l'autre), un plan dure 20 s au maximum, usage « brouillon ».
- Performance (mesurée par l'auteur) : clip de 10 s avec son, 2048×1024, 22 à 23 s de calcul une fois les modèles chargés, sur la moitié de la machine ; première tentative 5 min 20 s à 960×544. Comparaison avec l'API de LTX (23,7 s pour 10 s en 1080p, chiffre annoncé par LTX) ; aucune mesure CUDA comparable trouvée par l'auteur.
- Même code, même fichier de film, même graine : le même film, « octet pour octet ».
- Extension robotique : un plan peut démarrer sur la première seconde d'une vraie vidéo de caméra et inventer la suite ; une seule image ne suffit pas (le modèle ne peut pas deviner la vitesse). Les vidéos ne suivent pas les commandes du robot.

## Points incertains / à ne pas dire
- Le billet constate que le texte seul ne garde pas le personnage ; il n'explique pas pourquoi le modèle dérive. Nous ne donnons aucune cause technique. « Pourquoi » dans l'accroche renvoie seulement à ce constat.
- Résultats du billet : from/to, 25 images = 1 s, renard/fondu, 4 prises, chèvre 3 sur 4, chiffres de vitesse. Déductions à nous (signalées comme telles à l'écran) : réutiliser la dernière image dans un autre outil vidéo, et « un lieu par plan » comme règle valable ailleurs.
- Le billet teste LTX-2.5 avec diffusers. Dire que « la même idée existe dans tous les outils » serait faux : on suggère seulement de tester la méthode dans un outil qui accepte une image de départ. C'est notre déduction, pas un résultat du billet.
- Aucun chiffre de coût, de prix ou de qualité par rapport à d'autres modèles : le billet n'en donne pas.
- Ne pas parler de « film IA prêt à diffuser » : l'auteur dit « brouillon ».
- Les performances Trainium3 ne sont pas utiles au grand public : seulement en carrousel, avec « annoncé / mesuré ».
- Nous n'avons rien testé nous-mêmes. Dire « selon Hugging Face ».
