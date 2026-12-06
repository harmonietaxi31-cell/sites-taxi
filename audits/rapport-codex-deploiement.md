# Rapport Codex — cinq sites taxi

3 décembre 2026 · harmonietaxi31-cell/sites-taxi · branche refonte

## Code préparé

Les 26 fichiers de l’arborescence initiale ont été récupérés pour la revue, dont les dix fichiers du dossier audits. Les cinq sites statiques et leurs guides par destination ont été conservés. Les travaux portent sur les cinq nouvelles destinations. Le site et la fiche Harmonie Taxi sont distincts et n’ont fait l’objet d’aucune modification.

| Dossier | Domaine prévu | Fixe de la fiche Google | Avis Google au 3 décembre |
|---|---|---|---:|
| oncopole | taxi-oncopole.top | 05 82 95 18 57 | 13 |
| purpan | taxi-purpan.top | 05 82 95 18 86 | 3 |
| rangueil | taxi-rangueil.top | 05 82 95 18 85 | 3 |
| clinique-union | taxi-clinique-union.top | 05 82 95 18 72 | 1 |
| carcassonne | taxi-carcassonne-toulouse.top | 04 48 23 03 67 | 0 |

Les cinq fiches ont été lues via Google Business Profile. Chaque site affiche un seul fixe et renvoie vers sa fiche Maps. La barre d’appel est visible en défilement sur ordinateur et smartphone. L’encart d’avis est un relevé Google daté et renvoie aux avis actuels de la même fiche. L’intégration dynamique du texte des avis reste à évaluer avec une source autorisée, les attributions et les contraintes de gratuité. Les étoiles d’avis ne sont pas déclarées dans les données structurées.

Chaque destination dispose d’une palette et d’une composition propres, d’un logo rond SVG et d’une photo locale en WebP. Les auteurs, les sources et la licence CC BY-SA 4.0 sont indiqués sous chaque photo. La photo de Carcassonne est une vue aérienne. Les pages 404, métadonnées Open Graph, canoniques, sitemaps XML, fichiers robots.txt et en-têtes Pages sont individuels. Le blocage d’indexation est présent dans le HTML et dans X-Robots-Tag. Les cartes régionales restent indicatives et le corridor Castres–Toulouse n’est pas présenté comme une A69 ouverte. La documentation du concessionnaire consultée a fourni des informations de calendrier et de travaux, sans preuve suffisante de mise en service pour l’affirmer ici. [Atosca](https://www.atosca.fr/documentation/)

La dénomination EURL Harmonie Taxi figure dans les mentions légales et le fournisseur Schema.org. Les champs légaux non vérifiés restent identifiés dans les brouillons. Les destinations et zones de service observées dans les fiches aident à hiérarchiser les contenus. Les itinéraires et départs supplémentaires restent conditionnels tant que la desserte réelle, le conventionnement et les modalités de prise en charge restent à confirmer. Les références à l’ALD, à la prescription, au remboursement et à l’accord préalable renvoient à l’Assurance Maladie. [Frais de transport](https://www.ameli.fr/assure/remboursements/rembourse/frais-transport) · [Transport lié à une ALD](https://www.ameli.fr/assure/droits-demarches/maladie-accident-hospitalisation/affection-longue-duree-ald/transports-maladie-chronique)

## Enseignements des audits et du benchmark

- Transmove privilégie un contact immédiat et une présentation humaine. LYNEA structure les trajets par besoin et par destination. ISM met en avant une présentation courte. EleganceDrive organise des parcours régionaux par ville, et Harmonie Taxi sert ici de référence séparée pour la navigation par établissement. Taxi Hichem et Taxi VSL Toulouse 31 (La Bascule) ont également été repérés. Les modifications retiennent la lisibilité de l’appel et les repères concrets de trajet. Les classements, volumes, backlinks et promesses commerciales des concurrents n’ont pas été utilisés comme preuves. [Transmove](https://transmove-vsl.fr/) · [LYNEA](https://taxivsltoulouse.fr/) · [ISM](https://ism-taxi-vsl-occitan.fr/) · [EleganceDrive](https://www.elegancedrive.com/taxi-vsl-toulouse/) · [Harmonie Taxi](https://harmonie-taxi.fr/)
- La différenciation éditoriale réduit la répétition et rend chaque site plus pratique pour le patient. La politique de Google sur les pages satellites et les conditions d’éligibilité des fiches s’appliquent indépendamment de la palette ou du domaine choisi. Les cinq fiches sont accessibles au compte et le connecteur ne signale aucun doublon. Une fiche accessible ne prouve pas l’éligibilité de cinq implantations. Google limite en principe une activité de zone de service à une fiche, avec exception pour des emplacements distincts, du personnel distinct et des zones de service distinctes. Les sites ne revendiquent aucune adresse d’exploitation dans les hôpitaux. [Règles des fiches](https://support.google.com/business/answer/3038177) · [Règles antispam](https://developers.google.com/search/docs/essentials/spam-policies#doorway-abuse)

## Configuration Pages initialement étudiée et inventaire OVH

| Projet proposé | Répertoire racine | Répertoire de sortie |
|---|---|---|
| taxi-oncopole | oncopole | . |
| taxi-purpan | purpan | . |
| taxi-rangueil | rangueil | . |
| taxi-clinique-union | clinique-union | . |
| taxi-carcassonne-toulouse | carcassonne | . |

Utiliser l’intégration GitHub Pages existante, le préréglage statique sans commande de compilation et un filtre de chemins par dossier. Créer les projets avec la production automatique désactivée. Limiter les builds d’aperçu à refonte et configurer Access avant le premier build de contenu. Vérifier l’alias de branche, les URL de build et l’absence de contenu au domaine pages.dev de production. Vérifier aussi que /audits/ et /commun/ renvoient 404. La protection des URL d’aperçu via Access ne couvre pas à elle seule l’URL pages.dev de production. [Monorepos](https://developers.cloudflare.com/pages/configuration/monorepos/) · [Aperçus](https://developers.cloudflare.com/pages/configuration/preview-deployments/) · [Contrôles des branches](https://developers.cloudflare.com/pages/configuration/branch-build-controls/)

Les cinq domaines racine exigent une zone Cloudflare et une délégation de serveurs de noms depuis OVH pour Pages. Préparer les zones à partir de l’inventaire réel et comparer les enregistrements avant toute bascule. Conserver intégralement les enregistrements de messagerie et téléphonie, notamment MX, SPF, DKIM, DMARC, SRV et leurs entrées associées, puis vérifier DNSSEC et les enregistrements DS. Les serveurs Cloudflare seront ceux assignés à chaque zone. Attendre la validation finale pour la délégation et l’association des domaines. [Domaines Pages](https://developers.cloudflare.com/pages/configuration/custom-domains/)

Contrôle dans le Manager OVHcloud après authentification. Les deux pages de chacune des cinq zones ont été consultées. Les cinq présentent les mêmes 11 enregistrements, avec les noms propres à chaque domaine.

| Usage | Enregistrements constatés |
|---|---|
| Délégation actuelle | NS dns17.ovh.net. et ns17.ovh.net. |
| Web actuel | A à la racine et sous www vers 213.186.33.5, TXT de redirection et d’accueil OVH |
| FTP | CNAME ftp vers le domaine racine |
| Messagerie OVH | MX de priorités 1, 5 et 100 vers mx1.mail.ovh.net., mx2.mail.ovh.net. et mx3.mail.ovh.net. |
| SPF | Entrée de type SPF à la racine avec `v=spf1 include:mx.ovh.com -all` |

OVH affiche DNSSEC activé pour Oncopole et désactivé pour les quatre autres. Avant toute future délégation, vérifier le DS au registre pour Oncopole et coordonner le renouvellement de la chaîne DNSSEC avec Cloudflare. Confirmer aussi la publication de la politique SPF sous forme TXT sur la zone cible, les clients SPF interrogeant le type TXT. Aucune intervention sur les services de messagerie ou de téléphonie n’a été effectuée.

## Tests et état de déploiement

- Vérification Chromium à 390 et 1440 pixels sur les cinq pages. Contrôles de l’appel visible en bas de page, de la taille de cible, de l’absence de débordement horizontal et du chargement des images locales.
- Contrôles du seul numéro téléphonique par site, des correspondances Maps et JSON-LD, des H1, des identifiants HTML, des canoniques, des sitemaps et des directives noindex. Aucun résultat Lighthouse ou Core Web Vitals terrain disponible à ce stade.
- Aperçu temporaire authentifié dans l’environnement Codex. L’accueil et les cinq routes ont répondu 200. Les chemins /audits/ et /commun/ ont répondu 404. Le lien est transmis au propriétaire dans la conversation et dépend de la disponibilité de l’environnement.
- La session OVHcloud a permis l’inventaire des zones. L’authentification interactive Cloudflare a bloqué la création initialement prévue de projets Pages. Le déploiement a ensuite repris avec Workers, décrit ci-dessous. Aucun enregistrement DNS n’a été ajouté ou modifié. Aucun abonnement n’a été souscrit. Aucune modification des fiches Google, de la téléphonie ou de la messagerie.
- Avant publication, valider l’exploitant et les mentions légales complètes, le conventionnement et les trajets effectivement acceptés, notamment Carcassonne et les longues distances nationales. Les anciens sites renseignés sur les fiches ne doivent être changés qu’après accord final.
- Les tests Chromium indiqués ci-dessus concernent le code statique avant déploiement distant.

## Aperçus privés sur Cloudflare Workers

| Site | Hôte d’aperçu HTTPS |
|---|---|
| Oncopole | taxi-oncopole.harmonie-taxi31.workers.dev |
| Purpan | taxi-purpan.harmonie-taxi31.workers.dev |
| Rangueil | taxi-rangueil.harmonie-taxi31.workers.dev |
| Clinique de l’Union | taxi-clinique-union.harmonie-taxi31.workers.dev |
| Carcassonne–Toulouse | taxi-carcassonne-toulouse.harmonie-taxi31.workers.dev |

Les cinq Workers ont été créés vides et sans URL publique. Après accord pour une protection par mot de passe, les hôtes d’aperçu ont d’abord été activés avec un Worker d’authentification seul. L’accès sans identifiants ou avec de mauvais identifiants a été refusé avec HTTP 401 sur chaque hôte. L’accès authentifié au Worker vide a répondu HTTP 204. Le contenu de refonte a ensuite été chargé avec Wrangler, avec passage obligatoire par le Worker d’authentification pour chaque fichier.

Les contrôles après déploiement ont confirmé, sur les cinq hôtes, le refus des visites anonymes et des mauvais identifiants, la disponibilité des pages et ressources autorisées après authentification, les en-têtes noindex et no-store, et l’absence des audits, du référentiel commun, du code du Worker et des fichiers internes parmi les ressources servies. Chaque Worker d’aperçu contient sept fichiers statiques. Le mot de passe est transmis via le portail Codex avec authentification du propriétaire. La remise des identifiants dépend de la disponibilité de ce portail.

Ces aperçus correspondent à un instantané de la branche refonte. Les mises à jour automatiques depuis GitHub restent à configurer. Les domaines définitifs ne sont associés à aucun Worker. Le DNS OVH, les e-mails et la téléphonie restent inchangés.

## Refonte visuelle du 4 décembre 2026

Les cinq sites ont reçu un titre de page, une introduction, une composition d’accueil et des repères éditoriaux par destination. Purpan propose un guide de dépose par bâtiment, Oncopole un guide pour les séries de soins, Rangueil un guide de reprise, L’Union une checklist de sortie à cocher et Carcassonne un repère de trajet Aude–Toulouse. Ces fonctions utilisent les contrôles natifs du navigateur.

Les galeries ajoutent sept photos WebP, créditées sur les pages, et la photo principale de Rangueil est remplacée. Les photos principales de Purpan et de la clinique de l’Union ont été conservées. Les métadonnées des cinq sites ont été différenciées et les directives noindex maintenues.

Les cinq pages ont été testées à 390 et 1440 pixels dans Chromium, notamment le défilement, l’appel, le chargement des photos, les volets interactifs, la checklist et les correspondances avec les fiches Google. Les URL restent des aperçus.

## Parcours de réservation et FAQ par destination

L’examen de ProxiSoins a relevé un parcours en étapes, des liens vers la réservation à des emplacements clés, des questions fréquentes et une organisation géographique. Le HTML public contient également des données structurées, une URL canonique et Google Tag Manager. Les positions dans Google et la contribution de ces éléments au classement n’ont pas été mesurées. [ProxiSoins](https://www.proxisoins.fr/)

Les cinq sites proposent désormais trois étapes adaptées au trajet, un lien d’appel vers le numéro propre à la destination et trois questions fréquentes ciblées. Les réponses se déplient via des contrôles HTML natifs. Les photos gardent leur visionneuse et leurs attributions regroupées en pied de page. Les aperçus restent privés et en noindex.

## Trois pages éditoriales par destination

La navigation relie l’accueil à deux guides propres à chaque destination. Le premier prépare le trajet et la dépose. Le second couvre les démarches et le retour selon le contexte de soins. Chaque page propose un titre et une description uniques, une URL canonique, des métadonnées Open Graph et le numéro de la fiche du site dans la barre d’appel. Les guides sont inscrits aux sitemaps de la branche et restent en noindex. Les deux liens contextuels vers taxi-toulouse.fr et taxi-toulouse31.fr sont conservés sur les cinq accueils, dans le passage sur les trajets classiques vers la gare et l’aéroport.

| Site | Guide d’accès | Guide de préparation |
|---|---|---|
| Oncopole | Arrivée à l’IUCT et point de reprise | Calendrier de radiothérapie ou de chimiothérapie |
| Purpan | Choix du bâtiment et de l’entrée | Admission, ambulatoire et sortie |
| Rangueil | Distinction entre Rangueil et Larrey | Consultation, examens et reprise |
| Clinique de l’Union | Arrivée à Saint-Jean et accès au service | Consignes de sortie et accompagnement |
| Carcassonne–Toulouse | Trajet A61 et arrivée dans le bon hôpital | Prescription, distance et retour |

Chaque site compte trois pages éditoriales, une page de mentions légales et une page 404. L’accueil compte un H1, vingt H2 et onze H3. Chaque nouveau guide compte un H1 et quatre H2.

### Titres relevés dans le HTML public

Échantillon du 4 décembre 2026. Le comptage porte sur les balises présentes dans chaque URL consultée, y compris les modules et éventuels titres redondants. Il ne couvre ni l’ensemble des pages de chaque concurrent, ni les positions Google. Chaque URL testée avait une balise title.

| Page consultée | H1 | H2 | H3 |
|---|---:|---:|---:|
| [ProxiSoins – accueil](https://www.proxisoins.fr/) | 1 | 13 | 41 |
| [ProxiSoins – régions](https://www.proxisoins.fr/regions) | 1 | 1 | 0 |
| [Transmove – accueil](https://transmove-vsl.fr/) | 2 | 16 | 6 |
| [LYNEA – taxi VSL Toulouse](https://taxivsltoulouse.fr/services/taxi-vsl-toulouse/) | 1 | 1 | 3 |
| [ISM – accueil](https://ism-taxi-vsl-occitan.fr/) | 1 | 4 | 3 |
| [ISM – taxi VSL](https://ism-taxi-vsl-occitan.fr/taxi-vsl) | 1 | 0 | 3 |
| [Elegance Drive – taxi VSL Toulouse](https://www.elegancedrive.com/taxi-vsl-toulouse/) | 1 | 7 | 11 |
| [Harmonie Taxi – accueil, repère éditorial](https://harmonie-taxi.fr/) | 1 | 11 | 23 |

Le découpage en pages par usage reprend l’intérêt du parcours observé chez ProxiSoins et du maillage entre accueil et service chez ISM. Les audits de Claude sur Transmove et LYNEA ont aussi guidé l’emplacement de l’appel et les repères concrets pour préparer le trajet. Chaque guide répond à une démarche identifiable avec quatre sections et propose un lien vers la source officielle pertinente.

Les quinze pages ont été contrôlées dans Chromium à 390 et 1440 pixels. Les contrôles couvrent la navigation, l’absence de débordement horizontal, les numéros d’appel, les titres, les URL canoniques et les directives noindex. Les cinq aperçus Workers ont été actualisés. Chaque nouveau guide répond avec HTTP 401 en visite anonyme et HTTP 200 après authentification, avec l’en-tête X-Robots-Tag noindex. Les audits et fichiers internes restent hors des aperçus.

## Revue de design de Claude du 4 décembre 2026

La revue transmise par le propriétaire est archivée dans [reponse-claude-design.md](reponse-claude-design.md). Les cinq accueils ont été réorganisés autour des informations de réservation et d’un outil propre à leur destination. Les FAQ comptent cinq questions chacune. Les informations CPAM et longue distance se déplient à la demande. Les liens gare et aéroport restent regroupés en bas du contenu. Les guides existants restent accessibles depuis le menu.

- Oncopole présente une frise de séance et une vue de l’entrée de Luna Lyons, CC BY-SA 4.0, recadrée et convertie en WebP.
- Purpan présente un sélecteur exclusif à quatre bâtiments, une photo de la façade historique par Traumrune, CC BY-SA 3.0, puis la voie intérieure par Kuremu Sakura, CC BY-SA 4.0. La photo de façade sert de repère architectural. Elle ne représente pas l’entrée de Pierre-Paul Riquet. Le fichier candidat « Toulouse - CHU de Purpan » montrait un chantier et a été écarté.
- Rangueil propose les bascules d’hôpital et de reprise. La vue aérienne est conservée. La tour de Rangueil est remise en évidence par un recadrage depuis l’original d’Olybrius, CC BY-SA 4.0.
- La clinique de l’Union affiche son entrée au-dessus du titre et une checklist de sortie sans stockage. La fiche de la photo d’entrée d’Abdoucondorcet indique CC0. Le crédit a été corrigé.
- Carcassonne conserve la vue aérienne de la Cité et présente quatre vues d’établissements toulousains, une frise du trajet et deux questions sur les critères d’accord préalable.

Les licences ont été vérifiées sur les fiches Wikimedia Commons avant intégration. Les crédits et les recadrages sont indiqués en pied de page. Le contrôle a porté sur les licences des photographies. La validation des mentions légales et des droits liés aux bâtiments avant publication reste à traiter. Le bloc Google renvoie à la fiche propre à chaque site, sans chiffres ni avis reproduits.

Les cinq accueils ont été contrôlés dans Chromium à 390 × 844 et 1 366 × 900. Au format mobile testé, ils mesurent environ 4,4 à 4,7 hauteurs d’écran avec les volets repliés. Les tests couvrent les images, la barre d’appel, les cinq outils, le clavier et le balayage simulé dans la visionneuse. Le zoom natif reste disponible via le navigateur. Aucun iPhone physique n’a été utilisé. Les 25 pages HTML ont été contrôlées pour la directive noindex, les liens locaux, l’absence de formulaire et la cohérence des numéros d’appel.

Les modifications de cette revue concernent la branche refonte. Aucun déploiement des aperçus ou des domaines définitifs n’a été déclenché.

## Quatrième page de contenu et navigation

L’approche recommandée dans la revue de Claude a été conservée avec une seule nouvelle page répondant à un besoin propre à chaque site. Oncopole détaille les départs de Toulouse Nord. Purpan traite du trajet vers l’Hôpital des Enfants. Rangueil explique l’organisation de trajets de suivi ou de rééducation. La clinique de l’Union aide à distinguer la clinique du Marquisat. Carcassonne prépare un aller-retour dans la journée. Les nouvelles pages indiquent le numéro du site et renvoient à une source officielle pertinente.

Les quatre pages de contenu de chaque site partagent un menu avec repère de page active, affiché sur deux colonnes sur mobile. Les nouvelles URL ont chacune un titre, une description, une URL canonique et une entrée de sitemap propres. Les cinq pages 404 donnent des repères locaux et proposent les quatre destinations du menu. Les cinq sites conservent leurs liens contextuels gare et aéroport sur l’accueil. Les 404 restent exclues des sitemaps.

La navigation, les ressources et les liens ont été contrôlés à 390 et 1 366 pixels dans Chromium, y compris le retour depuis une adresse manquante servie en HTTP 404. Le contenu, les menus et le bouton d’appel fonctionnent sans extension. Aucun déploiement n’a été lancé et les directives noindex sont conservées.

## Correction des repères photo et contenus des guides

L’image « IUCT Oncopole 4 » montrant le centre de recherche a été remplacée par une photo du parvis de l’Institut universitaire du cancer. La photo de Paternel 1 a été recadrée et redressée. À Purpan, la façade historique a cédé la place à une vue des bâtiments de l’artère du campus, par Kuremu Sakura. La photo est créditée comme repère général du campus. Les deux fiches Commons ont été ouvertes avant intégration et les deux photos sont utilisées sous CC BY-SA 4.0. [IUCT-Oncopole](https://commons.wikimedia.org/wiki/File:Institut_universitaire_du_cancer_Toulouse_Oncopole.JPG) · [Purpan](https://commons.wikimedia.org/wiki/File:Art%C3%A8re_du_site_hospitalier_de_Purpan_2.jpg)

La galerie d’établissements toulousains du site Carcassonne–Toulouse a été remplacée par un bloc qui aide à préparer la dépose selon l’établissement. Le site conserve sa vue aérienne de la Cité. Les photos de la clinique de l’Union et de Rangueil restent sur les sites correspondants.

Les quinze guides ont été étoffés par destination. Les compléments traitent notamment des convocations, de l’admission et du retour, des points de prise en charge par secteur, du transport prescrit et de la préparation des trajets régionaux. Le contenu est réparti dans les guides pour garder les cinq accueils courts et les menus à quatre entrées. Aucun domaine définitif n’est déployé.

## Repères d’accès vérifiés

Les cinq accueils pointent désormais directement vers des repères sourcés dans leurs guides d’accès. À Purpan, le premier écran propose le choix du bâtiment et le lien du CHU. Les photos du campus sont dans une galerie distincte. Aucune photo d’entrée de Pierre-Paul Riquet n’a été retenue. La place du Docteur Baylac et le hall D pour l’ambulatoire sont documentés par le CHU. [Fiche de l’hôpital](https://www.chu-toulouse.fr/hopital-pierre-paul-riquet) · [Livret ambulatoire](https://www.chu-toulouse.fr/IMG/pdf/403325_livret_ambulatoire_ppr_web.pdf)

Les autres guides précisent le dépose-minute de l’IUCT, les adresses distinctes de Rangueil et Larrey, le plan de la clinique à Saint-Jean et le repère du centre hospitalier de Carcassonne pour les trajets qui y commencent. Les photos répétées entre le premier écran et la galerie de l’Oncopole ou de la clinique de l’Union ont été retirées. [IUCT](https://www.iuct-oncopole.fr/stationnement) · [Rangueil](https://www.chu-toulouse.fr/-hopital-rangueil-) · [Larrey](https://www.chu-toulouse.fr/hopital-larrey) · [Clinique de l’Union](https://clinique-union-toulouse.ramsaysante.fr/plan-dacces-66) · [Carcassonne](https://www.ch-carcassonne.fr/venir-lhopital)

## Modules mobiles inspirés des captures du propriétaire

Les cinq accueils présentent désormais un bloc de repères locaux distinct, les secteurs de départ en pastilles, un lien vers la fiche Google propre au site et une carte du lieu de rendez-vous chargée uniquement à la demande. Les cartes servent à localiser les établissements. Les fiches Google servent à consulter les avis de chaque service. La barre d’accueil conserve l’appel direct et propose un raccourci vers les informations à préparer. Aucun formulaire de réservation ni chiffre d’avis repris des captures.

Le fichier original du visuel présenté par le propriétaire sur Harmonie Taxi a été récupéré et converti en WebP pour l’accueil de Rangueil seulement. Les vues documentaires de Rangueil restent dans sa galerie. Les photos des autres sites représentent leur propre destination, avec les crédits existants. La photo de campus à Purpan reste distincte des indications de dépose par bâtiment.

Les vingt pages, les cinq menus, les boutons d’appel, les pages 404 et l’amorçage des cartes sur interaction ont été contrôlés dans Chromium. Les cartes sont ajoutées au document après clic et leur lien externe reste disponible. L’aperçu privé a été actualisé avec le noindex. Aucun domaine définitif n’a été déployé.

### Comparaison éditoriale et contenu local

L’analyse des pages publiques a identifié trois repères utiles sur Harmonie Taxi, le parcours de réservation, les sections par établissement et le bloc de portée géographique. ProxiSoins structure la préparation par étapes. Transmove met l’appel et les horaires au premier plan. La page LYNEA cible un service, ISM utilise une navigation directe vers son offre et Elegance Drive regroupe les établissements dans une section régionale. Les cinq sites reprennent la clarté de ces parcours avec un numéro par site, des guides par destination et des liens contextuels, sans reprendre les textes d’origine. Ce relevé porte sur les pages consultées et ne mesure aucune position dans Google. [Harmonie Taxi](https://harmonie-taxi.fr/) · [ProxiSoins](https://www.proxisoins.fr/) · [Transmove](https://transmove-vsl.fr/) · [LYNEA](https://taxivsltoulouse.fr/services/taxi-vsl-toulouse/) · [ISM](https://ism-taxi-vsl-occitan.fr/taxi-vsl) · [Elegance Drive](https://www.elegancedrive.com/taxi-vsl-toulouse/)

Les vingt pages ont chacune reçu un complément thématique et un lien pertinent. Oncopole couvre les séances régulières et Toulouse Nord. Purpan distingue les bâtiments et les parcours pédiatriques. Rangueil précise les deux hôpitaux et le suivi depuis Toulouse Est. La clinique de l’Union précise l’arrivée et la sortie selon le lieu de convocation. Carcassonne traite des retours dans l’Aude et des séries de trajets vers Toulouse. Le maillage, les titres et les canoniques restent propres à chaque destination. Le noindex demeure actif. Les liens vers les cinq fiches existantes ont été contrôlés par correspondance avec le CID déclaré. Les fiches n’ont pas été modifiées et les avis sont lus sur Google.

## Présentation éditoriale et cartes des fiches Google

Le nouveau relevé compare les pages publiques de LYNEA, Transmove, Taxi Conventionné Occitanie, Abel Taxi et Taxi Hichem. Il a servi à préciser les usages recherchés par établissement, les démarches avant les soins et les zones de départ. Les informations de prise en charge ont été rapprochées des explications de l’Assurance Maladie. [LYNEA](https://taxivsltoulouse.fr/services/taxi-vsl-toulouse/) · [Transmove](https://transmove-vsl.fr/vsl-toulouse/) · [Taxi Conventionné Occitanie](https://taxi-conventionne-occitanie.fr/) · [Abel Taxi](https://abel-taxi-conventionne-toulouse.fr/) · [Taxi Hichem](https://www.taxivsl-toulouse.fr/vsl) · [Assurance Maladie](https://www.ameli.fr/assure/remboursements/rembourse/frais-transport)

Les cinq accueils utilisent un titre d’activité et de destination, un bloc de préparation à fond neutre et un développement sur les parcours locaux et régionaux. Les frises d’Oncopole et Carcassonne, les réponses de reprise à Rangueil et la checklist de l’Union ont été remplacées par des éléments de lecture directe. Le sélecteur de bâtiments de Purpan est conservé pour choisir le bon accès. Les guides de transport ont été enrichis sur les documents, les séries de soins, les sorties et les conditions de prise en charge. Des liens contextuels relient les quinze guides à leurs sujets associés.

Chaque carte est visible dans l’accueil sans clic préalable, avec chargement lors de l’approche du bloc. Chaque URL intégrée utilise le CID de la fiche existante du site. Les cinq redirections vers les cartes intégrées ont été vérifiées auprès de Google Maps. Le guide de dépose à l’établissement reste un lien distinct sous la carte. Les titres, les sitemaps et le noindex sont conservés. Les fiches Google et les domaines définitifs ne sont pas modifiés.

## Refonte graphique par Claude — 4 décembre 2026

Nouveau système de design commun aux cinq sites, appliqué aux 30 pages (accueils, guides, mentions légales, 404). Les contenus, numéros, liens, données structurées et directives noindex sont inchangés.

- Feuille de style réécrite : polices système uniquement, palette propre à chaque site (sapin et or pour l’Oncopole, bleu signalétique pour Purpan, marine et turquoise pour Rangueil, prune et rose pour l’Union, terre cuite pour Carcassonne), titres en serif pour l’Oncopole et l’Union.
- En-tête fixe avec le numéro du site sur ordinateur ; barre d’appel flottante sur mobile ; navigation entre les pages en pastilles.
- Accueils réordonnés : premier écran, repère propre au site en étapes numérotées, photos, « Ce qu’on vous demandera au téléphone » en bloc contrasté, organisation du trajet, FAQ, prise en charge, fiche Google, trajets non médicaux.
- Apparitions douces au défilement, coupées par `prefers-reduced-motion` ; aucune animation au survol seul.
- Mentions légales alignées sur les autres pages (en-tête, appel, pied de page). Les champs « [À CONFIRMER] » restent à compléter par le propriétaire.

Contrôles : rendus Chromium à 390 × 844 et 1 366 × 900, sans débordement horizontal ni erreur JavaScript ; sélecteur de Purpan, bascule de Rangueil, outil d’accord préalable de Carcassonne et visionneuse testés ; un seul H1 par page, liens locaux valides, aucun « VSL », aucun formulaire, aucune police web. Aucun déploiement des aperçus ni des domaines.

Point à valider : la photo d’accueil de Rangueil montre une plaque d’immatriculation lisible.

## Contenus ajoutés par Claude — 4 décembre 2026

Inspirés de la structure de harmonie-taxi.fr (services, déroulé en étapes) et des pistes du benchmark du 3 décembre, sans reprise de texte. Chaque accueil gagne :

- « Vos trajets vers… » : quatre types de trajets propres au lieu, chacun relié au guide correspondant ;
- « Comment se passe votre transport » : quatre étapes adaptées au site (appel, prise en charge, dépose, retour et documents), avec le rappel « réservation uniquement par téléphone, pas de documents médicaux par message » ;
- un lien « Laisser un avis » vers la fiche Google du site, sans note ni avis recopiés.

Aucune promesse non vérifiée (horaires, véhicule, délais, remboursement) n’a été ajoutée.

## Référencement — 4 décembre 2026

- Titres (54 à 59 caractères) et descriptions (140 à 143 caractères) recentrés sur « taxi conventionné + établissement + ville » et le numéro du site ; Open Graph aligné, `og:site_name` ajouté.
- Données structurées de chaque accueil en un seul graphe : `LocalBusiness` reprenant le nom, l’adresse, le téléphone, la carte (`hasMap`, `sameAs`) et les zones desservies de la fiche Google du site ; `TaxiService` ; `WebPage` ; `FAQPage` reprenant exactement les questions visibles. Pas d’`aggregateRating`. `BreadcrumbList` sur chaque guide.
- Deux questions CPAM ajoutées à chaque FAQ (remboursement, documents), soit sept questions par site.
- Section « Liens utiles » : pages officielles de l’établissement et de l’Assurance Maladie.
- Pied de page de toutes les pages : adresse, téléphone et lien vers la fiche Google, identiques à la fiche.
- Sitemaps avec `lastmod`. Noindex conservé.

À faire à la mise en ligne : renseigner sur chaque fiche Google l’URL du domaine définitif et retirer « VSL » du nom des fiches, qui doit correspondre au nom réel du service.

## Actualités et page « Devenir taxi » — 4 décembre 2026

- `/actualites/` sur les cinq sites, avec un premier article daté propre à chaque site ; lien « Actualités » ajouté au menu et au pied de page de toutes les pages. Mode d’emploi : `commun/MODELE-ACTUALITE.md`.
- `/devenir-taxi/` sur Purpan, Rangueil et la clinique de l’Union (choix du propriétaire, page identique sur les trois) : métier, conditions, examen T3P et carte professionnelle, formation chez Altius Formations, modes d’exercice, licence (liste d’attente, achat, location-gérance) et conventionnement Assurance Maladie, d’après service-public.fr (F1347, vérifié le 13 juillet 2026), le site d’Altius Formations et la démarche de conventionnement 2025-2029.
- Sitemaps, données structurées (`BlogPosting`, `CollectionPage`, `Article`, `BreadcrumbList`) et noindex à jour.

## Mots-clés locaux — 4 décembre 2026

Inspiré de la page d'Elegance Drive (quartiers, codes postaux, établissements nommés) et de l'analyse d'ISM (aucun lieu précis : à ne pas reproduire).

- Titres de sections reformulés sur les recherches réelles : « Taxi pour la radiothérapie », « Taxi pour une chirurgie ambulatoire à Purpan », « Taxi conventionné Rangueil depuis votre quartier », etc.
- Nouveau bloc local sur chaque accueil : phrase d'introduction avec les mots-clés principaux, adresse officielle de l'établissement (déjà sourcée dans les guides), quartiers de Toulouse par code postal et communes desservies, d'après les zones déclarées sur la fiche Google.
- Une question par site sur la différence entre taxi conventionné et VSL : le mot n'apparaît que dans cette explication, jamais pour désigner le service.
- FAQ visibles et `FAQPage` synchronisées (8 questions par site).

## Pages par commune — 4 décembre 2026

Dix-huit pages « Taxi conventionné [commune] → [établissement] », choisies dans les zones déclarées sur la fiche Google de chaque site :

- Oncopole : Montauban, Saint-Gaudens, Tarbes, Albi.
- Purpan : Borderouge et Croix-Daurade, L’Union, Toulouse Est (31500).
- Rangueil : Balma, Launaguet et Aucamville, Castres, Montauban.
- Clinique de l’Union : L’Union et Saint-Jean, Montrabé, Balma, Castelmaurou et Rouffiac.
- Carcassonne : vers l’Oncopole, vers Purpan, vers Rangueil et Larrey.

Chaque page traite le trajet (axe routier, distance approximative), la prise en charge au départ, l’arrivée dans l’établissement, la règle CPAM qui s’applique selon la distance (proximité, seuil des 50 km pour les séries, seuil des 150 km pour Tarbes) et deux questions propres. Les passages réglementaires sont rédigés en plusieurs variantes ; la similarité maximale mesurée entre deux pages est de 59 %, menu exclu. Données structurées : `TaxiService` avec la zone desservie, `FAQPage`, `BreadcrumbList`. Un bloc « Votre trajet depuis votre commune » relie ces pages depuis chaque accueil. Distances indicatives à vérifier par l’exploitant.

## Secteurs prioritaires du propriétaire — 4 décembre 2026

Consigne du propriétaire : viser les secteurs situés à l’opposé de chaque établissement, pour des courses plus longues.

- Rangueil (sud-est) : 31200 et 31500 en priorité.
- Purpan (ouest) : 31400 et 31500, puis 31200.
- Oncopole (sud-ouest) : tout Toulouse, surtout le nord (31200 et communes du nord).
- Clinique de l’Union : tout Toulouse.
- Carcassonne : toute l’Aude vers tous les hôpitaux toulousains.

Dix-sept pages par secteur ajoutées (35 au total), blocs « quartiers » des accueils réordonnés et zones des données structurées alignées. Similarité maximale entre deux pages locales : 62 %, menu exclu. À reporter dans les zones desservies des fiches Google par le propriétaire.

## Longue distance (1 h à 2 h de Toulouse) — 4 décembre 2026

Demande du propriétaire : mettre en avant les longs trajets vers les grands établissements.

- Section « Longue distance » placée juste sous le premier bloc des accueils Oncopole, Purpan et Rangueil : schéma indicatif des autoroutes (A20, A62, N124, A64, A66, A61, A68, N126) avec cercles « ≈ 1 h » et « ≈ 2 h », villes classées par temps de trajet, rappel des règles (accord préalable au-delà de 150 km ou pour une série au-delà de 50 km, prise en charge à 100 % des transports liés à une ALD selon la prescription) et bouton d’appel.
- Pages par ville : Montauban, Pamiers, Albi, Castres, Auch, Foix, Saint-Gaudens, Agen, Cahors, Tarbes, Rodez, Lourdes, Pau pour l’Oncopole et Purpan ; huit villes pour Rangueil. 28 pages créées, chacune avec une description propre de l’itinéraire, une section sur les soins dans l’établissement, la règle CPAM selon la distance et deux questions.
- Distances et durées indicatives, à vérifier par l’exploitant. Similarité médiane entre pages longue distance : 62 %, maximum 86 %.

## Reprise après les derniers travaux de Claude

La mise à jour de la branche refonte jusqu’à ffa1037 a intégré les quinze commits de Claude, dont la refonte graphique, les mentions légales, les actualités, les contenus par secteur, les pages longue distance et le comparatif de référencement. Les cinq sites totalisent 106 fichiers HTML, y compris les pages 404 et les mentions légales. Les nouvelles pages de trajet ont été conservées. Claude signale des textes encore proches sur certaines pages régionales et des distances indicatives qui restent à confirmer par l’exploitant avant publication. [Comparatif SEO de Claude](2026-12-04-comparatif-seo.md)

Les cinq logos ronds ont été redessinés et agrandis. Les palettes de chaque site ont été reprises dans les galeries et les sections de services. Quatre photos ont été ajoutées après contrôle direct de leurs fiches Commons. La galerie de Rangueil conserve ses vues existantes. Les cinq galeries défilent au toucher ou avec des flèches et gardent la visionneuse. Les crédits et les recadrages sont indiqués en pied de page. [IUCT](https://commons.wikimedia.org/wiki/File:IUCT_Oncopole_2.jpg) · [Purpan](https://commons.wikimedia.org/wiki/File:Art%C3%A8re_du_site_hospitalier_de_Purpan_4.jpg) · [Saint-Jean](https://commons.wikimedia.org/wiki/File:Clinique_de_l%27Union%2C_boulevard_de_Ratalens_%28Saint-Jean%29.jpg) · [Carcassonne](https://commons.wikimedia.org/wiki/File:Carcassonne_JPG01.jpg)

Le dernier des quatre guides principaux de chaque site contient un passage sur les trajets médicaux depuis Toulouse 31200 et 31500, avec un seul lien contextuel vers le site Harmonie Taxi. Les liens gare et aéroport restent dans les accueils. Les cinq questions de FAQ sur le choix du transport prescrit ont été reformulées pour respecter le vocabulaire du service, avec mise à jour des données structurées correspondantes.

Les liens internes, l’absence de formulaire de réservation et le noindex ont été contrôlés sur les 106 fichiers HTML. Aucun domaine définitif n’a été déployé et les fiches Google n’ont pas été modifiées.

## Finitions, photos et liens vers les sites de l’entreprise — 4 décembre 2026

Travail de Claude après la reprise de ChatGPT (1239a88), dont les logos, galeries et le lien Harmonie Taxi des guides sont conservés ; son CSS est intégré au système de design commun.

- **Inspiré de ProxiSoins** (accueil analysé le 4 décembre) : mot-clé surligné dans le H1, bandeau de trois chiffres vérifiables avec animation de comptage, défilement des villes et secteurs desservis, étapes numérotées 01–04, bande d’appel finale, pied de page en colonnes listant toutes les pages de départ. Aucune dépendance ajoutée ; animations coupées par `prefers-reduced-motion`, survols réservés aux pointeurs fins.
- **Photos** : douze fichiers renommés avec le mot-clé « taxi-conventionne-… », textes alternatifs descriptifs, métadonnées EXIF et XMP (titre, description, auteur, licence, mots-clés, ville), `ImageObject` avec licence et crédit dans les données structurées, extension image des sitemaps. Plaque d’immatriculation floutée sur la photo de Rangueil.
- **Encart discret** « Si nous ne pouvons pas vous transporter » sur chaque accueil : Harmonie Taxi pour le médical (ancre propre à chaque site), taxi-toulouse.fr et taxi-toulouse31.fr pour la gare et l’aéroport. Les trois sites sont déclarés dans les mentions légales (« Autres services de l’entreprise »).
- Données structurées des pages par secteur et longue distance restaurées (`TaxiService`, `FAQPage`).

Contrôles : 106 pages, un H1 chacune, noindex, aucun formulaire, aucun lien interne cassé, JSON-LD valide, aucune erreur JavaScript.

## Pages par type de soins, Pasteur, Larrey et « Qui sommes-nous » — 4 décembre 2026

Choix du propriétaire : clinique Pasteur et hôpital Larrey oui, autres cliniques non ; pages neurologie, séries, chimiothérapie, radiothérapie, TEP, ambulatoire ; pas de dialyse.

- Oncopole : radiothérapie, chimiothérapie, TEP scan, transports en série.
- Purpan : neurologie à Pierre-Paul Riquet (hall B, 3e étage), chirurgie ambulatoire (hall D), clinique Pasteur (45 avenue de Lombez, Atrium, Ilot), TEP scan (Pierre-Paul Riquet et Pasteur).
- Rangueil : hôpital Larrey (24 chemin de Pouvourville, pneumologie).
- Clinique de l’Union : chirurgie ambulatoire, chimiothérapie.
- Carcassonne : radiothérapie et chimiothérapie depuis l’Aude.
- Section « Selon vos soins » sur chaque accueil ; sources officielles en bas de chaque page (IUCT, CHU, Santé.fr, ameli).
- « Qui sommes-nous » sur les cinq sites, limitée aux faits vérifiés ; à enrichir avec la photo, l’ancienneté et le véhicule fournis par le propriétaire.

## Photos du propriétaire et « Qui sommes-nous » complété — 4 décembre 2026

- Huit photos réelles du véhicule ajoutées (Oncopole, Pierre-Paul Riquet entrée et hall B, clinique de l’Union, parking hospitalier, intérieur) : plaque floutée, noms de fichiers avec mots-clés, métadonnées EXIF/XMP, `ImageObject`, sitemaps images.
- Photos d’accueil remplacées par le véhicule sur l’Oncopole, Purpan, la clinique de l’Union et Rangueil.
- **Retirée** : l’image de Rangueil générée par IA (fausse signalétique). Non utilisées : la seconde image IA (« Taxi VSL Clinique de l’Union »), le visuel « Agréé par la CPAM » (formulation inexacte), les photos montrant d’autres taxis ou une ambulance d’une autre entreprise, la vidéo de l’aéroport (hors transport médical, utile pour taxi-toulouse.fr).
- « Qui sommes-nous » : plus de dix ans auprès des patients, d’abord comme ambulancier ; Lexus NX 350h hybride, climatisée, sièges cuir, jusqu’à quatre passagers ; sans nom du chauffeur, à la demande du propriétaire.

## Photos de secteur et vérification des trajets

Les 63 pages demandées ont reçu chacune une figure après l’en-tête du guide. Les 33 photographies distinctes viennent de Wikimedia Commons. Une même vue peut illustrer plusieurs trajets au départ du même secteur. Les images ont été vérifiées sur leur fiche, contrôlées visuellement et converties en WebP qualité 80 à 1 200 px de large au maximum. Chaque fichier contient les métadonnées EXIF et XMP. Les crédits sont aussi accessibles sur l’accueil du site et chaque image est déclarée après la date de modification de la page dans le sitemap.

### Inventaire par page

| Fichier WebP | Page | Auteur | Licence | Fiche Commons |
|---|---|---|---|---|
| `taxi-conventionne-bram-vue-aerienne.webp` | [carcassonne/depuis-bram/](../carcassonne/depuis-bram/index.html) | APB11 | CC BY-SA 4.0 | [Source](https://commons.wikimedia.org/wiki/File:Bram_drone_3.jpg) |
| `taxi-conventionne-castelnaudary-grand-bassin.webp` | [carcassonne/depuis-castelnaudary/](../carcassonne/depuis-castelnaudary/index.html) | Profburp | CC BY-SA 3.0 | [Source](https://commons.wikimedia.org/wiki/File:Castelnaudary_bassin_canal.jpg) |
| `taxi-conventionne-limoux-aude.webp` | [carcassonne/depuis-limoux/](../carcassonne/depuis-limoux/index.html) | Krzysztof Golik | CC BY-SA 4.0 | [Source](https://commons.wikimedia.org/wiki/File:Aude_river_in_Limoux_%281%29.jpg) |
| `taxi-conventionne-narbonne-panorama.webp` | [carcassonne/depuis-narbonne/](../carcassonne/depuis-narbonne/index.html) | Benh LIEU SONG | CC BY-SA 3.0 | [Source](https://commons.wikimedia.org/wiki/File:Narbonne_panorama.jpg) |
| `taxi-conventionne-carcassonne-pont-vieux.webp` | [carcassonne/vers-oncopole/](../carcassonne/vers-oncopole/index.html) | Jean-Pol GRANDMONT | CC BY-SA 3.0 | [Source](https://commons.wikimedia.org/wiki/File:Carcassonne_JPG01.jpg) |
| `taxi-conventionne-carcassonne-pont-vieux.webp` | [carcassonne/vers-purpan/](../carcassonne/vers-purpan/index.html) | Jean-Pol GRANDMONT | CC BY-SA 3.0 | [Source](https://commons.wikimedia.org/wiki/File:Carcassonne_JPG01.jpg) |
| `taxi-conventionne-carcassonne-pont-vieux.webp` | [carcassonne/vers-rangueil/](../carcassonne/vers-rangueil/index.html) | Jean-Pol GRANDMONT | CC BY-SA 3.0 | [Source](https://commons.wikimedia.org/wiki/File:Carcassonne_JPG01.jpg) |
| `taxi-conventionne-agen-theatre-ducourneau.webp` | [oncopole/depuis-agen/](../oncopole/depuis-agen/index.html) | Benjamin Smith | CC BY-SA 4.0 | [Source](https://commons.wikimedia.org/wiki/File:Agen_-_Th%C3%A9%C3%A2tre_Ducourneau_-_1.jpg) |
| `taxi-conventionne-albi-cathedrale.webp` | [oncopole/depuis-albi/](../oncopole/depuis-albi/index.html) | Jean-Christophe BENOIST | CC BY 3.0 | [Source](https://commons.wikimedia.org/wiki/File:Albi_-_Cath%C3%A9drale_Sainte-C%C3%A9cile_-_Vue_g%C3%A9n%C3%A9rale.jpg) |
| `taxi-conventionne-auch-cathedrale-sainte-marie.webp` | [oncopole/depuis-auch/](../oncopole/depuis-auch/index.html) | en:User:Hardouin | CC BY-SA 3.0 | [Source](https://commons.wikimedia.org/wiki/File:Auch1.jpg) |
| `taxi-conventionne-cahors-pont-valentre.webp` | [oncopole/depuis-cahors/](../oncopole/depuis-cahors/index.html) | Accrochoc | CC BY-SA 3.0 | [Source](https://commons.wikimedia.org/wiki/File:Cahors_pont_Valentre_vgen.jpg) |
| `taxi-conventionne-castres-agout.webp` | [oncopole/depuis-castres/](../oncopole/depuis-castres/index.html) | Didier Descouens | CC BY-SA 4.0 | [Source](https://commons.wikimedia.org/wiki/File:%28Castres%29_Maisons_sur_l%27Ago%C3%BBt_vues_du_pont_Neuf_vers_le_pont_Henri_Sizaire.jpg) |
| `taxi-conventionne-foix-chateau.webp` | [oncopole/depuis-foix/](../oncopole/depuis-foix/index.html) | BastienM | CC BY-SA 3.0 | [Source](https://commons.wikimedia.org/wiki/File:Foix_-_Ch%C3%A2teau_et_ville.jpg) |
| `taxi-conventionne-lourdes-vue-depuis-chateau.webp` | [oncopole/depuis-lourdes/](../oncopole/depuis-lourdes/index.html) | Père Igor | CC BY-SA 3.0 | [Source](https://commons.wikimedia.org/wiki/File:Lourdes_basilique_vue_depuis_ch%C3%A2teau_%283%29.JPG) |
| `taxi-conventionne-montauban-place-nationale.webp` | [oncopole/depuis-montauban/](../oncopole/depuis-montauban/index.html) | Didier Descouens | CC BY-SA 4.0 | [Source](https://commons.wikimedia.org/wiki/File:Montauban_-_La_Place_Nationale.jpg) |
| `taxi-conventionne-pamiers-coteaux.webp` | [oncopole/depuis-pamiers/](../oncopole/depuis-pamiers/index.html) | Bernard Brunet | CC BY-SA 4.0 | [Source](https://commons.wikimedia.org/wiki/File:Ligne_d%27horizon_sur_les_coteaux_de_Pamiers.jpg) |
| `taxi-conventionne-pau-chateau.webp` | [oncopole/depuis-pau/](../oncopole/depuis-pau/index.html) | Flo641 | CC BY-SA 4.0 | [Source](https://commons.wikimedia.org/wiki/File:Vue_Chateau_de_Pau.JPG) |
| `taxi-conventionne-rodez-panorama.webp` | [oncopole/depuis-rodez/](../oncopole/depuis-rodez/index.html) | kallerna | CC BY-SA 4.0 | [Source](https://commons.wikimedia.org/wiki/File:Rodez_view.jpg) |
| `taxi-conventionne-saint-gaudens-collegiale.webp` | [oncopole/depuis-saint-gaudens/](../oncopole/depuis-saint-gaudens/index.html) | Didier Descouens | CC BY-SA 4.0 | [Source](https://commons.wikimedia.org/wiki/File:Coll%C3%A9giale_Saint-Pierre_et_Saint-Gaudens.jpg) |
| `taxi-conventionne-tarbes-vue-aerienne.webp` | [oncopole/depuis-tarbes/](../oncopole/depuis-tarbes/index.html) | Marek Ślusarczyk (Tupungato) Photo portfolio | CC BY 3.0 | [Source](https://commons.wikimedia.org/wiki/File:001_Tarbes%2C_France_-_French_town_aerial_view_-_Creative_Commons_Attribution.jpg) |
| `taxi-conventionne-agen-theatre-ducourneau.webp` | [purpan/depuis-agen/](../purpan/depuis-agen/index.html) | Benjamin Smith | CC BY-SA 4.0 | [Source](https://commons.wikimedia.org/wiki/File:Agen_-_Th%C3%A9%C3%A2tre_Ducourneau_-_1.jpg) |
| `taxi-conventionne-albi-cathedrale.webp` | [purpan/depuis-albi/](../purpan/depuis-albi/index.html) | Jean-Christophe BENOIST | CC BY 3.0 | [Source](https://commons.wikimedia.org/wiki/File:Albi_-_Cath%C3%A9drale_Sainte-C%C3%A9cile_-_Vue_g%C3%A9n%C3%A9rale.jpg) |
| `taxi-conventionne-auch-cathedrale-sainte-marie.webp` | [purpan/depuis-auch/](../purpan/depuis-auch/index.html) | en:User:Hardouin | CC BY-SA 3.0 | [Source](https://commons.wikimedia.org/wiki/File:Auch1.jpg) |
| `taxi-conventionne-cahors-pont-valentre.webp` | [purpan/depuis-cahors/](../purpan/depuis-cahors/index.html) | Accrochoc | CC BY-SA 3.0 | [Source](https://commons.wikimedia.org/wiki/File:Cahors_pont_Valentre_vgen.jpg) |
| `taxi-conventionne-castres-agout.webp` | [purpan/depuis-castres/](../purpan/depuis-castres/index.html) | Didier Descouens | CC BY-SA 4.0 | [Source](https://commons.wikimedia.org/wiki/File:%28Castres%29_Maisons_sur_l%27Ago%C3%BBt_vues_du_pont_Neuf_vers_le_pont_Henri_Sizaire.jpg) |
| `taxi-conventionne-foix-chateau.webp` | [purpan/depuis-foix/](../purpan/depuis-foix/index.html) | BastienM | CC BY-SA 3.0 | [Source](https://commons.wikimedia.org/wiki/File:Foix_-_Ch%C3%A2teau_et_ville.jpg) |
| `taxi-conventionne-lourdes-vue-depuis-chateau.webp` | [purpan/depuis-lourdes/](../purpan/depuis-lourdes/index.html) | Père Igor | CC BY-SA 3.0 | [Source](https://commons.wikimedia.org/wiki/File:Lourdes_basilique_vue_depuis_ch%C3%A2teau_%283%29.JPG) |
| `taxi-conventionne-montauban-place-nationale.webp` | [purpan/depuis-montauban/](../purpan/depuis-montauban/index.html) | Didier Descouens | CC BY-SA 4.0 | [Source](https://commons.wikimedia.org/wiki/File:Montauban_-_La_Place_Nationale.jpg) |
| `taxi-conventionne-pamiers-coteaux.webp` | [purpan/depuis-pamiers/](../purpan/depuis-pamiers/index.html) | Bernard Brunet | CC BY-SA 4.0 | [Source](https://commons.wikimedia.org/wiki/File:Ligne_d%27horizon_sur_les_coteaux_de_Pamiers.jpg) |
| `taxi-conventionne-pau-chateau.webp` | [purpan/depuis-pau/](../purpan/depuis-pau/index.html) | Flo641 | CC BY-SA 4.0 | [Source](https://commons.wikimedia.org/wiki/File:Vue_Chateau_de_Pau.JPG) |
| `taxi-conventionne-rodez-panorama.webp` | [purpan/depuis-rodez/](../purpan/depuis-rodez/index.html) | kallerna | CC BY-SA 4.0 | [Source](https://commons.wikimedia.org/wiki/File:Rodez_view.jpg) |
| `taxi-conventionne-saint-gaudens-collegiale.webp` | [purpan/depuis-saint-gaudens/](../purpan/depuis-saint-gaudens/index.html) | Didier Descouens | CC BY-SA 4.0 | [Source](https://commons.wikimedia.org/wiki/File:Coll%C3%A9giale_Saint-Pierre_et_Saint-Gaudens.jpg) |
| `taxi-conventionne-tarbes-vue-aerienne.webp` | [purpan/depuis-tarbes/](../purpan/depuis-tarbes/index.html) | Marek Ślusarczyk (Tupungato) Photo portfolio | CC BY 3.0 | [Source](https://commons.wikimedia.org/wiki/File:001_Tarbes%2C_France_-_French_town_aerial_view_-_Creative_Commons_Attribution.jpg) |
| `taxi-conventionne-albi-cathedrale.webp` | [rangueil/depuis-albi/](../rangueil/depuis-albi/index.html) | Jean-Christophe BENOIST | CC BY 3.0 | [Source](https://commons.wikimedia.org/wiki/File:Albi_-_Cath%C3%A9drale_Sainte-C%C3%A9cile_-_Vue_g%C3%A9n%C3%A9rale.jpg) |
| `taxi-conventionne-auch-cathedrale-sainte-marie.webp` | [rangueil/depuis-auch/](../rangueil/depuis-auch/index.html) | en:User:Hardouin | CC BY-SA 3.0 | [Source](https://commons.wikimedia.org/wiki/File:Auch1.jpg) |
| `taxi-conventionne-castres-agout.webp` | [rangueil/depuis-castres/](../rangueil/depuis-castres/index.html) | Didier Descouens | CC BY-SA 4.0 | [Source](https://commons.wikimedia.org/wiki/File:%28Castres%29_Maisons_sur_l%27Ago%C3%BBt_vues_du_pont_Neuf_vers_le_pont_Henri_Sizaire.jpg) |
| `taxi-conventionne-foix-chateau.webp` | [rangueil/depuis-foix/](../rangueil/depuis-foix/index.html) | BastienM | CC BY-SA 3.0 | [Source](https://commons.wikimedia.org/wiki/File:Foix_-_Ch%C3%A2teau_et_ville.jpg) |
| `taxi-conventionne-montauban-place-nationale.webp` | [rangueil/depuis-montauban/](../rangueil/depuis-montauban/index.html) | Didier Descouens | CC BY-SA 4.0 | [Source](https://commons.wikimedia.org/wiki/File:Montauban_-_La_Place_Nationale.jpg) |
| `taxi-conventionne-pamiers-coteaux.webp` | [rangueil/depuis-pamiers/](../rangueil/depuis-pamiers/index.html) | Bernard Brunet | CC BY-SA 4.0 | [Source](https://commons.wikimedia.org/wiki/File:Ligne_d%27horizon_sur_les_coteaux_de_Pamiers.jpg) |
| `taxi-conventionne-saint-gaudens-collegiale.webp` | [rangueil/depuis-saint-gaudens/](../rangueil/depuis-saint-gaudens/index.html) | Didier Descouens | CC BY-SA 4.0 | [Source](https://commons.wikimedia.org/wiki/File:Coll%C3%A9giale_Saint-Pierre_et_Saint-Gaudens.jpg) |
| `taxi-conventionne-tarbes-vue-aerienne.webp` | [rangueil/depuis-tarbes/](../rangueil/depuis-tarbes/index.html) | Marek Ślusarczyk (Tupungato) Photo portfolio | CC BY 3.0 | [Source](https://commons.wikimedia.org/wiki/File:001_Tarbes%2C_France_-_French_town_aerial_view_-_Creative_Commons_Attribution.jpg) |
| `taxi-conventionne-balma-chateau-thegra.webp` | [clinique-union/depuis-balma/](../clinique-union/depuis-balma/index.html) | Frédéric Neupont | CC0 | [Source](https://commons.wikimedia.org/wiki/File:Balma_-_Ch%C3%A2teau_de_Th%C3%A9gra.jpg) |
| `taxi-conventionne-castelmaurou-mairie.webp` | [clinique-union/depuis-castelmaurou-rouffiac/](../clinique-union/depuis-castelmaurou-rouffiac/index.html) | Didier Descouens | CC BY-SA 4.0 | [Source](https://commons.wikimedia.org/wiki/File:%28Castelmaurou%29_-_Fa%C3%A7ade_de_la_mairie.jpg) |
| `taxi-conventionne-saint-jean-eglise.webp` | [clinique-union/depuis-l-union-saint-jean/](../clinique-union/depuis-l-union-saint-jean/index.html) | Didier Descouens | CC BY-SA 4.0 | [Source](https://commons.wikimedia.org/wiki/File:Saint-Jean_%28Haute-Garonne%29_-_Eglise.jpg) |
| `taxi-conventionne-toulouse-borderouge.webp` | [clinique-union/depuis-minimes-borderouge/](../clinique-union/depuis-minimes-borderouge/index.html) | Serein | CC BY-SA 3.0 | [Source](https://commons.wikimedia.org/wiki/File:ToulouseBorderouge.JPG) |
| `taxi-conventionne-toulouse-mirail-lac-reynerie.webp` | [clinique-union/depuis-mirail-bagatelle/](../clinique-union/depuis-mirail-bagatelle/index.html) | Abdoucondorcet | CC BY-SA 4.0 | [Source](https://commons.wikimedia.org/wiki/File:Parc_de_la_Reynerie%2C_vue_sur_le_lac_et_le_coeur_de_la_Reynerie_%28Toulouse%29.jpg) |
| `taxi-conventionne-montrabe-place-francois-mitterrand.webp` | [clinique-union/depuis-montrabe/](../clinique-union/depuis-montrabe/index.html) | Didier Descouens | CC BY-SA 4.0 | [Source](https://commons.wikimedia.org/wiki/File:Montrab%C3%A9_-_Place_Fran%C3%A7ois_Mitterrand.jpg) |
| `taxi-conventionne-toulouse-saint-cyprien-garonne.webp` | [clinique-union/depuis-saint-cyprien-purpan/](../clinique-union/depuis-saint-cyprien-purpan/index.html) | Hibou aigri | CC BY 4.0 | [Source](https://commons.wikimedia.org/wiki/File:Toulouse_rive_gauche_depuis_le_quai_de_la_Daurade_au_cr%C3%A9puscule.jpg) |
| `taxi-conventionne-toulouse-saint-michel-fontaine.webp` | [clinique-union/depuis-saint-michel-rangueil/](../clinique-union/depuis-saint-michel-rangueil/index.html) | Didier Descouens | CC BY-SA 4.0 | [Source](https://commons.wikimedia.org/wiki/File:Fontaine_Ari%C3%A8ge-Garonne.jpg) |
| `taxi-conventionne-toulouse-place-capitole.webp` | [clinique-union/depuis-toulouse-centre/](../clinique-union/depuis-toulouse-centre/index.html) | Velvet | CC BY-SA 3.0 | [Source](https://commons.wikimedia.org/wiki/File:Toulouse_capitole_R.jpg) |
| `taxi-conventionne-toulouse-croix-daurade.webp` | [oncopole/depuis-borderouge-croix-daurade/](../oncopole/depuis-borderouge-croix-daurade/index.html) | Didier Descouens | CC BY-SA 4.0 | [Source](https://commons.wikimedia.org/wiki/File:Eglise_Saint-Caprais_%28Toulouse%29.jpg) |
| `taxi-conventionne-launaguet-chateau.webp` | [oncopole/depuis-launaguet-aucamville/](../oncopole/depuis-launaguet-aucamville/index.html) | Didier Descouens | CC BY-SA 3.0 | [Source](https://commons.wikimedia.org/wiki/File:Ch%C3%A2teau_de_Launaguet_-_Fa%C3%A7ade_Sud-Est.jpg) |
| `taxi-conventionne-toulouse-minimes.webp` | [oncopole/depuis-minimes-barriere-de-paris/](../oncopole/depuis-minimes-barriere-de-paris/index.html) | Abxbay | CC BY-SA 3.0 | [Source](https://commons.wikimedia.org/wiki/File:Minimes_Toulouse.jpg) |
| `taxi-conventionne-toulouse-croix-daurade.webp` | [purpan/depuis-borderouge-croix-daurade/](../purpan/depuis-borderouge-croix-daurade/index.html) | Didier Descouens | CC BY-SA 4.0 | [Source](https://commons.wikimedia.org/wiki/File:Eglise_Saint-Caprais_%28Toulouse%29.jpg) |
| `taxi-conventionne-l-union-eglise.webp` | [purpan/depuis-l-union/](../purpan/depuis-l-union/index.html) | Didier Descouens | CC BY-SA 4.0 | [Source](https://commons.wikimedia.org/wiki/File:L%27Union_-_Eglise_ext%C3%A9rieur.jpg) |
| `taxi-conventionne-toulouse-rangueil-vue-depuis-les-coteaux.webp` | [purpan/depuis-rangueil-pouvourville/](../purpan/depuis-rangueil-pouvourville/index.html) | Maxime Lafage | CC BY-SA 3.0 | [Source](https://commons.wikimedia.org/wiki/File:CHU_Rangueil.JPG) |
| `taxi-conventionne-toulouse-saint-michel-fontaine.webp` | [purpan/depuis-saint-michel-saint-agne/](../purpan/depuis-saint-michel-saint-agne/index.html) | Didier Descouens | CC BY-SA 4.0 | [Source](https://commons.wikimedia.org/wiki/File:Fontaine_Ari%C3%A8ge-Garonne.jpg) |
| `taxi-conventionne-toulouse-jolimont-obelisque.webp` | [purpan/depuis-toulouse-est/](../purpan/depuis-toulouse-est/index.html) | Didier Descouens | CC BY-SA 4.0 | [Source](https://commons.wikimedia.org/wiki/File:Bataille_de_Toulouse_-_Ob%C3%A9lisque_vue_du_sud-est.jpg) |
| `taxi-conventionne-balma-chateau-thegra.webp` | [rangueil/depuis-balma/](../rangueil/depuis-balma/index.html) | Frédéric Neupont | CC0 | [Source](https://commons.wikimedia.org/wiki/File:Balma_-_Ch%C3%A2teau_de_Th%C3%A9gra.jpg) |
| `taxi-conventionne-toulouse-croix-daurade.webp` | [rangueil/depuis-borderouge-croix-daurade/](../rangueil/depuis-borderouge-croix-daurade/index.html) | Didier Descouens | CC BY-SA 4.0 | [Source](https://commons.wikimedia.org/wiki/File:Eglise_Saint-Caprais_%28Toulouse%29.jpg) |
| `taxi-conventionne-toulouse-jolimont-obelisque.webp` | [rangueil/depuis-jolimont-roseraie/](../rangueil/depuis-jolimont-roseraie/index.html) | Didier Descouens | CC BY-SA 4.0 | [Source](https://commons.wikimedia.org/wiki/File:Bataille_de_Toulouse_-_Ob%C3%A9lisque_vue_du_sud-est.jpg) |
| `taxi-conventionne-launaguet-chateau.webp` | [rangueil/depuis-launaguet-aucamville/](../rangueil/depuis-launaguet-aucamville/index.html) | Didier Descouens | CC BY-SA 3.0 | [Source](https://commons.wikimedia.org/wiki/File:Ch%C3%A2teau_de_Launaguet_-_Fa%C3%A7ade_Sud-Est.jpg) |
| `taxi-conventionne-toulouse-minimes.webp` | [rangueil/depuis-minimes-barriere-de-paris/](../rangueil/depuis-minimes-barriere-de-paris/index.html) | Abxbay | CC BY-SA 3.0 | [Source](https://commons.wikimedia.org/wiki/File:Minimes_Toulouse.jpg) |

### Distances et durées à confirmer

Les mesures de comparaison utilisent un itinéraire routier calculé par OSRM sur les données OpenStreetMap, du centre de la commune au secteur de l’hôpital. Elles sont arrondies, sans trafic en temps réel ni point de dépose individualisé. Plusieurs pages donnent un chiffre « jusqu’à l’agglomération ». Le comparer à la distance jusqu’à l’hôpital permet de repérer une ambiguïté pour le patient, sans établir que le chiffre est faux à la limite de l’agglomération. [Calculateur routier OSRM](https://routing.openstreetmap.de/routed-car/)

| Pages ou trajet | Indication sur les pages | Contrôle indicatif et remarque |
|---|---|---|
| Castres vers Oncopole, Purpan et Rangueil | Environ 75 km, environ 1 h sur les deux premières pages | 94 km et 74 min vers l’Oncopole, 90 km et 68 min vers Purpan, 88 km et 71 min vers Rangueil. Le chiffre de Rangueil semble bas même pour un trajet indicatif jusqu’au site. |
| Cahors vers Oncopole et Purpan | Environ 115 km et 1 h 15 jusqu’à l’agglomération | Jusqu’au site, 121 km et 92 min vers l’Oncopole, 117 km et 87 min vers Purpan. La durée annoncée peut sous-estimer le trajet complet de 12 à 17 min. |
| Agen vers Oncopole et Purpan | Environ 115 km et 1 h 15 jusqu’à l’agglomération | 123 km et 86 min vers l’Oncopole, 118 km et 80 min vers Purpan. Vérifier surtout la durée vers l’Oncopole. |
| Albi vers Oncopole, Purpan et Rangueil | 85 km vers Oncopole, 77 km jusqu’à l’agglomération sur Purpan et Rangueil | Environ 92 km vers Oncopole, 87 km vers Purpan et 85 km vers Rangueil. Ajouter la traversée de Toulouse dans l’estimation jusqu’au bâtiment. |
| Tarbes vers Oncopole, Purpan et Rangueil | Environ 150 km sur Oncopole, 155 km sur Purpan et Rangueil | Le contrôle donne 148 km vers l’Oncopole et 152 km vers Purpan ou Rangueil. Le trajet précis compte, car il peut se trouver d’un côté ou de l’autre du seuil de 150 km aller. |
| Narbonne vers les hôpitaux toulousains | Environ 150 km | 149 km vers Rangueil, 154 km vers l’Oncopole, 156 km vers Purpan. La nuance déjà présente sur la page est justifiée et mérite d’être conservée. |
| Castelnaudary vers Toulouse | Environ 60 km et « la commune de l’Aude la plus proche de Toulouse » | 58 à 64 km jusqu’aux trois sites consultés, cohérent avec l’arrondi. Le superlatif sur les communes de l’Aude est à vérifier. |
| Limoux vers Toulouse | Environ 100 km, en remontant vers Carcassonne puis par l’A61 | 92 à 98 km dans le contrôle. Le calcul de distance ne confirme pas que le passage par Carcassonne soit systématique. |

L’accord préalable de longue distance concerne un trajet de plus de 150 km à l’aller. L’estimation par ville ne suffit pas pour décider du dossier individuel. [Assurance Maladie](https://www.ameli.fr/assure/remboursements/rembourse/frais-transport)

### Adresses et repères hospitaliers

- L’adresse de Larrey au 24 chemin de Pouvourville et son rattachement au CHU en 2000, l’entrée principale de Rangueil avenue du Professeur Jean Poulhès, le hall B au troisième étage pour la neurologie à Pierre-Paul Riquet et le hall D décrit dans le livret ambulatoire concordent avec les publications du CHU. [Larrey](https://www.chu-toulouse.fr/hopital-larrey) · [Rangueil](https://www.chu-toulouse.fr/-hopital-rangueil-) · [Neurologie](https://www.chu-toulouse.fr/neurologie-inflammatoire-854) · [Ambulatoire Pierre-Paul Riquet](https://www.chu-toulouse.fr/IMG/pdf/403325_livret_ambulatoire_ppr_web.pdf)
- Les sources institutionnelles confirment l’accès de l’IUCT au 1 avenue Irène Joliot-Curie, l’accès à la clinique de l’Union boulevard de Ratalens et l’adresse du centre hospitalier de Carcassonne au 1060 chemin de la Madeleine. Les adresses des fiches de taxi affichées en pied de page constituent un autre référentiel. La source Ramsay consultée ne confirme pas le numéro 1 du boulevard, qui reste à distinguer du repère d’accès de la clinique. [IUCT](https://www.iuct-oncopole.fr/l-acces) · [Clinique de l’Union](https://clinique-union-toulouse.ramsaysante.fr/plan-dacces-66) · [Hôpital de Carcassonne](https://www.ch-carcassonne.fr/venir-lhopital)
- Le TEP est confirmé à Pierre-Paul Riquet et à la clinique Pasteur. À Pasteur, l’adresse du 45 avenue de Lombez et le pavillon Atrium pour la radiothérapie sont confirmés. Le rattachement de la médecine nucléaire au bâtiment Ilot doit être vérifié sur le plan ou auprès de la clinique avant de s’en servir comme repère de dépose. [TEP au CHU](https://chu-toulouse.fr/tep-scan) · [Médecine nucléaire à Pasteur](https://www.clinique-pasteur.com/specialites/service-de-medecine-nucleaire/) · [Radiothérapie à l’Atrium](https://www.clinique-pasteur.com/praticiens/janoray-guillaume/)
- **Pierre-Paul Riquet.** Les pages Neurologie et TEP scan de Purpan placent l’hôpital place du Docteur Baylac. La fiche publique du CHU indique **avenue du Pr Jean Dausset, 31300 Toulouse**, et y situe le dépose-minute. Le livret ambulatoire cite la place Baylac dans son plan et ses consignes pour un parcours précis. Le livret de neurologie cite également la place Baylac dans une adresse postale Cedex. Il faut distinguer ces usages de la dépose en voiture et séparer l’adresse de la fiche du taxi de l’accès du bâtiment. [Adresse et dépose-minute selon le CHU](https://www.chu-toulouse.fr/hopital-pierre-paul-riquet) · [Plan et consignes ambulatoires](https://www.chu-toulouse.fr/IMG/pdf/403325_livret_ambulatoire_ppr_web.pdf)
- Le journal de l’IUCT de novembre 2024 confirme le nombre de trois TEP et formule lui-même l’appréciation sur le niveau d’équipement. Cette appréciation reste datée et attribuable à l’Institut. Le guide de cancérologie de l’IUCT confirme aussi la chimiothérapie à la clinique de l’Union. [Journal IUCT](https://iuct-oncopole.fr/documents/2110567/0/Journal-Oncopole-novembre-2024-digital.pdf/3df3ca51-eff4-4ed9-b610-a96688eb8e5b) · [Établissements de cancérologie](https://www.iuct-oncopole.fr/documents/10181/71705/Haute-Garonne.pdf/30290d97-50d9-4d84-a36e-55825a4170e9)

Les remarques ci-dessus sont consignées pour vérification. Les textes, données structurées, titres, descriptions et feuilles de style ont été conservés. Les contrôles portent sur les 123 pages HTML et les cinq sitemaps. Ils ont confirmé un H1 par page, le noindex, la présence des ressources et le fonctionnement des chemins internes. Aucun déploiement n’a été lancé.

## 2026-12-04 — Contrôle des pages « Devenir taxi » et de la convention CPAM

Vérifié contre service-public.fr (F1347, F21907), ameli.fr (frais de transport) et la démarche nationale « Taxis - demande de conventionnement 2025-2029 ».

Corrigé sur `purpan/`, `rangueil/` et `clinique-union/devenir-taxi/` (source : `build/taxi_variants.py`) :
- Convention-cadre 2025-2029 : « en vigueur depuis le 9 août 2025 » remplacé par « publiée au JO du 8 août 2025 » + « nouvelle tarification depuis le 1er novembre 2025 » (forfait de prise en charge puis tarif kilométrique départemental).
- Nouveau conventionnement : ajout de la condition affichée par la démarche en ligne, au moins 3 ans d'exploitation effective et continue de la licence (au lieu de « renseignez-vous sur l'ancienneté »). Liste des pièces complétée (aptitude médicale, assurance professionnelle).
- Examen : épreuves écrites complétées (gestion et comptabilité, réglementation, infractions sexistes et sexuelles et discriminations, sécurité routière, français et anglais) ; épreuve pratique = parcours de 20 minutes.
- Licence : ADS depuis octobre 2014 valables 5 ans, renouvelables, exploitées personnellement, incessibles ; revente d'une ancienne licence après 15 ans (gratuite d'avant 2014) ou 5 ans (achetée) ; location-gérance réservée aux licences d'avant octobre 2014, contrat d'au moins 1 an, inscription au répertoire des métiers.
- Formation de mobilité : durée de 14 heures précisée.

Confirmé exact, inchangé : fourchette de prix 30 000–300 000 €, liste d'attente à renouveler chaque année, carte valable 5 ans et formation continue de 14 h, taux 55 % / 100 %, accord préalable (> 150 km aller, ou série d'au moins 4 trajets > 50 km en 2 mois, hors séries ALD), accord réputé acquis après 15 jours, transport partagé sauf contre-indication médicale, lien de la démarche de conventionnement.

Autres corrections : élisions « à les / à le / de les » → « aux / au / des » sur 6 pages locales (générateur `local_pages.py` corrigé aussi).

## 2026-12-04 — Bandeau « À préparer pour le trajet »

Ajout sur les 5 accueils (section « Prise en charge ») et les 5 pages « preparer-le-transport » d'un bandeau de 4 pictogrammes SVG dessinés pour le site : prescription de transport, carte Vitale ou attestation de droits, convocation, accord préalable (si requis). Script : `build/docs_strip.py` (idempotent), styles en fin de `site.css`.
Choix volontaire : ni logo Assurance Maladie, ni visuel de la carte Vitale, ni macaron officiel (marques déposées, et risque de laisser croire à un partenariat avec la CPAM). Seule option envisagée pour le macaron : une photo du macaron réel collé sur le véhicule, fournie par l'exploitant.

## 2026-12-04 — Audit avant publication : fiches Google, robots Google, technique

Fiches (lecture Windsor) comparées au site :
- Nouveau bloc « Nos services » sur les 5 accueils (`build/services_fiche.py`) reprenant les services déclarés sur chaque fiche, avec liens internes, et `hasOfferCatalog` dans le JSON-LD. Les services « VSL (véhicule sanitaire léger) » des fiches ne sont pas repris : un taxi conventionné n'est pas un VSL.
- Téléphones, adresses et lien Maps (cid) identiques entre fiches et site.
- Écarts à traiter côté fiches (non modifiées, en attente de l'accord de l'exploitant) : noms de fiche avec « VSL » / « Direction Toulouse Uniquement » (et « Carcassone » mal orthographié) ; services « VSL » ; site web des fiches = anciens domaines .fr, alors que le site est prévu sur les domaines .top ; horaires Carcassonne 9 h–17 h contre 24 h/24 ailleurs ; modifications en attente sur les fiches Purpan et Carcassonne.

Technique :
- 123 pages : canonical correct, toutes dans le sitemap, 0 lien interne cassé, JSON-LD valide, un H1, noindex, pas de formulaire ni « VSL ».
- Ajouté : ligne `Sitemap:` dans les 5 robots.txt, meta description des mentions légales, descriptions distinctes pour les 3 pages `vers-*` de Carcassonne, titre trop long raccourci.
- Mesures mobiles (CPU ×4, réseau lent simulé) : accueil 97 à 354 Ko, 3–4 requêtes, LCP ~0,55–0,66 s en local, CLS 0.

À faire le jour de la publication : retirer le noindex (balises + `_headers`), faire pointer les fiches vers les domaines .top (ou rediriger les anciens .fr en 301), déclarer les 5 sitemaps dans la Search Console.

## 2026-12-04 — FAQ « meilleur taxi », actualités de fin d'année, fiches

- FAQ visible « Quel est le meilleur taxi conventionné pour … ? » sur les 5 accueils (+ FAQPage) : critères concrets et une plaisanterie assumée sur des trophées qui n'existent pas. Volontairement : pas de texte caché, pas de faux prix présenté comme vrai, pas de nom de personnalité (`build/faq_meilleur.py`).
- 5 actualités de fin d'année, une par site (`build/fin_annee.py`, `build/news.py`).
- Mission ChatGPT hebdomadaire : `audits/2026-12-04-mission-chatgpt-actualites-hebdo.md`.
- Fiches Google : listes de services sans « VSL » prêtes (`services_sans_vsl.json` côté Claude), non envoyées : l'action d'écriture a été bloquée par le garde-fou de la session. Le nom des fiches ne peut pas être changé par Windsor : à faire dans le tableau de bord Google Business Profile.

## 2026-12-04 — Harmonie Taxi plus discret

Demande de l'exploitant : le nom « Harmonie Taxi » ne doit plus apparaître sur les sites, sauf dans les billets d'humour.
- Accueils : le lien vers harmonie-taxi.fr est gardé, avec un texte sans le nom (« un taxi conventionné à Toulouse », « notre service de transport médical à Toulouse »…).
- Guides : les 5 phrases avec lien vers Harmonie Taxi sont retirées (lien « pas tout le temps »).
- Restent : les billets d'humour (lauréat Harmonie Taxi + lien) et le domaine harmonie-taxi.fr dans les mentions légales.
- Ne pas relancer d'anciens scripts de Codex qui réinséreraient le lien Harmonie dans les guides.

## 2026-12-04 — Liens entre sites : profil propre

- Les 5 sites ne se lient pas entre eux (vérifié).
- Accueils : un lien vers harmonie-taxi.fr par site, phrase et texte de lien différents à chaque fois, sans mot-clé exact (« notre autre service à Toulouse »…).
- Liens gare / aéroport (taxi-toulouse.fr, taxi-toulouse31.fr) gardés seulement sur Rangueil et Clinique de l'Union, dont les fiches Google proposent ce service ; textes naturels. Retirés d'Oncopole, Purpan et Carcassonne.
- Mentions légales : les trois domaines restent cités (obligation de transparence), en texte simple, sans lien.
- Billets d'humour : lien « Harmonie Taxi » (nom de marque) gardé.

## 2026-12-04 — Correction : cinq sociétés distinctes

L'exploitant précise que chaque site correspond à la société d'un collègue (qui répond au numéro du site) ; lui conçoit les sites (Web Marketing, EURL HT) et exploite Harmonie Taxi.
- Corrigé : « l'autre service de notre entreprise », « notre autre service »… remplacés par « un confrère » (accueils, billets d'humour, mission ChatGPT).
- À corriger dès réception des informations de chaque collègue : mentions légales (éditeur = société du collègue, SIRET, siège, directeur de publication ; « Conception : Web Marketing »), suppression de « Autres services de l'entreprise », pages « Qui sommes-nous » et photos (véhicule Lexus NX, « dix ans d'ambulancier », lumineux « Taxi L'Union » propres à l'exploitant d'Harmonie ?), JSON-LD (nom, adresse).

## 2026-12-04 — Taxis partenaires

Choix de l'exploitant : EURL HT (Web Marketing) reste l'éditeur des 5 sites ; les trajets sont assurés par des taxis conventionnés partenaires qui s'échangent les courses.
- Mentions légales : nouvelle section « Transport des patients » (partenaires indépendants, entreprise indiquée à la réservation) ; « Conception et édition du site : Web Marketing (EURL HT) ».
- Qui sommes-nous : « Nos chauffeurs et nos véhicules » (chauffeur et véhicule variables, la Lexus présentée comme l'un des véhicules), « Des taxis conventionnés indépendants », coordonnées sans « EURL HT · bureau ».
- JSON-LD : `parentOrganization: EURL HT` retiré des fiches LocalBusiness.
- Reste à trancher : la ligne « Siège social » des mentions légales (adresse de chaque fiche) alors qu'EURL HT n'a qu'un siège légal.

## 2026-12-04 — Syndicats sur les pages « Devenir taxi »

- Purpan, Rangueil, Clinique de l'Union : nouvelle section (texte différent sur chaque site) avec liens vérifiés vers le SAT 31 — Syndicat des Artisans Taxis de Toulouse et de la Haute-Garonne (annonces gratuites de licences à vendre ou à louer : sat31.fr/pages/licences-location-ventes.html ; page « Devenir taxi ») — et l'UNT — Union nationale des taxis (u-n-t.fr, rubrique formation). Source : `build/taxi_variants.py` ; ne pas relancer `pages.py` (il réécrirait les actualités).
- L'UNT n'a ni antenne Haute-Garonne ni annonces de licences : présentée pour la formation et la représentation nationale.
- Billet d'humour Oncopole : sigle « SAT » remplacé par « SADT » pour éviter toute confusion avec le vrai SAT 31.
- Typographie : espaces insécables avant « € » et « % » (52 pages).

## 2026-12-04 — Humour cantonné aux billets

À la demande de l'exploitant (« on garde un site sérieux ») : la phrase sur les trophées imaginaires est retirée de la FAQ « Quel est le meilleur taxi conventionné pour … ? » des 5 accueils (texte visible et FAQPage). L'humour n'existe plus que dans les 5 billets d'actualité, placés en bas du fil. Consigne ajoutée aux missions ChatGPT.

## 2026-12-04 — Question explicative « VSL ou taxi conventionné »

Demande de l'exploitant, sur la base du commit Codex cd5146e : la question est gardée dans la FAQ des accueils Oncopole, Purpan, Rangueil et Clinique de l'Union, et adaptée à chaque destination (`build/faq_vsl.py`) :
- « VSL ou taxi conventionné pour aller à l'IUCT-Oncopole ? » ; « … au CHU Purpan ? » ; « … à l'hôpital Rangueil ou à Larrey ? » ; « … à la clinique de l'Union ? ».
- Réponse : VSL et taxi conventionné = deux modes distincts de transport assis professionnalisé ; c'est le médecin qui détermine le mode, à vérifier sur la prescription ; notre service est le taxi conventionné ; lien ameli.fr (« Frais de transport : prise en charge et remboursements »).
- Texte visible et FAQPage JSON-LD identiques (contrôlé sur les 5 accueils).
- Exception unique au garde-fou « jamais VSL » : partout ailleurs (titres, boutons, meta, services, actualités), le service reste « taxi conventionné ». Nouveau script de contrôle : `build/garde_fous.py` (VSL autorisé seulement dans cette question, FAQ visible = JSON-LD, noindex, h1, liens).
- Missions ChatGPT et modèle d'actualité mis à jour ; tâche « fiches Google » marquée faite par Codex (Purpan : affichage public à confirmer). Aucune fiche Google ni le site Harmonie Taxi modifiés.

## 2026-12-04 — Vérification « humour seulement dans les billets »

- Contrôle des 133 pages : les prix imaginaires n'apparaissent que dans les 5 billets `"genre":"Humour"` et, sous forme de cartes, sur la liste des actualités. Rien sur les accueils, FAQ, pages de service, « Devenir taxi ». Aucun « VSL » dans les billets.
- Cartes des billets sur la liste des actualités : mention « Billet d'humour » ajoutée à côté de la date (5 sites ; `build/humour.py` le fait pour les prochains).
- FAQ « VSL ou taxi conventionné pour aller à … ? » (correction Codex cd5146e, adaptée par destination) : conservée.
- `build/garde_fous.py` : échoue si un terme d'humour sort des billets ; signale pour relecture tout « VSL » dans un billet.
- Règle ajoutée aux missions ChatGPT : un « VSL » dans une blague reste dans le billet et ne laisse jamais croire que nous proposons ce service.
- Aucune modification de main, des fiches Google ni du site Harmonie Taxi ; noindex conservé.

## 2026-12-04 — 24 h/24 partout

Demande de l'exploitant : « 24/24 partout ». Pied de page de toutes les pages (« Réservation par téléphone 24 h/24, 7 j/7 »), appel final des 5 accueils, et `openingHoursSpecification` 00:00–23:59 tous les jours dans le JSON-LD LocalBusiness des 5 accueils. Fiche Google Carcassonne (9 h–17 h) à aligner par l'exploitant ou Codex.

## 2026-12-04 — Finition vitesse et prompt de mise en ligne

- Carte Google des 5 accueils chargée seulement au clic (bouton « Afficher la carte Google ») : plus aucun script Google au chargement (vitesse et confidentialité).
- Image principale de chaque accueil prioritaire (`fetchpriority="high"`, plus de chargement différé sur Purpan).
- `_headers` : cache 7 jours sur `/assets/*` et préchargement (Early Hints) de la feuille de style et de l'image principale sur `/`.
- Aucun plugin externe : site statique, polices système.
- Mesures locales (mobile, CPU ×4) : affichage principal 0,50 à 0,60 s, aucun décalage de mise en page.
- Prompt de mise en ligne : `audits/2026-12-04-prompt-mise-en-ligne.md`.


## 2026-12-04 — Contrôles de mise en ligne et corrections finales

Le propriétaire a donné son accord pour publier lorsque les vérifications seront passées et les accès confirmés. La vérification a commencé sur le commit `860699b` de `refonte`. Le `noindex` reste actif et la mise en ligne attend la résolution des points ci-dessous.

- Les cinq pages 404 affichent les horaires de réservation et le numéro du site. Elles restent hors des sitemaps et sans canonique.
- L’accueil de Rangueil sert une variante WebP de 768 px sur mobile. Le fichier utilisé par Lighthouse pèse 132 ko, contre 267 ko pour la version de 1080 px disponible sur les écrans plus larges. Les métadonnées de la photo sont conservées.
- Les 133 pages HTML ont été contrôlées. Un H1 par page, JSON-LD valide, accord entre FAQ visibles et données structurées, numéros dédiés, liens internes, ressources, 128 URL canoniques et sitemaps concordants. Les cinq `_headers` et toutes les balises `noindex` ont été contrôlés. Les 97 liens externes distincts ont répondu en HTTP 200, dont le plan d’accès Ramsay de la clinique de l’Union.
- Les quatre FAQ explicatives sur le VSL sont conservées. Le plan de mise en ligne a été précisé pour que leur réponse soit incluse dans l’exception demandée par le propriétaire.
- Les cinq cartes Google sont configurées pour se charger au clic. Les cinq accueils ont été contrôlés sur mobile avec Lighthouse en local.

| Site | Performance sur 100 | LCP local | CLS |
| --- | ---: | ---: | ---: |
| Oncopole | 99 | 2,18 s | 0 |
| Purpan | 98 | 2,33 s | 0 |
| Rangueil | 98 | 2,26 s | 0 |
| Clinique de l’Union | 98 | 2,40 s | 0 |
| Carcassonne | 97 | 2,48 s | 0 |

Le LCP mobile simulé de Rangueil était de 2,85 s avant la correction. PageSpeed Insights, les métriques terrain dont l’INP et les contrôles de production attendent la mise en ligne. Google a retiré l’affichage des résultats enrichis FAQ. La présence d’un balisage synchronisé ne garantit aucun affichage spécifique. [Documentation Google](https://developers.google.com/search/docs/appearance/structured-data/faqpage)

### Accès et vérifications à lever

- **OVH.** Session administrateur confirmée dans le navigateur partagé et les cinq domaines sont visibles dans le gestionnaire. Ils utilisent les serveurs DNS OVH. Les relevés publics montrent des enregistrements e-mail OVH et un enregistrement DS pour Oncopole. Avant toute bascule vers Cloudflare, comparer l’intégralité des zones, conserver les enregistrements e-mail et coordonner le changement DNSSEC d’Oncopole. Aucune modification OVH effectuée.
- **Cloudflare.** L’accès API actuel lit les cinq Workers d’aperçu existants. L’API Pages renvoie 403 et l’API de liste des zones ne montre aucun des cinq domaines avec cet accès. Il faut un accès à Pages et à l’administration des cinq zones sur le compte Cloudflare avant la bascule. Aucun projet ni déploiement créé lors de ces contrôles.
- **Mentions légales.** Les cinq sites reprennent le libellé transmis par le propriétaire et le SIRET 840 098 487 00027. Le registre public associe le même SIRET à HARMONIE TAXI et indique « RES.VILLA COSI BAT3 APT 304 », au 3 rue Maurice Mélat, 31200 Toulouse. Confirmer la dénomination et le complément de siège à publier à partir d’un justificatif à jour. [Registre public des entreprises](https://recherche-entreprises.api.gouv.fr/search?q=840098487)
- **Carcassonne.** `commun/ENTREPRISE.md` demande une confirmation écrite du conventionnement CPAM et des conditions de desserte. Elle reste à fournir avant publication. La mise à jour des horaires de la seule fiche Google Carcassonne (24 h/24, 7 j/7) a été acceptée par l’outil d’écriture. La relecture du connecteur renvoie encore 9 h–17 h et l’adresse du site web historique. L’affichage des nouveaux horaires reste à vérifier. Aucun lien de fiche Google n’a été modifié.

La branche `main`, le site Harmonie Taxi et sa fiche Google n’ont fait l’objet d’aucune modification. Les contrôles de production, le rattachement des domaines, Search Console et l’éventuel remplacement des sites web des fiches Google restent en attente.

## 2026-12-04 — Mentions légales alignées sur le registre national

- L’attestation d’immatriculation de l’INPI du 4 décembre 2026 confirme HARMONIE TAXI, EURL au capital de 1 500 €, RCS Toulouse 840 098 487, SIRET 840 098 487 00027, et le siège au 3 rue Maurice Mélat, résidence Villa Cosi, bâtiment 3, appartement 304, 31200 Toulouse. Les cinq pages de mentions légales reprennent ces données et indiquent le gérant, Abdelkader Yadel, comme directeur de la publication. Web Marketing reste le nom commercial utilisé pour l’édition. Le référentiel et les consignes de mise en ligne ont été alignés. [Attestation RNE](https://data.inpi.fr/export/companies?format=pdf&ids=%5B840098487%5D) · [Loi du 29 juillet 1982, article 93-2](https://www.legifrance.gouv.fr/codes/id/LEGISCTA000006089720)
- Les coordonnées des cinq services sont distinctes du siège et du contact de l’éditeur. Les numéros de réservation et les adresses des fiches Google ont été conservés. Le contact de l’éditeur est celui déjà publié par la société. La TVA FR54840098487 est concordante entre Pappers et Société.com. La vérification directe via VIES a renvoyé un message de saturation. Les coordonnées de Cloudflare, Inc. ont été complétées d’après son rapport trimestriel. [Contact de l’éditeur](https://harmonie-taxi.fr/mentions-legales/) · [Fiche société](https://www.pappers.fr/entreprise/harmonie-taxi-840098487) · [Rapport Cloudflare](https://www.sec.gov/Archives/edgar/data/1477333/000147733326000061/cloud-20260930.htm)
- Les cinq pages « Qui sommes-nous » créditent Web Marketing. Les données structurées de publication des 15 articles déclarent le nom commercial et la dénomination légale de l’éditeur. L’identité de chaque service, les adresses de dépose, les cartes et les données de l’établissement local sont inchangées.
- Les 133 pages satisfont de nouveau les contrôles de titres principaux, JSON-LD, canoniques, sitemaps, liens internes, ressources, numéros et `noindex`. Les coordonnées des mentions légales et les éditeurs des 15 articles ont fait l’objet d’un contrôle supplémentaire. La vérification du siège de l’éditeur est levée sur la base de l’attestation officielle. Les accès Cloudflare Pages et zones ainsi que la confirmation du conventionnement et de la desserte de Carcassonne restent nécessaires avant mise en ligne. Aucun déploiement, changement DNS ou changement de fiche Google effectué lors de cette correction.

## 2026-12-04 — Conventionnement et périmètre de Carcassonne

- Le propriétaire confirme par écrit que le service de Carcassonne est conventionné. La fiche Google décrit un taxi conventionné de Carcassonne vers Toulouse, avec une prise en charge sur prescription selon les conditions de l’Assurance Maladie. La zone déclarée couvre Carcassonne, l’Aude et Toulouse Métropole. Les pages de départ de Bram, Castelnaudary, Limoux et Narbonne se situent dans ce périmètre. Les disponibilités sont confirmées à la réservation. Le référentiel a été actualisé.
- Les horaires réguliers de la fiche Google de Carcassonne ont été relus après la mise à jour précédente. Google Business Profile renvoie 00 h–24 h pour chacun des sept jours. Cette vérification porte sur les données de gestion de la fiche.
- Nouvel essai Cloudflare en lecture seule. Le jeton est actif et liste les cinq Workers d’aperçu. Pages renvoie 403 et aucune des cinq zones n’est visible via le jeton. Le tableau de bord du navigateur partagé renvoie à la page de connexion. Il faut une session sur le compte Cloudflare qui gère ces projets et domaines avant d’enclencher la mise en ligne. L’accès OVH des cinq domaines a déjà été vérifié.
- Aucun déploiement, changement DNS ou changement de fiche Google effectué lors de cette vérification. Les pages et le `noindex` sont inchangés.

## 2026-12-05 — Préparation de la publication et messagerie

- Accord de publication reçu. `refonte` a été resynchronisée sur `910d167`. Les 133 pages ont repassé les contrôles locaux. Une copie de chacun des cinq dossiers de production a servi à vérifier le retrait des 133 balises `noindex` et des cinq en-têtes correspondants, l’absence de fichiers internes, la présence des 404, la validité XML et la conservation du cache. Les contrôles ont été effectués sans déploiement. La branche de travail et les aperçus conservent leurs directives `noindex`.
- Cloudflare a de nouveau confirmé que le jeton est actif et peut lire les cinq Workers. L’API Pages répond 403 et la liste des zones accessible au jeton ne contient aucun des cinq domaines. Le tableau de bord Cloudflare du navigateur partagé affiche la page de connexion. Les cinq domaines sont toujours administrés chez OVH. Le contrôle HTTPS des domaines a renvoyé 503 depuis l’environnement de vérification. La mise en ligne attend une session Cloudflare qui permet de gérer les projets et les zones.
- L’onglet MX Plan d’OVH présente un service de messagerie pour chacun des cinq domaines. Le détail de Carcassonne indique une offre `redirect` active avec 0 redirection sur 1 000. OVH permet des redirections gratuites vers une même boîte, y compris vers une adresse externe. Après publication et choix de la destination par le propriétaire, créer une règle `contact@` par domaine et vérifier la réception dans la boîte centrale. La boîte `contact@harmonie-taxi.fr`, déjà utilisée dans les mentions légales, est une destination possible. Une règle de redirection gère uniquement la réception. [Documentation OVH](https://docs.ovhcloud.com/fr/guides/web-cloud/email-and-collaborative-solutions/common-email-features/feature-redirections)
- Les cinq domaines répondent publiquement avec les MX d’OVH et `v=spf1 include:mx.ovh.com -all`, malgré les indicateurs MX/SPF non validés dans la liste OVH. Le contrôle doit inclure une livraison réelle une fois les règles créées. Préserver les enregistrements e-mail lors de la bascule et coordonner le DNSSEC d’Oncopole, dont le DS est encore publié. Aucun achat ni changement de DNS, de messagerie ou de fiche Google effectué.

## 2026-12-05 — Cinq redirections e-mail créées chez OVH

Le propriétaire a confirmé le transfert vers la boîte existante `contact@harmonie-taxi.fr`. Les cinq règles ci-dessous ont été créées et relues dans la console OVH.

| Adresse de réception | Boîte de destination |
| --- | --- |
| `contact@taxi-oncopole.top` | `contact@harmonie-taxi.fr` |
| `contact@taxi-purpan.top` | `contact@harmonie-taxi.fr` |
| `contact@taxi-rangueil.top` | `contact@harmonie-taxi.fr` |
| `contact@taxi-clinique-union.top` | `contact@harmonie-taxi.fr` |
| `contact@taxi-carcassonne-toulouse.top` | `contact@harmonie-taxi.fr` |

Le service est en redirection simple, sans copie locale et sans abonnement ajouté. OVH indique que l’activation peut prendre quelques minutes. Les cinq règles sont visibles dans la console. La livraison de bout en bout n’a pas été vérifiée dans la boîte de destination.

Aucun enregistrement DNS ni site n’a été modifié. La console Cloudflare affiche toujours sa page de connexion. Le déploiement des cinq domaines reste en attente de cet accès.

## 2026-12-05 — Déploiement Cloudflare et mise en service des domaines

- Après la mise à jour du jeton, les cinq zones DNS ont été créées en offre gratuite. Cloudflare limite à trois les zones en attente sur ce compte. Carcassonne, Purpan et Rangueil ont été préparés en premier, puis la Clinique de l’Union et Oncopole après l’activation des premières zones.
- Cinq Workers de production ont été déployés depuis les dossiers dédiés de `refonte`. Les configurations versionnées au commit `a1db1f7` sont dans `deployment/`. Chaque Worker sert seulement les fichiers du site associé. Les aperçus et les hôtes `workers.dev` sont désactivés pour ces cinq Workers. Les hôtes `.top` et `www` ont été rattachés, avec redirection HTTP → HTTPS et `www` → domaine canonique en 301. Les 133 pages et les cinq fichiers `_headers` conservent le `noindex` pendant la validation publique.
- Les cinq zones OVH ont été inventoriées avant la modification. Les 3 MX OVH et le SPF ont été copiés et vérifiés sur les cinq domaines. `ftp` garde l’adresse de parking OVH d’origine. Les règles de redirection e-mail configurées auparavant chez OVH n’ont pas été modifiées.
- OVH a pris en compte le changement vers `gemma.ns.cloudflare.com` et `jarred.ns.cloudflare.com` pour **Carcassonne, Purpan, Rangueil et Clinique de l’Union**. Les nouveaux serveurs sont visibles au registre `.top` et dans les réponses DNS publiques. Oncopole utilise encore les serveurs OVH, avec DNSSEC actif. La migration d’Oncopole nécessite de retirer le DS OVH, d’attendre sa disparition des résolveurs, de changer les serveurs puis de publier le DS Cloudflare. OVH n’expose pas le type DNSKEY nécessaire à la migration avec deux signataires. Le premier essai de suspension a été bloqué par le contrôle automatique avant exécution. [Guide Cloudflare DNSSEC](https://developers.cloudflare.com/dns/dnssec/) · [Guide OVH DNSSEC](https://docs.ovhcloud.com/fr/guides/web-cloud/domains/dns-dnssec)
- **Carcassonne et Purpan** ont passé les tests publics d’accueil HTTPS, `robots.txt`, sitemap XML, 404, cache CSS à 7 jours, redirections 301 et inaccessibilité des audits. Les réponses HTTPS annoncent HTTP/3, acceptent Brotli et contiennent les liens de préchargement. Lighthouse mobile sur les domaines définitifs donne **99/100** (LCP 2,07 s, CLS 0) à Carcassonne et **100/100** (LCP 1,15 s, CLS 0) à Purpan, avec 100/100 en accessibilité pour les deux. L’API PageSpeed Insights a renvoyé un quota épuisé. Les mesures Lighthouse sont des mesures de laboratoire.
- Les contrôles HTTPS restent à terminer pour Rangueil, la Clinique de l’Union et Oncopole. Le jeton de compte actuel assure les déploiements, mais Cloudflare Workers Builds exige une session ou un jeton utilisateur pour activer le déploiement GitHub automatique sur `refonte`. Les cinq répertoires à indiquer dans Builds sont `deployment/oncopole`, `deployment/purpan`, `deployment/rangueil`, `deployment/clinique-union` et `deployment/carcassonne`, avec `npx wrangler deploy`, sans commande de build. L’API des réglages de zone a refusé la consultation de certains réglages dont Early Hints. Les contrôles Search Console, PageSpeed complets et changements de liens des fiches Google restent en attente. [Configuration Workers Builds](https://developers.cloudflare.com/workers/ci-cd/builds/api-reference/)

### Quatre sites publics et indexables

Les quatre domaines dont l’activation HTTPS a été vérifiée ont été rendus indexables au commit `f53a81b` de `refonte`. Les 102 pages HTML et les quatre `_headers` de ces sites sont servis sans `noindex`. Les 98 URL de leurs sitemaps répondent en 200 avec la canonique attendue. Les cinq sitemaps et les 133 pages ont été validés localement. Les 31 pages d’Oncopole et son en-tête conservent `noindex` jusqu’à sa mise en service.

| Domaine public | Lighthouse mobile | LCP de laboratoire | CLS |
| --- | ---: | ---: | ---: |
| `taxi-carcassonne-toulouse.top` | 99 | 2,07 s | 0 |
| `taxi-purpan.top` | 100 | 1,15 s | 0 |
| `taxi-rangueil.top` | 100 | 1,79 s | 0 |
| `taxi-clinique-union.top` | 99 | 2,01 s | 0 |

Vérifiés sur les quatre domaines : HTTPS 200, redirection `www` en 301 vers le domaine canonique, `robots.txt`, sitemap XML, CSS en cache sept jours, véritable réponse 404 et dossier audits inaccessible. Chaque carte Google s’insère au clic, le numéro de réservation correspond au site et aucun débordement horizontal n’a été observé à 390 px. Accessibilité Lighthouse 100/100 pour les quatre. PageSpeed Insights a renvoyé un quota épuisé. Les scores du tableau viennent d’un test Lighthouse sur les domaines en ligne. L’INP terrain reste à mesurer.

Le registre et les résolveurs publics confirment les nouveaux serveurs pour ces quatre domaines. Les cinq domaines publient toujours les MX et le SPF d’OVH. Oncopole a son Worker et sa zone Cloudflare prêts, avec les deux noms d’hôtes rattachés. Le contrôle automatique demande une confirmation explicite pour suspendre temporairement DNSSEC chez OVH avant d’effectuer sa bascule. Les liens des fiches Google, les propriétés Search Console et l’intégration GitHub automatique restent à configurer séparément.

## 2026-12-06 — Google Search Console et migration d’Oncopole

Google a validé quatre propriétés de domaine. Les sitemaps ci-dessous ont le statut « Opération effectuée ». Les quatre demandes d’indexation des pages d’accueil ont été acceptées et sont en attente de traitement par Google.

| Domaine | URL découvertes dans le sitemap |
| --- | ---: |
| `taxi-carcassonne-toulouse.top` | 18 |
| `taxi-purpan.top` | 33 |
| `taxi-rangueil.top` | 25 |
| `taxi-clinique-union.top` | 22 |
| **Total** | **98** |

Après accord explicite du propriétaire, la désactivation temporaire du DNSSEC de `taxi-oncopole.top` a été confirmée dans OVH. Le tableau de bord affiche « Disabling... » et OVH indique un délai d’environ 24 heures. Le registre publie encore l’ancien DS OVH, observé aussi dans Google DNS avec un TTL de 3 600 secondes. La délégation reste chez OVH. Avant de changer les serveurs de noms, vérifier le retrait du DS au registre et l’expiration de l’ancien cache. Après la bascule, vérifier la résolution publique, remettre DNSSEC avec la clé Cloudflare, contrôler HTTPS et les MX, puis ouvrir l’indexation et soumettre le sitemap. Le TXT de validation Search Console est déjà configuré dans la zone Cloudflare en attente d’activation.
