# Mission ChatGPT — photos de secteur (4 décembre 2026)

Demande du propriétaire : ajouter une photo pertinente sur chaque page qui n’en a pas, en priorité les pages de départ par secteur et par ville. Claude n’a pas accès à Wikimedia Commons depuis son espace de travail ; ChatGPT l’a déjà utilisé (commit 1239a88).

## Pages à illustrer

Une photo par page, montrant le **lieu de départ** (quartier, commune, ville) ou l’**axe routier** cité dans la page. Liste complète :

```
carcassonne: /depuis-bram/
carcassonne: /depuis-castelnaudary/
carcassonne: /depuis-limoux/
carcassonne: /depuis-narbonne/
carcassonne: /vers-oncopole/
carcassonne: /vers-purpan/
carcassonne: /vers-rangueil/
clinique-union: /depuis-balma/
clinique-union: /depuis-castelmaurou-rouffiac/
clinique-union: /depuis-l-union-saint-jean/
clinique-union: /depuis-minimes-borderouge/
clinique-union: /depuis-mirail-bagatelle/
clinique-union: /depuis-montrabe/
clinique-union: /depuis-saint-cyprien-purpan/
clinique-union: /depuis-saint-michel-rangueil/
clinique-union: /depuis-toulouse-centre/
oncopole: /depuis-agen/
oncopole: /depuis-albi/
oncopole: /depuis-auch/
oncopole: /depuis-borderouge-croix-daurade/
oncopole: /depuis-cahors/
oncopole: /depuis-castres/
oncopole: /depuis-foix/
oncopole: /depuis-launaguet-aucamville/
oncopole: /depuis-lourdes/
oncopole: /depuis-minimes-barriere-de-paris/
oncopole: /depuis-montauban/
oncopole: /depuis-pamiers/
oncopole: /depuis-pau/
oncopole: /depuis-rodez/
oncopole: /depuis-saint-gaudens/
oncopole: /depuis-tarbes/
purpan: /depuis-agen/
purpan: /depuis-albi/
purpan: /depuis-auch/
purpan: /depuis-borderouge-croix-daurade/
purpan: /depuis-cahors/
purpan: /depuis-castres/
purpan: /depuis-foix/
purpan: /depuis-l-union/
purpan: /depuis-lourdes/
purpan: /depuis-montauban/
purpan: /depuis-pamiers/
purpan: /depuis-pau/
purpan: /depuis-rangueil-pouvourville/
purpan: /depuis-rodez/
purpan: /depuis-saint-gaudens/
purpan: /depuis-saint-michel-saint-agne/
purpan: /depuis-tarbes/
purpan: /depuis-toulouse-est/
rangueil: /depuis-albi/
rangueil: /depuis-auch/
rangueil: /depuis-balma/
rangueil: /depuis-borderouge-croix-daurade/
rangueil: /depuis-castres/
rangueil: /depuis-foix/
rangueil: /depuis-jolimont-roseraie/
rangueil: /depuis-launaguet-aucamville/
rangueil: /depuis-minimes-barriere-de-paris/
rangueil: /depuis-montauban/
rangueil: /depuis-pamiers/
rangueil: /depuis-saint-gaudens/
rangueil: /depuis-tarbes/
```

Priorité : Carcassonne (aucune photo du véhicule), puis les villes longue distance (Montauban, Albi, Castres, Auch, Foix, Pamiers, Saint-Gaudens, Agen, Cahors, Tarbes, Rodez, Lourdes, Pau), puis les quartiers de Toulouse (Borderouge, Croix-Daurade, Minimes, Jolimont, Roseraie, Saint-Michel, Saint-Agne, Saint-Cyprien, Mirail…) et les communes (L’Union, Saint-Jean, Balma, Montrabé, Launaguet, Aucamville, Castelmaurou, Castelnaudary, Bram, Limoux, Narbonne).

## Règles

- Source : Wikimedia Commons uniquement, licence CC0, CC BY ou CC BY-SA ; vérifier la fiche de chaque fichier.
- Pas de visage identifiable, pas de plaque lisible, pas de logo d’une autre entreprise de transport, aucune image générée par IA.
- Nom de fichier : `taxi-conventionne-<lieu>-<sujet>.webp` (minuscules, sans accents, tirets), WebP qualité 80, largeur 1200 px maximum.
- Métadonnées : EXIF (ImageDescription en ASCII, Artist, Copyright, XPTitle et XPKeywords en Unicode) et XMP (dc:title, dc:description, dc:creator, dc:rights, dc:subject, photoshop:City), sur le modèle des photos existantes (`exiftool` ou Pillow).
- Intégration : juste après `</header>` de la page, `<figure class="page-photo"><img src="/assets/<fichier>" width=".." height=".." alt="<description factuelle du lieu>" decoding="async" loading="lazy"><figcaption><lieu> · <auteur>, Wikimedia Commons · <licence></figcaption></figure>` (la classe existe déjà dans le CSS).
- Crédit : ajouter l’entrée dans le bloc « Crédits photos » du pied de page de l’accueil du site concerné, avec le lien vers la fiche Commons.
- Données : ajouter l’URL de l’image en `<image:image>` sous l’URL de la page dans `sitemap.xml` (après `<lastmod>`).
- Ne pas modifier `assets/site.css`, les textes, les données structurées existantes ni le noindex. Ne pas publier. Ne pas toucher à `main`.

## Contrôles avant commit

Un seul H1 par page, aucun lien interne cassé, chaque image présente dans `assets/`, sitemaps XML valides. Rendre compte dans `audits/rapport-codex-deploiement.md` avec la liste des fichiers et leurs sources.
