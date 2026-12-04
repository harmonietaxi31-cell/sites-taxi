# Revue de design — sites taxi conventionné (branche refonte)

4 décembre 2026 · Harmonie Taxi

## Synthèse

Les cinq sites sont aujourd'hui la même page en cinq couleurs : sur iPhone, seuls la teinte, le logo et la police du titre changent. Chaque page fait environ 13 écrans et 1 250 mots, et les photos de repère n'arrivent qu'au 12e ou 13e écran.

La base est saine. Le travail consiste surtout à raccourcir, à remonter les photos utiles et à donner à chaque site un outil et un mouvement qui lui appartiennent.

**À garder**

- Bouton d'appel fixe en bas d'écran sur iPhone (48 px de haut), qui laisse la place à la barre d'accueil.
- Contrastes conformes partout : de 6,5:1 (Carcassonne) à 15:1 (Rangueil), pour un minimum requis de 4,5:1.
- Boutons et menus d'au moins 44 px de haut, aucune erreur JavaScript, animations coupées quand l'iPhone demande moins de mouvement.
- Aucune légende sous les photos et crédits repliés en pied de page : c'est la bonne règle.

**À corriger sur les cinq sites**

- Même ordre de 16 sections, même menu rapide de 6 liens, même guide CPAM de près de 1 900 px (plus de deux écrans).
- Trois cartes aux textes identiques sur les cinq sites, sous des titres différents : hors Oncopole, au moins un texte ne répond plus à son titre. Exemple à Rangueil : « Prévenir quand le service confirme la sortie » est suivi d'un texte sur la prise en charge CPAM.
- Titre principal trop serré (−0,055 em, environ −2 px par lettre) et « : » rejeté en début de ligne (titre de Rangueil, titre CPAM).
- Visionneuse : sur iPhone, la photo passe de 305 à 316 px de large, sans balayage ni fermeture en touchant le fond.
- Schéma des axes routiers identique partout : ses noms de villes s'affichent à environ 7 px sur iPhone, et sa légende de deux lignes est le seul texte encore placé sous une image.
- Mouvement presque absent sur iPhone : les effets actuels se déclenchent au survol de la souris.

Différencier la structure sert aussi le référencement : l'[audit du 3 décembre](https://github.com/harmonietaxi31-cell/sites-taxi/blob/refonte/audits/2026-12-03-reponse-claude-benchmark.md) mesurait 69 à 78 % de similarité entre les sites, avec un risque de « pages satellites ». Hors design mais bloquant avant publication : les mentions légales contiennent encore « [À CONFIRMER] ».

Périmètre : branche refonte, commit 1aa8a5f ; rendus iPhone 390 × 844 et bureau 1 366 px ; photos contrôlées sur Wikimedia Commons.

## Concurrents : ce qu'on reprend, ce qu'on évite

[Proxisoins](https://www.proxisoins.fr/) est une plateforme nationale de réservation (ambulance, VSL, taxi conventionné), pas un taxi : sa page est un bon modèle de clarté, mais ses preuves chiffrées ne se transposent pas à un exploitant seul. Point commun des quatre concurrents : aucun texte sous les photos.

| Concurrent | Ce qui rend la page propre | À reprendre sur nos sites | À éviter |
| --- | --- | --- | --- |
| [Proxisoins](https://www.proxisoins.fr/) | Promesse courte dans le titre (« réservé en 2 minutes »), parcours en 4 étapes numérotées, rythme régulier (un titre, quatre points courts, un seul bouton par bloc), FAQ de 6 questions, pied de page en 3 rubriques | Une promesse courte et vraie, un parcours numéroté, une FAQ de 5 questions propre à chaque établissement, un pied de page rangé par rubriques | Compteurs (81 194 transports) et fil des demandes en direct : propres à une plateforme. Réservation en ligne : exclue, l'appel reste le seul canal |
| [Transmove](https://transmove-vsl.fr/) | Photo d'un chauffeur aidant une passagère, bloc d'avis Google (5,0 sur 76) avec lien pour en déposer un, FAQ groupée par thème | Une vraie photo du chauffeur ou du véhicule, avec accord écrit des personnes visibles ; un lien « Laisser un avis » à côté de la note | « 100 % remboursés » sans condition |
| [LYNEA](https://taxivsltoulouse.fr/services/taxi-vsl-toulouse/) | Galerie de 4 établissements (dont Pierre-Paul Riquet et l'Oncopole) sans légende, encadré des documents à préparer | La galerie d'entrées d'établissement, surtout pour Carcassonne ; l'encadré documents en liste courte | Logo « partenaire » d'une clinique, photo de carte Vitale issue d'une banque d'images |
| [ISM](https://ism-taxi-vsl-occitan.fr/) | Numéro cliquable répété environ 5 fois, vidéo en fond de hero | Rien de plus : le bouton d'appel fixe de nos sites fait mieux | Vidéo de fond (lourde sur mobile), photos de bâtiments non identifiés, avis non datés |

Proxisoins s'appuie aussi sur 40 pages par ville. Pour nos cinq sites, la visibilité viendra du contenu propre à chaque établissement, pas de pages supplémentaires. Inutile d'ajouter un balisage FAQ : Google n'affiche plus ce résultat enrichi depuis le 7 mai 2026 ([Google Search Central](https://developers.google.com/search/docs/appearance/structured-data/faqpage)). Positions Google et trafic des concurrents : non mesurés ici.

## IUCT-Oncopole — le calme des séances répétées

Personnalité visée : la régularité et le calme, pour des patients en traitement qui reviennent souvent. Vert sapin et or, titres en serif, mouvements lents.

1. **Hero (`.intro`)** — Titre : « Vos séances à l'Oncopole, préparées dès le premier appel ». Mention au-dessus : « IUCT-Oncopole · Toulouse » au lieu de « IUCT ».
   - Police du titre : `ui-serif, Georgia, serif` (New York sur iPhone), réservée à ce site.
   - Mouvement : la double vague du logo, agrandie en filigrane derrière le titre, se dessine une seule fois au chargement (environ 1,2 s).
2. **Outil `#repere` « Préparer une série de séances »** — Remplacer les deux accordéons par une frise verticale « Le déroulé d'une séance ».
   - 1 · L'aller : dépose à l'entrée indiquée sur la convocation.
   - 2 · Pendant les soins : si la séance s'allonge, prévenez le chauffeur.
   - 3 · Le retour : reprise au point convenu à l'avance.
   - Mouvement : le trait se dessine au fil du défilement, et chaque pastille se remplit quand son étape apparaît. Bouton d'appel sous la frise.
3. **Un seul encadré « La séance se prolonge ? »** — Le retard de fin de séance est traité aujourd'hui à trois endroits (`#repere`, `#section-6`, `#section-9`). Le regrouper dans un encadré placé juste après la frise : icône d'horloge, deux phrases, lien d'appel.
   - Supprimer au passage `#section-6`, la section « Transport pour vos soins et rendez-vous réguliers » et `.planning`, qui se répètent.

**Photos**

- Hero : la photo actuelle montre bien l'IUCT, mais elle est penchée, avec un panneau de sens unique au premier plan et un ciel gris. La remplacer par une vue droite de l'entrée (candidates « IUCT Oncopole 1 » à « 4 », voir la section Photos).
- À défaut, la recadrer depuis l'original Commons (3 648 px de large) sur sa partie gauche : l'auvent et l'enseigne de l'institut, sans le poteau.
- Retirer les deux photos Téléo : l'une ne montre pas l'Oncopole, l'autre est prise depuis une cabine, avec des passagers reconnaissables de dos.
- Repère idéal : la zone de dépose devant l'entrée principale, photographiée par l'exploitant.

## CHU Purpan — la signalétique d'un grand site

Personnalité visée : l'orientation. Bleu des panneaux hospitaliers, flèches, typographie droite. C'est aussi le seul hero clair des cinq sites : à garder.

1. **Outil `#repere` « Vérifier mon point de dépose »** — Sélecteur de bâtiment en tuiles façon panneaux (fond bleu, texte blanc, flèche) : « Pierre-Paul Riquet », « Hôpital des Enfants », « Paule de Viguier », « Autre bâtiment ».
   - Un toucher ouvre sous la tuile un volet (200 ms) : « À dire au téléphone : Purpan, bâtiment Paule de Viguier, service… ». Le volet pourra accueillir la photo de l'entrée correspondante.
   - Une seule tuile ouverte à la fois, avec `aria-expanded` sur chaque tuile.
2. **Hero (`.intro`)** — Titre : « Purpan : le bon bâtiment dès l'arrivée ». L'aside devient une rangée de trois panneaux cliquables (noms des bâtiments, flèche →) qui mènent au sélecteur.
   - Mouvement : les panneaux arrivent l'un après l'autre, avec 60 ms d'écart.
3. **Les trois cartes de `.sections`** — Les remplacer par une bande « Avant d'appeler, ayez sous les yeux » : quatre pictogrammes de signalétique, Bâtiment · Service · Heure · Retour.
   - Cette bande remplace aussi `#section-7`, identique sur les quatre sites toulousains.

**Photos**

- Hero : l'« artère du site hospitalier » montre la voie interne et un panneau d'orientation, mais aucun bâtiment nommé. La garder en second plan ; en tête, mettre une entrée identifiable, Pierre-Paul Riquet en priorité (le bâtiment le plus cité de la page).
- Retirer la station de tram : utile pour le tram, pas pour le taxi ; personnes assises reconnaissables ; image verticale de 675 px de large.
- Candidates Commons à examiner : « Toulouse - Hôpital Purpan - 20121009 (1) », « Toulouse - CHU de Purpan », « Artère du site hospitalier de Purpan 2 » à « 4 ».
- Piège : « Toulouse - Station Purpan du tram T1 (1c) » montre Pierre-Paul Riquet en construction.

## Rangueil et Larrey — deux hôpitaux, un retour à prévoir

Personnalité visée : la colline et le choix clair. Marine et turquoise, vue aérienne, interactions de bascule.

1. **Hero (`.intro`)** — Interrupteur segmenté « Rangueil | Larrey » en tête de bloc. Le choix met à jour le sous-titre et la ligne « À dire au téléphone » (fondu de 250 ms).
   - Titre : « Rangueil ou Larrey ? Choisissez votre hôpital ». Il supprime aussi le « : » qui ouvre aujourd'hui la deuxième ligne du titre.
2. **Outil `#repere` « Organiser ma reprise après les soins »** — Trois boutons-réponses : « Je connais mon heure de sortie », « Je ne la connais pas encore », « Je sors d'hospitalisation ».
   - Chaque réponse affiche la consigne déjà rédigée dans la page ; un soulignement turquoise glisse sous la réponse choisie.
3. **Les trois cartes de `.sections` en étapes numérotées** — Leurs titres sont justes, mais deux textes sur trois n'y répondent pas. En faire trois étapes reliées par un trait, dans l'ordre chronologique, chacune avec son vrai texte :
   - 1 · Confirmer Rangueil ou Larrey sur la convocation.
   - 2 · Vérifier le mode de transport prescrit (taxi conventionné, pas VSL).
   - 3 · Prévenir le chauffeur quand le service confirme la sortie.
   - Inspiration : le parcours numéroté de Proxisoins.

**Photos**

- Hero : la vue aérienne (Didier Descouens, 2019) est la plus belle image des cinq sites. La garder telle quelle.
- « Hôpital de Rangueil et Téléo » (Olybrius, 2023) : la tour est le vrai repère. Recadrer depuis l'original (5 472 px de large) sur sa moitié droite, pour couper le pylône, le parking et le mur tagué.
- Larrey : aucune photo fiable trouvée. Ne rien afficher plutôt qu'une photo fausse.
- Piège : sur Commons, « ancien hôpital Larrey » désigne le Conservatoire de Toulouse, rue Larrey, et non l'hôpital Larrey du CHU, voisin de Rangueil ([fiche PSS](https://www.pss-archi.eu/immeubles/FR-31555-842.html)).
- Candidate vue du sol : « CHU Rangueil.JPG » (Maxime Lafage, 2012, CC BY-SA 3.0).

## Clinique de l'Union — l'accueil d'une clinique de quartier

Personnalité visée : l'hospitalité et la proximité. Prune et rose poudré, serif douce. C'est le site le plus proche de votre zone (Toulouse 31200, L'Union) : le ton peut être celui du taxi du quartier.

1. **En-tête et hero** — Nom affiché sur une ligne : « Taxi Clinique de l'Union ». Il en prend deux aujourd'hui (en-tête de 121 px, comme à Carcassonne, contre 87 px sur les trois autres sites).
   - La photo d'entrée, avec son panneau de directions, passe en tête sur toute la largeur. Titre : « L'aller, puis le retour après votre intervention ».
   - Police du titre propre au site : `"Iowan Old Style", Palatino, Georgia, serif`, pour ne plus partager Georgia avec l'Oncopole.
2. **Checklist `#repere` « Ma checklist avant la sortie »** — Cases de 28 px dessinées en CSS (20 px aujourd'hui, centrées entre les deux lignes du texte), compteur « 2 sur 3 », coche animée en 150 ms.
   - À 3 sur 3, un encadré apparaît en fondu : « Tout est prêt : vous pouvez appeler », avec le bouton d'appel. Rien n'est enregistré ni envoyé.
3. **Encadré accompagnant sous le hero** — « Sortie ambulatoire : la clinique peut exiger un accompagnant », avec un pictogramme de deux silhouettes. L'information est aujourd'hui répétée dans l'aside du hero et dans `#section-6`.
   - Une phrase suffit pour dire que le taxi ne remplace pas l'accompagnant quand il est exigé ; retirer les redites.

**Photos**

- Hero : « Entrée de la clinique de l'Union » (Abdoucondorcet) est la meilleure photo des cinq sites : entrée et panneau de directions lisibles. La passer en tête.
- « La clinique depuis le boulevard de Ratalens » : nacelle élévatrice rouge à gauche (travaux) et plus de la moitié de l'image en ciel et parking. Recadrer depuis l'original pour couper la nacelle, ou retirer.
- Le Marquisat : aucune photo ; ne pas en ajouter sans source sûre.

## Carcassonne–Toulouse — le voyage, préparé

Personnalité visée : le trajet et le patrimoine. Terre cuite, la Cité, une ligne de route. C'est le seul site dont le sujet est un trajet, pas un établissement.

1. **Outil `#repere` : frise de trajet animée** — Remplacer les trois pastilles actuelles : sur iPhone, elles s'empilent alors que leurs flèches « → » pointent vers la droite. À la place, une ligne verticale :
   - Départ : commune et heure de prise en charge convenues.
   - Trajet : autoroute A61, durée selon la circulation.
   - Arrivée : porte de l'établissement indiquée sur la convocation.
   - Retour : si prévu, horaire à confirmer.
   - Mouvement : un point parcourt la ligne une fois quand la section apparaît (1,5 s).
2. **Mini-outil « Faut-il un accord préalable ? » en tête de `#guide-cpam`** — Deux questions oui/non qui reprennent mot pour mot les critères déjà affichés, exception ALD comprise : trajet aller de plus de 150 km ; au moins 4 trajets de plus de 50 km aller en 2 mois pour le même traitement.
   - Réponse : « Probablement oui : parlez-en à votre médecin » ou « A priori non », toujours suivie de « à confirmer avec votre caisse » et du lien ameli.
   - C'est le site où la question pèse le plus ; l'audit du 3 décembre demandait déjà de préciser ce point ici.
3. **Section `#photos` : « Vos arrivées à Toulouse »** — Remplacer la Cité de nuit (doublon du hero) par des vignettes des entrées toulousaines : Oncopole, Purpan, Rangueil, Clinique de l'Union. Aucun texte sous les vignettes ; le nom s'affiche seulement dans la visionneuse.
   - Idée reprise de la galerie de destinations de LYNEA, avec les photos validées des quatre autres sites.

**Photos**

- Hero : vue aérienne de la Cité (Chensiyuan, 2016, CC BY-SA 4.0). À garder : c'est l'emblème du départ.
- « Cité de Carcassonne depuis le Pont Vieux », de nuit : doublon du hero, avec l'éclat d'un lampadaire. Retirer.
- Repères utiles : les entrées des établissements toulousains (point 3).

## Photos : à garder, retirer ou remplacer

Règle pour les cinq sites : une photo montre ce que le patient verra en arrivant (entrée, auvent, panneau), sans texte dessous. Aujourd'hui, seule l'entrée de la clinique de l'Union remplit pleinement ce rôle, et quatre photos sur onze sont à retirer.

| Site | Photo actuelle | Verdict | Raison |
| --- | --- | --- | --- |
| Oncopole | IUCT vu du parvis | Remplacer ou recadrer | Penchée, panneau routier au premier plan, ciel gris |
| Oncopole | Cabines Téléo | Retirer | Ne montre pas l'Oncopole |
| Oncopole | Vue depuis une cabine Téléo | Retirer | Vue impossible depuis un taxi, passagers reconnaissables |
| Purpan | Artère du site hospitalier | Garder en second plan | Panneau d'orientation utile, aucun bâtiment nommé |
| Purpan | Station de tram | Retirer | Utile au tram, pas au taxi ; personnes visibles |
| Rangueil | Vue aérienne du CHU | Garder | Image de qualité, site reconnaissable |
| Rangueil | Tour et Téléo | Recadrer | Couper pylône, parking et mur tagué |
| Union | Entrée et panneau de directions | Garder, passer en tête | Meilleure photo des cinq sites |
| Union | Façade depuis le boulevard | Recadrer ou retirer | Nacelle de travaux, trop de ciel et de parking |
| Carcassonne | Cité vue du ciel | Garder | Emblème du départ |
| Carcassonne | Cité de nuit depuis le Pont Vieux | Retirer | Doublon du hero |

**Licences des photos gardées**

- Confirmées sur Wikimedia Commons : IUCT (Paternel 1, CC BY-SA 4.0 parmi d'autres licences), CHU de Rangueil (Didier Descouens, CC BY-SA 4.0), Cité vue du ciel (Chensiyuan, CC BY-SA 4.0).
- À lire sur leur page Commons avant publication, faute d'avoir pu l'ouvrir d'ici : artère de Purpan, Rangueil et Téléo, les deux photos de la clinique de l'Union.
- Passer en https les liens de licence écrits `//creativecommons.org` (Purpan, Rangueil), et ajouter « recadrée » au crédit de chaque photo recadrée.

**Candidates sur Wikimedia Commons, à regarder avant intégration**

| Site | Fichier | Auteur | Licence |
| --- | --- | --- | --- |
| Oncopole | IUCT Oncopole 1.jpg à 4.jpg | Luna Lyons, 2019 | CC BY-SA 4.0 (lue sur le n° 4) |
| Rangueil | CHU Rangueil.JPG | Maxime Lafage, 2012 | CC BY-SA 3.0 |

Autres fichiers à examiner, licence à lire : « Toulouse - Hôpital Purpan - 20121009 (1).jpg », « Toulouse - CHU de Purpan.jpg », « Hôpital de Rangueil, voie principale (Toulouse).jpg ».

**Pièges**

- « Ancien hôpital Larrey » : c'est le Conservatoire de Toulouse, pas l'hôpital Larrey du CHU.
- « Toulouse - Station Purpan du tram T1 (1c).jpg » : Pierre-Paul Riquet en construction.
- « Chantier téléphérique Oncopole.jpg » : photo de chantier.

Le plus utile reste une photo par point de dépose, prise par l'exploitant, sans visage ni plaque lisible : authentique, et ses droits appartiennent à l'entreprise. Une licence Creative Commons couvre le photographe, pas l'architecte ; or l'exception de panorama française exclut tout usage commercial ([L122-5 11° du code de la propriété intellectuelle](https://www.village-justice.com/articles/photographie-une-oeuvre-architecturale-prise-dans-espace-public-peut-elle-etre,27935.html)). Préférer les vues où l'entrée et la signalétique priment sur l'architecture, et faire valider en cas de doute : ceci n'est pas un avis juridique.

## Les cinq changements prioritaires

Dans cet ordre : ils rendent chaque page plus courte, plus juste et reconnaissable dès le premier écran.

1. **Raccourcir et réordonner chaque page, de 13 écrans à 6 environ.** Ordre type : hero → outil propre au site → photos du point de dépose → « Ce qu'on vous demandera au téléphone » → FAQ de 5 questions → CPAM et longue distance repliés → avis Google → pied de page.
   - Fusionner les doublons (`#section-6` à `#section-9`, « Transport pour vos soins et rendez-vous réguliers », `.planning`) en un seul bloc court, qui garde les quartiers réellement desservis.
   - Ranger le paragraphe isolé des liens gare et aéroport dans une carte « Trajets non médicaux », en bas du contenu.
   - Remplacer le menu rapide commun par 3 ou 4 liens propres à chaque site.
2. **Remonter les photos du point de dépose, sans texte dessous.** Retirer les quatre photos inutiles, ajouter les entrées validées (section Photos), garder les crédits groupés en pied de page.
   - Supprimer la légende de deux lignes du schéma des axes, dernier texte placé sous une image.
3. **Donner à chaque site son outil et son mouvement signature**, à la place du bloc d'accordéons commun : frise (Oncopole), sélecteur de bâtiment (Purpan), bascule Rangueil/Larrey (Rangueil), checklist animée (Union), trajet animé (Carcassonne).
   - Animations de 150 à 600 ms (1,5 s pour le trajet), jouées une seule fois, déclenchées au toucher ou au défilement, jamais au survol, et coupées par `prefers-reduced-motion`.
   - Ces structures différentes réduisent aussi la similarité entre les cinq sites.
4. **Corriger ce qui fait amateur.**
   - Les trois cartes aux textes copiés d'un site à l'autre : chaque titre doit recevoir son propre texte (hors sujet aujourd'hui à Purpan, Rangueil, l'Union et Carcassonne).
   - L'espacement des lettres du titre principal : de −0,055 em à −0,015 em.
   - Une espace fine insécable avant « : », « ? » et « ! » dans les titres (titre de Rangueil, titre CPAM, carte « Clinique ou Marquisat »).
   - Le point isolé sous le lien des avis Google, dû au `display: inline-flex` du lien : retirer le point ou l'intégrer au lien.
   - Le nom sur deux lignes dans l'en-tête de la clinique de l'Union et de Carcassonne (« Taxi Carcassonne → Toulouse » tient sur une ligne).
   - Le schéma des axes, aux noms de villes d'environ 7 px sur iPhone : le remplacer par la seule ligne du corridor de chaque site, en texte de 16 px (A64 pour l'Oncopole et Rangueil, A62 pour Purpan, A68 pour l'Union, A61 pour Carcassonne).
5. **Visionneuse plein écran sur iPhone.** Photo sur toute la largeur et jusqu'à 85 % de la hauteur, balayage gauche-droite, fermeture en touchant le fond, compteur « 2 / 3 », zoom à deux doigts.
   - Titre réduit au nom du lieu, sans légende.

**Garde-fous pour Codex** : réservation par téléphone uniquement ; aucun logo ni mention de partenariat avec un établissement ; jamais « VSL » pour ce service ; ni compteurs, ni avis recopiés ; ni police web, ni nouvelle dépendance ; `noindex` conservé.

## Sources

Pages ouvertes le 4 décembre 2026 :

- [Proxisoins](https://www.proxisoins.fr/), [Transmove](https://transmove-vsl.fr/), [LYNEA](https://taxivsltoulouse.fr/services/taxi-vsl-toulouse/), [ISM Taxi VSL Occitan](https://ism-taxi-vsl-occitan.fr/)
- [Google Search Central, résultat enrichi FAQ](https://developers.google.com/search/docs/appearance/structured-data/faqpage)
- [Audit benchmark du 3 décembre](https://github.com/harmonietaxi31-cell/sites-taxi/blob/refonte/audits/2026-12-03-reponse-claude-benchmark.md) et code de la branche refonte (commit 1aa8a5f)

Pages lues dans les résultats de recherche, Wikimedia Commons n'ayant pas pu être ouvert directement depuis cette session :

- Commons : [IUCT, Paternel 1](https://commons.wikimedia.org/wiki/File:Institut_universitaire_du_cancer_Toulouse_Oncopole.JPG) · [IUCT Oncopole 4](https://commons.wikimedia.org/wiki/File:IUCT_Oncopole_4.jpg) · [CHU de Rangueil](https://commons.wikimedia.org/wiki/File:CHU_de_Rangueil.jpg) · [CHU Rangueil.JPG](https://commons.wikimedia.org/wiki/File:CHU_Rangueil.JPG) · [Cité de Carcassonne, vue aérienne](https://commons.wikimedia.org/wiki/File:1_carcassonne_aerial_2016.jpg) · [Catégorie Hôpital Purpan](https://commons.wikimedia.org/wiki/Category:H%C3%B4pital_Purpan) · [Catégorie IUCT](https://commons.wikimedia.org/wiki/Category:Institut_Universitaire_du_Cancer_de_Toulouse) · [Station Purpan du tram T1 (1c)](<https://commons.wikimedia.org/wiki/File:Toulouse_-_Station_Purpan_du_tram_T1_(1c).jpg>) · [Conservatoire, ancien hôpital Larrey](<https://commons.wikimedia.org/wiki/File:Conservatoire_%C3%A0_rayonnement_r%C3%A9gional_de_Toulouse_(ancien_h%C3%B4pital_Larrey).jpg>) · [Catégorie Oncopole (téléphérique)](<https://commons.wikimedia.org/wiki/Category:Oncopole_(t%C3%A9l%C3%A9ph%C3%A9rique_de_Toulouse)>)
- [Hôpital Larrey, fiche PSS](https://www.pss-archi.eu/immeubles/FR-31555-842.html)
- [Village de la justice, exception de panorama](https://www.village-justice.com/articles/photographie-une-oeuvre-architecturale-prise-dans-espace-public-peut-elle-etre,27935.html)
