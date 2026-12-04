# Publier une actualité

Chaque site a une page `/actualites/` qui liste les articles, du plus récent au plus ancien.

Pour ajouter un article sur un site :

1. Copier le dossier d’un article existant, par exemple `oncopole/actualites/nouveau-site-oncopole/`, sous un nouveau nom court sans accents (`oncopole/actualites/seances-fin-annee/`).
2. Dans le nouveau `index.html`, changer : `<title>`, `meta description`, `canonical`, `og:title`, `og:description`, `og:url`, la date (`<time datetime="AAAA-MM-JJ">`), le titre `<h1>`, le texte et le bloc JSON-LD (`headline`, `datePublished`, URL).
3. Dans `actualites/index.html`, ajouter une carte `<article class="news-card">` **en haut** de la liste, avec la date, le titre en lien et une phrase de résumé.
4. Ajouter l’URL au `sitemap.xml` du site, avec `<lastmod>`.

Règles de contenu :

- Un sujet propre au site et à son établissement : changement d’accès, travaux, consignes de l’hôpital, rappel CPAM, conseils de saison.
- Citer et relier la source officielle (site de l’établissement, ameli.fr).
- Jamais « VSL » dans une actualité (le terme n’apparaît que dans la question explicative de FAQ des accueils), ni avis recopiés, ni promesse non vérifiée (horaires, délais, remboursement garanti).
- Un même texte ne doit pas être copié sur plusieurs sites.
- Rythme : un article par semaine et par site (voir `audits/2026-12-04-mission-chatgpt-actualites-hebdo.md`).
