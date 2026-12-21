# Fiche du lot : Une IA qui tourne chez toi, sans abonnement ? Meta Muse Glimmer 1.5

Date du lot : 2026-12-21. Type : Innovation / Comprendre l'IA. Source primaire lue en entier.

## Sujet
Le 18 décembre 2026, Meta (Meta Superintelligence Labs) publie Muse Glimmer 1.5 : modèle à 30 milliards de paramètres, dense et multimodal (images et vidéos en entrée), sous licence Apache 2.0, avec poids à télécharger et versions quantifiées. Angle : « une IA qui tourne chez toi, sans abonnement ». On explique poids ouverts, licence Apache 2.0, paramètres, quantification, et on donne un geste : tester un modèle local avec LM Studio.

## Pourquoi aujourd'hui
Publication du 18/12/2026 (3 jours). Recherche « glimmer » dans `lots/` et `content/` : aucun résultat. Proche mais distinct des lots « ia-hors-ligne-survival-llm » (11-02) et « qwen4-lire-nom-modele » (12-05) : ici, c'est un modèle précis et le vocabulaire des poids ouverts.

## Sources
| Nom | URL | Date | Consulté | Type |
|---|---|---|---|---|
| Meta, « Muse Glimmer 1.5 » (research.meta.ai) | https://research.meta.ai/blog/muse-glimmer-1-5 | 2026-12-18 | 2026-12-21 | primaire (lue en entier) |
| SiliconANGLE, « Google, OpenAI and Meta release new AI models » | https://siliconangle.com/2026/12/18/google-openai-and-meta-release-new-ai-models | 2026-12-18 | 2026-12-21 | secondaire (recoupe : 30 Md, 18/12, 32 « gigawatts » = erreur d'unité, voir plus bas) |
| LM Studio, « Run Muse Glimmer locally » | https://www.lmstudio.ai/blog/muse-glimmer | 2026-08-10 | 2026-12-21 | primaire outil, mais concerne Muse Glimmer (version antérieure), pas la 1.5 |
| LM Studio, docs « Basics » | https://lmstudio.ai/docs/basics | non affichée | 2026-12-21 | primaire outil (étapes réelles) |
| Ollama, page d'accueil | https://ollama.com/ | non affichée | 2026-12-21 | primaire outil (existence, OS, formule 0 $) |

## Faits vérifiés (lus sur la page Meta, à attribuer « selon Meta »)
- Date : 18 décembre 2026. 30 milliards de paramètres, architecture dense, multimodale (images et vidéos en entrée). Licence Apache 2.0.
- Mémoire (chiffres de Meta) : INT4 environ 22,1 GiB pour les poids et un cache KV pour 1 million de tokens ; NVFP4 environ 21,8 GiB. Hors buffers d'exécution (environ 2,5 à 3,5 GiB). GPU 24 GiB : 512K de contexte, ou 1M avec l'encodeur de vision déchargé sur le CPU. Avec cache KV en 4 bits : 32 GB de RAM suffisent pour 1M de contexte.
- Quantification annoncée : INT4 (Apple Silicon, GPU NVIDIA avant Blackwell, AMD, Intel, CPU), dégradation annoncée 2,0 %. NVFP4 (NVIDIA Blackwell et plus récents), dégradation annoncée 1,3 %.
- Disponibilité : Hugging Face (poids pleine précision, INT4, NVFP4), dev.meta.ai, GitHub « muse-inference » (moteur local, `pip install muse-inference`). Runtimes cités : llama.cpp, ExecuTorch, vLLM, SGLang, TorchTitan.
- LM Studio, étapes réelles (docs) : installer, télécharger un modèle dans l'onglet Discover, le charger dans l'onglet Chat, discuter. Fonctionne sur Mac, Windows, Linux (voir page « System Requirements »).
- Ollama existe (macOS, Windows, Linux) ; une formule « Pay as you go » à 0 $ permet d'exécuter des modèles en local.

## Annonce commerciale / auto-déclaré
- Tous les benchmarks (AA-Briefcase, DeepSWE, OSWorld v2.1, HLE Diamond, VideoMME v2, « meilleur du tableau ») et les débits (259 tok/s RTX 5090, 56 tok/s Apple M5 Max) sont des chiffres de Meta : non vérifiés par un tiers. Ne pas citer, ne pas dire « le meilleur ».
- Dégradation de 2,0 % / 1,3 % : mesure annoncée par Meta.

## Points incertains / à ne pas dire
- Erreur SiliconANGLE : « 32 gigawatts of RAM ». À ne pas reprendre. La page Meta dit 32 GB de RAM (gigaoctets), pour 1M de contexte avec cache KV en 4 bits.
- « Assez léger pour un PC de bureau » : formulation de la mission, pas une phrase de la page lue. Les chiffres montrent 22 GiB et plus : il faut un GPU de 24 GiB ou 32 GB de RAM, donc pas un petit portable. Le dire honnêtement. Pas de chiffre sur un contexte court dans notre lecture : ne pas inventer.
- Glimmer 1.5 dans LM Studio ou Ollama : NON vérifié. La page Meta ne les cite pas ; la page LM Studio parle de « Muse Glimmer » (10/08/2026), pas de la 1.5. Ne pas affirmer. Le geste est donc « tester un modèle ouvert local », pas « télécharge Glimmer 1.5 ».
- Prix de LM Studio : non lu. Ne pas dire « gratuit » pour LM Studio. Ollama : formule à 0 $ pour le local (page officielle), conditions non détaillées.
- La page LM Studio sur Muse Glimmer indique Settings puis Explore ; les docs « Basics » indiquent l'onglet Discover. Dire « l'onglet de recherche de modèles (Discover) » et « selon la version, le nom du menu peut changer ».
- « Coupe le wifi, il répond encore » : déduction de Poids & Mesures (un modèle téléchargé tourne sur la machine), non lue telle quelle dans une source.
- Disponibilité par pays : sans objet pour un téléchargement, mais non vérifiée ; ne rien promettre.
- Apache 2.0 : explication simplifiée (« en gros, usage, modification, partage permis, y compris en entreprise ») ; ne pas détailler les conditions.
