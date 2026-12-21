# Fiche du lot : Copié aujourd'hui, lu plus tard ? Microsoft avance à fin 2027 son passage au post-quantique

Date du lot : 2026-12-21. Type : Décryptage / Comprendre (catégorie retenue : Décryptage). Source primaire lue en entier.

## Sujet
Le 18 décembre 2026, Microsoft (billet de son directeur technique Azure) avance de 2029 à la fin 2027 sa cible pour faire passer ses produits et services critiques à une cryptographie hybride, incluant des algorithmes post-quantiques. Angle différent du lot du 07/12 : pas « les failles trouvées par des IA », mais l'idée « récolter maintenant, déchiffrer plus tard » et ce que ça change pour un particulier (mises à jour, messageries, gestionnaire de mots de passe), sans panique : ce qui est connu et ce qui ne l'est pas.

## Correction de date importante
La mission indique « cité par CNBC le 20/12/2026 ». Les sources lues donnent le 18/12/2026 : billet Microsoft Security Blog (18/12, 17 h UTC), Windows Experience Blog (18/12), Microsoft Responds (18/12), CyberScoop (18/12), The Next Web (18/12), Neowin (19/12). L'URL CNBC trouvée porte aussi 2026/12/18 ; la page n'a pas pu être ouverte (erreur côté site). Date à écrire dans le lot : 18 décembre. Ne pas écrire « 20 décembre ».

## Pourquoi aujourd'hui
Annonce du 18/12 (3 jours). Recherche « post-quantique », « chiffrement » dans `lots/` et `content/` : sujet voisin = `lots/2026-12-07-ia-failles-chiffrement-openai-anthropic` et la brève `content/breves/2026-12-06-openai-anthropic-failles-cryptographie.json`. Ils parlent des faiblesses trouvées par les labos d'IA ; ici : l'annonce de Microsoft, « récolter maintenant, déchiffrer plus tard », et les gestes d'un particulier. Pas de reprise des faits du 07/12 hors un renvoi bref.

## Sources
| Nom | URL | Date | Consulté | Type |
|---|---|---|---|---|
| Microsoft Security Blog, « Accelerating the transition to stronger cryptography » (M. Russinovich) | https://www.microsoft.com/en-us/security/blog/2026/12/18/accelerating-the-transition-to-stronger-cryptography/ | 2026-12-18 | 2026-12-21 | primaire (lue en entier) |
| Windows Experience Blog, « Moving to post-quantum cryptography with Windows » | https://blogs.windows.com/windowsexperience/2026/12/18/moving-to-post-quantum-cryptography-with-windows/ | 2026-12-18 | 2026-12-21 | primaire (lue en entier) |
| Microsoft Responds, « Microsoft responds to AI advances with an accelerated post-quantum cryptography timeline » | https://news.microsoft.com/microsoft-responds/2026/12/18/microsoft-responds-to-ai-advances-with-an-accelerated-post-quantum-cryptography-timeline/ | 2026-12-18 | 2026-12-21 | primaire |
| Microsoft Security Blog, « Accelerating the quantum-safe timeline » (cible 2029, « récolter maintenant, déchiffrer plus tard ») | https://www.microsoft.com/en-us/security/blog/2026/06/30/microsoft-advances-quantum-safe-security-as-the-risk-timeline-shifts/ | 2026-06-30 | 2026-12-21 | primaire |
| CyberScoop, « Microsoft joins tech industry push for faster post-quantum encryption adoption » | https://cyberscoop.com/microsoft-accelerates-post-quantum-cryptography-2027-linux-foundation/ | 2026-12-18 | 2026-12-21 | secondaire (recoupe) |
| Neowin | https://www.neowin.net/news/microsoft-accelerates-its-post-quantum-cryptography-transition-by-two-years/ | 2026-12-19 | 2026-12-21 | secondaire (recoupe) |
| CNBC | https://www.cnbc.com/2026/12/18/microsoft-post-quantum-cryptography.html | 2026-12-18 (d'après l'URL) | page non ouverte | secondaire, non lue : ne pas citer |
| Signal, « Signal Protocol and Post-Quantum Ratchets » | https://signal.org/blog/spqr/ | 2025-10-02 | 2026-12-21 | primaire (exemple de messagerie) |

## Faits vérifiés (source primaire Microsoft, à attribuer « selon Microsoft »)
- Microsoft avance à la fin 2027 sa cible pour la transition de ses produits et services critiques vers la cryptographie hybride. La cible de juin 2026 était 2029. Aucun produit précis n'est nommé.
- Cryptographie hybride : combiner plusieurs algorithmes, par exemple classiques et post-quantiques ; cela donne aussi de l'agilité pour changer d'algorithme quand les standards évoluent.
- Raison donnée : un paysage de menaces accéléré par l'IA ; le quantique restait le premier moteur, le risque lié à l'IA « solidifies the need to move to PQC more quickly ». Renvoi à un avis de la NSA.
- Microsoft rejoint une déclaration commune (Amazon, Anthropic, Apple, Cloudflare, Google, Meta, OpenAI, Oracle) et la Post-Quantum Cryptography Alliance (projet de la Linux Foundation).
- Début 2027 : outils de préparation (Security Exposure Management, Perception, MDASH pour le code). Feuille de route mise à jour fin janvier 2027.
- Conseils aux organisations : moderniser et corriger les systèmes, inventaire des algorithmes, commencer par TLS 1.3. Cible surtout entreprises et développeurs.
- Windows (blog Windows) : Windows 11 24H2 et suivants, Windows Server 2025 et Windows 365 Cloud PC prennent en charge les algorithmes ML-KEM et ML-DSA et l'échange de clés TLS 1.3 hybride, via mises à jour logicielles sur appareils compatibles. Edge applique par défaut, depuis la version 147, une protection post-quantique hybride pour les connexions compatibles.
- Billet du 30/06 (primaire) : l'attaque « récolter maintenant, déchiffrer plus tard » (des données chiffrées interceptées aujourd'hui pourraient être déchiffrées plus tard) est décrite comme une préoccupation ; Microsoft recommande de prioriser les données à longue durée de confidentialité.
- Signal (primaire, 02/10/2025) : mise à niveau post-quantique (PQXDH, puis SPQR) déployée progressivement, sans action de l'utilisateur ; garder l'appli à jour est logiquement nécessaire (déduction, non écrite par Signal).

## Annonce / objectif (pas un fait accompli)
- « Fin 2027 » est une cible de Microsoft pour ses produits et services critiques, pas un fait réalisé ni une date limite pour les particuliers. Le plan détaillé n'est pas publié (fin janvier 2027).

## Points incertains / à ne pas dire
- Pas de date connue pour un ordinateur quantique capable de casser le chiffrement actuel : aucune des sources lues n'en donne. Ne pas en avancer. Dire que les textes lus n'en donnent pas.
- Gestionnaire de mots de passe : aucune source lue ne dit quoi que ce soit sur ce point. Ne pas affirmer que tel gestionnaire est protégé ou non. Aucun des textes lus ne demande aux particuliers de changer leurs mots de passe à cause de cette annonce : dire « aucune source lue ne le demande ».
- Messageries : seul Signal est vérifié (blog d'octobre 2025). Ne rien dire de WhatsApp, iMessage, Telegram (non vérifiés). Pas de personnes nommées : Russinovich n'est pas cité à l'oral ; dire « le directeur technique d'Azure » ou « Microsoft ».
- NSA : l'avis est cité par Microsoft (note), non lu directement ; le contenu précis vient de CSO Online (lot du 07/12). Dire « selon Microsoft, un avis de la NSA ».
- Rien sur la disponibilité en France ni sur le coût : ne pas promettre. Les mises à jour Windows/Edge dépendent des appareils compatibles.
- Rumeur « une IA a cassé RSA » : ne pas relayer (voir lot du 07/12).
- Le geste « vérifier sa version de Windows et d'Edge » est une déduction de Poids & Mesures à partir des versions citées par Microsoft ; les chemins de menus (Paramètres puis Système puis À propos de ; edge://settings/help) sont à contrôler sur une machine avant la voix.
