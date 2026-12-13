# Prescription : case commune, exemples locaux et formulaire officiel

## Vérification de la règle

Le propriétaire a demandé de vérifier la case commune VSL/taxi conventionné, d’ajouter des exemples depuis Toulouse 31200, une illustration du formulaire et des métadonnées propres à chaque destination, avec des textes distincts sur les cinq sites.

Le 13 décembre 2026, les deux pages Ameli ont été relues en HTTP 200 :

- https://www.ameli.fr/medecin/exercice-liberal/regles-de-prescription-et-formalites/prescription-transports
- https://www.ameli.fr/assure/remboursements/rembourse/frais-transport

La page pour médecins dit explicitement : « En pratique, lorsque vous lui prescrivez un VSL, c’est au patient de choisir d’utiliser soit un taxi conventionné, soit un véhicule sanitaire léger (VSL). »

Le formulaire officiel téléchargé depuis cette page est :

https://www.ameli.fr/sites/default/files/formulaires/S3138-formulaire-prescription-medicale-transport.pd_.pdf

HTTP 200 ; S3138g, Cerfa 11574*07. La troisième page du PDF, examinée visuellement, comporte une seule case « transport assis professionnalisé (VSL, taxi conventionné) ». Les besoins particuliers de transport partagé et de fauteuil roulant sont indiqués séparément. Le choix du patient entre taxi conventionné et VSL pour ce mode est donc confirmé ; il ne signifie pas un remboursement automatique hors des conditions applicables.

## Modifications

- Comparatif Oncopole : explication plus directe du choix du patient dans la case commune ; exemple depuis Borderouge ou les Minimes, Toulouse 31200. Le VSL peut être réservé auprès d’une entreprise de transport sanitaire proposant cette prestation, y compris si elle exploite aussi des ambulances. Aucune affirmation que tous les VSL appartiendraient à une entreprise d’ambulances ou que tous les opérateurs proposent les deux véhicules.
- Pages existantes `preparer-le-transport/` : nouveau bloc, illustration, source et texte de contexte propres à Oncopole, Purpan, Rangueil/Larrey, Clinique de l’Union et Carcassonne vers Toulouse. Aucun nouveau site ni nouvelle URL.
- Titres, descriptions, Open Graph, aperçu image avec dimensions et texte alternatif, WebPage JSON-LD avec citation du formulaire et destination (Place/spatialCoverage). Le document officiel ne reçoit ni affiliation hospitalière ni auteur commercial inventé. Aucune licence ou autorisation de réutilisation inventée dans les données structurées.
- Chaque illustration est une restitution du formulaire vierge officiel, marquée SPECIMEN par le document source ; aucun document de patient. Nom de fichier local et texte alternatif descriptifs distincts. La version complète pèse environ 292 Kio ; elle est chargée en différé avec largeur/hauteur définies et rendu fluide. Le PDF de 1,2 Mo reste un lien Ameli, pas un document embarqué chargé automatiquement.
- Carcassonne : extrait d’identification et de motif uniquement (environ 146 Kio), annoncé comme extrait, lien vers le PDF national complet. Les termes interdits ne sont pas introduits dans le contenu du site ni dans les métadonnées ; le positionnement reste médical, Carcassonne vers Toulouse.
- Aucun changement de nom, adresse, catégorie ou autre champ des fiches Google ; la fiche de la Clinique de l’Union reste supprimée. Les lieux décrivent les destinations de soins, sans créer de nouveaux établissements de taxi. Aucune administration Harmonie Taxi ni changement de main.

## Contrôles

Les nouveaux paragraphes explicatifs des cinq blocs ont été comparés entre eux : aucun doublon exact. Les intitulés officiels, la source nationale et le formulaire sont nécessairement communs. Cela ne constitue pas un contrôle d’originalité de toutes les pages préexistantes.

Les contrôles locaux habituels des 129 URL ont réussi : H1, canoniques, titres/descriptions, JSON-LD, FAQ, téléphones, ressources, liens internes, absence des termes interdits à Carcassonne et cohérence des sitemaps. La date de modification des cinq guides a été mise à jour dans leurs sitemaps. Les illustrations ne sont pas ajoutées aux accueils et aucune nouvelle bibliothèque ou police distante n’est introduite.

Les scores PageSpeed précédents du 13 décembre restent des résultats datés de la version mesurée : ils ne sont pas présentés comme une nouvelle mesure après ajout des illustrations.

## Publication vérifiée

Commit de contenu `79f35d15fdd9bcb81c54311c2eaa30110a3e936b`, workflow GitHub Actions `49053647865`, terminé avec succès. Les cinq pages publiques ont été relues : nouveau bloc présent et contenu de chaque illustration publique identique au fichier local. La page comparative Oncopole a été publiée dans le même déploiement.
