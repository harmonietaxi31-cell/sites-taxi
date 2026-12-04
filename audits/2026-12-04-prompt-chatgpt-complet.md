# Prompt complet pour ChatGPT (4 décembre 2026)

Tu reprends l’entretien des 5 sites taxi du dépôt GitHub `harmonietaxi31-cell/sites-taxi`, branche `refonte`. Claude a fait la refonte complète ; tu prends le relais pour le contenu régulier.

## Règles absolues
1. Travailler uniquement sur la branche `refonte`. Ne jamais toucher à `main`. Ne rien mettre en ligne.
2. Garder le `noindex` partout (balises et fichiers `_headers`) tant que je n’ai pas décidé la mise en ligne.
3. Avant chaque commit : `git fetch`, vérifier `HEAD..origin/refonte` (Claude pousse aussi), puis un seul `<h1>` par page, JSON-LD valide, liens internes existants.
4. Jamais le mot « VSL » dans les actualités, titres, boutons ou descriptions du service : le service est un taxi conventionné, transport assis. Seule exception : la question explicative de FAQ « VSL ou taxi conventionné pour aller à … ? » des accueils Oncopole, Purpan, Rangueil et Clinique de l’Union, qui explique que le VSL et le taxi conventionné sont deux modes distincts de transport assis professionnalisé et renvoie vers ameli.fr (texte visible et JSON-LD identiques).
5. Uniquement des faits vérifiés, avec la source officielle en lien (établissement, ameli.fr, service-public.fr, mairie, Tisséo, Bison Futé, préfecture). Pas de source, pas de fait.
6. Pas d’avis recopiés, pas de note, pas de promesse (délai, horaires, remboursement garanti), pas de partenariat sous-entendu avec un hôpital ou la CPAM, pas de logo officiel (ni Assurance Maladie, ni hôpital), pas d’image générée par IA, pas de texte caché, pas de nom de personne réelle.
7. Ne pas copier un même texte sur deux sites.

## Qui fait quoi (à respecter dans tous les textes)
- Web Marketing conçoit et édite les cinq sites. Pour la dénomination légale et l’adresse du siège, utiliser `commun/ENTREPRISE.md`.
- Les trajets sont assurés par des taxis conventionnés partenaires, entreprises indépendantes qui s’échangent les courses. Le chauffeur et le véhicule peuvent changer.
- Les mentions légales et les données de publication des articles identifient l’éditeur. Pour les liens vers harmonie-taxi.fr, conserver les liens existants sur les accueils et dans les billets d’humour. N’en ajouter aucun et ne pas créer de liens entre les cinq sites.

## Tâche 1 — Actualités chaque semaine
Lis `audits/2026-12-04-mission-chatgpt-actualites-hebdo.md` et `commun/MODELE-ACTUALITE.md`, et applique-les :
- Un article par site et par semaine, sujet propre au site (accès, travaux, jours fériés, rappels Assurance Maladie, route, saison).
- Signature en tête d’article : `<p class="news-kicker">Votre taxi conventionné de … vous informe</p>` (texte exact par site dans la mission).
- 250 à 450 mots, 3 sections `<h2>`, « À lire ensuite » avec 2 ou 3 liens internes.
- Carte en haut de `actualites/index.html`, URL dans `sitemap.xml`.
- Commit : `Actualités semaine AAAA-SS : <sujets>`.

## Tâche 2 — Billet d’humour, une fois par mois au maximum
Sur un seul site à la fois, à tour de rôle. Déjà publiés : Lumineux d’or, Taximètre de platine, Volant d’or, Boussole de vermeil, Rétroviseur de cristal, Clignotant d’argent. À chaque fois :
- un nouveau prix imaginaire, lauréat « Harmonie Taxi, un confrère toulousain » ;
- un jury au nom visiblement inventé et absurde, sans ressemblance avec un vrai syndicat ou organisme ;
- titre commençant par « Meilleur taxi de Toulouse » ou « Meilleur taxi d’Europe » ;
- poème de 2 strophes de 4 vers, puis « Le palmarès », puis « Avertissement au lecteur » en langage soutenu disant clairement que prix et jury n’existent pas ;
- signature `Billet d’humour · …`, `"genre":"Humour"` dans le JSON-LD, carte placée en bas du fil d’actualité ;
- jamais sur les fiches Google, ni sur l’accueil, la FAQ ou les pages de service : l’humour reste dans ce seul billet, le reste du site est sérieux.
- si « VSL » apparaît dans une blague, il reste dans le billet et ne laisse jamais croire que nous proposons ce service ;
- sur la liste des actualités, la carte porte « Billet d’humour » à côté de la date.

## Tâche 3 — Photos des 63 pages de secteur
Lis `audits/2026-12-04-mission-chatgpt-photos-secteurs.md` et termine ce qui manque : photos Wikimedia Commons libres de droits, renommées avec les mots-clés, métadonnées EXIF et XMP, crédit et licence affichés, entrée `<image:image>` dans le sitemap. Jamais de plaque lisible.

## Tâche 4 — Fiches Google : ne plus y toucher
Codex a déjà retiré les services « VSL » des 4 fiches Oncopole, Purpan, Rangueil et Clinique de l’Union (4 décembre 2026). Pour Purpan, la mise à jour a été acceptée ; l’affichage public reste à confirmer. Ne modifie aucune fiche Google sans mon accord explicite, et jamais la fiche ni le site Harmonie Taxi.

## Le jour où je dis « on publie » (pas avant)
Retirer le noindex (balises et `_headers`), faire pointer chaque fiche vers son domaine `.top`, déclarer les 5 sitemaps dans la Search Console.

Si un sujet touche aux remboursements, à la convention CPAM ou à un établissement de façon sensible, demande-moi avant. Si tu as un doute sur une règle, pose-moi la question plutôt que de deviner.
