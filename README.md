# JLM Design — site trilingue (FR / HE / EN)

Site de l'activité d'Ilan Atlani : rideaux sur mesure, meubles sur mesure et rembourrage (ריפוד).
Basé à Jérusalem, déplacements dans tout Israël. Contact WhatsApp : 058 678 1896.

## Langage visuel

Sombre et plein écran, à la manière des sites montrés par Meir le 30 décembre 2026 :
fond nuit (`#05070b`), héros photo plein écran, très gros titres (`Archivo`), bandeau défilant,
sections éditoriales à filets fins, révélations au scroll, une section claire (papier `#f2efe9`)
pour casser le rythme. Le bleu de la marque (`#054080`) reste l'accent : filets, numéros, boutons.

Aucune librairie : animations en CSS, `IntersectionObserver` dans `assets/site.js`, images
compressées et `loading="lazy"` hors héros. Le site doit rester rapide sur un Galaxy S10+.

Les trois métiers sont en onglets (`role="tab"`), un écran plein par métier : fond de couleur
pleine page (bleu nuit pour les rideaux, ocre pour les meubles, bordeaux pour le rembourrage),
mot géant en filigrane derrière les cartes, une accroche courte en gros, puis une rangée de
cartes qui défile horizontalement avec ses points de pagination.

## Structure

- `index.html` — version française (page d'entrée : elle détecte la langue du téléphone)
- `en.html` — version anglaise
- `he.html` — version hébraïque (RTL)
- `assets/style.css` — styles communs, propriétés logiques (compatibles RTL)
- `assets/site.js` — détection de la langue, mémorisation du choix, menu mobile, révélations, parallaxe
- `assets/hero-wide.jpg` / `assets/hero-tall.jpg` — photo d'ouverture, recadrée pour ordinateur et téléphone
- `assets/hero-interieur.jpg` — photo d'origine (non chargée par les pages)
- `build.py` — génère les trois pages depuis un seul jeu de contenus (les trois langues sont dans le même fichier pour ne pas diverger)
- `content/projects/` — les photos de réalisations, un dossier par domaine

Pour modifier un texte : éditer `build.py`, lancer `python3 build.py`, puis publier. Les fichiers HTML sont générés : ne pas les modifier à la main.

## Ajouter une photo de réalisation

Trois dossiers, un par domaine :

- `content/projects/rideaux/` — rideaux
- `content/projects/meubles/` — meubles sur mesure
- `content/projects/rembourrage/` — rembourrage (ריפוד)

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

1. Photos de réalisations — les galeries sont en place, elles attendent les fichiers.

Pas de magasin : Ilan se déplace chez le client, prend les mesures sur place et revient poser. Le bloc « En pratique » de la section Contact et le pied de page le disent. Aucun horaire et aucune adresse ne sont affichés.

Aucun avis client, aucune note et aucun chiffre n'est affiché : ils n'ont pas été fournis.

## Déploiement

GitHub Pages, branche `main`, racine du dépôt : https://meir2578.github.io/ilan-atlani/
