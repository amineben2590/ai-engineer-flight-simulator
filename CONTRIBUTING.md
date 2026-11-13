# Contribuer à AI Engineer Flight Simulator

Merci de vouloir contribuer ! Ce projet vise à construire un simulateur pédagogique pour la maintenance des systèmes d'IA en production. Toute contribution — nouveau scénario, correction de documentation, test, prompt, ou signalement de bug — est utile.

## Sommaire

1. [Proposer une issue](#proposer-une-issue)
2. [Soumettre une Pull Request](#soumettre-une-pull-request)
3. [Standards de code](#standards-de-code)
4. [Processus de revue](#processus-de-revue)
5. [Ajouter un nouveau scénario de simulation](#ajouter-un-nouveau-scénario-de-simulation)
6. [Relever une version (maintainers uniquement)](#relever-une-version-maintainers-uniquement)

---

## Proposer une issue

Avant d'ouvrir une issue, vérifiez qu'une discussion similaire n'existe pas déjà dans [Issues](https://github.com/amineben2590/ai-engineer-flight-simulator/issues) ou [Discussions](https://github.com/amineben2590/ai-engineer-flight-simulator/discussions).

### Choisir le bon modèle

| Besoin | Modèle |
| --- | --- |
| Bug reproductible | `.github/ISSUE_TEMPLATE/bug_report.md` |
| Nouvelle fonctionnalité / scénario | `.github/ISSUE_TEMPLATE/feature_request.md` |
| Question générale | [GitHub Discussions](https://github.com/amineben2590/ai-engineer-flight-simulator/discussions) |

### Ce qu'une bonne issue contient

- **Titre concis** : `[BUG]` ou `[FEATURE]`, suivi du composant concerné.
- **Comportement attendu** vs **comportement observé**.
- **Étapes pour reproduire** (commandes Docker Compose, scénario, version de l'image).
- **Environnement** : OS, Docker version, version du dépôt (commit ou tag).
- **Logs** : extraits pertinents (ne collez jamais de secrets ni de clés API).
- **Capture d'écran** (optionnel) pour les problèmes d'interface.

---

## Soumettre une Pull Request

1. **Fork** le dépôt, puis créez une branche depuis `main` :
   ```bash
   git checkout -b feat/nom-de-votre-contribution
   ```
2. **Implémentez** votre modification en respectant les [standards de code](#standards-de-code).
3. **Ajoutez ou mettez à jour les tests** si votre touche du code métier.
4. **Mettez à jour la documentation** si vous changez un comportement utilisateur (README, docs/, scénario).
5. **Exécutez localement** : `flake8 .` et `pytest -ra`.
6. **Ouvrez la Pull Request** vers `main` en utilisant [PULL_REQUEST_TEMPLATE.md](.github/PULL_REQUEST_TEMPLATE.md).
7. **Liez l'issue** correspondante dans la description (ex: `Closes #42`).
8. **Répondez aux commentaires** de la revue et mettez à jour votre branche si demandé.

### Règles de nommage de branche

- `feat/...` : nouvelle fonctionnalité ou scénario
- `fix/...` : correction de bug
- `docs/...` : documentation uniquement
- `chore/...` : outillage, CI, configuration

---

## Standards de code

### Python

- Style : **PEP 8**, vérifié avec **flake8**.
- Formatage : lignes de maximum 88 caractères.
- Imports groupés : stdlib, puis tiers, puis locaux.
- Docstrings : style Google ou Sphinx, obligatoires sur les fonctions et classes publiques.
- Typage : annotations de type recommandées sur les signatures publiques.

### Docker / Docker Compose

- Fichiers YAML : indentation 2 espaces, fin de ligne LF.
- Nommage des services en minuscules, séparés par des tirets.
- Pas de secrets codés en dur : utilisez des variables d'environnement et `.env.example`.
- Chaque service doit définir un `healthcheck` quand c'est pertinent.

### Tests

- Framework : **pytest**.
- Nommage : `test_*.py` ou `*_test.py` dans `tests/`.
- Un test par comportement, nom explicite (`test_quota_limit_rejects_request_above_threshold`).
- Pas de tests qui dépendent de services externes réels (utilisez des mocks ou le fournisseur de modèle mock inclus).

### Prompts (dossier `prompts/`)

- Versionnés comme du code : un changement de prompt nécessite une PR et une revue.
- Documenter le comportement attendu et les scénarios cibles.
- Garder une approche socratique : l'agent donne des indices avant les réponses.

---

## Processus de revue

1. **Un maintainer approuve** la PR (approbation GitHub requise).
2. **La CI doit passer** : lint (`flake8`) et tests (`pytest`) vert sur toutes les branches cibles.
3. Au moins un **review de code** humain est obligatoire, même pour des changements mineurs.
4. Le maintainer fusionne après approbation et CI verte.
5. Les PR de l'auteur principal peuvent être fusionnées après approbation d'un autre maintainer (pas d'auto-approbation).

---

## Ajouter un nouveau scénario de simulation

Les scénarios sont le cœur du projet. Chaque scénario est un dossier autonome dans `scenarios/`.

### Structure attendue d'un scénario

```
scenarios/<nom-du-scenario>/
├── scenario.yaml        # Déclaration du scénario (services cibles, pannes injectées)
├── README.md            # Objectif, prérequis, solution attendue, rubrique de scoring
├── prompts/             # Prompts spécifiques au scénario (optionnel)
├── seed/                # Données de départ (optionnel)
└── tests/               # Tests de validation du scénario (optionnel)
```

### Champs minimaux de `scenario.yaml`

```yaml
id: retrieval-latency-spike          # Identifiant unique, kebab-case
name: Latence de récupération anormale
description: >
  Le service de retrieval répond lentement, simulant une surcharge
  de la base vectorielle. Le candidat doit identifier la cause et
  appliquer une atténuation.
version: 0.1.0
services:
  - vector-store
  - model-gateway
faults:
  - type: latency
    target: vector-store
    delay_ms: 2000
difficulty: intermediate            # beginner | intermediate | advanced
estimated_minutes: 15
tags:
  - retrieval
  - latency
  - observability
```

### Checklist avant d'ouvrir la PR

- [ ] `scenario.yaml` valide et documenté
- [ ] `README.md` du scénario présente l'objectif et la solution de référence
- [ ] Le scénario se lance avec `docker compose up` sans configuration externe
- [ ] Un test unitaire ou d'intégration valide le scénario (si applicable)
- [ ] Documentation mise à jour dans `docs/` si nécessaire

---

## Relever une version (maintainers uniquement)

Les versions suivent le [versioning sémantique](https://semver.org/lang/fr/).

1. Ouvrez une issue de release décrivant les changements.
2. Mettez à jour le `CHANGELOG.md` (à créer quand la première version sera prête).
3. Créez un tag `vX.Y.Z` et pushez-le :
   ```bash
   git tag v0.1.0
   git push origin v0.1.0
   ```
4. La CI publiera les artefacts de release associés.

---

## Communauté

- [Code of Conduct](CODE_OF_CONDUCT.md)
- [SUPPORT.md](SUPPORT.md) pour les questions
- [GOVERNANCE.md](GOVERNANCE.md) pour le modèle de prise de décision

En contribuant, vous acceptez nos règles de bonne conduite et nos standards de revue.
