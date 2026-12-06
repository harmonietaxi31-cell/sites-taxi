# Audit final qualité et SEO — cinq sites taxi conventionné

6 décembre 2026 · branche `refonte` · audit de Claude

Point de départ : `cca1249` (« Supprimer les doublons de liens Ameli »), identique à `origin/refonte`, arbre de travail propre. Les corrections font l'objet de commits locaux. Rien n'a été poussé ni publié. Aucune modification n'a touché `main`, harmonie-taxi.fr, une fiche Google, Search Console, un DNS, Cloudflare ou OVH.

## 1. Verdict

| Site | Prêt ? | Défauts bloquants restants |
| --- | --- | --- |
| Purpan | Oui, sous réserve des validations du §8 | Aucun |
| Rangueil | Oui, sous réserve des validations du §8 | Aucun |
| Clinique de l'Union | Oui, sous réserve des validations du §8 | Aucun |
| Carcassonne | Oui, sous réserve des validations du §8 | Aucun |
| Oncopole | **Non, pour des raisons d'infrastructure** | taxi-oncopole.top coupe la connexion TLS depuis l'environnement d'audit (migration DNS / DNSSEC en cours). Le `noindex` est conservé, conformément à l'état prévu. Le code du site est prêt. |

Le dépôt ne contient aucun défaut bloquant, qu'il s'agisse de liens morts, de H1, de canoniques, de sitemaps, de numéros ou d'indexation. Les défauts trouvés concernaient la qualité : liens répétés, cartes menant à la mauvaise page, réponse FAQ incohérente et pages de trajet trop proches. Ils ont été corrigés, sauf ceux qui demandent une validation (§8).

## 2. Méthode et périmètre

- **Inventaire confirmé :** 133 fichiers HTML, dont 5 pages 404 et 63 pages de trajet « depuis-… » ou « vers-… ». Le détail par site figure dans le tableau ci-dessous. Les chiffres du dernier contrôle sont exacts.
- **Liens internes** (script BeautifulSoup) : chaque `href`, `src`, `srcset` et `url()` est résolu dans le dossier du site. Pour chaque `#ancre`, la présence de l'`id` est vérifiée dans la page cible. Le contrôle couvre aussi le logo, les menus, les fils d'Ariane, les CSS, les images et les scripts. Au total, 4 058 références internes ont été vérifiées.
- **Liens externes :** 96 URL distinctes. Chacune a été testée par `curl` en HEAD, puis en GET si HEAD échouait, avec suivi des redirections et relevé de l'URL finale. Le titre et le H1 des pages officielles ont été relus pour vérifier qu'il s'agit bien du bon établissement ou du bon sujet.
- **Doublons :** le contenu principal (`<main>`) a été comparé hors menus, pied de page, bandeau d'appel, encadré « À préparer », carte et photos. La mesure est l'indice de Jaccard sur les suites de 5 mots. Elle reproduit le dernier audit : Foix → Oncopole contre Foix → Rangueil = 57,9 %. Les titres, descriptions, H1 et paragraphes identiques ont aussi été comparés.
- **Garde-fous :** JSON-LD valide, FAQ visible identique au JSON-LD `FAQPage`, occurrences de « VSL », `noindex`, numéros `tel:`.
- **Mobile et ordinateur :** Playwright à 390 × 844 (tactile) et 1 366 × 900, avec mouvement réduit. Les 256 pages ont été chargées dans chacun des deux formats (128 pages hors 404 × 2).
- **Vitesse :** Lighthouse 12 en mode mobile et en limitation simulée, avec le Chromium de l'environnement :
  - en ligne, sur les quatre domaines publics ;
  - en local, avant et après corrections, avec un serveur qui reproduit le Worker (barre oblique finale, vraie 404, cache des `/assets/`) et dans des conditions identiques.

| Site | Pages HTML | dont 404 | Pages de trajet | URL du sitemap | Références internes vérifiées |
| --- | ---: | ---: | ---: | ---: | ---: |
| oncopole | 31 | 1 | 16 | 30 | 1 004 |
| purpan | 34 | 1 | 18 | 33 | 1 200 |
| rangueil | 26 | 1 | 13 | 25 | 798 |
| clinique-union | 23 | 1 | 9 | 22 | 606 |
| carcassonne | 19 | 1 | 7 | 18 | 450 |
| **Total** | **133** | **5** | **63** | **128** | **4 058** |

## 3. Liens et parcours

### 3.1 Liens internes

- 0 lien mort, 0 ancre manquante et 0 ressource manquante (CSS, images, logo).
- 0 lien interne sans barre oblique finale qui provoquerait une redirection.
- Toutes les canoniques correspondent à l'adresse de la page. Les 5 pages 404 n'ont ni canonique ni entrée dans le sitemap.
- Les 128 URL des sitemaps existent, sont sur le bon domaine et n'ont pas de `noindex`, hors Oncopole où il est voulu.

**Cartes et ancres qui ne menaient pas à la bonne page (corrigé).** Sur les accueils, des cartes « En savoir plus » renvoyaient vers une page générique alors qu'une page dédiée existe :

| Site | Carte | Avant | Après |
| --- | --- | --- | --- |
| Oncopole | Taxi pour la radiothérapie | `/preparer-le-transport/` | `/radiotherapie/` |
| Oncopole | Taxi pour une chimiothérapie | `/preparer-le-transport/` | `/chimiotherapie/` |
| Purpan | Taxi pour une chirurgie ambulatoire à Purpan | `/preparer-le-transport/` | `/chirurgie-ambulatoire/` |
| Rangueil | Taxi depuis Toulouse Est et l'A64 | `/suivi-et-reeducation/` (hors sujet) | `/depuis-jolimont-roseraie/` |
| Clinique de l'Union | Taxi pour une chirurgie ambulatoire à l'Union | `/preparer-le-transport/` | `/chirurgie-ambulatoire/` |
| Clinique de l'Union | Taxi depuis L'Union, Saint-Jean et Montrabé | `/acces/` | `/depuis-l-union-saint-jean/` |
| Carcassonne | Taxi depuis Bram, Castelnaudary ou Narbonne | `/acces/` | `#par-commune` (liste des communes de départ) |

Deux intitulés de la section « Nos services » restent approximatifs. Ils ne sont pas modifiés, faute d'une meilleure page cible :
- Rangueil, « Cliniques et centres de soins de Toulouse » → `/suivi-et-reeducation/` ;
- Clinique de l'Union, « Hôpitaux et cliniques de Toulouse » → `/clinique-ou-marquisat/`.

Je recommande de renommer ces deux liens d'après la page cible.

### 3.2 Liens répétés sur une même page

**Corrigé :**

- **Purpan, accueil :** le lien `chu-toulouse.fr/sites-hospitaliers` apparaissait 3 fois. Je l'ai gardé dans l'encadré « Où se faire déposer ? » du premier écran, là où le patient choisit son point de dépose. Je l'ai retiré du bloc replié « Longue distance et accès » et de la liste « Liens utiles », qui garde Pierre-Paul Riquet, Paule de Viguier et le livret ambulatoire.
- **Les 5 accueils :** le bloc replié « Longue distance et accès » répétait le lien officiel déjà présent dans « Liens utiles » (Oncopole, Rangueil, Clinique de l'Union). À Carcassonne, ce lien pointait vers l'accueil du centre hospitalier de Carcassonne, qui n'est pas la destination du site. Ce bloc ne garde plus que « Voir le guide d'accès ».

**Conservé volontairement :**

- **Boutons Maps.** Sur chaque accueil, la fiche Google est ouverte par deux liens qui ont des rôles distincts : « Voir les avis sur Google » et « Ouvrir la fiche du taxi dans Maps ». S'y ajoutent l'intégration de la carte au clic et « Laisser un avis », qui mène à une autre URL.
- **Liens internes répétés entre le menu, les cartes et le guide local** (jusqu'à 7 vers `/acces/` à Carcassonne et vers `/suivi-et-reeducation/` à Rangueil). Aucun n'est caché ni artificiel. Je recommande d'en retirer un ou deux sur ces accueils lors de la prochaine refonte du contenu, sans urgence.
- **Ameli :** aucune page ne contient deux fois le même lien Ameli. La règle du commit `cca1249` est respectée.

### 3.3 Liens externes (96 URL distinctes)

| Résultat | Nombre | Détail |
| --- | ---: | --- |
| 200, contenu conforme | 82 | Les 43 fiches Wikimedia Commons, les 5 licences Creative Commons, le CHU (sites hospitaliers, Rangueil, Larrey, Pierre-Paul Riquet, Paule de Viguier, livret ambulatoire en PDF), l'IUCT (accès, stationnement, spécialités, documents), Ramsay (accueil, présentation, **plan d'accès `plan-dacces-66` : titre « Plan d'accès / Clinique de l'Union – Clinique le Marquisat », conforme**, « Se rendre facilement »), le CH de Carcassonne (accueil, « Venir à l'hôpital »), Bison Futé, SAT 31, U-N-T, Altius (2 pages), les 5 fiches Maps (`maps.google.com/maps?cid=…`) et les 5 liens « Laisser un avis » |
| Redirection vers la bonne page | 2 | `iuct-oncopole.fr/documents/…` (journal de novembre 2024, rapport d'activité 2023) → même document sur `www.iuct-oncopole.fr`, en 200 |
| Contrôle impossible : protection anti-robots | 4 | `www.ameli.fr` (3 URL : frais de transport, transports en ALD, accord préalable) répond **403** en HEAD comme en GET. `altius-formations.com/contact` renvoie 200 avec une page « Checking Your Request » (défi anti-robot). Ce n'est pas un lien mort. |
| Contrôle impossible : réseau de l'environnement | 8 | Hôtes hors de la liste réseau de la session : `demarche.numerique.gouv.fr`, `entreprendre.service-public.gouv.fr/vosdroits/F1347`, `harmonie-taxi.fr`, `neurologie-psychiatrie.lequotidiendumedecin.fr/…tep-scan…`, `taxi-toulouse.fr`, `taxi-toulouse31.fr`, `www.cloudflare.com`, `www.hopital.fr/…hopital-larrey,12143`, `www.sante.fr/node/1264002`. Le relais de lecture web a échoué pour les mêmes hôtes (résolution DNS refusée). |
| Lien vraiment mort | 0 | — |

Avant publication ou dans un navigateur, il reste à vérifier : les 3 URL ameli.fr, les 9 URL hors liste ci-dessus et Altius. Le précédent contrôle de Codex (4 décembre) les donnait toutes en 200.

### 3.4 Parcours, boutons et composants

Contrôles sur les 128 pages hors 404, à 390 px et à 1 366 px :

- **Numéros :** tous les liens `tel:` correspondent au site.

| Site | Numéro |
| --- | --- |
| Oncopole | +33 5 82 95 18 57 |
| Purpan | +33 5 82 95 18 86 |
| Rangueil | +33 5 82 95 18 85 |
| Clinique de l'Union | +33 5 82 95 18 72 |
| Carcassonne | +33 4 48 23 03 67 |

  Aucune page n'est sans bouton d'appel. Les accueils en comptent 6 ou 7.
- **Barre d'appel fixe** (mobile, 63 px, `env(safe-area-inset-bottom)`) : en bas de page, elle ne recouvre aucun lien, puisque le pied de page réserve 104 px. Elle est masquée sur ordinateur. Son bouton « Préparer l'appel » mène à `#reservation`, qui existe.
- **Carte Google :** aucune requête externe au chargement, sur aucune page. Au clic sur « Afficher la carte Google », l'iframe `google.com/maps/embed` s'insère (testé sur les 5 accueils).
- **Visionneuse :** elle s'ouvre (358 px sur mobile), se ferme avec Échap et rend le focus au bouton.
- **Sélecteurs :**
  - Rangueil/Larrey : `aria-pressed` mis à jour, texte « À dire au téléphone » remplacé.
  - Tuiles de Purpan : une seule ouverte à la fois, `aria-expanded` exact.
- **Checklist :** l'outil de la Clinique de l'Union n'utilise pas les sélecteurs que j'ai testés (`.refined-home .checklist`). Il n'a donc pas été testé automatiquement. À vérifier à la main avant de déclarer ce point validé.
- **404 :** en ligne, les 4 domaines publics renvoient une vraie réponse HTTP 404, avec un lien vers l'accueil et le numéro. `/audits/` renvoie 404 sur les 4 domaines.
- **Erreurs JavaScript :** 0 sur les 256 chargements.
- **Débordement horizontal :** 0 à 390 px. Seuls le ruban de chiffres et le menu défilent, dans leur propre conteneur.
- **Focus clavier :** le lien d'évitement est le premier élément focalisable, avec un contour plein de 3 px.
- **Mouvement réduit :** les transitions `.reveal` passent à 0 s.

## 4. Contenus trop ressemblants

### 4.1 Mesure avant et après (Jaccard, suites de 5 mots, contenu principal)

| | Paires ≥ 50 % | Pages concernées | Maximum |
| --- | ---: | ---: | --- |
| Avant (`cca1249`) | 14 (15 en comptant la paire Albi Purpan/Rangueil à 49,5 %) | 19 à 21 (Purpan 9, Oncopole 6, Rangueil 6) | Foix → Oncopole / Foix → Rangueil : 57,9 % |
| Après | 1 | 2 | Albi → Purpan / Saint-Gaudens → Purpan : 51,4 % |

| Paire | Avant | Après |
| --- | ---: | ---: |
| Foix → Oncopole / Foix → Rangueil | 57,9 % | 49,3 % |
| Auch → Oncopole / Auch → Rangueil | 56,4 % | 48 % |
| Pamiers → Oncopole / Pamiers → Rangueil | 55,9 % | 48 % |
| Foix → Purpan / Foix → Rangueil | 55,3 % | 47 % |
| Saint-Gaudens → Purpan / Saint-Gaudens → Rangueil | 53,3 % | 45 % |

Clinique de l'Union (29,9 %) et Carcassonne (26,3 %) restent bien en dessous du seuil.

Au-delà des pages de trajet :

- Aucun corps de page n'est strictement identique.
- Aucun titre ni aucune meta description n'est dupliqué.
- Les seuls H1 identiques sont attendus : « Qui sommes-nous », « Mentions légales » et « Actualités », sur des domaines différents.
- Les mentions légales (90 à 93 %) et les pages « Qui sommes-nous » (80 à 83 %) sont très proches d'un site à l'autre. C'est normal pour les mentions légales, qui portent sur le même éditeur. Pour « Qui sommes-nous », c'est acceptable, mais ces pages ne doivent pas viser de requête.

### 4.2 Lecture des pages (Foix, Auch, Pamiers, Saint-Gaudens, Albi)

Les pages de trajet partent d'un même gabarit. Le paragraphe sur la route est propre au départ, et une section est propre à l'établissement (oncologie, suivi à Rangueil, hospitalisation à Purpan). Les parties suivantes, en revanche, étaient identiques quel que soit l'établissement :

1. Le paragraphe « Prise en charge à [ville] » se terminait par la même phrase sur 28 pages et 3 sites (« Pour un rendez-vous du matin, le départ se fait tôt… »). Le patient ne savait pas quoi dire à l'appel pour **son** établissement.
2. La réponse FAQ à « Un patient en ALD paie-t-il le trajet depuis [ville] ? » commençait par « Ils le sont lorsque… » (28 pages, texte visible et JSON-LD). Cette phrase ne répond pas à la question posée.
3. Le paragraphe CPAM est identique, au kilométrage près. C'est normal : la règle est la même partout.

**Corrections faites (fond inchangé) :**

- **Point 1.** La phrase commune est remplacée par une consigne d'appel propre à l'établissement. Elle reprend uniquement des repères déjà publiés et sourcés sur la page d'accès du même site :
  - **Oncopole** : signaler si la convocation indique la radiothérapie ou une autre entrée que l'accueil principal, et si la séance peut se prolonger (source : page d'accès du site, d'après [iuct-oncopole.fr/l-acces](https://www.iuct-oncopole.fr/l-acces)).
  - **Purpan** : donner le bâtiment (Pierre-Paul Riquet, Paule de Viguier ou Hôpital des Enfants) et le service ; pour une sortie d'hospitalisation, dire que l'heure du retour reste à confirmer.
  - **Rangueil** : préciser Rangueil ou Larrey, le bâtiment, l'heure de présentation et si le retour a lieu le jour même.
- **Point 2.** « Ils le sont lorsque le transport est lié à une ALD » devient « Le trajet est remboursé à 100 % lorsqu'il est lié à une ALD… ; sinon le taux habituel est de 55 % ». Le contenu est identique à celui des accueils (« 55 % ou 100 % selon votre situation »). Le texte visible et le JSON-LD sont alignés.
- **Coquilles :** 11 élisions corrigées (« de Auch », « de Agen », « de Albi » → « d'Auch », « d'Agen », « d'Albi »).

**Restant :**

- **Albi → Purpan / Saint-Gaudens → Purpan (51,4 %).** La section « Chirurgie ambulatoire à Purpan » et la consigne d'appel sont les mêmes pour toutes les pages Purpan, ce qui est logique pour une même destination. Les paragraphes sur la route diffèrent déjà. Je ne recommande pas de fusion, car les deux requêtes (« taxi Albi Purpan » et « taxi Saint-Gaudens Purpan ») sont distinctes.
- **Piste suivante :** remplacer la section commune « Chirurgie ambulatoire à Purpan depuis [ville] » par une information propre au départ, par exemple le lieu de rendez-vous habituel ou l'organisation d'un retour tardif vers une ville éloignée. Elle doit être confirmée par l'exploitant.
- **Fusions :** aucune recommandée. Je n'ai trouvé aucune paire de pages qui réponde à la même recherche sans valeur distincte. Aucune URL n'a été supprimée ni redirigée.

### 4.3 Estimations, distances et consignes à valider (non modifiées)

- **« Comptez environ 1 heure jusqu'à Toulouse… »** figure mot pour mot sur 12 pages : Auch, Castres et Foix vers l'Oncopole ; Albi, Auch, Castres, Foix et Saint-Gaudens vers Purpan ; Albi, Auch, Foix et Saint-Gaudens vers Rangueil. Les distances annoncées vont de 75 à 95 km. Le contrôle OSRM du rapport Codex (§ « Distances et durées à confirmer ») donne 68 à 74 minutes jusqu'à l'hôpital pour Castres. Je n'ai pas remplacé ces estimations, faute de source vérifiable plus précise. Je recommande d'écrire « environ 1 h à 1 h 15 jusqu'à l'hôpital, selon la circulation » après validation de l'exploitant.
- **Tarbes (3 pages) :** « Un accord préalable est obligatoire au-delà de 150 km aller », pour un trajet mesuré à environ 148–155 km selon l'établissement (rapport Codex). Le patient ne sait pas de quel côté du seuil il se trouve. Il faut une formulation validée, par exemple « le trajet est proche du seuil de 150 km : faites vérifier par votre médecin si un accord préalable est nécessaire ».
- **FAQ ALD des pages de trajet :** « Pour une série de trajets de plus de 50 km, prévoyez l'accord préalable. » La même page précise ailleurs « sauf séries liées à une ALD ». La réponse à un patient en ALD paraît donc contredire la règle affichée juste au-dessus. Source à confirmer : [ameli, frais de transport](https://www.ameli.fr/assure/remboursements/rembourse/frais-transport), que je n'ai pas pu relire (403). **Validation requise avant de toucher au fond.**
- **Bandeaux de chiffres :**
  - Les chiffres « 13 villes de départ à 1 h – 2 h » (Oncopole, Purpan) et « 8 villes » (Rangueil) correspondent bien au nombre de pages. En revanche, Montauban et Pamiers sont annoncés à environ 50 minutes sur leurs propres pages : la tranche « 1 h – 2 h » est inexacte pour elles.
  - Clinique de l'Union, « 9 communes du nord-est toulousain » : la liste affichée comprend Mirail, Saint-Cyprien, Toulouse centre et Saint-Michel, qui ne sont pas au nord-est.
  - À corriger après validation de l'intitulé.
- **Carcassonne « ≈ 95 km par l'A61 » :** cohérent avec les distances publiques (environ 98 km jusqu'à Matabiau selon un comparateur commercial, source non officielle). Rien à changer.

## 5. Référencement « taxi conventionné »

### 5.1 Intention principale par page importante

| Site | Page | Requête principale visée | Titre (`<title>`) | H1 |
| --- | --- | --- | --- | --- |
| Oncopole | `/` | taxi conventionné Oncopole Toulouse | Taxi conventionné IUCT-Oncopole Toulouse \| Séances et soins | Taxi conventionné à l'IUCT-Oncopole |
| Oncopole | `/acces/` | accès IUCT-Oncopole en taxi, dépose-minute | Accès à l'IUCT-Oncopole en taxi \| Toulouse | Arriver à l'IUCT-Oncopole en taxi |
| Oncopole | `/radiotherapie/`, `/chimiotherapie/`, `/tep-scan/` | taxi radiothérapie / chimiothérapie / TEP Oncopole | propres à chaque page | propres à chaque page |
| Purpan | `/` | taxi conventionné CHU Purpan | Taxi conventionné Purpan Toulouse \| Dépose au bon bâtiment | Taxi conventionné vers le CHU Purpan |
| Purpan | `/acces/` | accès Pierre-Paul Riquet, halls de Purpan | **Accès en taxi au CHU Purpan \| Pierre-Paul Riquet et halls** (modifié, avant : « Bâtiments et dépose ») | Trouver la bonne entrée au CHU Purpan |
| Rangueil | `/` | taxi conventionné Rangueil Larrey | Taxi conventionné Rangueil et Larrey \| CHU de Toulouse | Taxi conventionné vers Rangueil et Larrey |
| Rangueil | `/acces/`, `/hopital-larrey/` | Rangueil ou Larrey, quelle adresse ; taxi Larrey | propres | « Rangueil ou Larrey : quel lieu donner au chauffeur ? » |
| Clinique de l'Union | `/` | taxi conventionné Clinique de l'Union Saint-Jean | Taxi conventionné Clinique de l'Union \| Saint-Jean, L'Union | Taxi conventionné vers la clinique de l'Union |
| Clinique de l'Union | `/clinique-ou-marquisat/`, `/chirurgie-ambulatoire/` | Union ou Marquisat ; taxi ambulatoire Union | propres | propres |
| Carcassonne | `/` | taxi conventionné Carcassonne Toulouse | Taxi conventionné Carcassonne Toulouse \| Trajet médical | Taxi conventionné de Carcassonne vers Toulouse |
| Carcassonne | `/vers-oncopole/`, `/vers-purpan/`, `/vers-rangueil/` | taxi Carcassonne → établissement | propres | propres |

- **Accueils :** les 5 combinent « taxi conventionné » et la destination dans le titre, le H1 et la meta description, de façon naturelle et sans bourrage.
- **Pages d'accès et articles :** ils formulent la question du patient (« Rangueil ou Larrey : quel lieu donner au chauffeur ? »).
- **Répétition de l'expression :** « taxi conventionné » figure dans 76 titres sur 133, surtout sur les pages de trajet et de soins, où c'est l'intention réelle. Les pages d'accès, de préparation, d'actualités, « Qui sommes-nous » et mentions légales ne la répètent pas. Je ne recommande pas d'aller plus loin.

### 5.2 Contrôles techniques

| Contrôle | Résultat |
| --- | --- |
| Un seul H1 par page | 133/133 |
| Hiérarchie des titres (pas de saut, H2 → H4 par exemple) | Aucun saut détecté |
| Canoniques | 128/128 égales à l'URL de la page ; 404 sans canonique |
| Sitemaps | 128 URL ; aucune en 404, redirigée ou en `noindex` (hors Oncopole, prévu) ; images déclarées présentes |
| robots.txt | `Disallow:` vide et lien vers le sitemap sur les 5 sites |
| JSON-LD | Valide sur 133/133 ; FAQ visible = `FAQPage` sur toutes les pages qui en ont ; pas d'`aggregateRating` |
| « VSL » | 7 occurrences, toutes dans la question explicative « VSL ou taxi conventionné pour aller … ? » et sa réponse, sur les 4 accueils toulousains. Inchangé. Aucune dans les titres ni les descriptions. |
| Indexation | Oncopole : 31/31 balises `noindex` et `X-Robots-Tag: noindex, follow`. Purpan, Rangueil, Clinique de l'Union, Carcassonne : 0 `noindex` dans le dépôt et en ligne (en-têtes et balises vérifiés). **Aucun écart.** |
| Lighthouse SEO | 100 sur les 4 sites publics et leurs pages ; 69 à Oncopole, uniquement à cause du `noindex` voulu |

### 5.3 Concurrents et positions

- **Positions réelles :** non mesurées.
  - L'API PageSpeed et Search Console ne sont pas accessibles depuis cette session : l'API PageSpeed renvoie « quota épuisé », et je n'ai aucun accès Search Console.
  - Le moteur disponible ici n'est pas Google France. Sur les cinq requêtes « taxi conventionné [destination] », il a renvoyé surtout :
    - des annuaires (GobyTaxi, montransport) ;
    - la démarche de conventionnement de la CPAM de Haute-Garonne ;
    - sante.fr, acceslibre et des PDF de l'IUCT (« Se rendre à l'IUCT Oncopole », guide d'accueil).

    **Ni nos sites ni Proxisoins, Transmove, LYNEA ou ISM n'y apparaissent.** C'est un résultat observé, pas une position.
- **Search Console :** pas d'accès en lecture. Le dernier état connu (rapport Codex, 6 décembre) donne quatre propriétés validées, des sitemaps « Opération effectuée » (98 URL découvertes) et des demandes d'indexation en attente. Aucune impression, aucun clic ni aucune requête ne peut encore être rapporté.
- **Sites concurrents :** je n'ai pas pu les rouvrir, car leurs hôtes sont hors de la liste réseau. La comparaison s'appuie sur les observations datées des 3 et 4 décembre (`2026-12-03-reponse-claude-benchmark.md`, `reponse-claude-design.md`) :

  | Ce que le patient trouve | Proxisoins | Transmove | LYNEA | ISM | Nos sites |
  | --- | --- | --- | --- | --- | --- |
  | Page dédiée à l'établissement | Non (pages par ville) | Purpan et Rangueil cités | Environ 15 établissements cités | Non | Oui, un site par établissement, avec sa page d'accès |
  | Point de dépose / bâtiment | Non | Non | Galerie d'entrées | Non | Oui : bâtiments de Purpan, Rangueil ou Larrey, Union ou Marquisat, dépose-minute de l'IUCT |
  | Règles CPAM exactes | Générales | « 100 % remboursés » | « 100 % » dans des cas listés | « jusqu'à 100 % » | 55 % ou 100 %, accord préalable, transport partagé, sources Ameli |
  | Réservation | Formulaire en ligne | WhatsApp et formulaire | WhatsApp, SMS et formulaire | Formulaire | **Téléphone uniquement** (choix maintenu) |
  | Avis | Compteurs de plateforme | 5,0 sur 76, widget | Aucun | Non sourcés | Lien vers la fiche Google, pas d'avis recopié |

- **Réponses qui nous manquent encore :**
  - un repère visuel de la zone de dépose, sous forme de photo prise par l'exploitant (Purpan et Rangueil restent sans photo de leur entrée exacte) ;
  - une indication honnête de l'organisation d'une journée complète depuis les villes à 2 h (Pau, Lourdes, Rodez) : attente, repas, retour tardif ;
  - pour le site de Carcassonne, une réponse claire aux questions « qui paie l'attente sur place ? » et « que se passe-t-il si la sortie est tardive ? », à rédiger avec l'exploitant d'après la convention CPAM.

## 6. Mobile et vitesse

### 6.1 Contrôles mobiles (390 px) et ordinateur (1 366 px)

| Contrôle | Résultat |
| --- | --- |
| Débordement horizontal | 0 page |
| Zones tactiles du menu horizontal | **40 px → 44 px** (corrigé dans `assets/site.css` des 5 sites) |
| Autres zones tactiles | Boutons d'appel 48 px, liens du pied de page 44 px. Le lien « Voir les accès officiels du CHU » de l'encadré Purpan fait moins de 24 px de haut, car c'est un lien de texte (exception WCAG 2.5.8). |
| Contraste | Lighthouse Accessibilité 100/100 sur toutes les pages mesurées, contraste compris |
| Focus clavier | Visible (contour de 3 px), lien d'évitement en premier |
| Mouvement réduit | Animations coupées |
| Images | Dimensions `width`/`height` présentes sur toutes les images du HTML ; photo principale des accueils en `fetchpriority="high"` sans chargement différé ; logo SVG |

### 6.2 Lighthouse mobile

Les mesures sont de laboratoire : Lighthouse 12, limitation simulée (4G lente, CPU ×4). Elles ont été faites le 6 décembre 2026.

**Production, avant correction** (domaines en ligne, état `cca1249` déployé) :

| URL | Perf. | Access. | SEO | LCP | TBT | CLS | Poids |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| taxi-purpan.top/ | 100 | 100 | 100 | 1,2 s | 20 ms | 0 | 182 Ko |
| taxi-rangueil.top/ | 99 | 100 | 100 | 1,8 s | 90 ms | 0 | 156 Ko |
| taxi-clinique-union.top/ | 99 | 100 | 100 | 2,0 s | 0 ms | 0 | 185 Ko |
| taxi-carcassonne-toulouse.top/ | 99 | 100 | 100 | 2,0 s | 0 ms | 0 | 204 Ko |
| taxi-purpan.top/acces/ | 100 | 100 | 100 | 1,1 s | 0 ms | 0 | 16 Ko |
| taxi-purpan.top/depuis-foix/ | 98 | 100 | 100 | 2,3 s | 0 ms | 0 | 162 Ko |
| taxi-oncopole.top | — | — | — | Connexion coupée (migration en cours) | | | |

Ces chiffres sont cohérents avec le point de comparaison du rapport Codex du 5 décembre (99 ou 100 sur les quatre accueils publics).

Le score « Bonnes pratiques » est de 96 en ligne. La seule cause est une erreur de console : **le script `static.cloudflareinsights.com/beacon.min.js` (Cloudflare Web Analytics) est injecté par Cloudflare en production.** Il ne figure pas dans le dépôt et a été bloqué par le réseau de l'audit. Voir §8.

**Local, avant / après, conditions identiques** (serveur local non compressé, d'où des LCP plus élevés qu'en production) :

| Page | Perf. avant → après | LCP avant → après | CLS | TBT |
| --- | --- | --- | ---: | ---: |
| Oncopole `/` | 98 → 98 | 2,3 → 2,3 s | 0 | 0 |
| Purpan `/` | 98 → 98 | 2,3 → 2,4 s | 0 | 0 |
| Rangueil `/` | 99 → 99 | 2,2 → 2,2 s | 0 | 0 |
| Clinique de l'Union `/` | 98 → 98 | 2,3 → 2,4 s | 0 | 0 |
| Carcassonne `/` | 98 → 98 | 2,3 → 2,3 s | 0 | 0 |
| Oncopole `/acces/` | 100 → 100 | 1,1 → 1,1 s | 0 | 0 |
| Purpan `/acces/` | 100 → 100 | 1,1 → 1,1 s | 0 | 0 |
| Purpan `/depuis-foix/` (version finale) | 100 → 100 | 1,2 → 1,2 s | 0 | 0 |

Les écarts de 0,1 s sur les accueils relèvent du bruit de mesure : seul le HTML hors premier écran a changé. Les objectifs LCP < 2,5 s et CLS < 0,1 sont tenus partout.

**INP :** aucune donnée terrain disponible (sites trop récents, PageSpeed indisponible). Le TBT de laboratoire, de 0 à 90 ms, est donné à titre de diagnostic distinct.

**Essai retiré.** J'avais d'abord passé la photo de tête des 66 pages internes en chargement immédiat avec `fetchpriority="high"`, car elle apparaît au premier écran mobile, à 350–428 px du haut. Mesure faite, le LCP de laboratoire des pages de trajet passait de 1,1–1,2 s à 2,0–2,1 s, avec ou sans priorité haute. J'ai donc rétabli `loading="lazy"` (commit `ce97fb8`).

**Vraie cause du poids de ces pages :** chaque photo de trajet fait 1 200 px de large, soit environ 149 Ko pour Foix, pour 358 px affichés sur mobile.

**Recommandation :** produire une variante de 600 à 768 px et la servir via `srcset`/`sizes`, comme pour la photo de l'accueil de Rangueil. Je ne l'ai pas fait ici, car cela crée 33 nouveaux fichiers dont il faut conserver les métadonnées de licence.

### 6.3 Carte et scripts tiers

- La carte Google ne fait aucune requête avant le clic (vérifié sur les 5 accueils, à 390 px et à 1 366 px).
- Aucune police web ni aucun plugin. Seul script tiers : la balise Cloudflare injectée côté serveur (§8).

## 7. Fichiers modifiés

Commits locaux sur `refonte`, **non poussés** :

- `ae32558` — Audit qualité : liens répétés, cartes mal ciblées, FAQ ALD, photos de tête
- `ce97fb8` — Rétablir le chargement différé des photos de tête
- commit du présent rapport (voir `git log`)

Différence nette par rapport à `cca1249` : 39 fichiers du site, 112 lignes modifiées, plus ce rapport.

- `*/index.html` (5 accueils) : liens officiels répétés et cartes de service.
- `*/assets/site.css` (5) : hauteur des liens du menu.
- `oncopole/depuis-{agen,albi,auch,cahors,castres,foix,lourdes,pamiers,pau,rodez,saint-gaudens,tarbes,…}/index.html` : consigne d'appel, FAQ ALD, élisions. Même traitement pour les pages de trajet concernées de `purpan/` et `rangueil/`, 28 pages au total.
- `purpan/acces/index.html` : titre et `og:title`.
- `audits/audit-final-qualite-seo.md` : le présent rapport.

**Aperçus :** aucun aperçu publié. Je n'ai rien déployé, conformément aux consignes. Les sites peuvent être relus localement avec n'importe quel serveur statique pointé sur le dossier du site.

## 8. Points qui exigent une validation

1. **Script Cloudflare Web Analytics** (`static.cloudflareinsights.com`), injecté en production sur les 4 sites publics. Il contredit la règle « aucun script tiers ». Les mentions légales (sections Éditeur, Coordonnées, Hébergement, Autres sites, Transport des patients, Indépendance) ne contiennent aucune rubrique sur les données personnelles ni sur la mesure d'audience. Le propriétaire doit choisir entre désactiver la mesure dans Cloudflare et ajouter une mention à faire valider. Je n'ai touché ni à Cloudflare ni à ce texte.
2. **Oncopole :** terminer la bascule DNS et DNSSEC, puis retirer le `noindex` et soumettre le sitemap. Le site n'est pas prêt tant que le domaine ne répond pas en HTTPS.
3. **FAQ ALD des pages de trajet :** la phrase « prévoyez l'accord préalable » est adressée à un patient en ALD alors que la page indique une exception pour les séries liées à une ALD (§4.3). Le fond doit être validé d'après [ameli, frais de transport](https://www.ameli.fr/assure/remboursements/rembourse/frais-transport).
4. **Seuil de 150 km depuis Tarbes** (3 pages) : formulation à valider.
5. **Durée « environ 1 heure »** (12 pages) : nouvelle estimation à fournir ou à valider (§4.3).
6. **Bandeaux de chiffres :** la tranche « 1 h – 2 h » inclut Montauban et Pamiers ; l'intitulé « 9 communes du nord-est toulousain » ne correspond pas à la liste de la Clinique de l'Union.
7. **Liens externes non vérifiables d'ici :** 3 URL ameli.fr (403), Altius (anti-robot) et 9 hôtes hors liste réseau (§3.3). À contrôler dans un navigateur.
8. **Checklist de la Clinique de l'Union :** à tester à la main.
9. **Variantes d'images mobiles** pour les 33 photos de trajet (§6.2), si l'on veut gagner du poids sur ces pages.
10. **Push :** les commits sont locaux. Il faut une validation explicite avant tout envoi sur `origin/refonte`, puisque la publication pourrait être déclenchée par la branche.
