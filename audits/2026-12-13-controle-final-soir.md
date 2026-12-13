# Contrôle des cinq sites — 13 décembre 2026, vers 22 h UTC

Périmètre : Oncopole, Purpan, Rangueil, Clinique de l’Union et Carcassonne vers Toulouse. Branche `refonte` uniquement. Aucun changement de contenu ou de configuration de production n’a été nécessaire pendant cette reprise : les corrections déjà publiées passent les contrôles ci-dessous. Aucune administration d’Harmonie Taxi, aucune recréation de la fiche supprimée de la Clinique de l’Union.

## 🟢 Publication et qualité technique vérifiées

- `git fetch origin refonte` confirme le même commit local et distant : `83d3c911f49bdd414eb65b5a1bae066dea958e8e`. Aucun travail de tiers plus récent n’a été remplacé.
- Contrôle public complet exécuté avec le script existant `deployment/check_sites.py --public` : **129 URL conformes** au code de `refonte` — Purpan 33, Carcassonne 18, Oncopole 30, Rangueil 26, Union 22.
- Contrôles : HTML public conforme à la version locale, réponses 200, canoniques, titres/descriptions présents, H1, JSON-LD parseable, correspondance des FAQ visibles, liens/ancres/ressources locales, numéros d’appel, cohérence des sitemaps et des pages indexables, robots.txt, clé publique IndexNow et vraie réponse 404. Absence de `X-Robots-Tag: noindex` sur les URL indexables ; les pages 404 conservent leur exclusion volontaire.
- Les cinq variantes `https://www…` et `http://…` aboutissent à l’accueil HTTPS sans www, en réponse finale 200. Ce contrôle confirme la destination ; il ne requalifie pas les codes intermédiaires de redirection.
- L’interdiction des termes VSL/ambulance dans les contenus de Carcassonne est conservée. Le contrôle automatisé ne constitue pas une nouvelle vérification juridique indépendante de toutes les mentions légales.
- Les cinq guides illustrés et le comparatif restent ceux du commit de contenu `79f35d15fdd9bcb81c54311c2eaa30110a3e936b`, dont le [déploiement 49053647865](https://github.com/harmonietaxi31-cell/sites-taxi/actions/runs/49053647865) avait réussi. Les textes explicatifs propres à chaque destination et la source nationale Ameli sont conservés.

## 🟢 Vitesse après ajout des illustrations

Nouvelles analyses **PageSpeed Insights officielles**, sur les pages effectivement modifiées, le 13 décembre entre 22 h 00 et 22 h 03 UTC. Mode mobile, Moto G Power simulé, 4G lente, Lighthouse 13.7.0. Il s’agit de mesures de laboratoire, pas de Core Web Vitals terrain ni de positions Google.

| Page mesurée | Performance | FCP | LCP | TBT | CLS | Speed Index |
|---|---:|---:|---:|---:|---:|---:|
| Préparation Oncopole | 100 | 0,905 s | 0,905 s | 0 ms | 0 | 1,478 s |
| Préparation Purpan | 100 | 0,901 s | 0,901 s | 0 ms | 0 | 0,901 s |
| Préparation Rangueil | 100 | 1,508 s | 1,508 s | 0 ms | 0 | 1,508 s |
| Préparation Clinique de l’Union | 100 | 0,903 s | 0,903 s | 0 ms | 0 | 0,939 s |
| Préparation Carcassonne | 100 | 0,902 s | 0,902 s | 0 ms | 0 | 1,186 s |
| Comparatif VSL/taxi conventionné Oncopole | 100 | 1,527 s | 1,527 s | 0 ms | 0 | 1,527 s |

Les six rapports donnent également 100 en accessibilité, bonnes pratiques et SEO automatisés. Ces notes ne couvrent pas tous les contrôles manuels et ne garantissent pas le classement. Tous affichent « No Data » pour les données d’utilisateurs réels. Le TBT ne remplace pas l’INP terrain. Aucun nouveau changement de bibliothèque, de police ou de script n’est justifié par ces résultats.

Liens exacts des rapports lus :

- [Oncopole](https://pagespeed.web.dev/analysis/https-taxi-oncopole-top-preparer-le-transport/m2uhpuei858u9x0wjwj9td?form_factor=mobile)
- [Purpan](https://pagespeed.web.dev/analysis/https-taxi-purpan-top-preparer-le-transport/4ew1ji83htx5fzro0f4et4?form_factor=mobile)
- [Rangueil](https://pagespeed.web.dev/analysis/https-taxi-rangueil-top-preparer-le-transport/mynhyi3vfzpwtxyydgc7vz?form_factor=mobile)
- [Clinique de l’Union](https://pagespeed.web.dev/analysis/https-taxi-clinique-union-top-preparer-le-transport/48ngtfi315vhuc2tbngqtl?form_factor=mobile)
- [Carcassonne](https://pagespeed.web.dev/analysis/https-taxi-carcassonne-toulouse-top-preparer-le-transport/6ttth33tnbu4ey2ozwzxmh?form_factor=mobile)
- [Comparatif Oncopole](https://pagespeed.web.dev/analysis/https-taxi-oncopole-top-vsl-taxi-conventionne-toulouse/ov4ixzsq14ubep5zjqmqc5?form_factor=mobile)

## 🟢 Connexion Search Console ; 🟡 indexation en cours

Les cinq propriétés domaine sont disponibles via Windsor. Les cinq sitemaps ont un enregistrement identifiable et remontent sans erreur ni avertissement. Dernier téléchargement remonté pour Oncopole : **13 décembre à 19 h 27 min 42 s UTC** ; les quatre autres datent du 12 décembre. Le champ `submitted` du connecteur n’est pas assimilé à un nombre de pages indexées ; le nombre exact d’URL actuelles a été contrôlé dans les sitemaps publics.

Le rapport Oncopole « Exclue par la balise noindex » reste sur **validation commencée le 12 décembre, 15 pages concernées**. Les exemples affichent une dernière exploration ancienne, le 8 décembre. Le courriel Google du 12 décembre à 23 h 02 UTC confirme le début de validation ; aucun message de fin n’a été trouvé. Aucun redémarrage de cette validation n’a été effectué.

Le nouveau comparatif `https://taxi-oncopole.top/vsl-taxi-conventionne-toulouse/` était encore inconnu de l’index Google au moment de l’inspection. Une demande d’indexation a été faite **une seule fois pendant cette reprise**. Après son test d’admissibilité, Google a confirmé : **« Indexation demandée — Cette URL a été ajoutée à une file d’attente d’exploration prioritaire »**. Il n’est donc pas encore confirmé indexé. Ne pas répéter la demande pour tenter de gagner une priorité.

### Visibilité disponible, du 5 au 11 décembre inclus

Requête Windsor du 1er au 12 décembre : les lignes disponibles vont du 5 au 11. Aucun résultat du 12 ou du 13 n’est inventé. Positions agrégées pondérées par impressions à partir des moyennes journalières renvoyées, donc approximatives en raison de leurs arrondis ; jamais sommées.

| Site | Impressions | Clics | Position moyenne approximative |
|---|---:|---:|---:|
| Clinique de l’Union | 55 | 4 | 1,91 |
| Carcassonne vers Toulouse | 42 | 2 | 18,57 |
| Oncopole | 25 | 1 | 4,04 |
| Rangueil | 19 | 0 | 5,74 |
| Purpan | 8 | 1 | 7,63 |
| **Total** | **149** | **8** | — |

Ces positions couvrent les requêtes observées de chaque site ; elles ne prouvent pas ces rangs sur « taxi conventionné Toulouse ». Faible volume. Les résultats s’arrêtent avant les modifications du 13 décembre : aucune hausse ne leur est attribuée. La fenêtre exacte des statistiques communiquées par le propriétaire le 10 décembre n’étant pas établie ici, aucune comparaison de croissance avec une période différente n’est fabriquée.

## 🟢 Liens enregistrés dans quatre fiches ; 🟡 publication à distinguer

Lecture via le connecteur Google Business Profile, sans écriture :

| Fiche active identifiée | Champ Site Web relu | État remonté |
|---|---|---|
| Taxi IUCT Oncopole | https://taxi-oncopole.top/ | URL correcte ; indicateur de modification en attente non renseigné |
| Taxi Hôpital Purpan VSL | https://taxi-purpan.top/ | URL correcte ; indicateur de modification en attente non renseigné |
| Taxi Hôpital Rangueil VSL | https://taxi-rangueil.top/ | URL correcte ; indicateur de modification en attente non renseigné |
| Taxi Carcassonne – Direction Toulouse Uniquement | https://taxi-carcassonne-toulouse.top/ | URL correcte ; indicateur global `has_pending_edits=True` |
| Clinique de l’Union | — | Fiche supprimée volontairement ; site conservé ; aucune recréation ni reconnexion |

Un indicateur nul n’est pas interprété comme une certification de publication. L’indicateur de Carcassonne n’identifie pas le champ concerné. L’affichage indépendant des quatre liens sur les fiches publiques n’a pas été recontrôlé pendant cette reprise : les valeurs ci-dessus sont celles de la gestion des fiches, pas une preuve d’affichage public. Aucun autre champ, nom, horaire, catégorie ou service n’a été modifié.

## 🟡 DNSSEC Oncopole : blocage OVH confirmé

Google DNS et Cloudflare DNS renvoient :

- NS `gemma.ns.cloudflare.com` et `jarred.ns.cloudflare.com` ;
- trois MX OVH conservés : priorités 1 / 5 / 100 vers `mx1.mail.ovh.net`, `mx2.mail.ovh.net`, `mx3.mail.ovh.net` ;
- SPF `v=spf1 include:mx.ovh.com -all` conservé, ainsi que le TXT de vérification Google ;
- DNSKEY Cloudflare 257/3/13 toujours publiée ;
- **aucun DS** au parent, réponse DNS de statut 0, réponse négative authentifiée `AD=true`. Cela confirme l’absence de DS, pas une chaîne DNSSEC complète pour le domaine.

Les essais directs vers le serveur du registre `.top`, `a.zdnscloud.com`, ont expiré en UDP ; l’essai TCP a été refusé. L’absence de DS est donc confirmée par les deux résolveurs publics, sans prétendre avoir obtenu une nouvelle réponse directe du registre depuis cet environnement.

Le portail support OVH a été ouvert avec la session autorisée. Ticket unique **CS17369096**, créé le 13 décembre à 01 h 54 min 54 s heure du portail : toujours **« Nouveau »**, aucune réponse d’un conseiller dans l’activité. Gmail ne contient que son accusé de réception. Le message technique initial est présent et décrit le refus `13 is not supported by registry`, l’ancienne clé 1366 et la nouvelle clé Cloudflare. Aucun second ticket, relance en doublon ou réintroduction de l’ancienne clé.

DS Cloudflare attendu, à revérifier avec la clé publiée au moment où OVH répondra :

`2371 13 2 7337E8A4B66D8605F8A064356295209EE5DA9FD64D2B271C721643409E372EFE`

Ne pas déclarer DNSSEC terminé avant acceptation au registre et validation publique de la chaîne. Le blocage restant dépend du support OVH, pas d’une nouvelle autorisation du propriétaire à ce stade.

## ⚪ Accès et limites ; 🟠 développement SEO ultérieur

Le jeton Cloudflare du processus local retourne encore HTTP 401 « Invalid API Token ». Ce n’est pas le secret GitHub utilisé par le déploiement réussi et cela ne remet pas en cause les 129 pages publiées vérifiées. Aucune nouvelle clé n’a été demandée puisque la publication existante et le contrôle OVH restent accessibles. Aucun secret n’a été copié dans ce rapport.

Les backlinks tiers ne sont pas créés automatiquement : le rapport Liens consulté plus tôt le 13 décembre indiquait zéro lien externe recensé par Google sur chacun des cinq sites, sans constituer un inventaire exhaustif du Web. Aucune nouvelle collecte exhaustive de liens ni analyse concurrentielle générale n’est revendiquée pour cette reprise. Les priorités suivantes sont des liens éditoriaux pertinents et une mesure par requête sur des fenêtres identiques, sans changements quotidiens de titres ni promesses de classement.

## Suite nécessaire

1. Lire la première réponse utile du ticket OVH existant, puis appliquer uniquement la procédure DNSSEC compatible et autorisée ; vérifier DS et validation publique avant clôture.
2. Attendre la fin de validation Google des 15 pages et l’exploration du nouveau comparatif ; alerter sur un refus ou un nouveau blocage réel, sans soumissions répétées.
3. Contrôler l’évolution de Carcassonne et les liens publics dès qu’une source de vérification indépendante est accessible ; ne pas assimiler l’enregistrement à la publication.
4. Conserver les nouvelles mesures datées. Ne pas relancer des tests identiques sur cette version sans changement, échec ou préoccupation nouvelle.

Les preuves techniques de cette reprise sont conservées dans `/workspace/audit-taxi-2026-12-13/reprise-connexion/`. Une sauvegarde de la branche, `sites-taxi-refonte-20261213-soir.bundle`, a été recréée dans `/workspace/audit-taxi-2026-12-13/` ; `git bundle verify` confirme une histoire complète et une archive valide. Elle est régénérée après la dernière mise à jour documentaire pour inclure ce rapport.
