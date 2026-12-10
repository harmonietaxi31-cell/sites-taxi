# Contrôle public des cinq sites et comparaison monTransport — 10 décembre 2026

## Résultat des contrôles

128 URL de sitemaps publics contrôlées : Oncopole 29, Purpan 33, Rangueil 26, Union 22, Carcassonne 18. Toutes répondent en 200, avec une canonique attendue, un titre, une description, un seul H1 et un JSON-LD analysable. Aucun doublon exact de titre ou de description à l’intérieur de chaque site. Aucun noindex sur les pages de ces sitemaps. Langue française et viewport présents ; aucune image HTML sans attribut alt ni sans dimensions dans les pages contrôlées.

Les sitemaps et robots.txt sont accessibles. Les 95 pages des quatre sites publiés correspondent à GitHub après retrait de l’injection analytique Cloudflare. Purpan conserve quatre écarts connus avec GitHub et n’a pas été modifié.

Il reste des améliorations facultatives : métadonnées de droits d’images sur les quatre autres accueils, balises Open Graph absentes des seules mentions légales, trois titres d’actualité longs à relire. La longueur d’un titre au-delà de 65 caractères n’est pas à elle seule une erreur Google ni une pénalité. Aucun raccourcissement automatique n’a été appliqué.

La syntaxe du JSON-LD ne suffit pas à valider l’exactitude commerciale. Les adresses hospitalières déclarées en LocalBusiness nécessitent de distinguer l’établissement réel du prestataire du lieu de dépose. Le siège juridique, la base opérationnelle et la destination ne doivent pas être confondus. Cette correction de fond doit être préparée avec les informations réelles déjà documentées.

## Correction Oncopole publiée

Commit `a5a44a7bfc8bfd0feea846d232fcbcbf6de2483a`, branche `refonte`. Version Worker `607a6560-8b9b-4aa1-9383-d4e8ad3a1a3f`.

Les quatre ImageObject ont désormais license et acquireLicensePage. Les deux photos de bâtiments renvoient à leurs fiches Commons vérifiées et conservent CC BY-SA 4.0 et leurs auteurs. Les photos du taxi conservent Tous droits réservés ; les liens renvoient à la section explicative et à la demande de réutilisation dans les mentions légales. L’affichage de l’accueil hors JSON-LD est inchangé. Les 29 pages passent le contrôle public. Le propriétaire doit relancer le test Google pour observer le nouveau diagnostic des images : ce résultat Search Console n’a pas été lu directement après publication.

## Connexions : distinguer accès et fonctionnement

- GitHub : push et lecture opérationnels sur refonte. Le workflow de déploiement démarre et ses contrôles passent ; l’écriture Cloudflare depuis GitHub est bloquée par l’absence du secret Actions CLOUDFLARE_API_TOKEN. Les permissions disponibles ne permettent pas d’ajouter le secret. Les erreurs rouges des notifications GitHub ne sont pas un constat de panne des sites. Elles signalent néanmoins une automatisation non opérationnelle.
- Cloudflare : publications directes et contrôles publics opérationnels. Les réglages WAF/Bot Management restent non lisibles avec le jeton actuel. Ne pas les déclarer validés.
- Search Console : les captures fournies par le propriétaire montrent la propriété Domaine Oncopole et un test en ligne réussi, « Google a accès à cette URL » et « La page peut être indexée ». Le propriétaire indique avoir envoyé le sitemap. Ni la confirmation finale d’envoi d’une demande d’indexation ni l’état déjà indexé ne sont prouvés par ces captures. Windsor conserve quatre propriétés raccordées, sans Oncopole.
- Bing Webmaster Tools : aucune connexion de compte dans Windsor. Balises publiées sur les quatre sites autorisés ; validation des propriétés dans Bing non confirmée.
- IndexNow : les notifications précédentes des 95 URL ont reçu HTTP 202. Une notification acceptée ne prouve pas l’indexation.
- OVH / DNSSEC : messagerie et résolution précédemment contrôlées, aucun changement réalisé ; pas d’accès OVH pour rétablir la chaîne DNSSEC. Aucune modification de fiche Google, de téléphone, de messagerie ou d’horaire.

## Analyse de monTransport sur les pages réellement consultées

Sources primaires lues le 10 décembre 2026 :

- https://montransport.com/
- https://montransport.com/annuaire/taxi-minivan/haute-garonne/toulouse/index.html

La deuxième URL a été trouvée dans les liens de l’accueil, puis consultée directement. Les deux pages répondent en 200. Le propriétaire observe souvent monTransport en tête de Google ; aucune position de recherche indépendante, aucun trafic et aucun profil de backlinks n’ont été mesurés dans cet audit.

| Élément observé sur monTransport | Utilité plausible | Adaptation pertinente pour les sites médicaux |
|---|---|---|
| Page Toulouse avec titre/H1 locaux, fil d’Ariane et liens vers d’autres lieux | Cohérence du sujet et navigation géographique | Conserver une destination claire par page et des liens contextuels utiles vers accès et préparation |
| Questions sur des trajets précis | Réponse directe à une intention de recherche | Répondre aux questions réelles des patients sur le départ, le bâtiment et le retour |
| Prix, méthode de calcul et comparaison des offres | Réponse à la demande commerciale de prix | Expliquer les conditions réelles d’organisation et de prise en charge ; ne pas inventer de prix ou de remboursement garanti |
| Avis et présentation des chauffeurs | Réassurance visible | Identification réelle de l’exploitant et lien vers les avis authentiques de la bonne fiche, sans recopier les avis ni fabriquer de note |
| Actions de réservation répétées et parcours explicite | Facilite la prise de contact | Garder le téléphone, avec une courte liste des informations à communiquer lors de l’appel |
| Liens géographiques nombreux | Structure de découverte interne | Relier seulement les pages utiles et déjà justifiées par les dessertes réelles |

Ce sont des observations de structure et de contenu, pas une preuve des causes de son classement. Les chiffres commerciaux, tarifs et notes affichés par monTransport sont ses déclarations, pas des données indépendamment vérifiées et ne doivent pas être repris sur les cinq sites.

La page Toulouse consultée est principalement axée sur taxi/VTC, comparaison de prix, gares, aéroports et trajets locaux. Les cinq sites disposent d’un angle plus précis : transport assis conventionné vers une destination de soins. Cet angle doit être expliqué concrètement et avec des informations vérifiables. Rien ne justifie de créer une série de pages généralistes « pas cher » ou de dupliquer le contenu de la plateforme.

## Stratégie proposée, avant application

### Priorité 1 : fiabilité et suivi

1. Raccorder le jeton Cloudflare déjà existant au secret GitHub Actions et obtenir un run complet réussi ; ne pas masquer les échecs en les transformant en succès.
2. Raccorder Oncopole à la lecture Search Console Windsor existante, relire le résultat du sitemap et l’état de l’URL. Les captures montrent l’indexabilité, pas l’indexation effective.
3. Vérifier la sémantique des adresses et des établissements dans LocalBusiness/TaxiService. Ne pas présenter une entrée d’hôpital comme une implantation de taxi sans preuve.
4. Finaliser les champs d’images des sites autorisés, après présentation des liens et textes adaptés. Purpan reste en lecture seule.

### Priorité 2 : améliorer les pages qui répondent aux trajets réels

| Site | Pages à travailler en priorité | Information originale utile à confirmer ou renforcer |
|---|---|---|
| Oncopole | Accueil, accès, préparation, pages de séances existantes | Entrée figurant sur la convocation, informations à donner au téléphone et retour à horaire incertain |
| Purpan | Accueil, bâtiments et préparation, seulement après autorisation | Différences entre les bâtiments et organisation de la sortie ; examiner les URL exactes signalées en redirection par Google |
| Rangueil | Accueil et accès Rangueil/Larrey | Destination exacte, repères d’accès vérifiés et organisation du retour |
| Union | Accueil et accès Saint-Jean | Arrivée à la clinique et informations pratiques confirmées, sans inventer de disponibilité |
| Carcassonne | Accueil, vers Purpan, vers Rangueil, vers Oncopole | Départ médical réel de l’Aude vers Toulouse, convocation, organisation de l’aller-retour ; conserver les termes exclus hors contenu |

Les pages d’accès et de préparation existent déjà : améliorer leur utilité avant de créer de nouvelles URL. Les pages de départ doivent apporter un renseignement réel propre au trajet, pas seulement remplacer un nom de ville. Garder les formulations de réservation par téléphone, les numéros et la présentation actuelle. Ne pas multiplier les liens entre les cinq domaines pour fabriquer une autorité artificielle.

### Priorité 3 : mesurer avant de réécrire tous les titres

Conserver les titres pertinents actuels. Utiliser les requêtes et pages réellement visibles dans Search Console pour choisir les ajustements. Comparer des périodes de même durée, avec pays/appareils/requêtes cohérents, et une fenêtre suffisante. Les volumes de référence du 10 décembre sont trop faibles pour attribuer une évolution à une modification précise. L’apparition d’impressions ne mesure pas à elle seule le nombre d’appels ou de réservations.

Indicateurs utiles : URL indexées, impressions et clics par groupe de trajets, requêtes médicales pertinentes, clics sur le téléphone si une mesure respectueuse des données est configurée. Aucun classement ni gain d’activité n’est garanti.

## Périmètre des modifications de cette étape

Seule la correction des métadonnées d’images Oncopole et de sa section de droits a été publiée. L’analyse monTransport et les évolutions de contenu ci-dessus sont des propositions. Aucun contenu monTransport, avis, tarif ou chiffre commercial n’a été recopié dans les sites.
