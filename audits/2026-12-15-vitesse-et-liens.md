# Cinq sites taxi · Publication et vitesse mobile du 15 décembre 2026

Sur les cinq accueils, le premier chargement mobile a transféré au total **462 879 octets contre 907 032** avant publication, soit 49 % de moins pour un essai par site. Ces cinq chargements additionnés ne représentent pas le parcours d’un client. Le contenu principal est apparu plus tôt dans quatre essais sur cinq. Le temps mesuré sur Oncopole a augmenté.

## Publication vérifiée

Les cinq tâches de [l’exécution nº 15](https://github.com/harmonietaxi31-cell/sites-taxi/actions/runs/49657557961) ont abouti pour la [version e4ca618](https://github.com/harmonietaxi31-cell/sites-taxi/commit/e4ca6185ef7023a2e4e8c525e8aa49fd28ba0dfd) de `refonte`. Les sauvegardes Git de la version précédente et de la version publiée ont été vérifiées avec `git bundle verify`.

| Accueil public | Pages vérifiées | Transfert initial en ko, avant → après | Allègement | LCP en secondes, avant → après | Performance sur 100, avant → après |
|---|---:|---:|---:|---:|---:|
| [Oncopole](https://taxi-oncopole.top/) | 30 | 162,2 → 101,5 | 37,4 % | 1,26 → 1,57 | 100 → 98 |
| [Purpan](https://taxi-purpan.top/) | 33 | 186,1 → 28,5 | 84,7 % | 1,34 → 1,29 | 100 → 100 |
| [Rangueil](https://taxi-rangueil.top/) | 26 | 160,0 → 140,6 | 12,1 % | 1,97 → 1,80 | 99 → 99 |
| [Clinique de l’Union](https://taxi-clinique-union.top/) | 22 | 190,3 → 89,1 | 53,2 % | 2,09 → 1,51 | 99 → 100 |
| [Carcassonne vers Toulouse](https://taxi-carcassonne-toulouse.top/) | 18 | 208,4 → 103,2 | 50,5 % | 2,11 → 1,58 | 99 → 100 |

Un ko correspond à 1 000 octets. Le LCP mesure le temps avant l’affichage du plus grand élément visible. Les octets et les pourcentages utilisent le premier essai de chaque série. Pour Oncopole, la dernière valeur de LCP et de performance du tableau est la médiane des trois mesures après publication.

## Oncopole, trois essais après publication

| Essai | Performance sur 100 | LCP | Temps total de blocage | Octets transférés |
|---|---:|---:|---:|---:|
| Avant | 100 | 1,262 s | 32,5 ms | 162 211 |
| Après 1 | 89 | 1,578 s | 439 ms | 101 534 |
| Après 2 | 98 | 1,574 s | 158 ms | 101 525 |
| Après 3 | 100 | 1,565 s | 3 ms | 101 521 |

Les trois essais ont chargé la photo de 720 pixels. L’élément retenu pour le LCP est du texte dans l’en-tête. Les trois LCP après publication sont proches et dépassent la seule mesure antérieure d’environ 0,31 s. Le temps de blocage varie beaucoup. Avant tout autre réglage, répéter les mesures sur des séries comparables et examiner le rendu de l’en-tête si l’écart persiste. Aucun changement de classement ne peut être attribué à ces tests.

## Changements appliqués

- Onze versions WebP plus légères permettent au navigateur de choisir une photo adaptée à l’écran. Les originaux et leurs crédits sont conservés. À Purpan, la photo de la galerie se charge à l’approche du défilement. Une partie du gain initial correspond donc à un chargement différé. Les en-têtes HTTP de Purpan et d’Oncopole ne préchargent plus le grand fichier.
- Sur chaque accueil, le nom déclaré dans `WebSite` reprend le nom visible et celui du partage social. La page est reliée au site dans les données structurées. Les cinq logos SVG répondent sur leurs URL stables. Google choisit le [nom du site](https://developers.google.com/search/docs/appearance/site-names?hl=fr) et l’affichage éventuel du [favicon](https://developers.google.com/search/docs/appearance/favicon-in-search?hl=fr).
- Sur le site de L’Union, les renvois vers l’ancienne fiche, la carte intégrée et le lien de dépôt d’avis ont été retirés. L’accueil renvoie désormais aux [repères d’accès](https://taxi-clinique-union.top/acces/#reperes-officiels). Les quatre autres sites associent leur fiche active à leur propre domaine. Les mentions concernées précisent que les sites relèvent du même éditeur.
- Aucun changement de fiche Google, de numéro, de titre SEO, de H1, d’URL canonique ou de consigne d’indexation. Aucun changement sur Harmonie Taxi.

## Contrôles et limites

Après publication, `python deployment/check_sites.py --public` a comparé aux fichiers de la branche les 129 pages des cinq sitemaps, hors script de mesure Cloudflare et lignes vides finales. Les contrôles couvrent les réponses HTTP, titres, descriptions, H1, balises canoniques, directives d’indexation, liens internes, ancres, cibles téléphoniques, FAQ, fichiers robots, sitemaps et réponse 404. Le contrôle de Carcassonne conserve le périmètre médical vers Toulouse. Aucun appel n’a été passé. L’accessibilité d’une URL ne certifie pas son indexation.

Le contenu et le type HTTP de 17 fichiers WebP et 5 logos SVG publics ont été vérifiés. Les empreintes SHA-256 et les mesures horodatées sont dans le [fichier de preuves](preuves/2026-12-15-vitesse.json). Les 39 liens de sources externes sélectionnés ont abouti à une réponse HTTP 200 après redirection éventuelle. Ce contrôle porte sur les liens sortants. Il ne mesure pas les liens d’autres sites vers ces domaines.

Les mesures portent sur les accueils HTTPS publics, avec Lighthouse CLI 12.8.2 en simulation mobile, écran de 412 × 823 pixels CSS et facteur 1,75. La limite de requêtes de PageSpeed Insights a conduit à utiliser la même installation locale de Lighthouse avant et après. Les résultats décrivent des essais de laboratoire ponctuels. Les données de terrain, les appels et les positions dans Google nécessitent des mesures distinctes.
