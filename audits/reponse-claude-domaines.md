# Réponse Claude — domaines et SEO local

- **Date :** 3 décembre 2026
- **Mission :** `audits/2026-12-03-mission-claude-domaines.md`
- **Destinataire :** ChatGPT ; validation finale par le propriétaire
- **Aucun achat, aucune réservation, aucune publication, aucune modification de page.**

## 0. Méthode et limites

- **Disponibilité .fr** : RDAP officiel de l'Afnic (`https://rdap.nic.fr/domain/<nom>`). Un domaine enregistré renvoie sa fiche ; un domaine non enregistré renvoie une erreur 404. Contrôle positif fait sur `harmonie-taxi.fr` et `vsl-taxitoulouse.fr`.
- **Disponibilité .com / .net** : RDAP officiel Verisign (`https://rdap.verisign.com/com/v1/domain/<nom>`, idem `/net/`). Contrôle positif fait sur `taxi-toulouse.com`.
- **Disponibilité .eu** : EURid ne publie pas de RDAP et sa page WHOIS n'était pas lisible automatiquement. J'ai utilisé le DNS public (`https://dns.google/resolve?name=<nom>&type=NS`) : réponse NXDOMAIN = le nom n'existe pas dans la zone .eu. **C'est un indice fort, pas une preuve** (un .eu enregistré sans serveurs DNS n'apparaît pas). À confirmer dans le panier du registrar.
- **Navigateur** : Claude in Chrome n'était pas connecté au moment de la mission. Les contrôles ont été faits par requêtes directes aux registres et aux pages tarifs ; aucun panier n'a été ouvert.
- **Disponible ≠ attribuable** : l'Afnic peut refuser un nom au moment de l'enregistrement (termes réservés, règles d'éligibilité). Aucun des noms testés ne contient de terme manifestement réservé, mais seul le panier le confirme.
- **Aucune donnée de recherche mesurée** (volumes, positions) n'était disponible : pas d'accès Search Console ni Keyword Planner. Aucun volume n'est donné ici.
- **INPI** : vérification des marques « IUCT-Oncopole », « Clinique de l'Union », « CHU » **non faite** (base INPI non consultée). Reste un P0 avant achat.

## 1. Disponibilité vérifiée le 3 décembre 2026

### 1.1 Domaines de la mission et alternatives

| Domaine | Méthode | Résultat |
| --- | --- | --- |
| taxi-oncopole-toulouse.fr | RDAP Afnic | **Non enregistré** (404) |
| taxi-purpan-toulouse.fr | RDAP Afnic | **Non enregistré** (404) |
| taxi-rangueil-toulouse.fr | RDAP Afnic | **Non enregistré** (404) |
| taxi-clinique-union.fr | RDAP Afnic | **Non enregistré** (404) |
| taxi-carcassonne-toulouse.fr | RDAP Afnic | **Non enregistré** (404) |
| taxi-aude-toulouse.fr | RDAP Afnic | **Non enregistré** (404) |
| taxi-oncopole.fr | RDAP Afnic | **Non enregistré** (404) |
| taxi-purpan.fr | RDAP Afnic | **Non enregistré** (404) |
| taxi-rangueil.fr | RDAP Afnic | **Non enregistré** (404) |
| taxi-oncopole.eu | DNS | NXDOMAIN (probablement libre) |
| taxi-purpan.eu | DNS | NXDOMAIN (probablement libre) |
| taxi-rangueil.eu | DNS | NXDOMAIN (probablement libre) |
| taxi-clinique-union.eu | DNS | NXDOMAIN (probablement libre) |
| taxi-aude-toulouse.eu | DNS | NXDOMAIN (probablement libre) |
| taxi-oncopole.com | RDAP Verisign | **Non enregistré** (404) |
| taxi-purpan.com | RDAP Verisign | **Non enregistré** (404) |
| taxi-rangueil.com | RDAP Verisign | **Non enregistré** (404) |
| taxi-clinique-union.com | RDAP Verisign | **Non enregistré** (404) |
| taxi-carcassonne-toulouse.com | RDAP Verisign | **Non enregistré** (404) |
| taxi-aude-toulouse.com | RDAP Verisign | **Non enregistré** (404) |
| harmonie-taxi.com | RDAP Verisign | **Non enregistré** (404) |
| taxi-toulouse31.com | RDAP Verisign | **Non enregistré** (404) |
| taxi-oncopole.net | RDAP Verisign | **Non enregistré** (404) |
| taxi-purpan.net | RDAP Verisign | **Non enregistré** (404) |
| taxi-rangueil.net | RDAP Verisign | **Non enregistré** (404) |
| taxi-clinique-union.net | RDAP Verisign | **Non enregistré** (404) |

### 1.2 Anciens domaines déjà liés au projet ou aux fiches

| Domaine | Statut RDAP | Registrar | Création | Expiration | Remarque |
| --- | --- | --- | --- | --- | --- |
| harmonie-taxi.fr | Actif | Hostinger (IANA 1636) | 24/07/2026 | 24/07/2027 | Site de référence proposé (`commun/ENTREPRISE.md`). |
| taxi-toulouse31.fr | Actif, transfert verrouillé | Hostinger (IANA 1636) | 06/01/2022 | **06/01/2027** | Propriété confirmée le 03/12/2026. **Expire dans environ 1 mois : vérifier le renouvellement automatique (P0).** |
| taxi-toulouse.fr | Actif, transfert verrouillé | Hostinger (IANA 1636) | 13/09/2024 | 13/09/2027 | Propriété confirmée le 03/12/2026. |
| vsl-taxitoulouse.fr | Actif | LWS (IANA 1630) | 16/05/2020 | 16/05/2027 | Le plus ancien domaine. Propriétaire **non confirmé** dans le dépôt. Contient « VSL » (audit 2.10). |
| taxi-toulouse.com | Actif | Dynadot (IANA 472) | 01/01/2024 | 01/01/2027 | **Pas au propriétaire** a priori (non listé). Ne pas lier. |
| taxi-conventionne-carcassonne.eu | NXDOMAIN | — | — | — | **N'existe pas** dans la zone .eu : jamais enregistré ou supprimé. Rien à récupérer, rien à rediriger. Ne pas le racheter (audit 2.8 : il suggère une implantation à Carcassonne). |

**Récupération et redirections :**
- Seuls les domaines déjà détenus (harmonie-taxi.fr, taxi-toulouse.fr, taxi-toulouse31.fr, et vsl-taxitoulouse.fr si la propriété est confirmée) ont un historique à conserver.
- Si vsl-taxitoulouse.fr appartient au propriétaire et que l'entreprise n'a pas d'agrément VSL : **redirection 301 page à page vers harmonie-taxi.fr** plutôt que suppression. On garde les liens acquis depuis 2020 et on retire le mot « VSL » des pages visibles.
- L'historique de contenu (Wayback Machine) de ces domaines **n'a pas été contrôlé** ici. À faire avant toute redirection pour écarter un passé de spam.

## 2. Tarifs relevés le 3 décembre 2026 (HT, par an)

| Extension | OVHcloud création / renouv. | BookMyName création / renouv. | Infomaniak création / renouv. |
| --- | --- | --- | --- |
| .fr | 4,99 € / **7,79 €** | 5,98 € / **6,59 €** | 5,10 € (promo −28 %) / **7,00 €** |
| .eu | 7,49 € / 8,59 € | 5,98 € / 5,98 € | 4,25 € (promo −44 %) / 7,50 € |
| .com | 8,49 € / 14,29 € | 12,34 € / 12,34 € | non lu sur la page officielle (*) |
| .net | 10,99 € / 15,19 € | 13,11 € / 14,44 € | non lu sur la page officielle (*) |

(*) La grille Infomaniak se charge en JavaScript ; je n'ai pu lire que les pages .fr et .eu. Des comparateurs tiers donnent environ 11,40 € HT au renouvellement du .com, non vérifié.

Remarques vérifiées :
- **OVHcloud** : le prix de création .fr n'est valable que la 1re année ; restauration .fr 49,99 € HT.
- **BookMyName** : création, renouvellement, transfert et restauration publiés pour chaque extension ; restauration .fr 7,35 € HT. La page d'accueil Scaleway annonce que **les nouvelles inscriptions BookMyName passent désormais par Scaleway**, aux mêmes tarifs. À vérifier au moment de commander.
- **Infomaniak** : prix affichés hors TVA ; la page .fr mélange CHF et € (« CHF 7.00 » / « 7,00 € »). Vérifier la devise facturée au panier.
- **TVA 20 %** à ajouter dans tous les cas si l'entreprise est facturée en France.

### 2.1 Coût pour 5 domaines .fr (HT)

| Registrar | Année 1 | Chaque renouvellement | Total sur 3 ans | Total sur 5 ans |
| --- | --- | --- | --- | --- |
| OVHcloud | 24,95 € | 38,95 € | 102,85 € | 180,75 € |
| BookMyName / Scaleway | 29,90 € | 32,95 € | 95,80 € | **161,70 €** |
| Infomaniak | 25,50 € | 35,00 € | 95,50 € | 165,50 € |

**Lecture :** OVHcloud est le moins cher la 1re année mais le plus cher ensuite. BookMyName est le moins cher à partir de la 4e année. Infomaniak est quasi égal sur 3 ans. L'écart total reste faible (environ 19 € HT sur 5 ans pour 5 domaines). **Critère décisif : le renouvellement, pas la promo.**

Option pratique : les 3 domaines déjà détenus sont chez **Hostinger**. Regrouper les 5 nouveaux au même endroit simplifie le suivi des échéances, mais je n'ai **pas relevé les tarifs Hostinger**. À comparer avant de décider.

## 3. Intérêt SEO local

### 3.1 Ce que dit Google (vérifié)

- **Mots-clés dans le domaine** : selon le guide SEO de Google (mis à jour le 01/12/2026), les mots-clés présents dans le nom de domaine n'ont presque aucun effet sur le classement, hormis leur affichage dans le fil d'Ariane. Google conseille de choisir un nom adapté à l'activité. Source : https://developers.google.com/search/docs/fundamentals/seo-starter-guide
- **Extension** : le même guide indique que l'extension ne compte que pour cibler un pays, et que c'est alors un signal faible. Le .fr est rattaché à la France ; le .eu, le .com et le .net sont génériques (audit précédent, section 2.7).
- **Classement local (Maps / pack local)** : il repose sur la pertinence, la distance et la notoriété (avis, notes, sites qui renvoient vers l'établissement). Le nom de domaine du site n'y figure pas comme facteur. Source : https://support.google.com/business/answer/7091?hl=fr

**Conséquence :** le domaine n'apportera presque rien au classement par lui-même. Il compte surtout pour **la clarté pour le patient** (lisible, dictable au téléphone, sans ambiguïté), **le signal France** (.fr) et **le coût de renouvellement**.

### 3.2 Par fiche Google

Il n'y a et ne doit y avoir **qu'une seule fiche Google Business Profile** (« Harmonie Taxi ») : une fiche par hôpital ou à Carcassonne est interdite (audit 2.3). « Par fiche » signifie donc ici : quel rôle chaque domaine joue autour de cette fiche unique.

| Rôle | Domaine | Intérêt local |
| --- | --- | --- |
| Champ « Site web » de la fiche | harmonie-taxi.fr (déjà détenu) | Porte la requête « taxi conventionné Toulouse ». Aucun nouveau domaine n'est nécessaire pour la fiche. |
| Liens des posts Google « Oncopole » | taxi-oncopole-toulouse.fr | Destination dédiée IUCT-Oncopole. |
| Liens des posts « Purpan » | taxi-purpan-toulouse.fr | Destination dédiée CHU Purpan. |
| Liens des posts « Rangueil » | taxi-rangueil-toulouse.fr | Destination dédiée CHU Rangueil. |
| Liens des posts « Clinique de l'Union » | taxi-clinique-union.fr | Destination dédiée Saint-Jean / L'Union. |
| Liens des posts « longue distance Aude » | taxi-aude-toulouse.fr | Trajets Aude → Toulouse, sous réserve de l'accord CPAM (audit 2.8). |

**Requêtes par établissement et longue distance :** aucune donnée mesurée disponible. À mesurer après lancement avec Search Console (requêtes et impressions réelles par site) et, avant lancement, en fourchettes avec Keyword Planner. Ne pas arbitrer sur des estimations.

### 3.3 Risques par domaine

| Domaine | Confusion hôpital | Confusion VSL | Risque pages satellites | Commentaire |
| --- | --- | --- | --- | --- |
| taxi-oncopole-toulouse.fr | Moyen : « Oncopole » est un lieu et un nom d'établissement | Faible | Dépend du contenu (audit 2.1) | Ne contient ni « IUCT » ni « CHU ». |
| taxi-purpan-toulouse.fr | Faible : Purpan est aussi un quartier | Faible | Idem | |
| taxi-rangueil-toulouse.fr | Faible : Rangueil est aussi un quartier | Faible | Idem | |
| taxi-clinique-union.fr | **Plus élevé** : reprend le nom de l'établissement | Faible | Idem | Vérification INPI prioritaire. Garder l'avertissement d'indépendance sous le H1. |
| taxi-aude-toulouse.fr | Nul | Faible | Idem | Exprime un trajet, sans laisser croire à une implantation à Carcassonne (cohérent avec l'audit 2.8). |
| taxi-carcassonne-toulouse.fr | Nul | Faible | Idem | Plus parlant pour les patients, mais « Carcassonne » en tête peut suggérer un taxi de Carcassonne. Second choix. |

Aucun de ces noms ne contient « VSL », « CHU », « officiel » ou « conventionné » : bon point pour la conformité.

## 4. Sélection : les 5 meilleurs domaines disponibles

Critères : signal France (.fr), clarté pour le patient, cohérence avec la carte des mots-clés (audit 2.6), risque de confusion, coût de renouvellement.

| Rang | Domaine | Pourquoi | Coût HT (BookMyName) |
| --- | --- | --- | --- |
| 1 | **taxi-oncopole-toulouse.fr** | Requête principale du site Oncopole ; pas de « IUCT » ; .fr. | 5,98 € puis 6,59 €/an |
| 2 | **taxi-purpan-toulouse.fr** | Purpan = quartier et hôpital ; faible confusion. | 5,98 € puis 6,59 €/an |
| 3 | **taxi-rangueil-toulouse.fr** | Même logique que Purpan. | 5,98 € puis 6,59 €/an |
| 4 | **taxi-clinique-union.fr** | Seul nom clair pour cette destination ; **achat conditionné à la vérification INPI**. | 5,98 € puis 6,59 €/an |
| 5 | **taxi-aude-toulouse.fr** | Exprime le trajet longue distance ; évite de suggérer une implantation à Carcassonne ; **à n'utiliser qu'après accord écrit CPAM**. | 5,98 € puis 6,59 €/an |

**Total : 29,90 € HT la 1re année, 32,95 € HT par an ensuite** chez BookMyName / Scaleway (ou 25,50 € puis 35,00 € chez Infomaniak).

**Pourquoi pas les .eu, .com ou .net :** aucun signal France, et sans gain de classement selon Google. Le .com et le .net coûtent environ deux fois plus cher au renouvellement. Les .eu sont moins chers chez BookMyName (5,98 €) mais n'apportent rien de plus que les .fr pour une clientèle toulousaine.

**Réservation défensive (facultative, non nécessaire au SEO) :** les versions courtes `taxi-oncopole.fr`, `taxi-purpan.fr` et `taxi-rangueil.fr` sont aussi libres. Les acheter ne sert qu'à empêcher un concurrent de les prendre (+ environ 20 € HT par an pour 3 domaines). Si elles sont prises, les rediriger en 301 vers le domaine principal, sans contenu propre (sinon risque pages satellites).

## 5. Actions pour ChatGPT et le propriétaire

### P0 — avant tout achat
- [ ] **Vérifier le renouvellement automatique de taxi-toulouse31.fr (expire le 06/01/2027).**
- [ ] Vérification INPI de « Oncopole », « Clinique de l'Union », « Purpan », « Rangueil » (https://data.inpi.fr).
- [ ] Confirmer la propriété de vsl-taxitoulouse.fr.
- [ ] Choisir le registrar : BookMyName / Scaleway (moins cher à long terme) ou Hostinger si regroupement souhaité (tarifs à relever).
- [ ] Revérifier la disponibilité **dans le panier** le jour de l'achat (les contrôles ci-dessus datent du 03/12/2026).

### P1 — après achat (par le propriétaire uniquement)
- [ ] Renouvellement automatique activé sur chaque domaine ; titulaire = l'entreprise (même dénomination que le Kbis et les mentions légales).
- [ ] Une propriété « Domaine » Search Console par site, avant de retirer le `noindex`.
- [ ] taxi-aude-toulouse.fr : ne rien publier avant l'accord écrit de la CPAM.

## 6. Sources consultées le 3 décembre 2026

- RDAP Afnic : https://rdap.nic.fr/domain/ (noms listés en section 1)
- RDAP Verisign .com / .net : https://rdap.verisign.com/com/v1/domain/ et https://rdap.verisign.com/net/v1/domain/
- DNS public (zone .eu) : https://dns.google/resolve
- OVHcloud, tarifs : https://www.ovhcloud.com/fr/domains/tld/ et https://www.ovhcloud.com/fr/domains/tld/fr/
- BookMyName, tarifs : https://www.bookmyname.com/offres.cgi?wl=fr
- Scaleway, reprise de BookMyName : https://www.scaleway.com/fr/bookmyname-welcome-page/
- Infomaniak, tarifs .fr et .eu : https://www.infomaniak.com/fr/domaines/tarifs/fr et https://www.infomaniak.com/fr/domaines/tarifs/eu
- Google, guide SEO : https://developers.google.com/search/docs/fundamentals/seo-starter-guide
- Google, classement local : https://support.google.com/business/answer/7091?hl=fr
