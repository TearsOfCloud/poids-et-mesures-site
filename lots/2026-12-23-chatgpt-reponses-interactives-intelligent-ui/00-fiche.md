# Fiche : ChatGPT construit une interface pour chaque réponse (Intelligent UI)

**Date du lot** : 2026-12-23. **Rubrique** : outils.

## Sujet
OpenAI explique (article technique du 18/12/2026) comment ChatGPT peut répondre avec un petit outil sur mesure (comparaison côte à côte, curseur, calculateur) au lieu d'un simple texte. Le produit existe depuis le 07/10/2026 (note de version) ; l'article du 18/12 donne le « pourquoi » et le « comment ».

## Pourquoi aujourd'hui
Aucun des sujets de la veille du jour (DeepMind surveillance d'agents, Git 2.98, Liquid AI, OpenAI Voyager) n'était libre : tous ont déjà une brève dans `content/`. Ce sujet est absent de `lots/` et `content/` (recherche sur « Intelligent UI »). Il parle à un débutant : on voit la différence tout de suite en ouvrant ChatGPT. **Honnêteté** : ce n'est pas une nouveauté produit du jour ; l'actu est l'explication publiée le 18/12. À dire à l'oral (« OpenAI a expliqué le 18 décembre »), sans faire croire à un lancement.

## Sources
| Nom | URL | Date de la source | Type |
|---|---|---|---|
| OpenAI — How we built Intelligent UI in ChatGPT (Andrew Chen, Ethan Kay) | https://openai.com/index/how-we-built-intelligent-ui/ | 2026-12-18 | primaire (lu en entier) |
| OpenAI — ChatGPT release notes, entrée « GPT-6 and Intelligent UI in ChatGPT » | https://help.openai.com/en/articles/6825453-chatgpt-release-notes | 2026-10-07 | primaire (entrée lue) |

## Faits vérifiés dans les sources
- Premières formes de réponse : Markdown, puis HTML écrit par le modèle, puis cartes prédéfinies. HTML : « lent à générer » ; sur mobile, rendu dans une WebView, les applis « plantaient parfois quand plusieurs WebViews étaient ouvertes ». (article)
- Carte météo prédéfinie : pour comparer deux villes, ChatGPT pouvait montrer la carte deux fois mais pas les mettre côte à côte. (article)
- Intelligent UI : le modèle compose l'interface avec des composants de base (syntaxe JSX) et du JavaScript pour l'interactivité ; un compilateur côté serveur, un moteur d'exécution côté appli, des rendus natifs sur mobile. « La majorité des conversations ChatGPT commencent sur mobile. » (article)
- Streaming : l'utilisateur peut déplacer un curseur pendant que la réponse s'écrit ; il ne revient pas en arrière quand la suite arrive. (article)
- Le code écrit par le modèle tourne dans un bac à sable isolé ; accès limité par une API restreinte ; OpenAI dit avoir fait des tests d'attaque automatisés avec un point d'envoi leurre (« honeypot »). (article, déclaration d'OpenAI)
- OpenAI dit que Codex a ramené le surcoût de calcul serveur d'« plus du double » à « un pourcentage à un chiffre ». (article, non utilisé à l'oral)
- Exemples cités dans l'article : mettre une recette à l'échelle (3 → 7 bagels), tracer ses 8 dernières courses de 5 km, trouver les heures où deux fuseaux sont éveillés, un simulateur de coucher de soleil. (article)
- Disponibilité (note du 07/10) : déploiement mondial pour Plus, Pro, Business, Enterprise, puis Free et Go le lendemain ; Entreprise selon réglage admin ; ChatGPT choisit le format automatiquement et garde le texte simple quand il suffit ; disponible de Instant à Extra High ; l'option « Pro reasoning » ne le gère pas. (note de version, à jour au 07/10 seulement)

## Points incertains
- La note de version date du 07/10 : la disponibilité par offre a pu changer depuis. Dire « selon la note d'octobre ».
- Aucun test indépendant de la sécurité ou de la vitesse. Tout est déclaration d'OpenAI.
- Les phrases à essayer viennent des exemples de l'article ; ChatGPT choisit lui-même le format, donc le résultat n'est pas garanti. Non testé en vrai par nous (pas d'accès à ChatGPT dans la tâche) : à tester sur le Mac avant la voix.
- Ne pas affirmer que « les concurrents ne le font pas » : non vérifié.
