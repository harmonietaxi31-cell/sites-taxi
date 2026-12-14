# Suivi des cinq sites — 14 décembre 2026 au soir

Périmètre : branche `refonte` de `harmonietaxi31-cell/sites-taxi`, cinq sites spécialisés seulement. Purpan est autorisé. Aucune administration du site ou de la fiche Harmonie Taxi ; aucune recréation de la fiche supprimée de la Clinique de l’Union. Ce rapport distingue les contrôles du soir des mesures déjà réalisées.

## 🟢 Publication et connexions vérifiées

Le 14 décembre à 22 h 30 UTC, les cinq accueils HTTPS répondent 200 avec leur canonique correcte, un H1, un titre et une description, le bon lien d’appel et sans noindex HTML/HTTP. Les variantes HTTP et HTTPS avec www aboutissent à leur accueil canonique HTTPS en réponse finale 200. Ce contrôle vérifie la destination, pas chaque code intermédiaire.

Les accueils, robots.txt et sitemaps publics correspondent exactement à la version `refonte` testée : `f7b67591c46c1c0e3ae2fa8cc6b8ac7353612341`. `git ls-remote origin refs/heads/refonte` confirme le même commit distant. Les sitemaps contiennent Purpan 33, Carcassonne 18, Oncopole 30, Rangueil 26 et Union 22 URL, soit 129. Le contrôle intégral des 129 pages du 13 décembre reste documenté dans [le contrôle précédent](2026-12-13-controle-final-soir.md) ; il n’a pas été relancé sur cette version inchangée. Aucun nouveau contenu de site ni réglage de production n’a été modifié pendant cette reprise.

Les cinq propriétés Search Console sont connectées via Windsor. Les quatre fiches actives autorisées renvoient les bons sites :

| Fiche relue | Champ Site Web | Indicateur global de modification en attente |
|---|---|---|
| Taxi IUCT Oncopole | https://taxi-oncopole.top/ | Non renseigné |
| Taxi Hôpital Purpan VSL | https://taxi-purpan.top/ | Non renseigné |
| Taxi Hôpital Rangueil VSL | https://taxi-rangueil.top/ | Non renseigné |
| Taxi Carcassonne – Direction Toulouse Uniquement | https://taxi-carcassonne-toulouse.top/ | True |

Ces valeurs sont celles de la gestion des fiches ; l’affichage public indépendant des liens n’a pas été vérifié ce soir. L’indicateur de Carcassonne ne désigne pas le champ concerné. Aucun champ de fiche n’a été modifié. Les anciennes fiches inactives ne sont pas reconnectées et la suppression volontaire de la fiche Union est respectée.

La sauvegarde `sites-taxi-refonte-20261213-soir.bundle` inclut le commit f7b6759 et son histoire complète ; `git bundle verify` réussit. La sauvegarde sera actualisée après le présent rapport.

## 🟡 Visibilité Google : sept jours du 6 au 12 décembre inclus

Totaux demandés directement à Windsor par propriété, sans dimension page/requête. Les CTR et positions ne sont ni sommés ni moyennés entre sites. L’option de données fraîches non définitives est désactivée.

| Site | Impressions | Clics | CTR | Position moyenne |
|---|---:|---:|---:|---:|
| Clinique de l’Union | 55 | 4 | 7,27 % | 1,91 |
| Carcassonne–Toulouse | 50 | 3 | 6,00 % | 18,26 |
| Oncopole | 29 | 1 | 3,45 % | 6,24 |
| Rangueil | 23 | 0 | 0 % | 5,30 |
| Purpan | 14 | 3 | 21,43 % | 11,07 |
| **Total des propriétés** | **171** | **11** | — | — |

Le connecteur renvoie maintenant la journée du 12 décembre : 25 impressions et 5 clics sur les cinq propriétés, mais aucune ligne du 13. Pour cette requête de journées récentes, Windsor précise utiliser le cache, l’offre actuelle ne permettant pas de rafraîchissement à la demande ; il ne fournit pas son âge. Ces résultats ne sont donc pas présentés comme une mesure Google en temps réel et ne justifient aucun changement d’abonnement.

La requête du 28 novembre au 4 décembre ne renvoie aucune ligne. Une absence de données n’est pas assimilée à zéro et aucun pourcentage de croissance n’est calculé. Les chiffres de référence fournis par le propriétaire le 10 décembre n’ont toujours pas de fenêtre exacte confirmée. Aucune comparaison de périodes différentes n’est fabriquée.

Les résultats détaillés par page ou requête ne sont pas additionnés pour reconstituer les totaux de propriété : ils utilisent des agrégations différentes et les requêtes visibles ne sont pas exhaustives.

### Ce que montrent réellement les recherches

- `taxi oncopole` : 1 impression, 1 clic, position moyenne 1. Ce très petit échantillon ne prouve pas une première place durable.
- `taxi conventionné toulouse` : Rangueil 1 impression, position 55 ; Oncopole 1 impression, position 57. Les bonnes positions moyennes globales ne signifient donc pas une première page sur cette expression concurrentielle.
- `taxi carcassonne` : 18 impressions, 2 clics, position 28,83. La requête `taxi carcassonne téléphone` apporte aussi 1 clic sur 1 impression. Le positionnement exclusivement médical vers Toulouse est maintenu ; aucune extension vers les trajets de gare n’est proposée à partir d’une impression isolée.
- Les pages Carcassonne vers Rangueil et Purpan ont respectivement 3 et 6 impressions, positions moyennes 4 et 6,33, sans clic. Les faibles volumes appellent une observation plus longue, pas une refonte immédiate.
- Le site Purpan a des impressions sur l’accueil, l’Hôpital des Enfants et la préparation du transport ; Rangueil sur l’accueil et trois pages de départ. Le rapport par page n’est pas assimilé à un inventaire exhaustif d’indexation.

## 🟡 Indexation et sitemaps

La lecture Search Console effectuée plus tôt le 14 décembre affiche une dernière mise à jour des rapports au 11 décembre, filtre « Toutes les pages connues » :

| Site | Dans l’index | Non indexées dans le rapport |
|---|---:|---:|
| Oncopole | 1 | 15 |
| Purpan | 3 | 31 |
| Rangueil | 17 | 10 |
| Clinique de l’Union | 3 | 20 |
| Carcassonne–Toulouse | 3 | 16 |

Total dans l’index selon ces rapports différés : 27. Leurs compteurs ne couvrent pas nécessairement les 129 URL actuelles. Ils ne constituent pas une inspection en temps réel de chaque page.

Oncopole conserve 14 anciennes exclusions noindex en cours de validation et une URL HTTP redirigée normalement. L’accueil HTTPS a été confirmé indexé ; la redirection HTTP → HTTPS reste volontaire. Les anciennes exclusions ne prouvent pas la présence actuelle de noindex. La demande d’indexation du comparatif Oncopole faite une fois le 13 décembre n’est pas répétée et son indexation n’est pas encore confirmée.

Les cinq lignes identifiant réellement un sitemap remontent zéro erreur et zéro avertissement. Derniers téléchargements remontés : Rangueil 14 décembre 08:34:14 UTC ; Oncopole 13 décembre 19:27:42 UTC ; autres sites le 12 décembre. Les lignes sans URL de sitemap sont ignorées, et le champ déprécié `indexed` n’est pas utilisé.

## 🟡 DNSSEC : contrôle public du 14 décembre à 22 h 30 UTC

Google DNS et Cloudflare DNS ne renvoient aucun DS pour chacun des cinq domaines : statut 0, réponse négative avec AD=true. AD sur cette absence au parent ne signifie pas une chaîne DNSSEC complète pour le domaine. Aucun nouveau contrôle direct du serveur de registre n’a été obtenu pendant cette reprise.

Pour Oncopole, les deux résolveurs confirment les NS `gemma.ns.cloudflare.com` et `jarred.ns.cloudflare.com`, les MX OVH de priorités 1 / 5 / 100 vers mx1 / mx2 / mx3.mail.ovh.net, le SPF `v=spf1 include:mx.ovh.com -all` et les DNSKEY Cloudflare algorithme 13. La dérivation indépendante de la KSK publique redonne le DS :

`2371 13 2 7337E8A4B66D8605F8A064356295209EE5DA9FD64D2B271C721643409E372EFE`

La restauration DNSSEC d’Oncopole reste bloquée par le refus OVH documenté `13 is not supported by registry`. Ce message ne prouve pas à lui seul une incompatibilité générale du registre .top. L’ancien DS OVH 1366 ne doit pas être réintroduit. Les quatre autres domaines n’ont fait l’objet d’aucune mutation DNSSEC pendant cette intervention.

Le propriétaire a rétabli la session OVH du bureau partagé. Le ticket unique CS17369096 a été relu : toujours « Nouveau », aucune réponse d’un conseiller dans l’historique. Gmail ne contient que son accusé de réception du 13 décembre.

À sa demande, le blocage et les observations publiques datées ont été communiqués à l’assistant IA officiel. Après deux messages, celui-ci déclare : « je n'ai pas la capacité technique de transférer directement des tickets internes, d'ajouter des observations officielles dans le système de ticketing, ou de réaffecter un dossier à une équipe spécifique ». Il ne fournit pas de procédure pour faire accepter la clé et recommande une intervention humaine. Ses formulations sur le registre reprennent l’erreur fournie et ne constituent pas une vérification indépendante de la compatibilité générale de .top.

La page Contactez-nous annonce un Live Chat 24 h/24, en anglais hors heures ouvrées. Dans cette session, le lien « Discuter avec un conseiller » conduit au Manager puis à la liste des tickets de la nouvelle console : aucun échange avec un conseiller n’a été établi. Aucun nouveau ticket ni abonnement de support n’a été créé.

Un seul message complémentaire a donc été ajouté au **ticket existant**, avec les contrôles du 14 décembre, la concordance du DS calculé et les limites constatées de l’assistant. Il demande la reprise par l’équipe domaines/DNS et la vérification de l’origine du refus, en conservant NS, MX, SPF et sans réintroduire l’ancienne clé. Son texte intégral a été relu après publication dans l’historique, horodaté **14.12.2026 23:43:24** par le portail ; le ticket affiche « Mis à jour 14.12.2026 23:43:25 », toujours « Nouveau ». L’ajout d’un commentaire ne prouve pas une réaffectation, une prise en charge humaine ou une résolution. Attendre la réponse dans ce même dossier ; ne pas répéter cette relance.

[Ticket OVH CS17369096 — accès au compte nécessaire](https://help.ovhcloud.com/csm?id=csm_ticket&table=sn_customerservice_case&sys_id=c9900636794d5b501e11ddfdd39e975a)

## 🟢 Mesures de vitesse conservées ; 🟠 priorités suivantes

Les six pages modifiées mesurées le 13 décembre entre 22 h et 22 h 03 UTC conservent leurs rapports officiels : performance mobile 100, LCP de 0,901 à 1,527 s, TBT 0 ms, CLS 0. Aucune nouvelle mesure identique n’est annoncée le 14 ; ces chiffres de laboratoire ne constituent pas des Core Web Vitals terrain ni une garantie de classement. Liens exacts dans [le rapport du 13 décembre](2026-12-13-controle-final-soir.md).

Les prochaines actions sont ciblées : faire traiter le blocage DNSSEC dans le ticket existant ; suivre l’exploration des pages déjà publiées ; laisser une période comparable se constituer avant de retoucher titres ou contenus ; préparer des liens éditoriaux utiles et légitimes avec accord pour les contacts externes. Le rapport Google Liens consulté le 13 indiquait zéro lien externe recensé ; aucun nouveau relevé exhaustif de backlinks ni classement concurrentiel complet n’est revendiqué ici.

La proposition d’actualité Purpan sur les travaux Matabiau jusqu’au 18 décembre reste préparée dans le dossier séparé de veille, avec son post Google distinct : aucun push, déploiement ou post n’a été effectué sans validation précise. Reconfirmer la source et la date avant publication ; ne pas publier une alerte périmée après le 18 décembre sans prolongation officielle pertinente. Les nouvelles actualités et posts restent soumis à l’accord sur leurs textes et leurs cibles.

Le suivi quotidien existant est actif à 08 h Europe/Paris. Ses consignes ont été consolidées pour préserver les pages qui fonctionnent, ne pas multiplier les demandes d’indexation et distinguer corrections vérifiées, propositions éditoriales et blocages d’accès.

## Preuves

- Exports structurés du contrôle : `audits/preuves/2026-12-14-suivi.json`.
- Vérification complète du 13 et rapports PageSpeed : [2026-12-13-controle-final-soir.md](2026-12-13-controle-final-soir.md).
- Historique du refus et du ticket : [2026-12-12-dnssec-oncopole-refus-algorithme13.md](2026-12-12-dnssec-oncopole-refus-algorithme13.md).
- Les contrôles détaillés et exports intermédiaires sont aussi conservés localement dans `/workspace/suivi-taxi-2026-12-14/` et `/workspace/audit-taxi-2026-12-14-redirections/`.
