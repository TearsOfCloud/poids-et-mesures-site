# Lot du 18/12/2026 : dicter à voix haute dans presque toutes les applis avec Claude (« quick write »)

## Sujet
Le 17 décembre 2026, Anthropic lance en bêta « quick write » dans Claude Desktop (Mac, Windows, Linux avec X11). On maintient une touche, on parle, on relâche : les mots sont écrits à l'endroit du curseur, dans presque n'importe quelle appli (un mail en cours, un document, un champ de site web). Par défaut, Claude nettoie la dictée (on peut se reprendre en parlant) ; on peut désactiver ce nettoyage pour obtenir ses mots exacts. Deux autres touches permettent de demander à Claude de rédiger ou de modifier un texte (« réponds que jeudi me convient »). La page d'aide détaille la vie privée : l'audio n'est pas stocké, mais il est envoyé ; le texte nettoyé est enregistré dans une liste que l'on peut supprimer.
Angle débutant : parler plutôt que taper, sans changer d'appli, et ce qu'il faut savoir avant d'activer un micro permanent.

## Pourquoi aujourd'hui
Annonce du 17/12/2026 (journal des nouveautés et page d'aide mise à jour le jour même). Sujet jamais traité : recherches « dict », « quick write », « parler », « voix » dans `lots/` et `content/` : seul résultat, un mot dans la fiche du 11/11 sans rapport. Pas le MacBook Pro. Pas de rumeur : fonction lancée, documentée par l'éditeur. Candidats écartés : Mistral 5 (modèles à poids ouverts, source primaire non lue : pas de brève sans source primaire), GPT-6.3 Astra et surveillance (usage détourné, personnes nommées possibles, sensible), plainte contre Grok (santé, justice), amende TikTok (justice), Nvidia et Lutnick (géopolitique, politique), Thinking Machines (TechCrunch bloqué, source primaire non lue).

## Sources
| Nom | URL | Date | Type |
|---|---|---|---|
| Claude, journal des nouveautés, « Dictate with quick write » | https://claude.com/changelog/dictate-with-quick-write | 2026-12-17 | primaire |
| Centre d'aide Claude, « Use quick write in Claude Desktop » | https://support.claude.com/en/articles/18981055 | 2026-12-17 (page « mise à jour aujourd'hui » au moment de la lecture, 2026-12-18) | primaire |
| The Verge, « You can use Claude to dictate text in other apps and websites now » | https://www.theverge.com/ai-artificial-intelligence/1058421/anthropic-claude-quick-write-dictation | 2026-12-17 | presse (recoupement seulement ; aucun fait n'en est tiré sauf mention) |

Consultées le 2026-12-18, pages lues en entier via curl (texte extrait). Aucun test réalisé par nous.

## Faits utilisés (tous tirés des deux pages primaires)
- Bêta, plans Free, Pro, Max et Ultra. Claude Desktop 19.28495.0 ou plus récent ; macOS 14 ou plus, Windows, Linux avec X11 (Wayland non pris en charge). Sur un ordinateur géré par une organisation, la fonction reste coupée tant qu'un administrateur ne l'allume pas.
- Activation : Settings > Desktop app > Quick write > « Dictate anywhere » ; lire l'avis sur ce qui est envoyé ; sur Mac, autoriser Accessibilité et Micro.
- Dictée : maintenir Commande de droite (Mac) ou Ctrl de droite (Windows, Linux), parler, relâcher. Texte tapé au curseur ; s'il n'y a nulle part où écrire, il est copié dans le presse-papiers. La dictée s'arrête seule après deux minutes. Échap annule (avec nettoyage actif, Échap tape les mots tels que dits).
- « Clean up dictation » : actif par défaut (journal des nouveautés), désactivable.
- « Écris pour moi » : Parler = Commande de droite + Option de droite (Mac) ou Ctrl de droite + Maj de droite (Windows, Linux), exemple de la page : « reply that Thursday works ». Taper = Option de droite (Mac) ou Alt de droite. Texte sélectionné avant = Claude le modifie ou répond à une question dessus ; le remplacement est en texte brut (liens, gras perdus).
- Ne tape pas dans : terminaux, gestionnaires de mots de passe, champs sécurisés, applis de la liste « ne jamais taper », zones qui ne sont pas des champs de texte.
- Vie privée (page d'aide) : l'audio n'est pas stocké ; l'audio, y compris les personnes qui parlent près de toi, est envoyé après 0,7 seconde ; avec le nettoyage actif, les mots dictés et le type d'appli sont aussi envoyés à Claude. Le texte dicté n'est pas stocké, sauf si Claude le nettoie ou si tu lui demandes ensuite de travailler dessus ; on peut retrouver et supprimer les dictées enregistrées dans Settings > Privacy. Un enregistrement complet de la requête est gardé un temps limité même après suppression de la liste ; les requêtes signalées par les systèmes de sécurité peuvent être gardées plus longtemps. Pas utilisé pour entraîner les modèles, quel que soit le réglage « améliorer l'IA », sauf contenu signalé pour revue de sécurité. Pas de capture d'écran ; avec rien de sélectionné, Claude peut demander à lire le texte de la fenêtre et ne le fait que si on dit oui.
- Les requêtes comptent dans les limites d'usage. L'éditeur écrit que Claude peut se tromper et qu'il faut vérifier le résultat.

## Points incertains / à ne pas dire
- Nous n'avons rien testé : qualité de reconnaissance en français, vitesse, comportement dans telle appli précise. Ne pas promettre « ça marche en français » : les pages lues ne listent pas les langues de quick write (l'article de presse parle de langues de dictée, non vérifié par nous, ne pas l'utiliser).
- Ne pas dire « gratuit pour toujours » : bêta, disponible sur les plans cités ; limites d'usage s'appliquent.
- Ne pas dire « rien n'est conservé » : l'audio n'est pas stocké, mais le texte nettoyé l'est (liste suppressible) et un enregistrement complet est gardé un temps limité.
- Les noms de menus viennent de la version anglaise de la page d'aide ; ne pas affirmer leurs traductions françaises.
- Le sujet est propre à Claude : formuler comme une actualité, pas comme un classement face à d'autres outils de dictée (aucune comparaison faite).
- Un sujet voisin (Reel « parler au lieu de taper », script 252 côté Mac) existe sur mobile ; ne pas le recopier, celui-ci porte sur l'ordinateur.
