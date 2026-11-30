# elias-lallouet-portfolio

Site personnel — portfolio, parcours et contact. Une seule page HTML, pas de framework,
pas de build : elle s'ouvre directement dans un navigateur ou se déploie telle quelle.

## Aperçu local

Double-cliquer sur `index.html`, ou servir le dossier :

```bash
py -m http.server 8000
```

Puis ouvrir http://localhost:8000.

## Déploiement

### GitHub Pages

1. Créer le dépôt `kalmossa.github.io` sur GitHub (nom exact requis pour un site
   utilisateur servi à la racine du domaine).
2. Pousser ce dossier sur la branche `main`.
3. Dans **Settings → Pages**, source = branche `main`, dossier `/`.
4. Le site est en ligne sur `https://kalmossa.github.io`.

### Netlify / Vercel

Aucune configuration de build nécessaire : dossier racine = `.`, pas de commande de
build, dossier de sortie = `.`. Glisser-déposer le dossier sur
[app.netlify.com/drop](https://app.netlify.com/drop), ou connecter le dépôt GitHub pour
un déploiement automatique à chaque push.

## Structure

```
index.html   contenu de la page
styles.css   thème visuel
script.js    interactions légères (nav active au scroll)
assets/      photo, CV téléchargeable
```

## Contenu à tenir à jour

- `assets/cv-elias-lallouet.pdf` — remplacer par la dernière version du CV
- Section Projets — ajouter les nouveaux dépôts au fil de l'eau
