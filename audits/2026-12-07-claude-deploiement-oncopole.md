# Contrôle de déploiement Oncopole et des quatre sites — 7 décembre 2026, 16 h 15

Auteur : Claude. Branche : `refonte`. Rien n'est présenté comme fait sans preuve ci-dessous.

## Constat principal (P0)

La version optimisée d'Oncopole n'est **pas** en ligne. À 16 h 11, https://taxi-oncopole.top/ sert encore `noindex,follow`, un sitemap de 30 URL (dont l'article humoristique) et la FAQ « VSL ou taxi conventionné ». Ces trois marqueurs correspondent à un instantané de `refonte` entre `cd5146e` (4 déc.) et `833241f` (6 déc.), antérieur à `b333a1b`.

Le déploiement passe par Wrangler (`deployment/oncopole/wrangler.json`, Worker `taxi-oncopole-production`, domaines `taxi-oncopole.top` et `www`). Aucun build Cloudflare n'est relié à GitHub : aucun check-run ni statut sur `743745a`, `0baf37b` et `9d78631`. Cette session n'a ni jeton Cloudflare ni accès aux tableaux de bord : le propriétaire relie le Worker au dépôt depuis son téléphone (branche `refonte`, répertoire `deployment/oncopole`, commande `npx wrangler deploy`, chemins surveillés `oncopole/*`, `deployment/oncopole/*`, `deployment/site-worker.mjs`).

## Commits de cette session

| Commit | Contenu |
| --- | --- |
| `0baf37b` | Purpan, Rangueil, Clinique de l'Union : la FAQ « VSL ou taxi conventionné » devient « Quel transport prescrit… » (visible et JSON-LD). `noindex,follow` ajouté aux 404 des quatre sites. |
| `9d78631` | Oncopole : la question visible « Quel transport prescrit pour aller à l'Oncopole ? » ajoutée au JSON-LD FAQPage (9 questions visibles = 9 en JSON-LD). |

## Preuves techniques publiques (Oncopole)

| Contrôle | Résultat | Source |
| --- | --- | --- |
| Serveurs de noms | gemma / jarred.ns.cloudflare.com | dns.google NS |
| HTTP/3 | Enregistrement HTTPS `alpn=h3,h2`, ECH présent | dns.google HTTPS |
| TLS | TLSv1.3, échange X25519MLKEM768, proxy Cloudflare | /cdn-cgi/trace |
| Messagerie OVH | MX 1, 5, 100 vers mx1/2/3.mail.ovh.net ; SPF `v=spf1 include:mx.ovh.com -all` | dns.google MX, TXT |
| Search Console | TXT `google-site-verification=…` déjà publié | dns.google TXT |
| DNSSEC | Aucun DS au registre `.top` (preuve négative signée) : inactif, sans risque de panne | dns.google DS |
| URL inexistante | Réponse 4xx | requête directe |
| Compression, en-têtes de cache, 301 www → racine | Non vérifiables depuis cette session (pas d'accès aux en-têtes). Le code du Worker redirige www et HTTP en 301. | — |
| Reste à nettoyer (P2) | TXT `1|www.taxi-oncopole.top`, ancien enregistrement OVH | dns.google TXT |

## Tests sur `refonte` (`9d78631`)

Oncopole : 31 pages HTML, 29 indexables = 29 URL du sitemap ; article humoristique en `noindex` et hors sitemap ; canoniques exactes ; un H1 par page ; JSON-LD valide sur 29 pages (LocalBusiness, TaxiService, WebPage, FAQPage, ImageObject) ; adresse 1 avenue Irène Joliot-Curie conservée ; seul numéro 05 82 95 18 57 ; 58 images avec alt, dimensions et fichier présent ; 22 images déclarées au sitemap ; 0 mention VSL.

Parcours Chrome 390 px : 29/29 URL en 200, aucun débordement horizontal, aucune erreur console, aucune requête en échec.

Mesures de laboratoire Chrome (médiane de 3, cache vidé, serveur local sans compression). Ce ne sont pas des scores Lighthouse : Lighthouse n'est pas installable dans cette session et l'API PageSpeed a refusé la requête.

| Page | Mobile 4G lente, CPU ×4 : LCP | Ordinateur : LCP | CLS |
| --- | ---: | ---: | ---: |
| / | 1 348 ms | 976 ms | 0 |
| /radiotherapie/ | 712 ms | 208 ms | 0 |
| /depuis-tarbes/ | 1 416 ms | 364 ms | 0 |
| /transport-en-serie/ | 732 ms | 204 ms | 0 |

## Quatre autres sites

Les quatre répondent en HTTPS (TLSv1.3, Cloudflare), sont indexables et ont un seul numéro. Purpan, Rangueil et la Clinique de l'Union affichent encore la FAQ VSL en ligne : corrigée dans `0baf37b`, à redéployer. Écart entre `refonte` et le dernier déploiement documenté `2f2e316` : Purpan 27 fichiers, Rangueil 22, Clinique de l'Union 10, Carcassonne 9. QA locale : aucun lien cassé, sitemaps = pages indexables, JSON-LD valides ; trois titres d'articles dépassent 65 caractères (P2). Fiche Google Purpan non touchée.

## Concurrence Oncopole

Recherche locale près de l'Oncopole : Taxi IUCT Oncopole 5,0 (12 avis) en premier ; Javi Taxi 5,0 (35) ; Taxi VSL Toulouse & Taxi Conventionné Toulouse 4,8 (17) ; Taxi Conventionné 31 Haute-Garonne 5,0 (10) ; Taxi oncopole VSL toulouse 5,0 (7). En recherche web, la requête renvoie surtout des annuaires : aucune page dédiée n'occupe la place. Le rapport 2023 de l'IUCT-Oncopole indique 40 % de patients d'Occitanie hors Haute-Garonne et 12 % de France et du monde, ce qui justifie les pages longue distance.

## Restant, par priorité

- P0 : relier le Worker au dépôt et lancer le build ; vérifier ensuite `index,follow`, 29 URL et FAQ sans VSL en ligne.
- P0 : Search Console (propriété Domaine, jeton déjà publié), envoi de `sitemap.xml` après le déploiement.
- P1 : DNSSEC — activer dans Cloudflare puis ajouter le DS (flag 257, algorithme 13, clé publique) chez OVH.
- P1 : Bing Webmaster Tools par import Search Console ; activer Crawler Hints (IndexNow) dans Cloudflare.
- P1 : dans Cloudflare, vérifier que le blocage des robots d'IA laisse passer OAI-SearchBot, PerplexityBot et Bingbot.
- P1 : redéployer Purpan, Rangueil, Clinique de l'Union et Carcassonne après accord du propriétaire.
- P1 : avis Google réels (12 contre 35 pour le premier concurrent).
- P2 : Windsor.ai Search Console — le connecteur de cette session ne couvre que les réseaux sociaux et Google Business Profile.
- P2 : supprimer le TXT OVH `1|www…` ; raccourcir trois titres d'articles.
