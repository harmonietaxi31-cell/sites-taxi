# Publication vérifiée — 10 décembre 2026

Accord explicite du propriétaire dans le chat sur les corrections, les fichiers publics IndexNow, les scripts, le commit/push `refonte` et la publication des quatre sites. Purpan, Harmonie Taxi et les fiches Google sont exclus.

## Code et publication effective

Commit publié : `25e0d1a13e54311445da4fa8c761fbd1a96f502b`, branche `refonte`. Aucun changement de `main`.

| Site | Pages publiques comparées au code | Version Cloudflare publiée | IndexNow |
|---|---:|---|---|
| Carcassonne | 18 / 18 conformes | `1e27cda2-42e7-4a0d-b31b-58eb9788f54e` | 202, 18 URL |
| Oncopole | 29 / 29 conformes | `f454a795-751a-45bb-9108-23b5453a88b0` | 202, 29 URL |
| Rangueil | 26 / 26 conformes | `d5f16547-2b1a-452b-ab94-c2cc32797517` | 202, 26 URL |
| Clinique de l’Union | 22 / 22 conformes | `72966f99-65d8-4f1a-be2b-987f8ea9c789` | 202, 22 URL |

Les quatre publications ont été réalisées directement via Wrangler avec le jeton Cloudflare déjà configuré, puis vérifiées avec `deployment/check_sites.py --public`. Le statut 202 d’IndexNow signifie notification acceptée, pas indexation garantie.

Carcassonne : FAQ et présentation corrigées selon les textes proposés ; aucune occurrence des termes exclus dans les HTML locaux publiés. Les autres modifications déjà enregistrées sur `refonte`, dont les coordonnées et mentions légales, sont également servies. Les téléphones ne sont pas modifiés.

Oncopole : les 29 pages de sitemap sont publiques, canoniques et sans `noindex` HTML ou HTTP. Le billet humoristique exclu et la page 404 conservent leur exclusion. Le sitemap et robots.txt correspondent aux fichiers validés. La balise Bing est en ligne sur chacun des quatre accueils.

## Préservation

Les MX et SPF publics des quatre domaines ont été comparés avant/après : inchangés. Aucun changement de DNS, règle de messagerie, fiche Google ou horaire n’a été réalisé. Les GET publics avec les noms Googlebot, bingbot, OAI-SearchBot et PerplexityBot retournent 200 ; cela ne vérifie pas les règles appliquées aux adresses IP de robots authentiques.

Purpan conserve la version Worker `e0443652-64ce-43bf-9dd7-7b9c6db2a478`, identique à celle relevée avant intervention. Ses fichiers n’ont pas changé.

## Automatisation : installée mais bloquée

Le workflow `.github/workflows/deploy-taxi.yml` a réellement démarré sur le push. Les quatre jobs ont réussi l’installation et les contrôles avant publication. Le déploiement s’est arrêté avant toute écriture Cloudflare parce que le secret GitHub Actions `CLOUDFLARE_API_TOKEN` est absent. L’accès GitHub disponible retourne 403 sur la gestion des secrets et ne permet pas de le renseigner.

Preuve : https://github.com/harmonietaxi31-cell/sites-taxi/actions/runs/48611466776

Ne pas considérer le déploiement automatique comme opérationnel tant que le secret existant n’a pas été raccordé et qu’un run complet n’a pas réussi. Ne pas publier de jeton dans le dépôt. Les versions publiques ci-dessus proviennent du déploiement direct vérifié.

## Restant

- Search Console Oncopole n’est pas dans la connexion Windsor actuelle : propriété et envoi du sitemap non vérifiés depuis cet accès. Un TXT de vérification est déjà publié ; ne pas créer un doublon de propriété sans vérifier l’existant.
- Le connecteur Search Console ne propose aucune action d’écriture dans cette session.
- Bing Webmaster Tools n’est pas connecté dans Windsor ; balise publique prête, validation du compte et soumission de sitemap non confirmées.
- DNSSEC reste sans DS publié ; la réactivation coordonnée Cloudflare/OVH nécessite l’accès OVH. Aucun ancien DS n’a été réintroduit.
- Les réglages Cloudflare WAF/Bot Management restent non lisibles avec le jeton actuel.

Une page indexable n’est pas nécessairement déjà indexée ou positionnée. Ne pas présenter ces publications comme une confirmation de visibilité Google d’Oncopole.

## Contrôle Lighthouse Oncopole après publication

Accueil public : performance 100/100, accessibilité 100/100, bonnes pratiques 100/100, SEO 100/100. Le test d’indexabilité passe désormais. Une mesure mobile de laboratoire, sans garantie de classement Google.
