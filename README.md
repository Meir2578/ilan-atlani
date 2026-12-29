# JLM Design — site trilingue (FR / HE / EN)

Site de l'activité d'Ilan Atlani : rideaux sur mesure, meubles sur mesure et revêtements muraux intérieurs.
Basé à Jérusalem, déplacements dans tout Israël. Contact WhatsApp : 058 678 1896.

Identité : fond blanc, couleur de marque `#054080` (titres, boutons, liens).

## Structure

- `index.html` — version française (page d'entrée : elle détecte la langue du téléphone)
- `en.html` — version anglaise
- `he.html` — version hébraïque (RTL)
- `assets/style.css` — styles communs, propriétés logiques (compatibles RTL)
- `assets/site.js` — détection de la langue du visiteur, mémorisation du choix manuel, menu mobile
- `assets/favicon.svg`
- `build.py` — génère les trois pages depuis un seul jeu de contenus (les trois langues sont dans le même fichier pour ne pas diverger)
- `content/projects/` — les photos de réalisations, un dossier par domaine

Pour modifier un texte : éditer `build.py`, lancer `python3 build.py`, puis publier. Les fichiers HTML sont générés : ne pas les modifier à la main.

## Ajouter une photo de réalisation

Trois dossiers, un par domaine :

- `content/projects/rideaux/` — rideaux
- `content/projects/meubles/` — meubles sur mesure
- `content/projects/murs/` — revêtements muraux intérieurs

Pour chaque projet, deux fichiers portant le **même nom** :

1. la photo — `.jpg`, `.png` ou `.webp`, cadrage paysage (4:3 conseillé), 1600 px de large suffisent ;
2. un fichier `.json` avec une légende courte dans les trois langues.

Exemple — `content/projects/rideaux/salon-lin.json` :

```json
{
  "caption": {
    "fr": "Rideaux en lin, salon à Jérusalem",
    "en": "Linen curtains, living room in Jerusalem",
    "he": "וילונות פשתן, סלון בירושלים"
  }
}
```

et la photo `content/projects/rideaux/salon-lin.jpg`.

Puis `python3 build.py` et publication. La galerie du domaine se remplit automatiquement, dans l'ordre alphabétique des fichiers.
Tant qu'un dossier est vide, la galerie affiche des emplacements « Photo à venir » — jamais de photo de stock.

## À compléter

1. Horaires d'ouverture — bloc « À compléter » de la section Contact, dans les trois langues.
2. Adresse exacte, si elle doit figurer sur le site.
3. Photos de réalisations — les galeries sont en place, elles attendent les fichiers.

Aucun avis client, aucune note et aucun chiffre n'est affiché : ils n'ont pas été fournis.

## Déploiement

GitHub Pages, branche `main`, racine du dépôt : https://meir2578.github.io/ilan-atlani/
