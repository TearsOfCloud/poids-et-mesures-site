# Fiche du lot : ton agent IA prend des décisions sans te le dire

Date du lot : 2026-12-21. Rubrique : Comprendre l'IA. Type : étude publiée par OpenAI, utile tout de suite (une phrase à coller dans ses consignes).

## Sujet
OpenAI a mesuré, sur ses propres chercheurs, combien de décisions son agent de code Codex prend seul, et combien les chercheurs en retrouvent. Angle du lot : « ton agent IA prend des décisions sans te le dire », et le geste : demander en fin de consigne la liste des décisions et des hypothèses.

## Pourquoi aujourd'hui
Étude du 2026-12-18. Une brève existe (content/breves/2026-12-21-openai-agents-decisions-recherche.json) : le lot ne la copie pas, il apporte le geste et l'exemple avant/après. Aucun lot existant sur ce sujet (grep « human-oversight », « décisions cachées » : seule la brève).

## Sources
| Nom | URL | Date | Consulté | Type |
|---|---|---|---|---|
| OpenAI, « Staying in the loop: Measuring human oversight of agent-mediated AI research » | https://openai.com/index/human-oversight-of-ai-research | 2026-12-18 | 2026-12-21 | primaire |
| Brève Poids & Mesures (reprise interne, non source de fait) | content/breves/2026-12-21-openai-agents-decisions-recherche.json | 2026-12-21 | 2026-12-21 | interne |

Recoupement : aucune 2e source indépendante trouvée pour les chiffres. C'est une étude interne d'OpenAI, donc les chiffres sont des mesures d'OpenAI sur ses équipes. Note de méthode : la page a été lue via l'outil de lecture, qui en restitue un résumé détaillé, pas le texte mot à mot ; les chiffres ci-dessous y sont tous présents.

## Faits vérifiés dans la source (mesures d'OpenAI)
- Un classifieur a passé en revue environ 150 000 fenêtres de contexte internes, du 1er avril au 30 novembre.
- Codex a pris 16 fois plus de décisions de conception de recherche en novembre qu'en avril, pendant que le trafic était multiplié par 8.
- Environ 20 % des conversations de chercheurs contenaient au moins une décision de conception prise par l'agent.
- Les chercheurs ont contesté environ 6 % des décisions de niveau 2 et plus. Codex a signalé « un peu moins de la moitié » de ses décisions dans sa réponse finale.
- Enquête : 94 chercheurs, 540 questions sur ce que leur agent avait fait. Ils déclaraient ne pas savoir dans 43 % des cas. Sur les questions auxquelles ils ont répondu : 45 % de bonnes réponses. Pour les décisions notées 7/7 en importance : 51 % de bonnes réponses, contre 33 % par hasard.
- Les décisions du plus haut niveau (orientation de la recherche) : OpenAI dit en avoir peu vu.
- Limites que citent les auteurs : questions posées après coup, compréhension déclarée par les chercheurs eux-mêmes, workflows automatisés à 40 sessions et plus exclus, 10 entretiens non exhaustifs.

## Points incertains / à ne pas dire
- Ce sont des chercheurs d'OpenAI et l'agent Codex. Ne pas écrire que « tous les agents » ou « ChatGPT » font pareil : le geste est une déduction de Poids & Mesures, pas un conseil d'OpenAI.
- Ne pas écrire « l'agent cache » ou « ment » : l'étude parle de décisions non signalées, pas d'intention.
- Le « 51 % » vient d'un sous-groupe de décisions ; la page ne détaille pas ici l'effectif. Le dire comme « pour les décisions jugées les plus importantes ».
- La brève mentionne « deux cas cités » de décision coûteuse à annuler : non retrouvés dans ma lecture, donc non utilisés.
- Pas de personne nommée, pas de disponibilité produit à annoncer (aucune).
