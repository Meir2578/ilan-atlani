# JLM Design — site trilingue (FR / HE / EN)

Site de l'activité d'Ilan Atlani : rideaux sur mesure, meubles sur mesure et revêtements muraux intérieurs.
Basé à Jérusalem, déplacements dans tout Israël. Contact WhatsApp : 058 678 1896.

## Structure

- `index.html` — version française (page d'entrée : elle détecte la langue du téléphone)
- `en.html` — version anglaise
- `he.html` — version hébraïque (RTL)
- `assets/style.css` — feuille de styles commune (propriétés logiques, donc compatible RTL)
- `assets/site.js` — détection de la langue du visiteur, mémorisation du choix manuel, menu mobile
- `assets/favicon.svg`
- `build.py` — génère les trois pages depuis un seul jeu de contenus (les trois langues sont dans le même fichier, pour éviter qu'elles divergent)

Pour modifier un texte : éditer `build.py` puis lancer `python3 build.py`. Les pages HTML sont générées, ne pas les modifier à la main.

## À compléter (textes provisoires en place)

1. Horaires d'ouverture — bloc « À compléter » de la section Contact, dans les trois langues.
2. Adresse exacte, si elle doit figurer sur le site.
3. Photos de réalisations — aucune photo pour l'instant : l'illustration des rideaux est un dessin, pas une photo de chantier.

Aucun avis client, aucune note et aucun chiffre n'est affiché : ils n'ont pas été fournis.

## Déploiement

GitHub Pages, branche `main`, racine du dépôt : https://meir2578.github.io/ilan-atlani/
