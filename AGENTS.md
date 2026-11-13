# AGENTS.md

Ce fichier est le point d'entrée canonique pour tout agent de codage (Codex, Copilot, Cursor, Claude, etc.) qui contribue au dépôt **AI Engineer Flight Simulator**. Lisez-le en entier avant de modifier le moindre fichier.

---

## 1. Mission du projet

AI Engineer Flight Simulator est un environnement de simulation (Docker Compose) pour pratiquer la maintenance de systèmes d'IA en production. Il injecte des pannes réalistes dans une pile IA (application, passerelle de modèle, base vectorielle, observabilité) et guide l'apprenant via un agent pédagogique.

Objectif pédagogique : passer de "j'ai construit une appli LLM" à "je sais garder une appli LLM en production".

---

## 2. Règles de style et conventions

### Python
- PEP 8, lignes ≤ 88 caractères.
- Vérification : `flake8 .`
- Tests : `pytest`, dossier `tests/`, nommage `test_*.py`.
- Typage : annotations sur les signatures publiques.
- Docstrings : style Google, obligatoires sur les fonctions et classes publiques.
- Pas de secrets codés en dur : variables d'environnement uniquement (`.env.example` comme référence).

### Docker / YAML
- Indentation 2 espaces, fin de ligne LF.
- Noms de services en minuscules, séparés par des tirets.
- Chaque service pertinent définit un `healthcheck`.
- Fichiers dans `docker/`, référence principale : `docker/compose.yaml`.

### Prompts (dossier `prompts/`)
- Versionnés comme du code : tout changement de prompt nécessite une PR et une revue.
- Approche socratique : l'agent donne des indices avant les réponses, jamais de spoiler direct.
- Documenter le comportement attendu et les scénarios cibles.

### Markdown / Documentation
- Titres en français pour les fichiers de gouvernance, anglais possible pour le code.
- Lier les fichiers communautaires entre eux (README → CONTRIBUTING → CODE_OF_CONDUCT → SECURITY → SUPPORT → GOVERNANCE).

---

## 3. Architecture attendue (squelette)

```
.
├── .github/            # Templates, CI, CODEOWNERS, funding
├── docker/             # Docker Compose + images (compose.yaml)
├── docs/               # Architecture, runbooks, guides d'auteur de scénario
├── prompts/            # Prompts versionnés de l'agent Codex
├── scenarios/          # Un dossier par scénario (scenario.yaml + README)
├── scripts/            # Automation (bootstrap, seed, release)
├── tests/              # Suite pytest
├── .env.example        # Variables d'environnement de référence
├── AGENTS.md           # Ce fichier
├── GOVERNANCE.md       # Modèle de prise de décision
└── README.md
```

Pas de code métier complexe pour l'instant. Ajoutez uniquement des placeholders clairs jusqu'à ce qu'un scénario ou un service soit spécifié.

---

## 4. Comment exécuter les tests et le lint

```bash
# Environnement virtuel
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\Activate.ps1

# Dépendances de développement
pip install -r requirements-dev.txt

# Lint
flake8 .

# Tests
pytest -ra
```

Docker (quand le Compose est prêt) :

```bash
docker compose -f docker/compose.yaml up --build
docker compose -f docker/compose.yaml down -v
```

---

## 5. Comment ajouter un scénario

1. Créez `scenarios/<nom>/scenario.yaml` avec les champs : `id`, `name`, `description`, `version`, `services`, `faults`, `difficulty`, `estimated_minutes`, `tags`.
2. Ajoutez `scenarios/<nom>/README.md` (objectif, prérequis, solution de référence, scoring).
3. Ajoutez éventuellement des tests dans `tests/`.
4. Ouvrez une PR liée à une issue. Voir `CONTRIBUTING.md#ajouter-un-nouveau-scénario-de-simulation`.

---

## 6. Fichiers symboliques (agents spécifiques)

Les fichiers suivants sont des pointeurs vers ce fichier `AGENTS.md` :

- `.cursorrules` → pointe vers `AGENTS.md`
- `.windsurfrules` → pointe vers `AGENTS.md`
- `CLAUDE.md` → pointe vers `AGENTS.md`

Si vous utilisez Cursor, Windsurf ou Claude, lisez `AGENTS.md` en priorité ; ces fichiers ne contiennent que la redirection.

---

## 7. Checklist avant toute PR

- [ ] `flake8 .` passe sans erreur.
- [ ] `pytest -ra` passe en vert.
- [ ] Documentation mise à jour si le comportement utilisateur change.
- [ ] Pas de secrets ni de clés API en dur.
- [ ] PR liée à une issue existante.
- [ ] Si nouveau scénario : `scenario.yaml` + `README.md` du scénario présents.

---

## 8. Ressources du projet

- [README.md](README.md) — vision et démarrage rapide.
- [CONTRIBUTING.md](CONTRIBUTING.md) — workflow de contribution.
- [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md) — règles de bonne conduite.
- [SECURITY.md](SECURITY.md) — signalement de vulnérabilités.
- [SUPPORT.md](SUPPORT.md) — où poser les questions.
- [GOVERNANCE.md](GOVERNANCE.md) — modèle de prise de décision.
