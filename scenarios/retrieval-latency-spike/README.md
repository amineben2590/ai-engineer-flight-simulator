# Latence anormale de la recherche documentaire

**Objectif.** Localiser un ralentissement de la récupération dans une
simulation RAG. La passerelle renvoie un passage fixe. Aucun modèle, donnée
personnelle ou compte externe n'est utilisé.

## Exercice

Avec Docker Compose v2, depuis ce dossier :

```sh
docker compose up -d --wait
curl -fsS http://127.0.0.1:18029/health
time curl -fsS http://127.0.0.1:18029/ask
```

Mesurez la réponse plusieurs fois. Pourquoi la passerelle peut-elle être
disponible sans respecter un objectif de latence de 500 ms ? Appuyez votre
diagnostic sur le champ `retrieval_ms` et les journaux des deux services.

<details>
<summary>Solution de référence</summary>

`/health` teste la disponibilité de la passerelle et ne lance pas de recherche.
`/ask` observe environ 2 s côté récupération, sans génération. Le service
`vector-store` simule cette latence. Annulez le délai injecté dans la simulation
puis comparez les résultats :

```sh
RETRIEVAL_DELAY_MS=0 docker compose up -d --wait vector-store
time curl -fsS http://127.0.0.1:18029/ask
docker compose down
```

La réponse doit rester identique et `retrieval_ms` doit passer sous 500 ms sur
une machine locale sans charge particulière. En production, une mesure par
étape et par percentile aiderait à confirmer le diagnostic.

</details>

## Barème sur 10 points

- 2 points pour la mesure initiale de `/ask`.
- 3 points pour l'identification de la récupération lente à partir des preuves.
- 3 points pour une atténuation ciblée dans l'environnement de simulation.
- 2 points pour la comparaison après correction avec un résultat inchangé.
