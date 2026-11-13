# Changelog

Tous les changements notables apportés à ce projet seront documentés dans ce fichier.

Le format est basé sur [Keep a Changelog](https://keepachangelog.com/fr/1.1.0/),
et ce projet adhère au [versioning sémantique](https://semver.org/lang/fr/).

## [Unreleased]

### Ajouté

- Structure initiale du dépôt : README, LICENSE, CONTRIBUTING, CODE_OF_CONDUCT, SECURITY, SUPPORT, GOVERNANCE
- Fichiers pour agents IA : AGENTS.md, .cursorrules, .windsurfrules, CLAUDE.md
- Configuration tooling : .gitignore, .editorconfig, .flake8, pyproject.toml, requirements-dev.txt, .env.example
- Dossiers vides avec .gitkeep : scenarios/, docker/, docs/, prompts/, scripts/, tests/
- Templates GitHub : ISSUE_TEMPLATE/bug_report.md, ISSUE_TEMPLATE/feature_request.md, PULL_REQUEST_TEMPLATE.md
- Workflow CI : .github/workflows/ci.yml (flake8 + pytest)
- CODEOWNERS et FUNDING.yml
- Test placeholder : tests/test_placeholder.py

### Modifié

- Remplacement des placeholders `[YOUR_EMAIL]` par `amine.benabderrahmane@gmail.com` dans CODE_OF_CONDUCT.md et SECURITY.md

## [0.1.0-alpha] - 2026-11-13

### Ajouté

- Scaffolding initial du projet "AI Engineer Flight Simulator"
- Fichiers de santé communautaire GitHub (README, LICENSE MIT, CONTRIBUTING, CODE OF CONDUCT v2.1, SECURITY, SUPPORT, GOVERNANCE)
- Fichier canonique pour agents IA (AGENTS.md) et redirections (.cursorrules, .windsurfrules, CLAUDE.md)
- Configuration de lint et de tests (flake8, pytest) avec pipeline CI GitHub Actions
- Structure de dossiers pour scénarios, Docker Compose, documentation, prompts et scripts
- CODEOWNERS pointant vers @amineben2590
