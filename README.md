<div align="center">

# 🌐 [kalmossa.github.io](https://kalmossa.github.io)

**Le portfolio d'Elias Lallouet, développeur Full-Stack & Data / IA**

<a href="https://kalmossa.github.io"><img src="assets/img/og-cover.jpg" width="80%" alt="Aperçu du portfolio d'Elias Lallouet"></a>

<a href="https://kalmossa.github.io"><img src="https://img.shields.io/badge/Visiter%20le%20site-kalmossa.github.io-34D399?style=for-the-badge&logo=googlechrome&logoColor=white" alt="Visiter le site"></a>
<a href="https://kalmossa.github.io/cv.html"><img src="https://img.shields.io/badge/Mon%20CV-en%20ligne%20et%20PDF-111827?style=for-the-badge&logo=readdotcv&logoColor=white" alt="Mon CV"></a>

</div>

---

Le site présente mes projets (dont [RoundZero](https://roundzerofight.com)), mon parcours, mes
compétences et mon CV. Une seule page HTML, sans framework ni étape de build : elle s'ouvre
directement dans un navigateur et se déploie telle quelle sur GitHub Pages et Netlify.

## Modifier le site

Chaque push sur `main` met le site à jour automatiquement, en une minute environ.

| Je veux changer… | Fichier |
|---|---|
| Le texte de la page d'accueil | `index.html` |
| Les couleurs, la mise en page | `styles.css` |
| Le CV | `cv.html`, puis double-clic sur `generer-cv-pdf.bat` pour refaire le PDF |
| La photo | `assets/img/avatar.jpg` |

Pour une petite correction de texte, on peut aussi modifier `index.html` directement sur GitHub
(icône crayon), sans rien installer.

## Aperçu local

```bash
py -m http.server 8000
```

Puis ouvrir http://localhost:8000.
