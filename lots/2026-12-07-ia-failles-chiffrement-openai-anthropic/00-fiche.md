# Lot du 07/12/2026 : des IA ont trouvé des failles dans le chiffrement d'internet. Faut-il s'inquiéter ?

## Sujet
Le 5 décembre 2026, OpenAI et Anthropic publient une déclaration commune. Leurs chercheurs ont séparément trouvé, « ces derniers mois, en testant des modèles non publiés », des faiblesses dans une partie de la cryptographie qui protège internet. Les deux sociétés écrivent que ces faiblesses sont dans les mathématiques elles-mêmes, qu'elles ont toujours existé, qu'elles ne touchent pas les standards « post-quantiques » du NIST et qu'elles « ne sont pas une menace immédiate pour le public ». Elles ont prévenu le gouvernement américain, ne publient ni leurs méthodes ni les dates exactes, et avancent la migration de leurs propres systèmes vers la première moitié de 2027.
Angle débutant : que veut dire « chiffrement cassé » dans un titre de presse, ce qui est réellement dit, et ce qui ne change pas pour toi aujourd'hui.

## Pourquoi aujourd'hui
Déclaration publiée le 05/12/2026 (veille de la tâche). Sujet non traité : recherche « chiffrement », « cryptograph », « post-quantique » dans `lots/` et `content/` : seules mentions incidentes dans les lots FlashProve (preuve de modèle), pas ce sujet. Pas le MacBook Pro. Source primaire lue en entier. Candidats écartés : Nvidia / audition de Jensen Huang (affaire judiciaire et personnes nommées), élection annulée par deepfake et débats présidentielle 2027 (justice, élections), YouTube et musique IA (source primaire non lue, voir plus bas), Anything qui ferme (échec d'une startup, peu applicable), OpenAI à 50 Md$ de revenus (chiffre « reportedly », non confirmé), mixture of experts (explicatif Numerama, bloqué pour la lecture primaire, à garder pour un lot de base).

## Sources
| Nom | URL | Date | Type |
|---|---|---|---|
| OpenAI, « Joint statement from OpenAI and Anthropic on recent advances in cryptography » | https://openai.com/index/joint-statement-recent-advances-cryptography | 2026-12-05 | primaire (lue en entier) |
| OpenAI, « Joint statement on transition to post-quantum cryptography » (Amazon, Anthropic, Apple, Cloudflare, Google, Meta, Microsoft, OpenAI, Oracle) | https://openai.com/index/joint-statement-post-quantum-cryptography/ | 2026-12-02 | primaire (lue en entier, 3 phrases) |
| CSO Online, « NSA urges immediate post-quantum shift after AI labs report cryptography breakthroughs » (cite l'avis de la NSA et la déclaration commune des agences américaines) | https://www.csoonline.com/article/4256210/nsa-urges-immediate-post-quantum-shift-after-ai-labs-report-cryptography-breakthroughs.html | non affichée sur la page lue (article de début décembre 2026) | presse |
| The Verge, « OpenAI and Anthropic found ‘weaknesses’ in internet cryptography » | https://www.theverge.com/ai-artificial-intelligence/1050928/openai-anthropic-weaknesses-internet-cryptography | 2026-12-05 | presse |

Consultées le 2026-12-07. Les pages de la NSA et de la CISA renvoient « accès refusé » (403) : leurs textes ne sont connus que par CSO Online et The Verge (« la NSA dit », jamais en fait établi par nous). La page Security Magazine (relais de l'avis de la NSA) a aussi été lue.

## Faits utilisés
Déclaration commune du 05/12 (primaire) :
- Les chercheurs des deux sociétés ont « séparément » trouvé des faiblesses dans « une partie » de la cryptographie qui protège internet, en testant des modèles non publiés.
- Elles sont « dans les mathématiques sous-jacentes » et « ont toujours existé ».
- Elles n'affectent pas les standards post-quantiques du NIST et « ne sont pas une menace immédiate pour le public ».
- Signalées au gouvernement américain, qui y a fait référence dans son annonce du 2 décembre.
- Les deux sociétés soutiennent l'appel du gouvernement à accélérer le passage à la cryptographie post-quantique, dont les nouveaux standards reposent sur d'autres principes mathématiques qui « ne partagent pas les mêmes faiblesses ». Elles disent que ces faiblesses n'ont pas de lien avec les récents articles d'Anthropic sur la cryptographie à réseaux (lattice).
- Migration de leurs propres systèmes avancée de « plusieurs années » à la première moitié de 2027 (systèmes critiques plus tôt).
- Elles testent les capacités cryptographiques de leurs modèles avant sortie pour que les défenseurs aient le temps d'agir ; accès aux résultats restreint, sécurité renforcée, méthodes et dates exactes non publiées ; garde-fous renforcés pour que les modèles commerciaux et internes n'aident pas à développer de nouvelles attaques.
Déclaration du 02/12 (primaire) : neuf sociétés (Amazon, Anthropic, Apple, Cloudflare, Google, Meta, Microsoft, OpenAI, Oracle) soutiennent les consignes du gouvernement américain : passer aux algorithmes des standards post-quantiques du NIST et accélérer la migration.
Presse (à attribuer) : selon CSO Online, la NSA demande aux propriétaires de systèmes de sécurité nationale d'« accélérer immédiatement » leur passage au post-quantique, ne nomme ni les sociétés ni les algorithmes touchés, et dit que des adversaires collectent déjà des données chiffrées pour les déchiffrer plus tard. Une déclaration commune d'agences américaines, citée par le même article, juge que ces avancées « ne présentent pas de menace immédiate et généralisée ». The Verge reprend aussi le point de la collecte de données chiffrées.

## Points incertains / à ne pas dire
- Aucun algorithme n'est nommé : ne pas dire « RSA est cassé », « Bitcoin est menacé » ou citer des courbes précises. Un commentateur cité par CSO suppose que des courbes de 256 bits sont touchées ; la NSA ne l'a pas confirmé : ne pas l'écrire.
- On ne sait pas si l'IA a « trouvé » seule ou aidée par des humains, ni ce que « faiblesses » veut dire en pratique (attaque réelle ou théorique) : la déclaration ne le précise pas. Le Monde titre qu'une attaque est possible « en théorie pour le moment » : non lu, ne pas le citer.
- Pas de lien établi avec le papier d'Anthropic du 30 novembre : la déclaration dit qu'il n'y en a pas pour les articles lattice, ne rien ajouter.
- La rumeur « une IA a cassé RSA-2048 » est évoquée par un intervenant de CSO ; ne pas la relayer.
- Nous n'avons rien testé nous-mêmes.
- Sujet proche mais distinct du script 260 « Bitcoin et quantique » (côté Mac, hors dépôt) : ici il s'agit de failles dites mathématiques trouvées par des IA, pas d'ordinateurs quantiques. Ne pas mélanger.
