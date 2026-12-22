# Fiche : Proton Translate, un traducteur qui promet de ne pas garder tes textes

**Sujet** : le 21/12/2026, Proton (entreprise suisse, messagerie chiffrée) ouvre à tous « Proton Translate », un traducteur en ligne de 75 langues, gratuit sans compte, avec une API pour les développeurs.
**Pourquoi aujourd'hui** : annonce du 21/12, utile tout de suite à un débutant (bail, courrier de banque, contrat), et angle vie privée absent de nos lots précédents. Aucun doublon dans `lots/` ni `content/` (recherche « proton », « translate » : rien).
**Catégorie** : Outils / vie privée.

## Sources
| Nom | URL | Date | Type |
|---|---|---|---|
| Proton, « Introducing Proton Translate, a private way to translate across 75 languages » (Eamonn Maguire) | https://proton.me/blog/proton-translate | 2026-12-21 | primaire (lue en entier le 22/12) |
| CyberInsider, article sur l'annonce | https://cyberinsider.com/proton-translate-private-ai-translation-service/ | 2026-12-21 | presse (recoupe limites et prix) |

## Chiffres vérifiés dans la source Proton
- 75 langues ; texte, images, documents (photo, PDF, Word, PowerPoint) ; original et traduction côte à côte.
- Réglage « Style » : naturel ou littéral, niveau de formalité, genre grammatical, contexte libre. « Careful mode » : plus de temps de calcul, meilleure précision annoncée.
- Dictée : on parle, il transcrit et traduit.
- Limites : 2 000 caractères sans compte, 5 000 avec compte gratuit, 10 000 avec une offre payante Proton. Limites de débit appliquées.
- Web seulement pour l'instant ; applis mobiles « si assez d'intérêt ».
- API : 5 crédits par million de caractères, compatible API Google Translate et DeepL ; 5 $ de crédits Lumo = 1 million de caractères.
- Vie privée (déclaré par Proton) : chiffrement dans le navigateur avant envoi, déchiffrement sur l'appareil, contenu gardé en mémoire sans écriture sur disque, pas de journaux côté serveur, pas d'entraînement d'IA sur les traductions, infrastructure Lumo en Suisse et en Europe.
- Test à l'aveugle (réalisé par Proton) : 13 paires de langues, 187 comparaisons, notes de 1 à 5 ; résultats préférés « plus de deux fois plus souvent » que Google Translate.

## Points incertains
- Le test de qualité est interne à Proton : aucune évaluation tierce trouvée. Ne pas écrire « meilleur que Google ».
- « Pas de journaux » et « pas d'entraînement » sont des déclarations, pas des audits. Le texte transite quand même par un serveur (CyberInsider le rappelle ; le billet Proton parle de chiffrement, pas de calcul local).
- Interface en français et langues exactes disponibles : non vérifiées. Les chemins de menu (« Style », « Careful mode ») viennent du billet, à contrôler à l'écran avant la voix.
- Pas d'avis sur Google Translate lui-même : Proton compare, nous ne le faisons pas.
