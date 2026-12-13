# DNSSEC Oncopole — refus OVH de l’algorithme 13

## État vérifié le 12 décembre 2026 à 23 h 34 UTC

Cloudflare publie désormais les DNSKEY de taxi-oncopole.top et la signature RRSIG du jeu de clés. Les résolveurs Google et Cloudflare renvoient la même KSK, tag 2371, flags 257, protocole 3, algorithme 13 (ECDSAP256SHA256).

DS SHA-256 calculé à partir du nom canonique et de la DNSKEY

2371 13 2 7337E8A4B66D8605F8A064356295209EE5DA9FD64D2B271C721643409E372EFE

Aucun DS n’est encore retourné par les deux résolveurs. DNSSEC n’est donc pas terminé au niveau de la délégation. Les réponses HTTPS de l’accueil et de www aboutissent à l’accueil canonique en 200. Les MX OVH et le SPF v=spf1 include:mx.ovh.com -all restent présents.

## Intervention et résultat

Après connexion du propriétaire au Manager OVH, le formulaire d’ajout de clé proposait seulement l’algorithme 5. Aucune clé avec un algorithme incorrect n’y a été soumise.

La documentation officielle OVH décrit l’algorithme 13 dans dnssec.KeyAlgorithmEnum. La console officielle API OVH a donc été utilisée comme autre interface. Le propriétaire a donné un accord explicite à l’écran d’autorisation de cette console, qui demandait un accès global au compte, pour la seule opération DNSSEC d’Oncopole.

La requête POST /domain/taxi-oncopole.top/dsRecord contenait uniquement la KSK Cloudflare, algorithme 13, flags 257, tag 2371. OVH l’a refusée le 12 décembre 2026 à 23 h 32 min 46 s UTC, HTTP 400, classe Client::BadRequest::DomDoaInvalidRequest, message exact « 13 is not supported by registry ». Aucun enregistrement de nouvelle clé n’a été accepté.

Après rechargement du Manager, seule l’ancienne clé 1366, algorithme 5, reste affichée Active. Elle ne doit pas être réintroduite dans la délégation. Son affichage dans le Manager ne prouve pas sa publication au registre.

## Blocage restant

Le message d’OVH ne permet pas de conclure à lui seul si la restriction est propre au registre .top ou à la configuration OVH. Une vérification par OVH est nécessaire pour préciser la procédure compatible avec Cloudflare. Le propriétaire a ensuite donné son accord explicite au contact du support pour ce refus. Le ticket a été envoyé et sa création confirmée le 13 décembre 2026 ; voir le suivi ci-dessous.

Les paramètres des quatre autres domaines n’ont pas été modifiés dans cette intervention. Les modifications de sites, de messagerie, de serveurs de noms et de fiche Google sont hors de cette intervention. DNSSEC reste marqué incomplet.

## Support OVH — envoi confirmé le 13 décembre 2026

- Accord explicite du propriétaire confirmé dans la conversation avant envoi.
- Recherche préalable dans la liste complète des sept dossiers existants : aucun ticket Oncopole/DNSSEC. Le dossier « Informations sur vos services » a été consulté et ne concerne pas ce problème.
- Un seul ticket technique créé : **CS17369096**, produit **Nom de domaine**, intitulé automatique **Domaine - Configuration**, état observé **Nouveau**.
- Confirmation affichée : « Votre ticket CS17369096 a bien été créé. » Date affichée par le portail : **13.12.2026 01:54:54** (fuseau non indiqué dans cet affichage).
- Le texte intégral a été relu dans l’historique après création. Il contient l’objet « taxi-oncopole.top — refus de la clé DNSSEC Cloudflare, algorithme 13 », le refus API daté, les paramètres publics de la clé, le DS calculé et la demande de préserver NS, MX et SPF. Aucun identifiant d’authentification ni secret transmis.
- [Ticket OVH CS17369096](https://help.ovhcloud.com/csm?id=csm_ticket&table=sn_customerservice_case&sys_id=c9900636794d5b501e11ddfdd39e975a&requestSubmitted=true) (connexion propriétaire nécessaire).

**À poursuivre dans ce même ticket**, sans créer de doublon : lire la réponse OVH, appliquer la procédure compatible si elle reste dans le périmètre autorisé, puis vérifier le DS public et la chaîne DNSSEC. La création du ticket ne constitue pas une résolution : DNSSEC reste incomplet à ce stade.
