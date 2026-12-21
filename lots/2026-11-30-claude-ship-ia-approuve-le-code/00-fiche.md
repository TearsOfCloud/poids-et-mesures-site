# Lot du 30/11/2026 : une IA peut maintenant dire « c'est bon » sur le travail d'un développeur (Claude Ship)

## Sujet
Anthropic lance en bêta « Claude Ship » (annonce du 23 novembre 2026) : après qu'un développeur a proposé une modification de code (une « pull request », c'est-à-dire une demande de relecture avant intégration), trois agents prennent le relais : Code Review (relit), PR Steward (corrige ce qui bloque), Claude Approvals (peut approuver si la règle de l'équipe l'autorise). Selon Anthropic, la règle est écrite par l'équipe dans un fichier du dépôt ; on conseille de commencer en « mode observation » (l'IA affiche sa décision mais n'approuve rien).
Angle débutant : même sans coder, la question « qui valide le travail de l'IA ? » se pose à tous. Deux réflexes transférables (déductions à nous, signalées comme telles) : demander à l'IA la liste de ce qu'elle a changé et comment l'annuler ; comparer ses décisions aux tiennes avant de lui laisser le dernier mot.

## Pourquoi aujourd'hui
Annonce du 23/11/2026 (page de la presse tech du 24/11), sujet jamais traité : recherche « Ship », « pull request », « Approvals » dans `lots/` et `content/` sans résultat. Pas le MacBook Pro. Pas une rumeur : annonce officielle, produit disponible en bêta. Candidats du jour écartés : enquête sur les enregistrements de rendez-vous par IA (vie privée de personnes, sujet sensible), Rocket qui ferme (nouvelle d'entreprise), Jensen Huang devant le Congrès et OpenAI contre Apple (politique et procédures judiciaires), Palantir et armée polonaise (sensible), « jeu IA tyrannique » (divertissement), 1Password piraté et Quad9 (sources primaires non lues), data centers d’Île-de-France (Le Monde, article payant non lu).

## Sources
| Nom | URL | Date | Type |
|---|---|---|---|
| Anthropic (claude.com), « Introducing Claude Ship » | https://claude.com/resources/articles/introducing-claude-ship | 2026-11-23 | primaire |
| Anthropic (claude.com), page produit Claude Ship (FAQ) | https://claude.com/product/claude-ship | non datée (consultée 2026-11-30) | primaire |
| The Register, « Claude Ship puts AI at the helm of pull request approvals » (R. Speed) | https://www.theregister.com/ai-and-ml/2026/11/24/claude-ship-puts-ai-at-the-helm-of-pull-request-approvals/5311883 | 2026-11-24 | presse (tiers : témoignage d'un ingénieur sceptique) |

Consultées le 2026-11-30, pages lues en entier via curl (texte extrait). La documentation technique liée (« documentation », « setup guide ») n'a pas été ouverte.

## Faits utilisés
- Date de l'annonce : 23 novembre 2026, « disponible aujourd'hui en bêta » (Anthropic).
- Claude Ship = Code Review (déjà disponible pour tous les clients concernés) + deux agents en bêta : PR Steward et Claude Approvals.
- Code Review relit la modification, vérifie ses propres trouvailles de façon « adversariale » avant de les publier, niveaux Quick / Standard / Deep par dépôt.
- PR Steward : intervient sur les tests automatiques qui échouent, les conflits de fusion et les remarques de relecture ; « conçu pour ne pas approuver ni fusionner » ; après chaque envoi il commente ce qu'il a changé et comment l'annuler ; `@claude stop` pour l'arrêter.
- Claude Approvals : applique une politique écrite par l'équipe sous forme de fichier dans le dépôt ; peut approuver des changements « routiniers » si la politique le permet, ou exiger une validation humaine ; fonctionne comme « un CODEOWNERS plus intelligent » (CODEOWNERS = fichier qui dit qui doit relire quoi). Anthropic recommande de commencer en mode observation avant d'exiger son feu vert.
- Équipe Claude Code d'Anthropic (chiffres annoncés par Anthropic, non mesurés par un tiers) : « Claude écrit la plupart de notre code » ; entre juin et septembre, les modifications fusionnées ont « plus que doublé » et la part de celles annulées a baissé de plus de 40 %. Ce sont les chiffres d'une équipe qui utilise son propre produit.
- Exemple d'Anthropic : une erreur dans la documentation de l'API d'analyse (une clé d'administrateur laissait croire qu'elle donnait accès aux usages Pro et Team) corrigée et fusionnée le soir même, après Code Review, relecteur de doc et Claude Approvals.
- Disponibilité : offres Claude Team et Enterprise, dépôts GitHub uniquement ; commande `/ship` dans Claude Code. Pas disponible avec Zero Data Retention, la configuration HIPAA ou des clés de chiffrement gérées par le client.
- Coût : facturé à l'usage (tokens), plafonds de dépenses réglables ; une politique qui utilise la relecture de Claude déclenche une relecture facturée, même en mode observation.
- Avertissement d'Anthropic : « Claude Ship uses AI and may miss bugs, security vulnerabilities, or other issues ».
- The Register : « Approuver n'est pas fusionner », les protections existantes et tests requis continuent de s'appliquer.

## Points incertains / à ne pas dire
- Rien n'est testé par nous ; aucune mesure indépendante de la qualité des approbations. Les chiffres « plus que doublé » et « moins de 40 % annulées » sont ceux d'Anthropic sur sa propre équipe : ne pas les généraliser.
- Ne pas dire que l'IA « remplace les relecteurs » : Anthropic parle de laisser les humains aux changements qui le demandent ; chaque équipe décide.
- Ne pas citer l'ingénieur sceptique du Register comme une opinion générale : un témoignage anonyme.
- Les deux réflexes « grand public » (liste des changements, comparaison avant délégation) sont des déductions à nous, pas des conseils d'Anthropic. Seul « commence en mode observation » vient d'Anthropic.
- Ne pas dire que le grand public peut l'utiliser : réservé aux offres Team/Enterprise sur GitHub.
- La date : Anthropic date l’annonce du 23/11, la presse du 24/11 (fuseaux). Écrire « 23 novembre » (source primaire).
