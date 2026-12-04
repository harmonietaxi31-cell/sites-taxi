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
