# Taxis médicaux à Toulouse et depuis l’Aude · 15 et 16 décembre 2026

**15 guides de trajet et de soins proposaient déjà le téléphone et un menu, mais aucun lien vers une autre page du même site dans le corps du texte.** Un lecteur qui arrivait depuis un moteur de recherche devait parfois retrouver seul les indications d’accès ou de retour. Trois réponses renvoyaient à une rubrique « longue distance » sans lien cliquable.

## Ce que les autres sites rendent facile

| Recherche du patient | Pages consultées le 15 décembre | Amélioration sur nos sites |
|---|---|---|
| Plusieurs séances à l’Oncopole | [Taxi Hichem](https://www.taxivsl-toulouse.fr/vsl/oncopole-iuct) distingue les rythmes des soins. [LYNEA](https://taxivsltoulouse.fr/services/taxi-vsl-toulouse/) rassemble établissements, documents et téléphone. | Après une chimiothérapie, le lecteur peut retrouver les conseils de retour à horaire variable ou organiser ses prochaines cures. |
| Quel bâtiment à Purpan ? | [Abel](https://abel-taxi-conventionne-toulouse.fr/taxi-vsl-hopital-purpan-toulouse/) distingue plusieurs bâtiments du CHU. | Le guide d’accès conduit à la neurologie ou au TEP scan. Le guide du TEP scan permet ensuite de vérifier si la convocation concerne Pasteur. |
| Rangueil ou Larrey, et quel trajet pour le suivi ? | [Aéroprime](https://taxi-conventionne-occitanie.fr/hopitaux/chu-rangueil/) insiste sur le lieu de présentation et le retour. [Abel](https://abel-taxi-conventionne-toulouse.fr/taxi-vsl-rangueil-31400/) traite les rendez-vous réguliers. | Depuis la page Larrey, le lecteur peut comparer les deux adresses du CHU ou préparer une série de trajets de suivi. |
| Où retrouver son taxi à Saint-Jean ? | [MT Taxi 31](https://www.mt-taxi31.fr/taxi-clinique-union.html) propose un repère géographique, des réponses et un accès téléphonique. | La page de chirurgie ambulatoire renvoie au choix entre la clinique et le Marquisat et aux consignes relatives à l’accompagnant. |
| De l’Aude vers quel hôpital de Toulouse ? | [La Bascule](https://www.taxisvslstoulouse.fr/destination-taxi-vsl/taxi-vsl-conventionne-carcassonne-pour-toulouse) et [Taxi 31 Toulouse](https://www.taxi-31-toulouse.fr/blog/vsl-taxi-conventionne-carcassonne) consacrent une page à cet axe. | Le guide de départ donne trois accès directs selon la convocation. La page Oncopole mène au retour dans la journée et aux déplacements répétés. |

Autres pages consultées pour comparer la présentation générale aux destinations précises. Voir [Taxi Hichem à Toulouse](https://www.taxivsl-toulouse.fr/vsl), [Abel à Toulouse](https://abel-taxi-conventionne-toulouse.fr/), [La Bascule à Toulouse](https://www.taxisvslstoulouse.fr/services/taxi-vsl-conventionne-toulouse), [La Bascule à l’Oncopole](https://www.taxisvslstoulouse.fr/taxi-vsl-i-u-c-t-oncopole-toulouse), [MT Taxi 31 à Rangueil](https://www.mt-taxi31.fr/taxi-chu-rangueil.html) et [Transmove](https://transmove-vsl.fr/vsl-toulouse/).

Les recherches en français sur DuckDuckGo, complétées par la lecture directe des sites, couvrent les requêtes génériques de taxi conventionné à Toulouse, les termes « taxi VSL Toulouse », les quatre établissements et l’axe Carcassonne vers Toulouse. Le domaine de Purpan figurait dans l’échantillon pour « taxi conventionné Purpan Toulouse ». Le classement local des concurrents sur Google et Maps reste inconnu. Les plateformes généralistes et les sites du même éditeur sont exclus de la comparaison. Aucune déduction sur le statut réglementaire des concurrents ou le nombre de leurs réservations.

## Résultats mesurés

| Domaine | Pages avec liens ajoutés | Liens ajoutés | Guides sans autre lien interne dans leur texte avant intervention | Pages du sitemap contrôlées |
|---|---:|---:|---:|---:|
| Oncopole | 6 | 12 | 4 | 30 |
| Purpan | 6 | 10 | 4 | 33 |
| Rangueil et Larrey | 3 | 5 | 1 | 26 |
| Clinique de l’Union | 3 | 6 | 2 | 22 |
| Carcassonne vers Toulouse | 6 | 11 | 4 | 18 |
| **Total** | **24** | **44** | **15** | **129** |

Les 44 liens comprennent 29 passages rendus cliquables, 9 ajouts dans des listes existantes et 6 liens à la suite d’un paragraphe. Ils restent sur leur domaine d’origine. Seules les dates de mise à jour des 24 pages concernées ont changé dans les cinq sitemaps.

Le nombre de pages distinctes qui envoient le lecteur vers un guide depuis leur contenu principal, hors menu, est passé de 1 à 3 pour le TEP scan de Purpan, de 2 à 4 pour la radiothérapie à l’Oncopole, de 3 à 4 pour l’hôpital Larrey, de 1 à 2 pour la chimiothérapie à L’Union et de 1 à 2 pour Carcassonne vers Rangueil. Il s’agit de chemins de lecture disponibles. Les nouveaux clics, appels et positions dans Google restent à mesurer.

## Publication et contrôles

- [Version de départ](https://github.com/harmonietaxi31-cell/sites-taxi/commit/875be66235198665ec0f964d6420940be49ead2b), sauvegarde Git complète vérifiée, [version publiée](https://github.com/harmonietaxi31-cell/sites-taxi/commit/234a0e11483d970fea1b3c780d91042fcd827adc), branche `refonte`.
- Les 44 clics ont été testés localement dans Chromium sur trois largeurs, 320, 390 et 1 366 pixels. Après chargement complet, 132 essais réussis. Le contrôle inclut l’URL de destination, la présence d’un numéro cliquable, le débordement horizontal et la visibilité de la rubrique quand un lien comporte une ancre. Aucun appel passé.
- [Exécution de publication](https://github.com/harmonietaxi31-cell/sites-taxi/actions/runs/49661365721) et [contrôles du projet](https://github.com/harmonietaxi31-cell/sites-taxi/blob/234a0e11483d970fea1b3c780d91042fcd827adc/deployment/check_sites.py). Des versions antérieures du HTML ou des sitemaps ont été observées lors du premier passage. Après reprise des tâches concernées le 16 décembre, les contrôles publics ont validé les 129 pages, les cinq sitemaps et les cinq fichiers robots. La comparaison HTML neutralise uniquement la balise de mesure Cloudflare et les lignes vides finales. IndexNow a accepté les notifications des cinq sites. Le classement et l’indexation Google se vérifient séparément.
- Aucun changement de titre SEO, de H1, de numéro, de donnée structurée, de règle d’indexation ou de fiche Google. Les informations médicales des sites comparés n’ont pas été reprises. Les conditions de remboursement doivent être vérifiées sur [ameli.fr](https://www.ameli.fr/assure/remboursements/rembourse/frais-transport).
- Les [recommandations de Google sur les liens](https://developers.google.com/search/docs/crawling-indexing/links-crawlable?hl=fr) et [les dates des sitemaps](https://developers.google.com/search/docs/crawling-indexing/sitemaps/build-sitemap?hl=fr) guident les contrôles. Comparer deux périodes complètes de même durée dans Search Console après consolidation. Les faibles effectifs, les fêtes et les changements récents d’indexation limitent les conclusions.

## Inventaire des liens ajoutés

### taxi-oncopole.top · 12 liens

| Page de départ | Lien ajouté et destination |
|---|---|
| [acces](https://taxi-oncopole.top/acces/) | [Vérifier le lieu de son TEP scan à Toulouse](https://taxi-oncopole.top/tep-scan/) |
| [chimiotherapie](https://taxi-oncopole.top/chimiotherapie/) | [prévenir le chauffeur pour le retour](https://taxi-oncopole.top/preparer-le-transport/#retour-apres-seance) |
| [chimiotherapie](https://taxi-oncopole.top/chimiotherapie/) | [Planifier plusieurs trajets pour les cures suivantes](https://taxi-oncopole.top/transport-en-serie/) |
| [preparer-le-transport](https://taxi-oncopole.top/preparer-le-transport/) | [séances de radiothérapie](https://taxi-oncopole.top/radiotherapie/) |
| [preparer-le-transport](https://taxi-oncopole.top/preparer-le-transport/) | [la chimiothérapie](https://taxi-oncopole.top/chimiotherapie/) |
| [preparer-le-transport](https://taxi-oncopole.top/preparer-le-transport/) | [Organiser une série de trajets vers l’IUCT](https://taxi-oncopole.top/transport-en-serie/) |
| [radiotherapie](https://taxi-oncopole.top/radiotherapie/) | [dépose-minute de l’Institut](https://taxi-oncopole.top/acces/#reperes-officiels) |
| [radiotherapie](https://taxi-oncopole.top/radiotherapie/) | [section longue distance de l’accueil](https://taxi-oncopole.top/#longue-distance) |
| [tep-scan](https://taxi-oncopole.top/tep-scan/) | [Repérer la dépose à l’IUCT-Oncopole](https://taxi-oncopole.top/acces/#reperes-officiels) |
| [tep-scan](https://taxi-oncopole.top/tep-scan/) | [prescription médicale de transport](https://taxi-oncopole.top/preparer-le-transport/#formulaire-prescription) |
| [transport-en-serie](https://taxi-oncopole.top/transport-en-serie/) | [une radiothérapie](https://taxi-oncopole.top/radiotherapie/) |
| [transport-en-serie](https://taxi-oncopole.top/transport-en-serie/) | [cures de chimiothérapie](https://taxi-oncopole.top/chimiotherapie/) |

### taxi-purpan.top · 10 liens

| Page de départ | Lien ajouté et destination |
|---|---|
| [acces](https://taxi-purpan.top/acces/) | [Neurologie à Pierre-Paul Riquet](https://taxi-purpan.top/neurologie-pierre-paul-riquet/) |
| [acces](https://taxi-purpan.top/acces/) | [TEP scan à Purpan ou à la clinique Pasteur](https://taxi-purpan.top/tep-scan/) |
| [chirurgie-ambulatoire](https://taxi-purpan.top/chirurgie-ambulatoire/) | [Pierre-Paul Riquet](https://taxi-purpan.top/acces/#reperes-officiels) |
| [chirurgie-ambulatoire](https://taxi-purpan.top/chirurgie-ambulatoire/) | [un accompagnant pour la sortie](https://taxi-purpan.top/preparer-le-transport/#sortie-ambulatoire) |
| [clinique-pasteur](https://taxi-purpan.top/clinique-pasteur/) | [TEP scan](https://taxi-purpan.top/tep-scan/) |
| [neurologie-pierre-paul-riquet](https://taxi-purpan.top/neurologie-pierre-paul-riquet/) | [hôpital Pierre-Paul Riquet](https://taxi-purpan.top/acces/#reperes-officiels) |
| [neurologie-pierre-paul-riquet](https://taxi-purpan.top/neurologie-pierre-paul-riquet/) | [section longue distance de l’accueil](https://taxi-purpan.top/#longue-distance) |
| [preparer-le-transport](https://taxi-purpan.top/preparer-le-transport/) | [Prévoir son retour après une chirurgie ambulatoire](https://taxi-purpan.top/chirurgie-ambulatoire/) |
| [tep-scan](https://taxi-purpan.top/tep-scan/) | [la clinique Pasteur](https://taxi-purpan.top/clinique-pasteur/) |
| [tep-scan](https://taxi-purpan.top/tep-scan/) | [section longue distance](https://taxi-purpan.top/#longue-distance) |

### taxi-rangueil.top · 5 liens

| Page de départ | Lien ajouté et destination |
|---|---|
| [acces](https://taxi-rangueil.top/acces/) | [Préparer son arrivée à l’hôpital Larrey](https://taxi-rangueil.top/hopital-larrey/) |
| [hopital-larrey](https://taxi-rangueil.top/hopital-larrey/) | [série de rendez-vous](https://taxi-rangueil.top/suivi-et-reeducation/) |
| [hopital-larrey](https://taxi-rangueil.top/hopital-larrey/) | [l’accord préalable](https://taxi-rangueil.top/preparer-le-transport/#consultation-hospitalisation-ald) |
| [hopital-larrey](https://taxi-rangueil.top/hopital-larrey/) | [deux sites du CHU avec deux adresses différentes](https://taxi-rangueil.top/acces/#reperes-officiels) |
| [preparer-le-transport](https://taxi-rangueil.top/preparer-le-transport/) | [consultation de suivi ou de rééducation](https://taxi-rangueil.top/suivi-et-reeducation/) |

### taxi-clinique-union.top · 6 liens

| Page de départ | Lien ajouté et destination |
|---|---|
| [chimiotherapie](https://taxi-clinique-union.top/chimiotherapie/) | [Repérer l’entrée et le lieu de reprise à Saint-Jean](https://taxi-clinique-union.top/acces/#reperes-officiels) |
| [chimiotherapie](https://taxi-clinique-union.top/chimiotherapie/) | [Vérifier les conditions de transport en cas d’ALD](https://taxi-clinique-union.top/preparer-le-transport/#consultation-hospitalisation-ald) |
| [chirurgie-ambulatoire](https://taxi-clinique-union.top/chirurgie-ambulatoire/) | [l’entrée indiquée sur la convocation](https://taxi-clinique-union.top/clinique-ou-marquisat/) |
| [chirurgie-ambulatoire](https://taxi-clinique-union.top/chirurgie-ambulatoire/) | [un accompagnant pour la sortie](https://taxi-clinique-union.top/preparer-le-transport/#accompagnant) |
| [preparer-le-transport](https://taxi-clinique-union.top/preparer-le-transport/) | [Rentrer chez soi après une chirurgie ambulatoire](https://taxi-clinique-union.top/chirurgie-ambulatoire/) |
| [preparer-le-transport](https://taxi-clinique-union.top/preparer-le-transport/) | [Organiser ses trajets pour les séances de chimiothérapie](https://taxi-clinique-union.top/chimiotherapie/) |

### taxi-carcassonne-toulouse.top · 11 liens

| Page de départ | Lien ajouté et destination |
|---|---|
| [acces](https://taxi-carcassonne-toulouse.top/acces/) | [Purpan](https://taxi-carcassonne-toulouse.top/vers-purpan/) |
| [acces](https://taxi-carcassonne-toulouse.top/acces/) | [Rangueil](https://taxi-carcassonne-toulouse.top/vers-rangueil/) |
| [acces](https://taxi-carcassonne-toulouse.top/acces/) | [l’Oncopole](https://taxi-carcassonne-toulouse.top/vers-oncopole/) |
| [preparer-le-transport](https://taxi-carcassonne-toulouse.top/preparer-le-transport/) | [Prévoir plusieurs trajets vers Toulouse pour ses séances](https://taxi-carcassonne-toulouse.top/radiotherapie-chimiotherapie/) |
| [radiotherapie-chimiotherapie](https://taxi-carcassonne-toulouse.top/radiotherapie-chimiotherapie/) | [Retour dans l’Aude le jour même](https://taxi-carcassonne-toulouse.top/aller-retour-dans-la-journee/) |
| [radiotherapie-chimiotherapie](https://taxi-carcassonne-toulouse.top/radiotherapie-chimiotherapie/) | [IUCT-Oncopole](https://taxi-carcassonne-toulouse.top/vers-oncopole/) |
| [vers-oncopole](https://taxi-carcassonne-toulouse.top/vers-oncopole/) | [une série de séances](https://taxi-carcassonne-toulouse.top/radiotherapie-chimiotherapie/) |
| [vers-oncopole](https://taxi-carcassonne-toulouse.top/vers-oncopole/) | [Prévoir son retour dans l’Aude le jour même](https://taxi-carcassonne-toulouse.top/aller-retour-dans-la-journee/) |
| [vers-purpan](https://taxi-carcassonne-toulouse.top/vers-purpan/) | [Vérifier le lieu de départ dans l’Aude et l’arrivée au CHU](https://taxi-carcassonne-toulouse.top/acces/#reperes-officiels) |
| [vers-purpan](https://taxi-carcassonne-toulouse.top/vers-purpan/) | [accord préalable](https://taxi-carcassonne-toulouse.top/preparer-le-transport/#consultation-hospitalisation-ald) |
| [vers-rangueil](https://taxi-carcassonne-toulouse.top/vers-rangueil/) | [la demande d’accord préalable](https://taxi-carcassonne-toulouse.top/preparer-le-transport/#consultation-hospitalisation-ald) |
