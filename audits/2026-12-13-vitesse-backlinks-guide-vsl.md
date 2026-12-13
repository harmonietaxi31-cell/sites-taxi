# Vitesse mobile, liens entrants et guide VSL / taxi conventionné

Contrôle du 13 décembre 2026. Dépôt `harmonietaxi31-cell/sites-taxi`, branche `refonte`. Aucun changement de `main`, du site ou de la fiche Harmonie Taxi, ni de la fiche supprimée Clinique de l’Union. Publication du guide autorisée par la demande du propriétaire de créer une page détaillée et ses accords de réalisation.

## 🟢 Mesures PageSpeed officielles

Tests des accueils publics réalisés sur le site PageSpeed Insights de Google, les 13 décembre 2026 entre 01 h 34 et 01 h 38 UTC. Tests mobiles : Moto G Power émulé, 4G lente, Lighthouse 13.7.0. Les résultats sont des mesures de laboratoire d’une navigation, variables selon les conditions ; ils ne sont pas des positions de recherche, ni une validation des Core Web Vitals de tous les visiteurs ou de toutes les pages.

| Page | Performance mobile | Premier affichage FCP | Contenu principal LCP | Blocage TBT | Décalage CLS | Speed Index |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Clinique de l’Union, accueil | 100/100 | 0,8 s | 0,8 s | 0 ms | 0 | 1,9 s |
| Oncopole, accueil | 100/100 | 0,9 s | 1,7 s | 0 ms | 0 | 1,0 s |
| Purpan, accueil | 100/100 | 0,9 s | 0,9 s | 0 ms | 0 | 1,0 s |
| Rangueil, accueil | 100/100 | 0,9 s | 1,9 s | 0 ms | 0 | 1,1 s |
| Carcassonne, accueil | 99/100 | 0,8 s | 2,0 s | 0 ms | 0 | 1,0 s |
| Nouveau guide Oncopole | 100/100 | 0,9 s | 0,9 s | 0 ms | 0 | 2,2 s |

Les six rapports indiquent également 100/100 pour les audits automatisés d’accessibilité, bonnes pratiques et SEO. Ces catégories ne garantissent pas une accessibilité intégrale, l’exactitude médicale ni un classement dans Google.

Rapports ouverts et relus :

- [Clinique de l’Union](https://pagespeed.web.dev/analysis/https-taxi-clinique-union-top/n6j7l8cz1uyq3jacuc523i?utm_source=search_console&form_factor=mobile&hl=fr)
- [Oncopole](https://pagespeed.web.dev/analysis/https-taxi-oncopole-top/8jw78j5mg67xg234wxyebk?hl=fr&form_factor=mobile)
- [Purpan](https://pagespeed.web.dev/analysis/https-taxi-purpan-top/w2lb71wffp6wr9dnsin7r3?hl=fr&form_factor=mobile)
- [Rangueil](https://pagespeed.web.dev/analysis/https-taxi-rangueil-top/6xe90jiggenma5zxgz73fm?hl=fr&form_factor=mobile)
- [Carcassonne](https://pagespeed.web.dev/analysis/https-taxi-carcassonne-toulouse-top/d5hyb9g0sct7irdmwl169q?hl=fr&form_factor=mobile)
- [Nouveau guide](https://pagespeed.web.dev/analysis/https-taxi-oncopole-top-vsl-taxi-conventionne-toulouse/xm1j9qvpibmptgituemkcx?hl=fr&form_factor=mobile)

### Ce que mesurent les indicateurs

- FCP : arrivée du premier contenu à l’écran.
- LCP : affichage de l’élément principal visible. Repère de bonne expérience : au plus 2,5 s dans les conditions d’évaluation des Core Web Vitals.
- CLS : stabilité visuelle. Repère : au plus 0,1. Les tests ici donnent 0.
- TBT : temps de blocage du navigateur pendant le test. Les six mesures sont à 0 ms. Le TBT ne remplace pas l’INP des vrais utilisateurs ; aucune valeur réelle d’INP n’a été obtenue.
- INP : réactivité aux interactions des utilisateurs. Repère : au plus 200 ms. Les seuils de Core Web Vitals concernent le 75e percentile des visites réelles ; on ne peut pas leur substituer une seule simulation Lighthouse.

Dans Search Console, le rapport Core Web Vitals de la Clinique de l’Union affiche explicitement un nombre insuffisant de données d’utilisation sur mobile et ordinateur, mise à jour du 11 décembre. Les six rapports PageSpeed affichent « Aucune donnée » dans la partie expérience réelle. Cela ne veut dire ni rapide ni lent en conditions réelles : ces données manquent encore.

Les mesures HTTP complémentaires (trois chargements compressés par accueil, depuis cet environnement) donnent des délais médians de premier octet de 0,445 s pour Oncopole, 0,392 s Purpan, 0,337 s Rangueil, 0,340 s Union et 0,297 s Carcassonne. Les documents HTML transférés pèsent environ 12 à 15 ko compressés. Ces chiffres incluent le chemin réseau de cet environnement ; ce ne sont pas des mesures depuis Toulouse ou sur le téléphone des clients.

### 🟠 Possibilités d’amélioration restantes

PageSpeed propose encore de mieux dimensionner certaines images : économies estimées de 114 Kio pour Oncopole, 142 Kio Purpan, 98 Kio Rangueil, 148 Kio Union, 156 Kio Carcassonne. Il signale aussi la feuille CSS bloquante et des ressources tierces. Ce sont des estimations, pas des octets déjà économisés. Le score de 99 ou 100 ne supprime pas ces opportunités. Elles seront à traiter avec une mesure avant/après et une vérification de qualité visuelle. Aucun nouveau script, police distante ou image lourde ajouté pour le guide.

Les premiers essais Lighthouse locaux ont échoué sur la confiance dans le certificat du proxy de cet environnement ; l’API publique PageSpeed a retourné un quota 429. Ces échecs n’ont pas été transformés en scores ni en diagnostic HTTPS des sites. Les résultats ci-dessus proviennent des analyses officielles réussies dans l’interface PageSpeed.

## 🟢 Rapport Liens de Search Console effectivement consulté

Les cinq propriétés ont été sélectionnées une par une dans Search Console. Le résultat observé est :

| Propriété | Liens externes recensés | Liens internes recensés |
| --- | ---: | ---: |
| Oncopole | 0 | 14 |
| Carcassonne–Toulouse | 0 | 3 |
| Purpan | 0 | 3 |
| Rangueil | 0 | 9 |
| Clinique de l’Union | 0 | 3 |

Les blocs « Principaux sites d’origine » et « Principaux textes d’ancrage » affichent « Aucune donnée ». Il s’agit du rapport de Google à la date d’observation, pas d’un inventaire exhaustif du Web. Les comptes de liens internes ne représentent pas non plus tous les liens présents dans les fichiers : le crawl public des sites en contrôle davantage.

Le statut précédent « rapport Liens non accessible via Windsor » reste exact pour le connecteur, mais le contrôle a maintenant été effectué dans l’interface Google. Ne plus présenter ce rapport comme non consulté. Aucune suppression, désaveu, création ou acquisition de backlink pendant cet audit.

La lecture publique seule de l’accueil harmonie-taxi.fr n’a pas trouvé de lien vers les cinq domaines spécialisés. Ce constat est limité à cet accueil ; aucune administration de ce site n’a été effectuée.

Priorité utile : identifier les références existantes de l’entreprise et les partenaires réels pouvant pointer vers une page pertinente, puis vérifier chaque lien effectivement publié, sa destination et la cohérence de l’identité. Ne pas traiter les cinq domaines comme cinq entreprises distinctes pour créer des établissements ou des annuaires fictifs. Toute prise de contact externe nécessite une instruction explicite du propriétaire.

## 🟢 Liens sortants et contrôles techniques

88 liens HTTPS externes distincts (hors liens Google et liens internes aux cinq domaines) ont été testés : 49 réponses 200, 32 limitations Wikimedia 429, six refus de consultation CHU Toulouse 403 et une réponse IUCT 503. Aucun 404 observé dans cet échantillon. Les réponses 403/429/503 ne prouvent pas qu’un lien est définitivement cassé. Les crédits et sources n’ont pas été supprimés sur cette seule base.

Les contrôles locaux couvrent désormais 129 URL indexables (Oncopole passe de 29 à 30). La chaîne de publication GitHub Actions a terminé avec succès, run **49052135830**, commit de contenu **9a7f42b3b00c582f9a87a03a5ddce7b60caa66ab**. Elle contrôle la publication sur les cinq sites. La nouvelle URL a également été ouverte dans le navigateur, avec titre, H1, contenu, liens de sources et bouton d’appel attendus, et répond en HTTPS 200.

Une sauvegarde Git complète de `refonte` a été créée dans le dossier privé de travail `audit-taxi-2026-12-13/sites-taxi-refonte.bundle`. `git bundle verify` confirme un historique complet et un bundle valide pour le commit de contenu ci-dessus.

## 🟢 Nouvelle page publiée

[VSL ou taxi conventionné à Toulouse : prescription et différences](https://taxi-oncopole.top/vsl-taxi-conventionne-toulouse/)

Contenu original détaillé sur Oncopole, relié depuis l’accueil et la page de préparation, ajouté au sitemap. Canonique propre, description, Open Graph, WebPage et fil d’Ariane JSON-LD. Une seule page de référence, sans recopier la même page sur les cinq sites et sans introduire les termes interdits à Carcassonne.

Le guide distingue le VSL, véhicule sanitaire léger, le taxi conventionné et l’ambulance. Il explique le transport assis professionnalisé, le rôle du médecin, les documents, les consultations/hospitalisations, les limites de l’ALD, l’accord préalable, les taux de prise en charge et le transport partagé. Il précise que notre prestation est le taxi conventionné. Il n’affirme pas que tous les VSL sont des ambulances ni que toute prescription est interchangeable. La signalétique ne sert pas de preuve du conventionnement ; aucune description graphique de croix bleue non vérifiée n’est ajoutée.

Sources Ameli consultées en HTTP 200 le 13 décembre :

- https://www.ameli.fr/assure/remboursements/rembourse/frais-transport
- https://www.ameli.fr/medecin/exercice-liberal/regles-de-prescription-et-formalites/prescription-transports

## Ce que Google cherche à favoriser et notre stratégie

Les deux documents officiels Google ci-dessous ont été consultés en HTTP 200. Ils expliquent que les systèmes cherchent des contenus utiles, fiables et créés pour les internautes, ainsi qu’une bonne expérience globale. Google indique aussi qu’il ne faut pas chercher un score parfait uniquement pour le SEO et que la pertinence du contenu reste importante même quand l’expérience est bonne.

- https://developers.google.com/search/docs/appearance/page-experience?hl=fr
- https://developers.google.com/search/docs/fundamentals/creating-helpful-content?hl=fr

Pour nos pages, les priorités sont donc :

1. Répondre précisément à une demande réelle : choisir son transport prescrit, préparer une sortie ou rejoindre une entrée d’hôpital. Employer naturellement les mots des patients et la destination, sans aligner des répétitions de « VSL Toulouse ».
2. Être exact et transparent : exploitant réel, prestation de taxi conventionné, sources officielles, dates de vérification, aucune promesse de remboursement ou affiliation hospitalière.
3. Rester rapide et utilisable sur téléphone : conserver les bons temps d’affichage, limiter les ressources, garder la stabilité visuelle, le contraste et l’appel accessible. Les résultats actuels montrent qu’une refonte lourde n’est pas le besoin prioritaire démontré.
4. Assurer l’exploration : URL stables, liens utiles, sitemap cohérent, canonique et absence de noindex involontaire. La publication du guide ne prouve pas encore son indexation par Google.
5. Développer une notoriété vérifiable : références locales réelles et liens éditoriaux utiles. L’absence de liens recensés est un point de développement ; le rapport n’indique pas de problème de backlink toxique à traiter.
6. Mesurer par requête et par page, sur des périodes identiques : apparitions, clics et réservations si elles sont effectivement mesurées. Les faibles volumes actuels ne permettent pas d’attribuer un changement de position à une seule modification.

## 🟡 Attentes encore ouvertes

- Ticket OVH CS17369096 pour DNSSEC Oncopole ; ne pas créer de doublon.
- Validation Google des anciennes exclusions noindex Oncopole, état « commencé », début 12 décembre, observé directement dans Search Console.
- Modifications en attente sur la fiche Carcassonne, champ exact non identifié par l’indicateur global.
- Données de visiteurs réels et premiers résultats de la nouvelle page : à mesurer quand disponibles, sans promesse de classement.
