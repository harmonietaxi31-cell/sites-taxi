# Suite de l’audit des cinq sites — 6 décembre 2026

## Version publique

Avant déploiement, l’accueil de Purpan contenait trois liens vers l’annuaire hospitalier du CHU et le nouveau macaron renvoyait 404 sur les quatre domaines publics. Le commit distant `2f2e316` a été redéployé sur Purpan, Rangueil, la Clinique de l’Union et Carcassonne. Les **40 fichiers modifiés et encore présents** ont été comparés aux réponses publiques, après retrait de la balise de mesure d’audience Cloudflare pour la comparaison HTML. Le macaron répond en 200 sur les quatre domaines et Purpan ne contient plus qu’un lien vers cet annuaire. Les quatre accueils, robots.txt, sitemaps et CSS répondent en 200. La redirection de www est en 301, les URL de test et le dossier d’audit renvoient 404. Les quatre domaines restent indexables.

## Corrections locales

- `clinique-union/index.html` et `clinique-union/assets/site.css` : le bloc de préparation à la sortie était statique. Trois cases natives reprennent les points existants. Sur Chromium à 390 × 844, test tactile de 0 à 3, message « Tout est prêt pour appeler », retour à 2 au clavier et région de statut `aria-live="polite"`. Aucun débordement horizontal ni erreur JavaScript observés pendant ce scénario. La région est exposée aux technologies d’assistance. Aucun lecteur d’écran vocal n’a été utilisé.
- `rangueil/index.html` et `clinique-union/index.html` : les deux libellés de « Nos services » nomment désormais les destinations réelles.
- `carcassonne/index.html` et `rangueil/index.html` : un lien redondant de moins dans chaque guide local. Les liens de navigation et des cartes sont conservés.
- Variantes de trajet : le dépôt compte 42 fichiers sources de 1 200 px admissibles en comptant les copies propres à chaque site. Parmi eux, j’ai retenu les **33 ayant le plus grand gain de poids**. Leur total passe de 5,66 Mo à 2,52 Mo (−55 %), sans modifier les originaux. Chaque variante mesure 768 px. L’EXIF et le XMP sont identiques octet pour octet, la licence reste affichée et les images gardent leurs dimensions HTML et `loading="lazy"`. À 390 px avec un écran 2×, Chromium charge la variante de 68 Ko à Foix, contre 149 Ko pour l’original, sur les deux sites mesurés.

## Lighthouse mobile local

Trois passages par version et par page, en alternant avant et après. Valeurs médianes de laboratoire :

| Page | LCP avant → après | Performance avant → après | CLS |
| --- | ---: | ---: | ---: |
| Oncopole `/depuis-foix/` | 1 201,8 → 1 201,5 ms | 100 → 100 | 0 |
| Purpan `/depuis-foix/` | 1 202,9 → 1 202,6 ms | 100 → 100 | 0 |

La différence est négligeable et les deux médianes ne se dégradent pas. Une mesure de référence à Purpan était à 1 953 ms et 99/100. Les médianes sont utilisées pour limiter l’effet de cette variation.

## Contrôles de commit

133 fichiers HTML, 128 URL dans les sitemaps et cinq pages 404 sans canonique. Un H1 par page, canoniques exactes, liens internes, ancres, ressources, FAQ et JSON-LD concordants, numéros de téléphone conformes. Les 31 pages d’Oncopole et son en-tête conservent le noindex. Aucun noindex sur les quatre autres sites. Aucun push. DNS, Search Console, fiches Google et réglages d’hébergement hors du redéploiement du contenu validé ne font pas partie de cette intervention.

## Liens externes à revérifier

| Liens | Résultat dans Chromium |
| --- | --- |
| Trois liens Ameli, Altius, Démarche numérique, Quotidien du Médecin, annuaire de l’Hôpital Larrey, taxi-toulouse.fr, taxi-toulouse31.fr, cloudflare.com | Pages attendues ouvertes |
| Service Public F1347 | Redirection vers F21907, « Devenir chauffeur de taxi » |
| Santé.fr `/node/1264002` | Redirection vers l’accueil spécialisé en chirurgie ORL de la Clinique Pasteur. Le lien fonctionne, mais sa cible est plus précise que le libellé générique. |
| Harmonie Taxi | Le contrôle automatique du navigateur a refusé la navigation. L’état de ce lien reste à confirmer dans le navigateur. |

Aucun lien mort confirmé parmi les liens ouverts. Les deux redirections restent en place.

## Textes proposés pour validation

### FAQ ALD des 20 trajets concernés

> Un transport prescrit lié à votre ALD peut être pris en charge à 100 % du tarif conventionnel lorsque les conditions de l’Assurance Maladie sont remplies. Une série de trajets liée à votre ALD bénéficie de l’exception à l’accord préalable pour les transports en série. Un autre motif peut toutefois l’exiger, notamment un trajet aller de plus de 150 km. Vérifiez votre situation avec votre médecin ou votre caisse.

[Assurance Maladie — Frais de transport](https://www.ameli.fr/assure/remboursements/rembourse/frais-transport) · [Assurance Maladie — Transport et ALD](https://www.ameli.fr/assure/droits-demarches/maladie-accident-hospitalisation/affection-longue-duree-ald/transports-maladie-chronique)

### Trois trajets depuis Tarbes

> Depuis Tarbes, le trajet se situe autour du seuil de 150 km à l’aller. L’Assurance Maladie demande un accord préalable si votre trajet aller dépasse 150 km. Donnez à votre médecin l’adresse de départ et celle de l’établissement pour vérifier si vous devez faire la demande.

Le relevé existant donne environ 148 km vers l’Oncopole et 152 km vers Purpan ou Rangueil, du centre de Tarbes au secteur hospitalier. [Rapport de déploiement, distances et durées](rapport-codex-deploiement.md#distances-et-durées-à-confirmer) · [Assurance Maladie — Frais de transport](https://www.ameli.fr/assure/remboursements/rembourse/frais-transport)

### Durées des douze pages

Pour Castres, où trois mesures vers les hôpitaux existent :
> Depuis le centre de Castres, le trajet jusqu’à l’hôpital est estimé à environ 1 h à 1 h 15, hors variations de circulation. Confirmez votre adresse de départ, le bâtiment et votre heure de rendez-vous à l’appel.

Pour les autres départs, en attendant un calcul dédié jusqu’au bâtiment :
> Le temps de trajet jusqu’au bâtiment dépend de votre adresse de départ et de la circulation à Toulouse. Indiquez l’heure de présentation figurant sur votre convocation pour convenir de l’heure de prise en charge.

Le relevé donne 68 à 74 minutes depuis Castres. Il ne justifie pas une même fourchette chiffrée pour les douze pages. [Rapport de déploiement, distances et durées](rapport-codex-deploiement.md#distances-et-durées-à-confirmer)

### Bandeaux d’accueil

- Oncopole et Purpan : « 13 villes de départ dans la région ».
- Rangueil : « 8 villes de départ dans la région ».
- Clinique de l’Union : « 9 secteurs de départ ».

Sources : listes de départ des accueils et durées indiquées sur les pages de Montauban et Pamiers. [Audit final, §4.3](audit-final-qualite-seo.md#43-estimations-distances-et-consignes-à-valider-non-modifiées)

### Cloudflare Web Analytics

Option 1 : désactiver la mesure d’audience dans Cloudflare après accord. Option 2, si elle reste active, ajouter cette mention à faire valider :

> Ce site utilise Cloudflare Web Analytics, fourni par Cloudflare, Inc., pour établir des statistiques de fréquentation et mesurer les temps de chargement. Cet outil de mesure n’utilise pas de cookies de suivi.

[Documentation Cloudflare — Collecte des données](https://developers.cloudflare.com/web-analytics/data-metrics/data-origin-and-collection/) · [Cloudflare — Web Analytics](https://www.cloudflare.com/web-analytics/)

### Albi et Saint-Gaudens vers Purpan

Conserver les deux pages et remplacer leur passage ambulatoire commun par un conseil propre à chaque départ :

- **Albi** : « Vous venez d’Albi via l’A68 ? Précisez l’heure de présentation à l’appel pour prévoir la traversée de Toulouse jusqu’au bâtiment indiqué. Si le départ est prévu à Gaillac ou dans une commune voisine, donnez l’adresse exacte au chauffeur. »
- **Saint-Gaudens** : « Vous venez du Comminges via l’A64 ? Si vous rentrez à Saint-Gaudens le jour de votre intervention, indiquez dès l’aller que l’heure de sortie reste à confirmer. Si le retour se termine à Montréjeau ou à Salies-du-Salat, précisez aussi l’adresse d’arrivée. »

Les axes et communes sont déjà documentés dans les deux pages de départ. Le bâtiment de dépose reste celui indiqué sur la convocation. À faire relire par l’exploitant avant d’appliquer. [Albi → Purpan](../purpan/depuis-albi/index.html) · [Saint-Gaudens → Purpan](../purpan/depuis-saint-gaudens/index.html) · [Accès au CHU Purpan](https://www.chu-toulouse.fr/sites-hospitaliers)

## Repère de dépose à Pierre-Paul Riquet

Le chauffeur a confirmé la dépose en taxi au niveau 3 devant le hall A, B, C ou D selon le service. Le repère figure sur l’accueil et le guide d’accès de Purpan. Il s’agit du point de dépose du taxi. Le livret ambulatoire du CHU indique séparément que l’unité est au hall A, au premier étage. Les anciens renvois systématiques au hall D ont été retirés. [Livret officiel du CHU](https://www.chu-toulouse.fr/IMG/pdf/403325_livret_ambulatoire_ppr_web.pdf)
