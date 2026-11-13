# Gouvernance

AI Engineer Flight Simulator est un projet open source éducatif. Ce document décrit comment les décisions sont prises, qui peut les prendre, et comment la gouvernance peut évoluer avec le temps.

## Modèle actuel : BDFL (Benevolent Dictator For Life)

Pour l'instant, le projet est sous un modèle **BDFL** :

- Le fondateur et mainteneur principal, **Amine Ben** (`@amineben2590`), détient l'autorité finale sur :
  - l'acceptation ou le refus des contributions,
  - l'orientation du projet et la feuille de route,
  - la nomination de nouveaux mainteneurs,
  - les changements de ce document de gouvernance.

Ce modèle a été choisi pour :

- Garantir une cohérence de vision dès les premières versions.
- Éviter les blocages de décision alors que la communauté est encore naissante.
- Permettre des itérations rapides sur le format des scénarios et l'agent instructeur.

## Évolution prévue

Lorsque le projet atteindra un niveau de maturité suffisant (plusieurs contributeurs réguliers, scénarios communautaires publiés, releases régulières), la gouvernance pourra évoluer vers :

1. **Un comité de mainteneurs** (3 à 5 personnes) prenant les décisions par consentement ou vote majoritaire.
2. Un processus RFC (Request for Comments) pour les changements majeurs de l'architecture ou du format des scénarios.
3. Un conseil consultatif incluant des utilisateurs du simulateur (ingénieurs IA, formateurs, équipes SRE).

Cette évolution sera proposée via une issue et discutée publiquement avant d'être actée.

## Comment les décisions sont prises

### Décisions courantes (code, documentation, scénarios)

- Proposées via une Pull Request.
- Revue par au moins un mainteneur.
- Approuvées si la CI passe et que le mainteneur principal est d'accord.

### Décisions importantes (architecture, format de scénario, licence, gouvernance)

- Proposées via une issue dédiée avec une description claire du pour et du contre.
- Discussion ouverte pendant au moins 7 jours civils pour permettre à la communauté de s'exprimer.
- Décision finale du mainteneur principal (modèle BDFL actuel) ou du comité une fois en place.

### Décisions bloquantes (urgence de sécurité)

- Le mainteneur principal peut prendre une décision immédiate et publier un correctif, avec communication a posteriori.

## Devenir mainteneur

Tout contributeur peut devenir mainteneur. Le processus est le suivant :

1. **Contribuer régulièrement** : au moins trois PR fusionnées (code, documentation, scénarios ou tests).
2. **Respecter les standards** : code, revue, Code of Conduct, et processus de contribution.
3. **Être proposé** : par un mainteneur existant, ou par soi-même via une issue ou une discussion.
4. **Approbation** : accord du mainteneur principal (modèle BDFL actuel) ou du comité.

Les responsabilités d'un mainteneur incluent :

- Revue des Pull Requests.
- Maintien de la CI et des releases.
- Animation des discussions et tri des issues.
- Garant du respect du Code of Conduct.

## Transparence

Toutes les décisions importantes sont documentées publiquement :

- Issues et Pull Requests sur GitHub.
- Releases et tags pour les changements de version.
- Ce fichier `GOVERNANCE.md`, versionné comme le reste du code.

## Contact

Pour toute question sur la gouvernance, ouvrez une discussion ou contactez le mainteneur principal à l'adresse indiquée dans [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md).
