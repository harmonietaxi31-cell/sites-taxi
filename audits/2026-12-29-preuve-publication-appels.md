# Preuves de publication · 29 décembre 2026

Version d'application : c38aff534175d3531dc35bb91fe85f6bbf5221ec (refonte). [Exécution GitHub Actions](https://github.com/harmonietaxi31-cell/sites-taxi/actions/runs/52622685669), résultat final success. Publication initiale suivie d'une reprise de Carcassonne, où certaines anciennes réponses provenaient du cache. Les contrôles locaux étaient passés avant le push ; la comparaison de l'arbre Git local et distant est exacte (2f251f1f3d35f1c8f5c1db482d6b1b53b80e7c).

| Site | Pages du sitemap publiées et conformes | Boutons natifs ajoutés | IndexNow |
|---|---:|---:|---|
| Purpan | 33 | 6 | HTTP 200 |
| Rangueil | 26 | 4 | HTTP 200, renvoi unique après vérification de la version récente |
| Oncopole | 30 | 6 | HTTP 200 |
| Carcassonne | 16 | 7 | HTTP 200 |

Contrôle indépendant post-publication : 115 réponses exactement conformes au contenu local (105 pages de sitemap, 8 fichiers robots/sitemap, 2 anciennes URL Carcassonne hors périmètre). Les 23 boutons sont présents avec les numéros existants. Les anciennes URL Limoux et Narbonne restent accessibles, noindex,follow, hors sitemap et sans offre de départ. Le contrôle 404 et les redirections HTTP/www des quatre domaines ont été constatés. Aucun appel de test effectué. Pas de test de rendu automatisé local : navigateur Chromium indisponible sur cet environnement ; le pipeline ne mesure pas Lighthouse ou les conversions.

Les notifications IndexNow sont acceptées pour 105 URL ; ce n'est pas une soumission Google ni une preuve d'indexation. Aucun champ de fiche, DNS, main ou domaine retiré n'a été modifié. Coût externe additionnel engagé : 0 €.
