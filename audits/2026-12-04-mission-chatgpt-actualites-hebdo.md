# Mission ChatGPT : actualités chaque semaine

Dépôt `harmonietaxi31-cell/sites-taxi`, branche `refonte` uniquement. Ne jamais toucher à `main`, ne rien publier en ligne.

## Le rythme

Chaque semaine, ajouter **un article par site** (5 articles), chacun sur un sujet propre à son site :

| Site | Dossier | Sujets possibles |
|---|---|---|
| Oncopole | `oncopole/actualites/` | IUCT-Oncopole : accès, travaux, séances, journées patients, rappels CPAM pour les séries |
| Purpan | `purpan/actualites/` | CHU Purpan : bâtiments, sorties d’hospitalisation, Hôpital des Enfants, Pierre-Paul Riquet |
| Rangueil | `rangueil/actualites/` | Rangueil et Larrey : accès, travaux, consultations, rééducation |
| Clinique de l’Union | `clinique-union/actualites/` | Clinique de l’Union, Saint-Jean, L’Union : ambulatoire, accès, quartier nord-est |
| Carcassonne | `carcassonne/actualites/` | Aude → Toulouse : route A61, météo, aller-retour, hôpitaux toulousains |

Sujets transversaux autorisés (en les adaptant à chaque site, jamais le même texte) : actualité de Toulouse qui change un trajet (travaux, tram, rocade, grève, neige), calendrier des jours fériés, rappels de l’Assurance Maladie, saison (épidémies d’hiver, canicule).

## Comment faire

Suivre `commun/MODELE-ACTUALITE.md` à la lettre :

1. Copier un article existant dans un nouveau dossier au nom court sans accents.
2. Changer le titre, la description, l’URL canonique, les balises `og:`, la date (`<time>` et `datePublished`), le H1, le texte et le JSON-LD.
3. Ajouter la carte en haut de `actualites/index.html`.
4. Ajouter l’URL dans `sitemap.xml` avec `<lastmod>`.

Le script `build/news.py` du dépôt de Claude fait ces quatre étapes ; ChatGPT peut les faire à la main.

## Signature

Chaque article commence, juste au-dessus de la date, par la signature du site :

| Site | Signature |
|---|---|
| Oncopole | `<p class="news-kicker">Votre taxi conventionné de l’Oncopole vous informe</p>` |
| Purpan | `<p class="news-kicker">Votre taxi conventionné de Purpan vous informe</p>` |
| Rangueil | `<p class="news-kicker">Votre taxi conventionné de Rangueil et Larrey vous informe</p>` |
| Clinique de l’Union | `<p class="news-kicker">Votre taxi conventionné de la clinique de l’Union vous informe</p>` |
| Carcassonne | `<p class="news-kicker">Votre taxi conventionné Carcassonne → Toulouse vous informe</p>` |

Pas de « meilleur taxi » ni de plaisanterie dans la signature.

## Billet d’humour (une fois par mois au maximum)

En plus des actualités, un « billet d’humour » par mois au plus, sur un seul site à la fois, en tournant entre les sites. Modèles : `*/actualites/*meilleur-taxi*/` (déjà publiés : Lumineux d’or, Taximètre de platine, Volant d’or, Boussole de vermeil, Rétroviseur de cristal, Clignotant d’argent).

- Un **nouveau prix imaginaire** à chaque fois (jamais deux fois le même), lauréat : Harmonie Taxi, « un confrère toulousain ».
- Un jury au nom **visiblement inventé et absurde**, qui ne ressemble à aucun vrai syndicat, ordre, fédération ou chambre (pas d’UNT, SAT, SAT 31, FNAT, CMA, CPAM…). Si un sigle est utilisé, l’écrire en entier.
- Un court poème (2 strophes de 4 vers) puis « Le palmarès » puis « Avertissement au lecteur » en langage soutenu, qui dit clairement que le prix et le jury n’existent pas.
- Titre commençant par « Meilleur taxi de Toulouse » ou « Meilleur taxi d’Europe ».
- Signature `Billet d’humour · …`, `"genre":"Humour"` dans le JSON-LD, carte placée **en bas** du fil d’actualité.
- Jamais de nom de personne réelle (sportif, célébrité).
- **Jamais sur les fiches Google** : ni post, ni description, ni service.
- Si le mot « VSL » apparaît dans une blague, il reste dans le billet et ne doit jamais laisser croire que nous proposons ce service : le service est le taxi conventionné.
- Sur la liste des actualités, la carte du billet porte la mention « Billet d’humour » à côté de la date.
- **Jamais ailleurs que dans le billet lui-même** : pas d’humour sur l’accueil, la FAQ, les pages de service ou « Devenir taxi ». Le site reste sérieux ; le billet est une petite actualité, en bas du fil.

## Règles obligatoires

- **Uniquement des faits vérifiés.** Chaque fait daté ou chiffré a une source officielle reliée dans l’article : site de l’établissement (chu-toulouse.fr, iuct-oncopole.fr, clinique), ameli.fr, service-public.fr, mairie, Tisséo, Bison Futé, préfecture. Pas de source, pas de fait : écrire un conseil pratique à la place.
- Jamais le mot « VSL » dans les actualités, les titres, les boutons ou les descriptions du service. Le service est un **taxi conventionné**, transport assis. Seule exception : la question explicative de FAQ « VSL ou taxi conventionné pour aller à … ? » des accueils Oncopole, Purpan, Rangueil et Clinique de l’Union, qui explique que le VSL et le taxi conventionné sont deux modes distincts de transport assis professionnalisé et renvoie vers ameli.fr (texte visible et JSON-LD identiques).
- Pas d’avis clients recopiés, pas de note, pas de faux prix ou trophée, pas de promesse (délai, remboursement garanti, horaires non confirmés).
- Pas de partenariat sous-entendu avec un hôpital ou avec la CPAM, et pas de logo officiel.
- Pas d’image générée par IA. Photo seulement si elle vient de l’exploitant ou de Wikimedia Commons, avec crédit, selon `audits/2026-12-04-mission-chatgpt-photos-secteurs.md`.
- Pas de texte caché, pas de liste de mots-clés.
- Ne pas écrire « Harmonie Taxi » dans les actualités ordinaires, ni ajouter de lien vers harmonie-taxi.fr : le nom et le lien n’apparaissent que dans les billets d’humour (et le lien discret déjà présent sur chaque accueil).
- Garder le `noindex` tant que l’exploitant n’a pas décidé la mise en ligne.
- 250 à 450 mots, trois sections `<h2>`, une section « À lire ensuite » avec 2 ou 3 liens internes.
- Ne pas copier un même texte sur deux sites.

## Avant chaque commit

- Un seul `<h1>` par page, JSON-LD valide, liens internes existants.
- `git fetch` puis vérifier `HEAD..origin/refonte` (Claude pousse aussi sur cette branche).
- Message de commit : `Actualités semaine AAAA-SS : <sujets>`.

## Questions

Si un sujet touche aux remboursements, à la convention CPAM ou à un établissement de façon sensible, demander à l’exploitant avant de l’écrire.

## Windsor

Pas besoin de Windsor pour écrire les actualités du site. Windsor ne sert qu’à lire ou modifier les fiches Google ; les publications sur les fiches (« posts Google ») se font seulement avec l’accord de l’exploitant, post par post.
