# Correction des anciens posts Google — 13 décembre 2026

## Autorisation et périmètre

Après présentation du constat des 18 anciens posts et des trois propositions récentes, le propriétaire a demandé : « Allez, vas-y, fais tout ce que tu peux faire maintenant ». Les corrections ont été appliquées aux textes de ces posts existants via Windsor.ai Google Business Profile. Aucune nouvelle publication créée. Aucune modification du site ni de la fiche Harmonie Taxi, aucune reconnexion ou recréation de la fiche Clinique de l’Union, aucun changement des champs des fiches.

## Résultat relu après écriture

| Fiche | Posts corrigés | Texte relu conforme | État API après relecture |
| --- | ---: | ---: | --- |
| Taxi Hôpital Purpan VSL | 7 | 7 | LIVE |
| Taxi IUCT Oncopole | 5 | 5 | LIVE |
| Taxi Hôpital Rangueil VSL | 6 | 6 | LIVE |
| Total | 18 | 18 | 18 LIVE |

Les noms des fiches ci-dessus sont les noms retournés par Google, conservés sans changement. Dans les corps des posts, la prestation est désormais désignée comme taxi conventionné. Le post explicatif d’Oncopole conserve les termes VSL et ambulance pour distinguer les modes et préciser que la prestation proposée est celle d’un taxi conventionné. Le post du 8 décembre ne prétend plus à un agrément VSL ni à des disponibilités garanties aux jours fériés. Les textes récents des 8, 9 et 10 décembre correspondent aux trois propositions préparées, avec prise en charge non automatique et disponibilité à vérifier.

Les quinze autres corrections sont ciblées sur les formulations de prestation VSL et les noms employés dans le corps des posts ; elles ne constituent pas une revalidation des autres affirmations historiques, notamment des horaires.

Chaque appel d’écriture contenait uniquement le compte, l’identifiant du post et le champ summary. Les boutons d’appel, URL de bouton et médias ont été relus et sont inchangés pour les 18 posts. Trois posts non concernés conservés sans modification. Les 18 réponses d’écriture indiquaient d’abord PROCESSING ; une nouvelle lecture indépendante via le connecteur a ensuite renvoyé les 18 textes exacts et l’état LIVE, sans cache déclaré. Le rendu public Search/Maps n’a pas été vérifié séparément : LIVE reste ici le statut fourni par l’API Google.

Une sauvegarde avant/après, les identifiants complets, textes et résultats sont conservés dans le dossier privé de travail `analyse-taxi-2026-12-12`. Aucune donnée d’authentification transmise dans les posts ou dans cet audit.

## Autres contrôles du même passage

- Les quatre fiches conservées renvoient toujours aux quatre URL canoniques attendues. La fiche active Carcassonne conserve un indicateur global de modifications en attente ; celui-ci ne permet pas d’attribuer l’attente au champ Site Web.
- Gmail ne retourne encore que l’accusé de réception du ticket OVH CS17369096. Aucun nouveau ticket ouvert.
- Google DNS et Cloudflare DNS répondent toujours sans DS pour Oncopole (Status 0, AD vrai) : la chaîne DNSSEC reste incomplète. Aucune clé OVH ancienne réintroduite.
- Le dernier mail Search Console disponible est celui du 12 décembre 23 h 02 UTC : correction d’indexation en cours de validation, pas encore confirmée comme réussie.

Le contrôle public effectué immédiatement avant cette intervention a validé 128 pages conformes au dépôt, leurs balises, ressources, liens internes, robots et sitemaps. Aucun site n’a été redéployé pendant cette correction des posts.
