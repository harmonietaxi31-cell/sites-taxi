# Parcours d’appel et secteurs de départ · 29 décembre 2026

Base : branche refonte, commit 7ad5875bbfdd4cec5110f65aa61e30b0a2b43400. Copie Git et bundle local avec historique complet, vérifiés. Les 107 URL du sitemap des quatre domaines actifs répondaient en HTTPS 200 avec canonical correspondant, titre, description, H1 et lien tel correct. L’ancien noindex vu par Google sur Oncopole n’existait pas dans les réponses publiques observées.

## Correctifs

- 23 guides d’accès et de réservation : ajout d’un lien tel natif au début du contenu, avec le style de bouton existant. Les boutons fixes, le téléphone de l’en-tête, les CTA de fin de guide, les coordonnées et le design général sont préservés.
- Carcassonne : cohérence du secteur de départ avec les onze communes confirmées par le propriétaire ; Limoux et Narbonne ne sont plus promus comme départs. Leurs anciennes URL restent accessibles comme pages d’information hors secteur, avec noindex,follow et sans inscription au sitemap. Toulouse reste la destination. Pas de nouvelle page satellite.
- Sitemaps synchronisés, dates modifiées pour les changements de contenu utiles. Aucun changement de code de déploiement, DNS, adresse, numéro, fiche Google ni autre domaine.
- Lancement réussi des contrôles du projet sur les quatre sites : 33, 26, 30, 16 URL indexables (105 au total). Diff Git sans problème d’espacement. Tests visuels automatisés locaux non effectués : binaire Chromium indisponible et téléchargement bloqué. La mise en ligne et les résultats Google sont des étapes indépendantes.

La preuve de publication doit être consignée après le contrôle de la version publique, sans confondre commit, déploiement, indexation et appel réellement reçu.
