# Réponse de Claude – benchmark concurrentiel

- **Date :** 3 décembre 2026
- **Mission :** `audits/2026-12-03-mission-claude-benchmark.md`
- **Branche analysée :** `refonte`, commit `2274093`
- **Concurrents analysés :** Transmove (https://transmove-vsl.fr/), LYNEA (https://taxivsltoulouse.fr/services/taxi-vsl-toulouse/), ISM Taxi VSL Occitan (https://ism-taxi-vsl-occitan.fr/ et https://ism-taxi-vsl-occitan.fr/taxi-vsl)
- **Rôle :** consultant technique et auditeur indépendant. ChatGPT décide et applique ; le propriétaire valide.

Aucune page n'a été modifiée. Ni `main`, ni le `noindex`, ni aucun domaine n'ont été touchés.

---

## 0. Légende

**Fiabilité de l'information**

- **(vérifié)** : constaté dans le code du dépôt, ou sur la page source consultée le 3 décembre 2026.
- **(observé)** : relevé sur une page concurrente via un outil d'extraction automatique de texte. Fiable pour la présence d'un élément, moins pour sa mise en forme exacte. À recontrôler visuellement avant toute décision importante.
- **(estimé)** : déduction ou ordre de grandeur.
- **(indisponible)** : non mesurable avec mes outils (positions Google, backlinks, volumes de recherche, vitesse réelle des concurrents, fiches Google).

**Nature de la règle** (repris de l'audit précédent)

- **[INTERDIT]** : règle officielle écrite (Google, loi, Assurance Maladie).
- **[RECOMMANDÉ]** : recommandation officielle sans interdiction.
- **[RISQUE]** : risque déduit, non écrit comme règle.
- **[PRÉFÉRENCE]** : choix de l'auditeur ; ChatGPT tranche.

---

## 1. Synthèse

Les trois concurrents ont surtout des atouts de **conversion** (WhatsApp, formulaire, avis visibles, longue liste de destinations). Nos cinq sites sont déjà **plus exacts** sur la CPAM et la distinction taxi / VSL, et plus spécifiques par établissement que ISM. En revanche, ils sont moins efficaces pour transformer une visite en réservation sur mobile.

Les trois concurrents font des promesses que nos sites ne doivent pas reprendre : « 100 % remboursé », « sans avance de frais » sans condition, « transport médicalisé » pour un VSL, « agréé par tous les organismes » (observé).

**Les trois actions les plus rentables pour nos sites :**

1. Une barre d'appel fixe sur mobile (appel + SMS), et un bloc « documents à préparer » en haut de page.
2. Un contenu vraiment propre à chaque établissement. Similarité actuelle entre deux sites : **69 à 78 %** (vérifié), contre 84 à 88 % au commit précédent. Objectif : moins de 40 %.
3. La correction du paragraphe sur le transport partagé : la règle CPAM a changé et le texte actuel est inexact (section 4.1).

---

## 2. Tableau comparatif

| Critère | Transmove | LYNEA | ISM | Nos 5 sites (`2274093`) |
| --- | --- | --- | --- | --- |
| Title | marque + « Taxi Vsl Toulouse » (observé) | « Taxi VSL Toulouse - LYNEA - » + numéro (observé) | marque répétée 2 fois (observé) | « Taxi conventionné [lieu] Toulouse », sans marque (vérifié) |
| H1 | 2 H1 quasi identiques (observé) | H1 répété en H2 (observé) | « TAXI VSL à Toulouse » (observé) | 1 H1 propre à chaque site (vérifié) |
| Volume de texte | ≈ 1 000 à 1 300 mots (observé, estimé) | ≈ 900 à 1 000 mots (observé, estimé) | ≈ 600 à 700 mots en accueil (observé, estimé) | 431 à 451 mots (vérifié) |
| Pages | 5 entrées de menu (observé) | plusieurs pages de service (observé) | 4 pages (observé) | 2 pages par site : accueil + mentions légales (vérifié) |
| Établissements nommés | Purpan, Rangueil (observé) | ≈ 15 établissements toulousains + hors région (observé) | aucun (observé) | 1 par site, avec lien officiel (vérifié) |
| Soins cités | généraux (observé) | dialyse, chimio, radio, rééducation, hospitalisation (observé) | dialyse, chimio, radio (observé) | séances, sorties ambulatoires, retours (vérifié) |
| Téléphone | répété en en-tête, pied de page, FAQ (observé) | lien d'appel mal formé en en-tête (observé) | répété (observé) | 2 liens d'appel, pas de barre fixe (vérifié) |
| WhatsApp / SMS | WhatsApp (observé) | WhatsApp + SMS (observé) | non (observé) | non (vérifié) |
| Formulaire | 2 formulaires : taxi et VSL (observé) | formulaire de contact (observé) | formulaire de réservation sur la page VSL (observé) | non (vérifié) |
| Avis | note 5,0 sur 76 avis Google, widget (observé) | aucun (observé) | 2 à 4 avis sans source (observé) | aucun (vérifié) |
| Documents à préparer | non relevé | carte Vitale, mutuelle, bon de transport (observé) | prescription (observé) | prescription, carte Vitale, accord préalable (vérifié) |
| Promesse de remboursement | « 100 % remboursés », sans avance de frais (observé) | « 100 % » dans une liste de cas (observé) | « jusqu'à 100 % », sous conditions (observé) | 55 % ou 100 % selon les droits, conforme ameli (vérifié) |
| Distinction taxi / VSL | distinguée, 2 parcours (observé) | confusion, VSL dit « médicalisé » (observé) | non expliquée (observé) | explicite : taxi conventionné, pas VSL (vérifié) |
| Mentions légales | non visibles en accueil (observé) | lien présent, contenu non lu (observé) | absentes (observé) | page présente, données [À CONFIRMER] (vérifié) |
| JSON-LD | non détecté (observé) | non détecté (observé) | non détecté (observé) | absent (vérifié) |
| Images | photo de chauffeur réelle (observé) | photos d'établissements, carte Vitale de banque d'images (observé) | images de banques d'images (observé) | photos postimg.cc, alt générique (vérifié) |
| Positions Google, backlinks, vitesse | indisponible | indisponible | indisponible | non publiés (`noindex`) |

**Limite :** l'outil d'extraction ne voit pas toujours les scripts JSON-LD. « Non détecté » ne prouve pas l'absence. À vérifier avec le test des résultats enrichis de Google sur chaque URL.

---

## 3. Meilleures idées par concurrent (à adapter, sans copier)

### 3.1 Transmove

**À adapter**

- **Conversion mobile :** numéro répété aux endroits où l'on décide (en-tête, après la FAQ, pied de page) et lien WhatsApp (observé). → Barre d'appel fixe sur mobile (section 6.1).
- **Deux parcours séparés** « rendez-vous médicaux » / « autres trajets » (observé). → Nos sites le font déjà avec la rubrique taxi classique ; garder une seule phrase et un seul lien, comme aujourd'hui.
- **Avis réels visibles** avec un lien pour en laisser (observé). → Afficher la note de la fiche Google avec un lien vers la fiche, et un bouton « Laisser un avis ». Pas de copie d'avis dans le code.
- **Photo réelle du chauffeur avec un patient** (observé). → Une photo réelle par site, avec accord écrit de la personne photographiée. **[RECOMMANDÉ]** pour la confiance.
- **FAQ** en fin de page (observé). → Une FAQ de 3 à 5 questions propres à chaque établissement.

**À ne pas reprendre**

- « 100 % remboursés » et « sans avance de frais » sans condition (observé). **[RISQUE]** information trompeuse : ameli.fr indique 55 % dans le cas général et 100 % dans des cas précis (vérifié).
- « Transport médicalisé » pour un VSL (observé, dans la meta description).
- Deux H1, des coordonnées incohérentes entre les métadonnées et la page (observé).

### 3.2 LYNEA (taxivsltoulouse.fr)

**À adapter**

- **Liste de destinations par établissement** et **par type de soins** : dialyse, chimiothérapie, radiothérapie, rééducation, entrée et sortie d'hospitalisation (observé). → Sur chaque site, une section « Vos soins à [établissement] » qui cite les services réellement présents, avec la source officielle.
- **Bloc « documents à préparer »** clair : carte Vitale, mutuelle, prescription remise au chauffeur (observé). → Nos sites le font déjà en bas de page ; le remonter juste sous le H1, sous forme de liste.
- **SMS en plus de l'appel** (observé). Utile pour les patients qui ne peuvent pas téléphoner pendant une séance.
- **Liens vers ameli.fr** comme référence (observé). → Déjà fait sur nos sites.

**À ne pas reprendre**

- « Agréés par l'ensemble des organismes » et « prise en charge totale » (observé). **[RISQUE]**.
- Logo « Partenaire » d'une clinique (observé). Pour nos sites, aucun logo d'établissement, aucune mention de partenariat sans contrat écrit. **[RISQUE]** confusion.
- Numéro de téléphone dans le title (observé) : inutile pour le classement, consomme de la place.
- Accumulation de mots-clés (« taxi ambulance Toulouse ») (observé).

### 3.3 ISM Taxi VSL Occitan

**À adapter**

- **Formulaire de réservation court** : nom, coordonnées, départ, arrivée, date, heure, accompagnant (observé). → Possible gratuitement (section 6.4). **[RISQUE]** RGPD si le formulaire recueille des données de santé.
- **Séparation nette médical / classique** dans le menu (observé). → Nos sites gardent une seule rubrique taxi classique ; suffisant.
- **Ton local et humain** (« service local ») (observé). → Nos sites peuvent nommer les quartiers réellement desservis : Toulouse Nord, Borderouge, Croix-Daurade, L'Union. Déjà commencé (vérifié).

**À ne pas reprendre**

- Images de banques d'images présentées comme le service, avis sans source (observé). **[RISQUE]** pratique trompeuse.
- Liens vers des réseaux sociaux sans profil (observé).
- Mentions légales absentes (observé). **[INTERDIT]** (obligation légale, voir l'audit précédent, section 2.11).
- Aucun établissement nommé (observé) : c'est **notre avantage**. Le conserver.

---

## 4. Vérifications officielles

### 4.1 CPAM (ameli.fr et circulaire CNAM)

| Point | Règle officielle (vérifiée) | Texte actuel de nos sites (vérifié) | Action |
| --- | --- | --- | --- |
| Taux | 55 % dans la plupart des cas, 100 % dans des cas précis (ALD exonérante, accident du travail, maternité à partir du 6e mois…). Source : ameli.fr | « 55 % ou 100 % du tarif conventionnel selon vos droits » | Conforme. Conserver. |
| Choix du mode de transport | Le médecin prescrit le mode adapté à l'état de santé et à l'autonomie, selon le référentiel de prescription. Source : ameli.fr | « Le médecin choisit le transport adapté à votre autonomie » | Conforme. |
| Accord préalable | Requis pour plus de 150 km aller, et pour les transports en série d'au moins 4 trajets de plus de 50 km aller sur 2 mois pour un même traitement, sauf ALD. Réponse sous 15 jours ; sans réponse, accord réputé donné. Source : ameli.fr | « dans certains cas, un accord préalable » | Conforme mais vague. **Préciser sur le site Carcassonne** (section 5.5). |
| Transport partagé | Partagé **par défaut** sauf contre-indication médicale (ameli.fr). Pour les soins itératifs (chimiothérapie, radiothérapie, dialyse, réadaptation, hôpital de jour), un patient qui refuse le partage **perd la dispense d'avance de frais**. La minoration du remboursement est prévue par la loi mais **n'était pas encore applicable** à la date de la circulaire (décret attendu). Exceptions : AME et Complémentaire santé solidaire pour le tiers payant, contre-indication médicale, attente totale de plus de 45 minutes, détour excessif. Source : circulaire CIR-5/2025 du 18/04/2025, mise à jour le 23/04/2025 | « Le transport partagé peut être proposé en l'absence de contre-indication médicale » | **Inexact (sous-évalue la règle).** Corriger (texte proposé ci-dessous). |

**Correction de mon audit précédent :** j'y indiquais qu'un refus de partage pouvait entraîner une minoration du remboursement. Selon la circulaire, seule la perte du tiers payant s'applique aujourd'hui ; la minoration attend un décret. Je n'ai pas vérifié si ce décret a été publié depuis avril 2025. (indisponible)

**Texte proposé (à adapter, surtout pour Oncopole) :**

> Pour les soins répétés (chimiothérapie, radiothérapie, dialyse, rééducation, hôpital de jour), le transport est en principe partagé avec d'autres patients, sauf contre-indication indiquée par votre médecin. Si vous refusez le partage sans contre-indication, vous devrez avancer les frais et demander ensuite le remboursement. Conditions détaillées : ameli.fr.

Sources : https://www.ameli.fr/assure/remboursements/rembourse/frais-transport et https://circulaires.ameli.fr/sites/default/files/directives/cir/2025/CIR-5-2025.pdf

### 4.2 Google

| Point | Règle (vérifiée) | Conséquence pour nos sites |
| --- | --- | --- |
| Étoiles d'avis en données structurées | Une entreprise qui contrôle les avis la concernant n'est pas éligible aux étoiles d'avis avec `LocalBusiness` ou `Organization`, même si les avis viennent d'un widget Google ou Facebook. Source : https://developers.google.com/search/docs/appearance/structured-data/review-snippet (mise à jour du 08/09/2026) | **[INTERDIT]** d'en attendre des étoiles ; **[RECOMMANDÉ]** de ne pas ajouter `aggregateRating` dans le JSON-LD. Afficher les avis seulement comme lien vers la fiche Google. |
| Pages satellites | Plusieurs domaines ou pages ciblant des lieux et menant vers une même destination. Source : https://developers.google.com/search/docs/essentials/spam-policies | Inchangé (audit précédent, section 2.1). Similarité actuelle 69 à 78 %, objectif < 40 %. |
| Fiche d'établissement | Une seule fiche, nom réel, pas d'adresse virtuelle. Source : https://support.google.com/business/answer/3038177?hl=fr | Inchangé. Les noms de fiche « Taxi VSL Toulouse… » des concurrents ne sont pas un modèle. |

### 4.3 Autres règles

- **WhatsApp et formulaires : [RISQUE] RGPD.** Une prescription médicale est une donnée de santé. Si un canal est ajouté, écrire clairement : « Ne nous envoyez pas de documents médicaux par message. Présentez la prescription au chauffeur. » Nos sites le disent déjà pour les formulaires (vérifié) ; l'étendre au SMS et à WhatsApp.
- **Photos de personnes :** accord écrit de la personne photographiée. **[INTERDIT]** sans consentement (droit à l'image).

---

## 5. Corrections par site

### 5.0 Corrections communes aux 5 sites

**P0 – avant publication**

- [ ] **Corriger le paragraphe sur le transport partagé** (section 4.1).
- [ ] **Supprimer le doublon** : la grille « Préparer votre trajet / Prescription médicale / Taxi ou VSL ? » et la section « Taxi conventionné, prescription et remboursement CPAM » répètent les mêmes informations. La distinction taxi / VSL apparaît deux fois sur chaque page (vérifié). Garder une seule section CPAM de 80 mots au maximum.
- [ ] **Exploitant incohérent :** le pied de page dit « EURL Harmonie Taxi » (vérifié), alors que `commun/ENTREPRISE.md` indique « forme juridique [À CONFIRMER] » (vérifié). Mettre `[À CONFIRMER]` dans le pied de page jusqu'à réception du Kbis.
- [ ] Mentions légales : toujours `[À CONFIRMER]` (vérifié). Bloquant.
- [ ] Ajouter la ligne « Ne nous envoyez pas de documents médicaux par message » à côté de tout canal SMS ou WhatsApp.

**P1 – conversion et différenciation**

- [ ] **Barre d'appel fixe sur mobile** (appel + SMS) : modèle en 6.1.
- [ ] **Bloc « À préparer » remonté sous le H1**, sous forme de liste (prescription, carte Vitale ou attestation, accord préalable si nécessaire, horaire du rendez-vous et du retour).
- [ ] **Section « Vos soins à [établissement] »** qui ne cite que les services présents sur le site officiel de l'établissement, avec l'URL en commentaire.
- [ ] **FAQ de 3 à 5 questions propres à chaque établissement.** Les questions actuelles en H3 vont dans ce sens (vérifié). Pas de balisage `FAQPage` attendu pour des étoiles : Google réserve l'affichage enrichi des FAQ à des sites d'autorité (estimé, non vérifié ici).
- [ ] **Avis :** lien « Voir nos avis Google » vers la fiche, et lien « Laisser un avis » (section 6.3). Ne pas recopier d'avis dans le code. Ne pas afficher de note non vérifiable.
- [ ] **Title avec la marque** : « Taxi conventionné [lieu] Toulouse | Harmonie Taxi », 50 à 60 caractères. La marque aide à la reconnaissance dans les résultats (**[PRÉFÉRENCE]**).
- [ ] Rubrique taxi classique : **conserver tel quel**, un seul lien par site vers taxi-toulouse.fr ou taxi-toulouse31.fr, avec ancres variées (vérifié : 5 ancres différentes). C'est conforme à la consigne « sans maillage artificiel ». Ajouter ces deux sites dans les mentions légales (« sites édités par la même entreprise »), puisque `commun/ENTREPRISE.md` confirme qu'ils appartiennent au propriétaire.

**P2 – technique**

- [ ] JSON-LD `LocalBusiness` + `TaxiService`, sans `aggregateRating` (modèle de l'audit précédent, section 4.2).
- [ ] Canonical, Open Graph, favicon, `robots.txt`, `sitemap.xml`, `_headers`, `404.html` par site.
- [ ] Images : rapatriement hors postimg.cc, WebP, `width`/`height`, image principale sans `loading="lazy"` et avec `fetchpriority="high"` (vérifié : toujours `lazy`).
- [ ] Un seul logo (vérifié : 5 URL de logo différentes).

### 5.1 Oncopole

- **Forces (vérifié) :** H2 « Organiser vos séances » et H3 sur le retard de séance, utiles et propres au lieu.
- **P0 :** le transport partagé concerne **directement** les patients de chimiothérapie et de radiothérapie (circulaire CIR-5/2025, vérifié). C'est le site où le texte corrigé est le plus important.
- **P1 :**
  - Section « Radiothérapie et chimiothérapie : organiser une série de trajets », avec la règle de tiers payant en cas de refus du partage.
  - Retour après traitement : fatigue, délai d'attente au-delà de 45 minutes (règle de la circulaire, vérifiée).
  - Rester sur ce que publie iuct-oncopole.fr ; ne pas décrire les bâtiments sans source.
- **Mots-clés (estimé) :** taxi Oncopole, taxi IUCT-Oncopole, taxi radiothérapie Toulouse, taxi chimiothérapie Toulouse.

### 5.2 Purpan

- **Forces (vérifié) :** H3 « Comment éviter une erreur de bâtiment ? », très utile sur un site hospitalier étendu.
- **P1 :**
  - Lister les bâtiments ou hôpitaux du site de Purpan **uniquement d'après chu-toulouse.fr**, avec l'URL de la page précise (le lien actuel pointe vers l'accueil du CHU : à affiner). LYNEA cite par exemple « Pierre-Paul Riquet » (observé) ; à vérifier sur le site du CHU avant de le mentionner.
  - Conseil pratique : indiquer au chauffeur le nom du bâtiment ou du service inscrit sur la convocation.
- **Mots-clés (estimé) :** taxi Purpan, taxi CHU Purpan, taxi hôpital Purpan.

### 5.3 Rangueil

- **Forces (vérifié) :** mention Rangueil / Larrey et H3 sur le retour réservé séparément.
- **P1 :**
  - Préciser la différence entre les deux sites (Rangueil et Larrey) d'après chu-toulouse.fr, lien de page précis.
  - Sorties d'hospitalisation : horaire de sortie souvent incertain, comment prévenir.
- **Mots-clés (estimé) :** taxi Rangueil, taxi hôpital Rangueil, taxi Larrey.

### 5.4 Clinique de l'Union

- **Forces (vérifié) :** lien vers la page officielle « se rendre à la clinique » (ramsaysante.fr) : c'est la source la plus précise des cinq sites. H3 sur la sortie ambulatoire.
- **P1 :**
  - Proximité réelle : L'Union, Saint-Jean, Croix-Daurade et Borderouge sont proches de votre zone de stationnement (Toulouse 31200) (estimé). C'est le site le plus cohérent avec votre implantation ; en faire un argument (« taxi conventionné du quartier »).
  - Sorties de chirurgie ambulatoire : rappeler la consigne fréquente de ne pas rentrer seul (à formuler d'après la source de la clinique, non vérifié ici).
  - Corriger la meta description pour nommer la clinique (vérifié : elle dit « la clinique à Saint-Jean »).
- **Mots-clés (estimé) :** taxi Clinique de l'Union, taxi Saint-Jean, taxi L'Union.

### 5.5 Carcassonne (trajet Aude–Toulouse, sous réserve CPAM)

- **Forces (vérifié) :** H1 « Transport médical de l'Aude vers Toulouse » ; aucune implantation fictive ; H3 « Le trajet est-il automatiquement remboursé ? », honnête.
- **P0 :**
  - Accord écrit de la CPAM toujours `[À CONFIRMER]` (vérifié dans `commun/ENTREPRISE.md`). Bloquant pour la publication.
  - Title « Taxi conventionné de l'Aude vers Toulouse » : cohérent. Le domaine `taxi-conventionne-carcassonne.eu` reste en décalage avec ce positionnement (audit précédent, section 2.8).
- **P1 – contenu propre à ce site, à forte valeur :**
  - **Accord préalable pour les séries :** Carcassonne–Toulouse fait plus de 50 km (environ 90 à 100 km par la route, estimé). Un traitement de 4 trajets ou plus sur 2 mois demande donc un accord préalable, **sauf ALD** (règle ameli, vérifiée). Sous 150 km aller, un trajet isolé n'en a pas besoin. C'est l'information la plus utile pour ces patients.
  - Délai : prévoir la demande au moins 15 jours avant ; sans réponse sous 15 jours, l'accord est réputé donné (vérifié, ameli).
  - Organisation de la journée : départ tôt, attente sur place, retour.
- **P2 :** ajouter une image (vérifié : aucune).

---

## 6. Modèles de code

### 6.1 Barre d'appel fixe sur mobile

```html
<nav class="barre-appel" aria-label="Réserver">
  <a href="tel:+33XXXXXXXXX" class="btn-appel">Appeler</a>
  <a href="sms:+33XXXXXXXXX" class="btn-sms">SMS</a>
</nav>
```

```css
.barre-appel{position:fixed;left:0;right:0;bottom:0;display:flex;gap:8px;padding:10px 12px calc(10px + env(safe-area-inset-bottom));background:#152c26;z-index:10}
.barre-appel a{flex:1;text-align:center;padding:14px 0;border-radius:10px;font-weight:700;text-decoration:none;min-height:48px}
.btn-appel{background:#e6c47b;color:#152c26}
.btn-sms{background:#fff;color:#152c26}
@media (min-width:900px){.barre-appel{display:none}}
body{padding-bottom:84px}
@media (min-width:900px){body{padding-bottom:0}}
```

Numéro : uniquement celui de `commun/ENTREPRISE.md`, une fois confirmé. Zones tactiles de 48 px minimum (**[RECOMMANDÉ]**, bonne pratique d'accessibilité mobile).

### 6.2 Bloc « À préparer » sous le H1

```html
<section aria-labelledby="a-preparer">
  <h2 id="a-preparer">À préparer avant votre trajet</h2>
  <ul>
    <li>La prescription médicale de transport, à remettre au chauffeur</li>
    <li>Votre carte Vitale ou votre attestation de droits</li>
    <li>L'accord préalable de l'Assurance Maladie, s'il est nécessaire</li>
    <li>L'heure du rendez-vous et, si possible, l'heure de fin prévue</li>
  </ul>
  <p>Ne nous envoyez pas de documents médicaux par SMS ou par message.</p>
</section>
```

### 6.3 Avis, sans données structurées d'avis

```html
<section aria-labelledby="avis">
  <h2 id="avis">Avis de nos patients</h2>
  <p><a href="[LIEN PUBLIC DE LA FICHE GOOGLE]" rel="noopener">Lire nos avis sur Google</a></p>
  <p><a href="[LIEN « LAISSER UN AVIS » DE LA FICHE]" rel="noopener">Vous avez voyagé avec nous ? Laissez un avis</a></p>
</section>
```

Aucune note chiffrée tant qu'elle n'est pas lue directement sur la fiche le jour de la mise à jour. Pas d'avis recopié dans le code ; pas d'`aggregateRating`.

### 6.4 Formulaire (option, si ChatGPT le juge utile)

Un site statique ne traite pas un formulaire seul. Options gratuites : un Worker Cloudflare qui envoie un e-mail, ou un lien `sms:` prérempli. **[RISQUE]** RGPD : ne demander aucune information de santé (pas de motif médical, pas de service hospitalier, pas de prescription). Champs suffisants : prénom, téléphone, départ, établissement, date et heure, besoin d'aide à la mobilité (oui / non). Ajouter une mention d'information RGPD et l'adapter dans les mentions légales (« ce site ne collecte aucune donnée » deviendrait faux).

Lien SMS prérempli (aucun serveur nécessaire) :

```html
<a href="sms:+33XXXXXXXXX?&body=Bonjour%2C%20je%20souhaite%20r%C3%A9server%20un%20taxi%20conventionn%C3%A9%20vers%20l%27Oncopole%20le%20...%20%C3%A0%20...%20depuis%20...">Réserver par SMS</a>
```

(Le séparateur `?&body=` est le plus compatible avec iOS et Android ; à tester sur les deux.)

---

## 7. Données indisponibles

- **Positions Google** des concurrents et de nos sites : non mesurées (sites en `noindex`, pas d'accès à Google).
- **Backlinks** : aucun outil disponible.
- **Volumes de recherche** : aucun volume mesuré ; tous les mots-clés cités sont des estimations.
- **Vitesse réelle** des sites concurrents (PageSpeed, Core Web Vitals) : non mesurée.
- **Fiches Google des concurrents** : note Transmove « 5,0 sur 76 avis Google » relevée sur leur site (observé), non vérifiée sur Google.
- **Statut de conventionnement réel** des concurrents : non vérifié.
- **Publication du décret de minoration** (transport partagé) après avril 2025 : non vérifiée.

---

## 8. Sources consultées le 3 décembre 2026

- Transmove : https://transmove-vsl.fr/
- LYNEA : https://taxivsltoulouse.fr/services/taxi-vsl-toulouse/
- ISM : https://ism-taxi-vsl-occitan.fr/ et https://ism-taxi-vsl-occitan.fr/taxi-vsl
- Ameli – frais de transport : https://www.ameli.fr/assure/remboursements/rembourse/frais-transport
- CNAM – circulaire CIR-5/2025, transport partagé : https://circulaires.ameli.fr/sites/default/files/directives/cir/2025/CIR-5-2025.pdf
- Google – données structurées d'avis : https://developers.google.com/search/docs/appearance/structured-data/review-snippet
- Google – politiques anti-spam : https://developers.google.com/search/docs/essentials/spam-policies
- Google – règles des fiches d'établissement : https://support.google.com/business/answer/3038177?hl=fr
- Audit précédent : `audits/2026-12-03-audit-independant-strategie-5-sites.md`
