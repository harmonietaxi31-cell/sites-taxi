# Mission ChatGPT — suite de l'audit final (6 décembre 2026)

Point de départ : `audits/audit-final-qualite-seo.md` (audit de Claude du 6 décembre 2026, branche `refonte`). Lis-le d'abord, en particulier les §4.3 et §8.

## Règles inchangées

- Branche `refonte` uniquement. Ne touche jamais à `main`, au site harmonie-taxi.fr ni à sa fiche Google.
- **Un push sur `refonte` peut déclencher la mise en ligne.** Pousse seulement avec l'accord du propriétaire.
- Ne modifie aucune fiche Google, aucun réglage Search Console, Cloudflare ou OVH, aucun DNS sans accord écrit.
- **Oncopole garde son `noindex`** (31 balises et `_headers`) jusqu'à la fin de la bascule DNS. Les quatre autres sites restent indexables.
- Réservation uniquement par téléphone, avec le numéro propre à chaque site. Aucun formulaire.
- « Taxi conventionné » pour désigner le service. « VSL » seulement dans la question explicative « VSL ou taxi conventionné pour aller … ? » et sa réponse, sur les 4 accueils toulousains.
- Aucun avis recopié, aucun chiffre inventé, aucune promesse de remboursement ou de délai non confirmée.
- FAQ visible et JSON-LD `FAQPage` toujours identiques : modifie les deux ensemble.

## Déjà fait par Claude (ne pas refaire, ne pas écraser)

Commits `ae32558` à `833241f` :

- Liens officiels en double retirés des accueils. Le lien `chu-toulouse.fr/sites-hospitaliers` de l'accueil Purpan n'apparaît plus qu'une fois, dans l'encadré « Où se faire déposer ? ».
- 7 cartes « En savoir plus » réorientées vers leur page dédiée (`/radiotherapie/`, `/chimiotherapie/`, `/chirurgie-ambulatoire/`, `/depuis-jolimont-roseraie/`, `/depuis-l-union-saint-jean/`, `#par-commune`).
- Pages de trajet (Oncopole, Purpan, Rangueil) :
  - consigne d'appel propre à l'établissement ;
  - réponse FAQ ALD reformulée (« Le trajet est remboursé à 100 % lorsqu'il est lié à une ALD… ») ;
  - élisions « d'Auch », « d'Agen », « d'Albi ».
- Liens du menu mobile `.site-paths a` à 44 px (`assets/site.css`, 5 sites).
- Titre de `purpan/acces/` : « Accès en taxi au CHU Purpan | Pierre-Paul Riquet et halls ».
- Macaron : `assets/macaron-taxi-conventionne.webp` (logo Assurance Maladie et macaron, sans voiture), demandé par le propriétaire. L'ancien fichier `macaron-taxi-conventionne-assurance-maladie.webp` est supprimé. Ne le remets pas.
- Photos de tête des pages internes : laisser `loading="lazy"`. Le chargement immédiat a été testé et dégrade le LCP de laboratoire.

## Ce qu'il te reste à faire

### A. Sans validation (à faire maintenant)

1. **Checklist de la Clinique de l'Union.** Teste-la à la main sur l'accueil, à 390 px : compteur, message « tout est prêt », lecteur d'écran (`aria-live`). Le test automatique de Claude ne l'a pas trouvée avec les sélecteurs `.refined-home .checklist`. Corrige si elle ne fonctionne pas.
2. **Deux libellés de « Nos services »** qui ne décrivent pas leur page cible :
   - Rangueil, « Cliniques et centres de soins de Toulouse » → `/suivi-et-reeducation/`. Renomme-le d'après la page, par exemple « Suivi et rééducation à Rangueil ou Larrey ».
   - Clinique de l'Union, « Hôpitaux et cliniques de Toulouse » → `/clinique-ou-marquisat/`. Renomme-le, par exemple « Clinique de l'Union ou Marquisat ».
3. **Liens internes très répétés sur deux accueils.** 7 liens vers `/acces/` à Carcassonne et 7 vers `/suivi-et-reeducation/` à Rangueil. Retire-en un ou deux dans le guide local (section `.local-guide`), sans toucher au menu ni aux cartes.
4. **Variantes d'images mobiles des pages de trajet.** Les 33 photos de secteur font 1 200 px pour environ 358 px affichés sur mobile (exemple : `taxi-conventionne-foix-chateau.webp`, 149 Ko).
   - Crée une variante de 768 px par photo (`-768.webp`), en conservant les métadonnées EXIF et XMP et la licence.
   - Ajoute `srcset` et `sizes` sur l'`<img>` de `.page-photo`. Garde `loading="lazy"` et les `width`/`height` actuels.
   - Mesure avant et après avec Lighthouse mobile sur `/depuis-foix/` (Oncopole et Purpan). Ne garde la modification que si le LCP ne se dégrade pas.
5. **Liens externes à vérifier dans un navigateur** (non contrôlables depuis l'environnement de Claude) :
   - les 3 URL `ameli.fr` (frais de transport, transports en ALD, accord préalable) ;
   - `altius-formations.com/contact` ;
   - `demarche.numerique.gouv.fr/commencer/taxis-demande-de-conventionnement-2025-2029` ;
   - `entreprendre.service-public.gouv.fr/vosdroits/F1347` ;
   - `neurologie-psychiatrie.lequotidiendumedecin.fr/…tep-scan…` ;
   - `hopital.fr/…hopital-larrey,12143` ;
   - `sante.fr/node/1264002` ;
   - `taxi-toulouse.fr`, `taxi-toulouse31.fr`, `harmonie-taxi.fr`, `cloudflare.com`.

   Remplace un lien mort uniquement par une page officielle qui traite le même sujet.

### B. Après validation du propriétaire (propose le texte, n'applique qu'avec son accord)

6. **FAQ ALD des pages de trajet** (20 pages, texte visible et JSON-LD). La réponse se termine par « Pour une série de trajets de plus de 50 km, prévoyez l'accord préalable. » Or la même page indique l'exception « sauf séries liées à une ALD ». Propose une formulation cohérente avec ameli.fr (page « Frais de transport »), en citant la source.
7. **Seuil de 150 km depuis Tarbes** (`depuis-tarbes/` sur Oncopole, Purpan et Rangueil). « Un accord préalable est obligatoire au-delà de 150 km aller » pour un trajet d'environ 148 à 155 km. Proposition : « Le trajet est proche du seuil de 150 km aller : faites vérifier par votre médecin si un accord préalable est nécessaire. »
8. **Durée « Comptez environ 1 heure jusqu'à Toulouse… »** (12 pages : Auch, Castres et Foix vers l'Oncopole ; Albi, Auch, Castres, Foix et Saint-Gaudens vers Purpan ; Albi, Auch, Foix et Saint-Gaudens vers Rangueil). Propose « environ 1 h à 1 h 15 jusqu'à l'hôpital selon la circulation » en t'appuyant sur le tableau OSRM du rapport Codex, ou garde le texte si le propriétaire confirme.
9. **Bandeaux de chiffres des accueils.**
   - « 13 villes de départ à 1 h – 2 h » (Oncopole, Purpan) et « 8 villes » (Rangueil) comptent Montauban et Pamiers, annoncés à environ 50 minutes. Proposition : « 13 villes de départ de la région ».
   - Clinique de l'Union, « 9 communes du nord-est toulousain » : la liste contient Mirail, Saint-Cyprien, Toulouse centre et Saint-Michel. Proposition : « 9 secteurs de départ ».
10. **Script Cloudflare Web Analytics** (`static.cloudflareinsights.com`), injecté en production. Les mentions légales n'ont aucune rubrique « données personnelles » ni « mesure d'audience ». Le propriétaire choisit entre deux options :
    - (a) désactiver la mesure dans Cloudflare ;
    - (b) ajouter une rubrique aux 5 mentions légales.

    Pour (b), rédige un texte court et factuel (mesure d'audience sans cookie par Cloudflare, Inc.) à faire valider.
11. **Pages de trajet Purpan encore proches.** Albi → Purpan et Saint-Gaudens → Purpan : 51 % de suites de 5 mots communes. La section « Chirurgie ambulatoire à Purpan depuis [ville] » est identique sur les pages Purpan. Remplace-la par une information propre au départ, confirmée par l'exploitant (horaire de départ habituel, retour tardif, pause sur le trajet). Ne rallonge pas les pages pour atteindre un nombre de mots. Aucune fusion d'URL n'est recommandée.
12. **Macaron.** Le visuel actuel affiche le logo de l'Assurance Maladie, à la demande du propriétaire. Si la CPAM ou le propriétaire demande de le retirer, la version sans logo est dans le commit `9c1b986`. Une photo nette du macaron réel (de face, de l'extérieur, en plein jour) reste la meilleure option.

### C. Infrastructure (Codex ou propriétaire, pas ChatGPT)

- Oncopole : terminer la bascule DNS et DNSSEC. Ensuite seulement :
  - retirer les 31 `noindex` et la ligne `X-Robots-Tag` de `oncopole/_headers` ;
  - contrôler HTTPS, la 404, le sitemap et le cache ;
  - soumettre le sitemap dans Search Console.
- Après mise en ligne : PageSpeed Insights mobile sur les 5 accueils quand le quota de l'API sera disponible, puis INP terrain dès que les données existent.

## Contrôles avant chaque commit

- Un seul `<h1>` par page. Canonique égale à l'URL. Page présente dans `sitemap.xml`. Les 404 sans canonique ni sitemap.
- Liens internes et ancres existants (aucun mort aujourd'hui).
- FAQ visible = JSON-LD. « VSL » seulement dans la question explicative.
- Numéro `tel:` du site sur chaque page :

  | Site | Numéro |
  | --- | --- |
  | Oncopole | +33582951857 |
  | Purpan | +33582951886 |
  | Rangueil | +33582951885 |
  | Clinique de l'Union | +33582951872 |
  | Carcassonne | +33448230367 |

- `noindex` : 31/31 sur Oncopole, 0 ailleurs.
- Consigne chaque changement dans `audits/rapport-codex-deploiement.md` ou dans un nouveau rapport daté.
