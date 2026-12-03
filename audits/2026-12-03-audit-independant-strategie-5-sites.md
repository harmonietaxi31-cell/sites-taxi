# Audit technique indépendant – stratégie 5 sites

- **Date :** 3 décembre 2026
- **Auteur :** Claude (consultant technique et auditeur indépendant)
- **Destinataire :** ChatGPT, responsable principal du projet et de la stratégie SEO
- **Validation finale :** le propriétaire, Harmonie Taxi
- **Dépôt audité :** `harmonietaxi31-cell/sites-taxi`, commit `cbb6d46` (branche `main`) et commit `c77408c` (branche `refonte`, voir section 1 bis)

---

## 0. Cadre de cet audit

La stratégie retenue est de **conserver cinq sites distincts** avec un référencement local et médical poussé. Cet audit ne la remet pas en cause. Il indique, pour chaque problème, ce qui est interdit, recommandé ou risqué, et propose une solution compatible avec les cinq sites.

Chaque constat est classé ainsi :

| Code | Signification | Conséquence si ignoré |
| --- | --- | --- |
| **[INTERDIT]** | Interdiction officielle écrite (règle Google, loi, convention CPAM) | Sanction possible : action manuelle, suspension de fiche, amende, déconventionnement |
| **[RECOMMANDÉ]** | Recommandation officielle de Google ou d'un organisme, sans interdiction | Perte de performance, pas de sanction |
| **[RISQUE]** | Risque potentiel déduit, non écrit comme règle | Dépend de l'exécution |
| **[PRÉFÉRENCE]** | Choix personnel de l'auditeur | Aucun ; ChatGPT décide |

Chaque fait est aussi marqué **(vérifié)** si je l'ai constaté dans le code ou sur une source citée, ou **(supposé)** sinon.

Les notes de l'audit précédent restent valables pour l'**état actuel** du code (Oncopole 29, Purpan 29, Rangueil 29, Clinique de l'Union 28, Carcassonne 21 sur 100). Elles ne jugent pas la stratégie à 5 sites, seulement l'exécution actuelle.

---

## 1. Constats sur le code actuel (vérifiés)

- 5 fichiers `index.html` de 2,7 à 2,8 Ko, 131 à 137 mots visibles chacun.
- **91 à 95 % de texte identique** entre deux sites (mesure mot à mot).
- `<meta name="robots" content="noindex,follow">` sur les 5 pages.
- Numéro `+33672877126` partout ; différent de vsl-taxitoulouse.fr (05 61 84 96 81) et d'un ancien annuaire (06 24 79 23 04).
- Aucune adresse, aucun horaire, aucun SIREN, aucune mention légale, aucun JSON-LD, aucune canonical, aucun Open Graph, aucun favicon, aucun `robots.txt`, `sitemap.xml` ni page 404.
- Texte provisoire visible : « Mentions légales complètes et coordonnées locales à vérifier avant publication ».
- Images hébergées sur postimg.cc ; image principale en `loading="lazy"`, sans `width`/`height` ; 5 logos différents.
- Carcassonne : aucune image, title de 71 caractères, description de 169 caractères avec « sur réservation » répété.
- Points positifs : avertissement d'indépendance vis-à-vis des hôpitaux, distinction taxi conventionné / VSL correcte, HTML léger sans dépendance.

### 1 bis. Mise à jour : état de la branche `refonte` (commit `c77408c`)

Contrôlé le 3 décembre 2026 après les commits « Enrichir les informations patients et CPAM ».

**Progrès constatés (vérifiés)**

- Une section par établissement avec un lien vers la source officielle (iuct-oncopole.fr, chu-toulouse.fr, page d'accès de la Clinique de l'Union sur ramsaysante.fr, ameli.fr) et l'URL en commentaire HTML. Bonne pratique.
- Les taux de remboursement cités (55 % ou 100 % selon les droits) sont conformes à la page ameli.fr consultée le 3 décembre 2026.
- La mention « taxi conventionné, pas VSL » est explicite. Conforme au `audits/README.md`.
- Title raccourcis (« Taxi conventionné Oncopole Toulouse »).
- Le volume de texte passe d'environ 130 à 270 mots par site.

**Problèmes restants ou nouveaux**

| Constat (vérifié) | Classement | Solution |
| --- | --- | --- |
| Similarité de texte entre deux sites : **84 à 88 %** (contre 91 à 95 % avant). Le bloc « Taxi conventionné, prescription et remboursement CPAM » est identique mot pour mot sur les 5 sites. | [RISQUE] pages satellites (2.1) | Garder un seul paragraphe CPAM commun de 80 mots maximum et rédiger le reste spécifiquement pour chaque établissement : types de soins, retours après traitement, fréquence des séances. Objectif : moins de 40 %. |
| Les 5 sites renvoient vers `taxi-toulouse.fr` et `taxi-toulouse31.fr` (« Taxi classique à Toulouse »). Le propriétaire de ces domaines n'est pas identifié ; un « Taxi Toulouse 31 » existe dans les annuaires à une autre adresse (9 rue Henri Douvillé). | Si ces sites **vous appartiennent** : [RISQUE] réseau de liens (2.2). S'ils **ne vous appartiennent pas** : [PRÉFÉRENCE] forte, vous envoyez vos visiteurs chez d'autres taxis. | Le propriétaire confirme à qui appartiennent ces domaines. S'ils sont à lui : les citer depuis une seule page « Nos autres services » et les déclarer dans les mentions légales. Sinon : retirer les liens. |
| Le texte dit que le transport partagé « peut être proposé ». Pour ameli.fr, le taxi ou VSL est **partagé par défaut**, sauf contre-indication médicale. Une circulaire CNAM de 2025 (CIR-5/2025) prévoit en outre une minoration du remboursement et la perte du tiers payant si le patient refuse sans motif. | [RISQUE] information inexacte sur un sujet médical | Reformuler : « Le transport est partagé par défaut, sauf contre-indication médicale. En cas de refus, le remboursement peut être minoré. » Source : https://www.ameli.fr/assure/remboursements/rembourse/frais-transport |
| `noindex` toujours présent ; mentions légales, adresse, JSON-LD, canonical, images internes toujours absents ; texte « à vérifier avant publication » toujours visible. | Voir sections 2.11 à 2.15 | Inchangé : P0 de la section 6. |

**Notes mises à jour (barème inchangé)**

| Site | Avant (`cbb6d46`) | Branche `refonte` (`c77408c`) | Écart |
| --- | --- | --- | --- |
| oncopole | 29 | 35 | +6 (contenu +3, on-page +2, confiance +1) |
| purpan | 29 | 35 | +6 |
| rangueil | 29 | 35 | +6 |
| clinique-union | 28 | 35 | +7 (source d'accès officielle précise) |
| carcassonne | 21 | 25 | +4 (le risque CPAM n'est pas traité) |

---

## 2. Registre des risques et solutions compatibles avec 5 sites

### 2.1 Pages satellites (doorway abuse)

- **Classement : [INTERDIT]** si les sites sont des intermédiaires créés pour se positionner sur des requêtes proches. **[RISQUE]** élevé en l'état.
- **Règle (vérifiée) :** les politiques anti-spam de Google citent comme abus le fait d'avoir plusieurs noms de domaine ou pages ciblant des villes ou régions et menant l'utilisateur vers une seule page, ou plusieurs sites avec de légères variations. Source : https://developers.google.com/search/docs/essentials/spam-policies (mise à jour du 23/11/2026).
- **Ce qui n'est pas interdit :** avoir plusieurs sites. L'interdiction vise des sites peu utiles qui servent d'étape vers une autre destination.
- **Constat (vérifié) :** 5 sites quasi identiques, mêmes H2, même texte, même numéro. C'est aujourd'hui le profil type.
- **Solution pour garder 5 sites :**
  1. Chaque site doit être **une destination complète en soi** : le patient y trouve tout ce qu'il lui faut pour l'établissement concerné et peut réserver directement depuis le site, sans être renvoyé vers un autre site.
  2. **Au moins 60 % de contenu propre** à chaque site ; similarité de texte inférieure à 40 % entre deux sites (contrôle automatisable, voir section 5).
  3. **Plusieurs pages par site** (3 à 6) plutôt qu'une page unique, par exemple accueil, « Vos soins à [établissement] », « Prise en charge CPAM », « Questions fréquentes », « Mentions légales ».
  4. Contenu fondé sur des informations réelles et sourcées : services présents sur le site hospitalier, organisation des transports en série, contraintes de dépose, temps de trajet depuis les quartiers desservis.
  5. Pas de gabarit textuel commun en dehors du bloc légal et du bloc de coordonnées.

### 2.2 Réseau de liens entre les 5 sites

- **Classement : [INTERDIT]** pour les liens destinés à manipuler le classement (rubrique « link spam » de la même page Google). **[RISQUE]** pour un pied de page reliant systématiquement les 5 domaines.
- **Solution :** chaque site mentionne l'entreprise et peut renvoyer vers les autres **depuis une seule page** (« Nos autres destinations » ou « À propos »), avec des ancres descriptives naturelles. Pas de bloc de 4 liens à mots-clés exacts sur chaque page.

### 2.3 Fiche Google Business Profile

- **Classement : [INTERDIT]** : une seule fiche par établissement ; pas de fiche par spécialité ; pas d'adresse virtuelle ou domiciliée ; nom réel sans mots-clés de service ni de lieu ; zone desservie d'environ 2 heures maximum. Le non-respect peut entraîner la suspension (vérifié). Source : https://support.google.com/business/answer/3038177?hl=fr
- **Conséquence pour 5 sites :** une seule fiche « Harmonie Taxi ». Une fiche par hôpital ou une fiche Carcassonne est exclue.
- **Solution :**
  1. Choisir **un site de référence** pour le champ « Site web » de la fiche. Il doit présenter toute l'entreprise et cibler « taxi conventionné Toulouse ». Ce peut être l'un des 5 sites ou un site de marque (par exemple vsl-taxitoulouse.fr, une fois le mot « VSL » retiré). Décision : ChatGPT.
  2. Les 4 autres sites sont rattachés à la même entité par le même nom, le même numéro et le même identifiant JSON-LD (`@id`), avec `sameAs`.
  3. Les posts Google (« Actualités ») peuvent contenir un lien : publier régulièrement un post par établissement desservi, avec un lien vers le site correspondant. **[RECOMMANDÉ]** par l'usage, autorisé par Google. **(Supposé : vérifier le format des posts dans l'interface au moment de publier.)**
  4. La description de la fiche ne doit contenir **aucun lien** (vérifié, règle Google).

### 2.4 Nom de la fiche et noms des concurrents

- **Classement : [INTERDIT]** : nom de fiche avec mentions de services ou de lieux (« Taxi VSL Toulouse … Conventionné »).
- **Constat (vérifié, annuaires) :** plusieurs concurrents le font.
- **Solution :** garder « Harmonie Taxi ». Les mots-clés vont dans la catégorie, les services, la description et les posts. Les noms abusifs des concurrents peuvent être signalés via « Proposer une modification » dans Maps.

### 2.5 Contenu dupliqué entre les sites

- **Classement : [RISQUE]** (filtrage : Google n'affiche qu'une version) et **[RECOMMANDÉ]** (contenu original et utile). Hors cas manipulatoire, la duplication n'est pas en soi une interdiction (supposé, non cité ici).
- **Solution :** voir 2.1. Les blocs communs autorisés sont les coordonnées, les mentions légales et un paragraphe CPAM générique de 80 mots maximum. Tout le reste est réécrit par site.

### 2.6 Cannibalisation entre les sites

- **Classement : [RISQUE]**.
- **Solution :** une **carte des mots-clés** stricte, une requête principale par site :

| Site | Requête principale | Requêtes secondaires | À ne pas viser |
| --- | --- | --- | --- |
| Site de référence (fiche Google) | taxi conventionné Toulouse | transport médical assis Toulouse, taxi CPAM Toulouse, Toulouse Nord / Borderouge | noms d'hôpitaux en H1 |
| oncopole | taxi Oncopole / taxi IUCT-Oncopole | taxi radiothérapie Toulouse, taxi chimiothérapie Toulouse | « taxi conventionné Toulouse » seul en title |
| purpan | taxi Purpan / taxi CHU Purpan | taxi hôpital Purpan, taxi Pierre-Paul Riquet (si pertinent et sourcé) | idem |
| rangueil | taxi Rangueil / taxi hôpital Rangueil | taxi Larrey (si desservi), taxi CHU Rangueil | idem |
| clinique-union | taxi Clinique de l'Union / taxi Saint-Jean | taxi L'Union, taxi maternité Clinique de l'Union | idem |
| carcassonne | voir 2.8 | | |

Tous les volumes de recherche sont **estimés, non mesurés**. Les mesurer avec Google Keyword Planner (gratuit avec un compte Ads, en fourchettes) puis avec Search Console après lancement.

### 2.7 Domaines .eu

- **Classement : [RECOMMANDÉ] / [PRÉFÉRENCE]**. Aucune interdiction.
- **Fait (vérifié) :** Google traite le .eu comme un domaine générique (comme .com), sans signal géographique ; le .fr est rattaché à la France. Source : https://developers.google.com/search/docs/specialty/international/managing-multi-regional-sites (mise à jour du 10/12/2025).
- **Impact :** limité pour le pack local Maps, qui repose surtout sur la fiche Google (pertinence, distance, notoriété ; vérifié : https://support.google.com/business/answer/7091?hl=fr). Plus sensible pour les résultats web classiques.
- **Coût (vérifié le 03/12/2026) :** .eu chez Spaceship à 5,68 $ à l'achat et au renouvellement, soit 28,40 $ par an pour 5 domaines. TVA et frais de change possibles au paiement (supposé ; vérifier le panier).
- **Solution si les .eu sont conservés :** `lang="fr"`, adresse et numéro français visibles, JSON-LD avec `areaServed` à Toulouse, liens depuis des sources locales (annuaires, partenaires). Option : acheter plus tard les équivalents .fr et les rediriger en 301 vers les .eu, ou l'inverse. Décision : ChatGPT.

### 2.8 Site Carcassonne

- **Classement : [INTERDIT] côté CPAM, pas côté Google.** Depuis la convention-cadre 2025, un taxi conventionné doit démontrer que **la majorité** de ses transports pris en charge par l'Assurance Maladie est réalisée dans la zone de son ADS, sous peine de sanctions pouvant aller jusqu'au déconventionnement (vérifié : question écrite AN n° 10189, JO du 07/10/2025, https://www.assemblee-nationale.fr/dyn/17/questions/QANR5L17QE10189.pdf).
- **Côté Google : [INTERDIT]** de créer une fiche ou une adresse à Carcassonne sans local réel.
- **Ce qui reste possible :** une activité minoritaire hors zone, sur réservation.
- **Solution pour garder le site :**
  1. Positionner le site sur le besoin réel : « patients de l'Aude suivis dans un établissement toulousain », trajets longue distance **sur réservation**, avec un exploitant toulousain clairement identifié.
  2. Ne jamais laisser entendre une implantation à Carcassonne (pas d'adresse, pas de « taxi Carcassonne » en H1).
  3. Afficher la caisse de conventionnement et la commune de stationnement dans les mentions légales.
  4. Obtenir **avant publication** une confirmation écrite de la CPAM de Haute-Garonne sur la prise en charge de ces trajets (patients relevant de la CPAM de l'Aude, tiers payant, règle des 50 %).
  5. Suivre la part de ces trajets dans l'activité conventionnée.
- Le domaine `taxi-conventionne-carcassonne.eu` suggère une implantation locale. **[RISQUE]** de confusion pour l'utilisateur et la CPAM. Option : un nom évoquant le trajet, par exemple « taxi Aude–Toulouse » (disponibilité non vérifiée).

### 2.9 Noms d'hôpitaux dans les domaines et les titres

- **Classement : [RISQUE]** (confusion, éventuel droit des marques). Aucune interdiction Google.
- **Constat :** « IUCT-Oncopole », « CHU », « Clinique de l'Union » sont des noms d'établissements. Un dépôt de marque n'a pas été vérifié (supposé ; vérifier sur https://data.inpi.fr).
- **Solution :**
  1. Avertissement d'indépendance **sous le H1**, pas seulement en pied de page.
  2. Aucun logo, aucune photo de façade, aucune charte graphique d'établissement.
  3. Jamais « officiel », « partenaire », « agréé par » l'hôpital.
  4. Formulation « Taxi conventionné **pour** l'IUCT-Oncopole », plutôt que « Taxi de l'Oncopole ».
  5. Vérification INPI des 4 noms avant achat des domaines.

### 2.10 Mention « VSL »

- **Classement : [RISQUE] légal** (pratique commerciale potentiellement trompeuse) si l'entreprise n'a pas d'agrément VSL ; ce n'est pas une règle Google.
- **Constat (vérifié) :** les 5 nouveaux sites sont corrects ; le site existant vsl-taxitoulouse.fr, la page Facebook et des annuaires utilisent « VSL ».
- **Solution :** garder la formulation actuelle des 5 sites ; corriger vsl-taxitoulouse.fr, la page Facebook et les annuaires si l'agrément n'existe pas.

### 2.11 Mentions légales

- **Classement : [INTERDIT]** de publier sans elles (obligation légale française, LCEN).
- **Contenu requis (vérifié) :** identité de l'éditeur (dénomination, forme, siège, RCS, contact), directeur de la publication, hébergeur (nom, adresse, téléphone, même si gratuit) ; pour une activité soumise à autorisation, l'autorité qui l'a délivrée. Sources : https://entreprendre.service-public.gouv.fr/vosdroits/F37351?lang=fr (vérifié le 13/10/2026) et https://www.economie.gouv.fr/entreprises/site-internet-mentions-obligatoires
- **Solution :** une page `/mentions-legales/` identique sur les 5 sites (modèle en section 4.3). C'est aussi un **signal de transparence** qui distingue un réseau de sites assumé d'un réseau satellite anonyme.

### 2.12 Cohérence NAP (nom, adresse, téléphone)

- **Classement : [RECOMMANDÉ]** (Google demande des informations exactes et complètes) ; **[RISQUE]** de dilution en l'état.
- **Solution :** un seul numéro sur les 5 sites, identique à la fiche Google. Pas de numéros de suivi d'appels différents par site (**[PRÉFÉRENCE]** forte : ils fragmentent la cohérence ; si ChatGPT veut mesurer les appels par site, utiliser plutôt des paramètres UTM sur les liens de la fiche et des posts).

### 2.13 Images

- **Classement : [RECOMMANDÉ]** (performance, Core Web Vitals) et **[PRÉFÉRENCE]** (hébergement interne).
- **Solution :** rapatrier les images dans chaque site (`/assets/img/`), WebP, 1200 px maximum, environ 150 Ko ; `width` et `height` partout ; image principale en `fetchpriority="high"` sans `loading="lazy"` ; noms et textes alternatifs descriptifs et vrais. **Des photos différentes par site** (véhicule à différents endroits, intérieur, chauffeur) renforcent la différenciation.

### 2.14 Contenu médical (YMYL)

- **Classement : [RECOMMANDÉ]** : Google attend un haut niveau de fiabilité pour les sujets de santé (supposé, consignes d'évaluation de la qualité, non citées ici).
- **Solution :** sur chaque site, une ligne « Informations vérifiées le [date] » avec les sources officielles (ameli.fr, site de l'établissement) ; pas de promesse de remboursement ; renvoi vers ameli.fr pour les règles de prise en charge.

### 2.15 Indexation

- **Classement :** le `noindex` est un **blocage de fait**.
- **Solution :** à retirer uniquement dans la pull request de lancement validée par le propriétaire. Puis une propriété **Domaine** Search Console par site (5 propriétés), un `sitemap.xml` et un `robots.txt` par site, des canonical absolues auto-référentes.

---

## 3. Hébergement : 5 sites, un dépôt, coût nul

- **Fait (vérifié) :** Cloudflare Pages gratuit permet 500 déploiements par mois, 100 domaines personnalisés par projet et 100 projets par compte (https://developers.cloudflare.com/pages/platform/limits/, mise à jour du 28/11/2026). Cloudflare recommande Workers Static Assets pour les nouveaux projets, Pages restant supporté (https://developers.cloudflare.com/workers/best-practices/workers-best-practices/, mise à jour du 18/11/2026).
- **Structure conservée : un dossier par site**, et **un projet Cloudflare par dossier**. Pour Pages, régler le répertoire de sortie sur le dossier ; pour Workers, un `wrangler.jsonc` par dossier.

```
/
├── audits/                          (rapports d'audit, non publiés)
├── commun/ENTREPRISE.md             (source unique : nom, numéro, SIREN, ADS, horaires)
├── oncopole/
│   ├── index.html
│   ├── soins-iuct-oncopole/index.html
│   ├── prise-en-charge-cpam/index.html
│   ├── questions-frequentes/index.html
│   ├── mentions-legales/index.html
│   ├── 404.html
│   ├── assets/img/
│   ├── robots.txt
│   ├── sitemap.xml
│   └── _headers
├── purpan/            (même structure)
├── rangueil/          (même structure)
├── clinique-union/    (même structure)
└── carcassonne/       (même structure, publication après accord CPAM)
```

- Le dossier `audits/` ne doit être publié par **aucun** projet Cloudflare (vérifier les répertoires de sortie).
- Le dépôt est **public** (vérifié : clonage sans authentification). N'y déposer aucun document personnel.
- **Automatisation par IA sans abonnement supplémentaire :** l'IA travaille sur une branche, Cloudflare publie un aperçu par branche, le propriétaire valide, puis fusion. Une GitHub Action contrôle chaque modification (section 5). Des mises à jour entièrement automatiques par API seraient payantes à l'usage et sont déconseillées pour du contenu médical (**[PRÉFÉRENCE]**).

---

## 4. Modèles de code

### 4.1 `<head>` type (exemple Oncopole)

```html
<!doctype html>
<html lang="fr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Taxi conventionné IUCT-Oncopole Toulouse | Harmonie Taxi</title>
<meta name="description" content="Taxi conventionné CPAM pour vos rendez-vous et traitements à l'IUCT-Oncopole de Toulouse. Réservation 24h/24, 7j/7. Service indépendant de l'hôpital.">
<link rel="canonical" href="https://DOMAINE-ONCOPOLE/">
<meta property="og:type" content="website">
<meta property="og:locale" content="fr_FR">
<meta property="og:title" content="Taxi conventionné IUCT-Oncopole Toulouse | Harmonie Taxi">
<meta property="og:description" content="Taxi conventionné CPAM vers l'IUCT-Oncopole, réservation 24h/24.">
<meta property="og:url" content="https://DOMAINE-ONCOPOLE/">
<meta property="og:image" content="https://DOMAINE-ONCOPOLE/assets/img/taxi-conventionne-oncopole-toulouse.webp">
<link rel="icon" href="/assets/img/favicon.png">
<meta name="robots" content="noindex,follow"> <!-- À RETIRER UNIQUEMENT DANS LA PR DE LANCEMENT -->
<script type="application/ld+json">{ "...": "voir 4.2" }</script>
</head>
```

Vérifier la longueur réelle : title de 50 à 60 caractères, description de 140 à 155 caractères, toutes uniques.

### 4.2 JSON-LD (syntaxe validée)

L'entité `LocalBusiness` a **le même `@id` sur les 5 sites**, pointant vers le site de référence de la fiche Google, pour signaler à Google qu'il s'agit d'une seule entreprise.

```json
{
  "@context": "https://schema.org",
  "@graph": [
    {
      "@type": "LocalBusiness",
      "@id": "https://SITE-DE-REFERENCE/#entreprise",
      "name": "Harmonie Taxi",
      "legalName": "À_CONFIRMER_KBIS",
      "url": "https://SITE-DE-REFERENCE/",
      "telephone": "+33-À_CONFIRMER",
      "address": {
        "@type": "PostalAddress",
        "addressLocality": "Toulouse",
        "postalCode": "31200",
        "addressCountry": "FR"
      },
      "areaServed": [
        {"@type": "City", "name": "Toulouse"},
        {"@type": "City", "name": "Saint-Jean"},
        {"@type": "City", "name": "L'Union"}
      ],
      "openingHoursSpecification": {
        "@type": "OpeningHoursSpecification",
        "dayOfWeek": ["Monday","Tuesday","Wednesday","Thursday","Friday","Saturday","Sunday"],
        "opens": "00:00",
        "closes": "23:59"
      },
      "sameAs": [
        "https://DOMAINE-ONCOPOLE/",
        "https://DOMAINE-PURPAN/",
        "https://DOMAINE-RANGUEIL/",
        "https://DOMAINE-CLINIQUE-UNION/",
        "https://www.facebook.com/VSLTOULOUSETAXICONVENTIONNEBYHARMONIE"
      ]
    },
    {
      "@type": "TaxiService",
      "@id": "https://DOMAINE-ONCOPOLE/#service",
      "name": "Taxi conventionné vers l'IUCT-Oncopole",
      "serviceType": "Transport assis professionnalisé en taxi conventionné CPAM",
      "provider": {"@id": "https://SITE-DE-REFERENCE/#entreprise"},
      "areaServed": {"@type": "City", "name": "Toulouse"},
      "url": "https://DOMAINE-ONCOPOLE/"
    }
  ]
}
```

Règles : pas de rue si la fiche Google masque l'adresse ; pas d'`aggregateRating` auto-déclaré ; données identiques au contenu visible et à la fiche Google. Tester avec le test des résultats enrichis de Google et le validateur schema.org.

### 4.3 Mentions légales (identiques sur les 5 sites)

```text
Mentions légales

Éditeur du site
[DÉNOMINATION EXACTE DU KBIS], [FORME JURIDIQUE] au capital de [CAPITAL] €
Siège social : [ADRESSE]
RCS Toulouse [NUMÉRO] – SIRET [NUMÉRO]
N° TVA intracommunautaire : [NUMÉRO ou « non assujetti »]
Téléphone : [NUMÉRO] – E-mail : [ADRESSE]

Directeur de la publication : [NOM PRÉNOM], gérant

Activité réglementée
Taxi titulaire de l'autorisation de stationnement n° [ADS] délivrée par [AUTORITÉ, ADRESSE]
Commune de stationnement : [COMMUNE]
Entreprise conventionnée avec la CPAM de [DÉPARTEMENT]

Sites édités par la même entreprise
[LISTE DES 5 DOMAINES]

Hébergeur
Cloudflare, Inc. – [ADRESSE ET TÉLÉPHONE À RELEVER SUR LE SITE DE CLOUDFLARE]

Indépendance
[DÉNOMINATION] est une entreprise de taxi indépendante, ni affiliée ni mandatée par le CHU de Toulouse,
l'IUCT-Oncopole ou la Clinique de l'Union. Les noms d'établissements indiquent uniquement des destinations desservies.

Données personnelles et cookies
Ce site ne dépose aucun cookie et ne collecte aucune donnée par formulaire.
[À MODIFIER si un formulaire ou une mesure d'audience est ajouté.]
```

La ligne « Sites édités par la même entreprise » est une **[PRÉFÉRENCE]** de transparence : elle assume le réseau au lieu de le dissimuler.

### 4.4 `robots.txt` et `sitemap.xml` (un par site)

```text
User-agent: *
Allow: /

Sitemap: https://DOMAINE/sitemap.xml
```

```xml
<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
  <url><loc>https://DOMAINE/</loc><lastmod>AAAA-MM-JJ</lastmod></url>
  <url><loc>https://DOMAINE/soins-iuct-oncopole/</loc><lastmod>AAAA-MM-JJ</lastmod></url>
  <url><loc>https://DOMAINE/prise-en-charge-cpam/</loc><lastmod>AAAA-MM-JJ</lastmod></url>
  <url><loc>https://DOMAINE/questions-frequentes/</loc><lastmod>AAAA-MM-JJ</lastmod></url>
</urlset>
```

### 4.5 `_headers` (un par site)

```text
/*
  X-Content-Type-Options: nosniff
  Referrer-Policy: strict-origin-when-cross-origin
  Permissions-Policy: geolocation=(), camera=(), microphone=()
/assets/*
  Cache-Control: public, max-age=31536000, immutable
```

---

## 5. Contrôle automatique (`.github/workflows/controle.yml`)

Ce contrôle mesure aussi la similarité de texte entre les sites, ce qui est le premier garde-fou contre le risque « pages satellites ».

```yaml
name: controle
on: [pull_request, push]
jobs:
  verif:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - name: Un seul numero de telephone
        run: |
          n=$(grep -rhoE 'tel:\+33[0-9]{9}' --include=*.html --exclude-dir=audits . | sort -u | wc -l)
          test "$n" -le 1 || { echo "Plusieurs numeros differents"; exit 1; }
      - name: Pas d images externes
        run: "! grep -rnE 'src=\"https?://' --include=*.html --exclude-dir=audits ."
      - name: Pas de texte provisoire
        run: "! grep -rniE 'avant publication|lorem|CONFIRMER' --include=*.html --exclude-dir=audits ."
      - name: Canonical sur chaque page
        run: |
          for f in $(find . -name '*.html' -not -path './.git/*' -not -path './audits/*' -not -name '404.html'); do
            grep -q 'rel="canonical"' "$f" || { echo "Canonical manquante : $f"; exit 1; }
          done
      - name: Similarite entre accueils inferieure a 40 %
        run: |
          python3 - <<'PY'
          import re, html, difflib, itertools, os, sys
          sites = [d for d in ["oncopole","purpan","rangueil","clinique-union","carcassonne"] if os.path.exists(f"{d}/index.html")]
          def mots(p):
              s = open(p, encoding="utf-8").read()
              s = re.sub(r"<(script|style|head)[\s\S]*?</\1>", " ", s)
              return html.unescape(re.sub(r"<[^>]+>", " ", s)).lower().split()
          t = {d: mots(f"{d}/index.html") for d in sites}
          ko = False
          for a, b in itertools.combinations(sites, 2):
              r = difflib.SequenceMatcher(None, t[a], t[b]).ratio()
              print(f"{a} / {b} : {r:.0%}")
              ko |= r > 0.40
          sys.exit(1 if ko else 0)
          PY
```

Au lancement seulement, ajouter une étape « aucun `noindex` ».

---

## 6. Priorités pour ChatGPT

### P0 – avant toute publication

- [ ] Créer `commun/ENTREPRISE.md` et y mettre `[À CONFIRMER]` pour chaque donnée manquante.
- [ ] Un seul numéro sur les 5 sites, en texte et en lien `tel:`.
- [ ] Page `/mentions-legales/` sur chaque site (modèle 4.3).
- [ ] Supprimer le texte provisoire du pied de page.
- [ ] Avertissement d'indépendance sous chaque H1.
- [ ] Choisir le site de référence de la fiche Google (2.3).
- [ ] Carcassonne : repositionnement et accord écrit CPAM avant publication (2.8).
- [ ] Vérification INPI des noms d'établissements avant achat des domaines (2.9).

### P1 – différenciation et SEO

- [ ] 3 à 6 pages par site, contenu propre à au moins 60 %, similarité inférieure à 40 % (contrôle section 5).
- [ ] Carte des mots-clés de la section 2.6 appliquée aux title, H1 et H2.
- [ ] `<head>` complet et JSON-LD avec `@id` commun (4.1 et 4.2).
- [ ] Liens entre sites limités à une page par site (2.2).
- [ ] Sources officielles datées sur chaque page médicale (2.14).

### P2 – performance et maintenance

- [ ] Images rapatriées en WebP, différentes par site (2.13).
- [ ] `robots.txt`, `sitemap.xml`, `_headers`, `404.html` par site.
- [ ] Un projet Cloudflare par dossier ; `audits/` jamais publié.
- [ ] GitHub Action de contrôle.
- [ ] Lighthouse mobile ≥ 95 en performance, accessibilité et SEO sur chaque aperçu.

---

## 7. Informations à confirmer par le propriétaire

| Information | Constaté en ligne | À faire |
| --- | --- | --- |
| Numéro principal | 06 72 87 71 26 (nouveaux sites) ; 05 61 84 96 81 (vsl-taxitoulouse.fr) ; 06 24 79 23 04 (ancien annuaire) | En choisir un seul |
| Dénomination et forme | « EURL Harmonie Taxi » (sites) ; SARL, SIREN 840 098 487 (annuaires) | Kbis |
| Siège | 3 rue Maurice Melat, bât 3, résidence Villa Cosi, 31200 Toulouse ; ancienne adresse 300 route de Launaguet | Confirmer, corriger les annuaires |
| N° ADS, commune, autorité | non publié | Fournir |
| Caisse de conventionnement | non publié | Fournir |
| Agrément VSL | aucun trouvé | Confirmer, sinon retirer « VSL » partout |
| Véhicule | Lexus NX 350h noire (annuaires) | Confirmer |
| Horaires | 24h/24, 7j/7 | Confirmer |
| E-mail de contact | une adresse Gmail publiée sur un ancien annuaire (reseau.site) | Confirmer l'adresse à afficher |
| Logo | 5 logos différents sur postimg.cc | En choisir un seul |
| Site de référence de la fiche Google | non choisi | Décision ChatGPT, validation propriétaire |

---

## 8. Limites de cet audit

- Résultats Google et pack local Maps non consultés directement (pas de navigateur disponible) ; concurrents relevés via des annuaires qui reprennent les notes Google.
- Aucun volume de recherche mesuré : tous sont estimés.
- Prix du .fr chez Spaceship non vérifié (page indisponible).
- Images postimg.cc non visualisées.
- Fiche Google, Search Console et documents de l'entreprise non consultés.

## Sources (consultées le 3 décembre 2026)

- Google – Politiques anti-spam : https://developers.google.com/search/docs/essentials/spam-policies
- Google – Règles des fiches d'établissement : https://support.google.com/business/answer/3038177?hl=fr
- Google – Classement local : https://support.google.com/business/answer/7091?hl=fr
- Google – Sites multirégionaux : https://developers.google.com/search/docs/specialty/international/managing-multi-regional-sites
- Cloudflare Pages – Limites : https://developers.cloudflare.com/pages/platform/limits/
- Cloudflare Workers – Bonnes pratiques : https://developers.cloudflare.com/workers/best-practices/workers-best-practices/
- Spaceship – .eu : https://www.spaceship.com/fr/domains/cctld/eu/
- Assemblée nationale – Question écrite n° 10189 : https://www.assemblee-nationale.fr/dyn/17/questions/QANR5L17QE10189.pdf
- Entreprendre Service Public – Mentions obligatoires : https://entreprendre.service-public.gouv.fr/vosdroits/F37351?lang=fr
- economie.gouv.fr – Mentions obligatoires : https://www.economie.gouv.fr/entreprises/site-internet-mentions-obligatoires
- Legalplace – Taxi conventionné, VSL, ambulance : https://www.legalplace.fr/guides/devenir-taxi-ambulancier/
