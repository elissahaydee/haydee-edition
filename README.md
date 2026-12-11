# Haydée — site vitrine

Site statique (Eleventy) administrable avec [Pages CMS](https://pagescms.org/fr/).

- Contenus : `src/artistes/*.md` (une fiche par artiste), `src/la-collectionneuse.md`, `src/_data/site.json`
- Images : `src/images/`
- Aperçu local : `npm install` puis `npm start` → http://localhost:8080
- Mise en ligne : chaque modification sur `main` (y compris depuis Pages CMS) redéploie via GitHub Pages.

`_migration.py` a servi une seule fois à importer les dossiers d’origine ; il n’est plus nécessaire.
