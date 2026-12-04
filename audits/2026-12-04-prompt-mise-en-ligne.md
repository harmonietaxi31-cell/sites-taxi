# Prompt — préparer la mise en ligne et vérification finale

Tu prépares la mise en ligne des 5 sites taxi du dépôt `harmonietaxi31-cell/sites-taxi`, branche `refonte` (dossiers `oncopole`, `purpan`, `rangueil`, `clinique-union`, `carcassonne` ; domaines `taxi-oncopole.top`, `taxi-purpan.top`, `taxi-rangueil.top`, `taxi-clinique-union.top`, `taxi-carcassonne-toulouse.top`).

Règles : ne fusionne rien dans `main`. Ne touche jamais au site ni à la fiche Harmonie Taxi. Ne modifie aucune fiche Google sans mon accord écrit. Si une vérification échoue, arrête-toi et fais-moi un rapport.

## Phase A — Vérification finale (ne rien modifier)
1. `git fetch`, se placer sur `refonte`, vérifier `HEAD..origin/refonte`.
2. Sur chaque page : un seul `<h1>` ; JSON-LD valide ; FAQ visible identique au JSON-LD FAQPage ; « VSL » seulement dans la question explicative « VSL ou taxi conventionné pour aller … ? » et sa réponse sur les 4 accueils concernés ; humour seulement dans les billets `"genre":"Humour"` (et leurs cartes « Billet d’humour ») ; liens et images internes existants ; adresse canonique = adresse de la page ; page présente dans `sitemap.xml` ; numéro de téléphone du site partout. Les cinq pages 404 n’ont ni canonique ni entrée dans le sitemap.
3. Contrôler la conformité des cinq mentions légales au référentiel `commun/ENTREPRISE.md`, dont l’identité et les coordonnées de l’éditeur, son siège enregistré, le directeur de la publication et l’hébergeur. Vérifier la section « Transport des patients » et les coordonnées propres à chaque service.
4. Pied de page : « Réservation par téléphone 24 h/24, 7 j/7 ».
5. Liens externes : chaque lien répond (200). Signaler le lien « plan d’accès » de la clinique de l’Union (ramsaysante.fr) s’il est toujours en erreur.
6. Rapport : liste des défauts trouvés, ou « aucun défaut ».

## Phase B — Mise en ligne, seulement quand j’écris « on publie »
1. Sur `refonte`, un commit « Mise en ligne » qui retire le noindex : la ligne `X-Robots-Tag: noindex, follow` des 5 fichiers `_headers`, et la balise `<meta name="robots" content="noindex,follow">` de toutes les pages. Vérifier qu’il en reste 0.
2. Cloudflare : un projet par site (Pages ou Workers avec fichiers statiques), branche de production `refonte`, dossier de sortie = dossier du site, sans étape de build. Les fichiers `_headers` doivent être pris en compte.
3. Domaines (achetés chez OVH) : relier chaque domaine `.top` à son projet Cloudflare ; HTTPS actif ; « Always Use HTTPS » ; `www` redirigé en 301 vers le domaine sans `www` (les adresses canoniques sont sans `www`).
4. Réglages de vitesse Cloudflare : HTTP/3 activé, Brotli (par défaut), Early Hints activé, cache standard. Rocket Loader désactivé. N’ajouter aucun plugin ni script tiers : le site est statique, sans police web, et la carte Google ne se charge qu’au clic.
5. Contrôles en ligne, pour chaque domaine : la page d’accueil répond 200 en HTTPS ; `curl -I` ne montre plus de `X-Robots-Tag: noindex` ; `/robots.txt` et `/sitemap.xml` répondent ; une adresse inconnue renvoie la page 404 ; `/assets/site.css` renvoie `Cache-Control: public, max-age=604800` ; le bouton « Afficher la carte Google » ouvre la carte.
6. PageSpeed Insights (mobile) sur chaque accueil : objectif LCP < 2,5 s, CLS < 0,1, INP < 200 ms. Me donner les 5 scores.
7. Test des résultats enrichis de Google sur chaque accueil (LocalBusiness, FAQPage) et sur un article (BlogPosting) : aucun avertissement bloquant.
8. Google Search Console : une propriété « Domaine » par site (vérification DNS), envoi de `https://<domaine>/sitemap.xml`, inspection de la page d’accueil et demande d’indexation.
9. Fiches Google, uniquement avec mon accord écrit : remplacer le site web de chaque fiche par son domaine `.top` (Oncopole, Purpan, Rangueil, Clinique de l’Union, Carcassonne) ; fiche Carcassonne : horaires « Ouvert 24 h/24 » tous les jours. Jamais la fiche Harmonie Taxi.
10. Rapport final : ce qui est en ligne, les scores, ce qui reste à faire.
