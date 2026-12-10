# Publication des sites taxi

Branche autorisée : `refonte`. Sites automatiques : Carcassonne, Oncopole, Rangueil et Clinique de l’Union. Purpan est volontairement absent de la matrice ; son autorisation doit être traitée séparément. Les domaines Harmonie Taxi, taxi-toulouse.fr et taxi-toulouse31.fr ne font partie d’aucune configuration de publication ici.

## Avant et après publication

Installer `deployment/requirements.txt`, puis lancer `python deployment/check_sites.py`. Les contrôles portent sur les domaines autorisés, les téléphones, le sitemap exact des pages indexables, les canoniques, la FAQ et son JSON-LD, les ressources et ancres locales, la balise Bing et les termes exclus sur Carcassonne. Les 404 et les pages explicitement exclues restent hors sitemap.

Le workflow `.github/workflows/deploy-taxi.yml` se déclenche sur les changements des quatre sites ou de leur outillage dans `refonte`. Il vérifie chaque site, publie son Worker avec une annotation contenant le SHA Git, puis compare les pages réellement servies aux fichiers du commit. Un succès Wrangler seul ne vaut pas validation publique.

Il réutilise le secret GitHub Actions `CLOUDFLARE_API_TOKEN` et le compte Cloudflare existant. Ne pas mettre le jeton dans un fichier versionné. Si le secret manque, le job échoue explicitement avant publication. Le jeton utilisé pendant la reprise ne permet pas de lire ni de gérer les secrets GitHub Actions : leur présence n’a pas pu être confirmée.

## IndexNow et Bing

`deployment/indexnow.json` contient des clés de vérification **publiques**, pas des identifiants API. Chaque clé possède son fichier texte à la racine du site correspondant. Après contrôle public, `python deployment/submit_indexnow.py` transmet les URL du sitemap à l’API IndexNow. HTTP 200 ou 202 signifie notification acceptée, pas indexation garantie. Un échec de notification ne doit pas être confondu avec un échec du déploiement.

La balise Bing déjà présente dans les accueils est conservée. La validation du compte Bing Webmaster Tools et la soumission des sitemaps dans son interface restent des contrôles distincts.

## Retour arrière

Conserver l’identifiant de version Worker précédent avant publication. Cloudflare conserve des versions de Worker ; utiliser une version antérieure compatible avec ses assets après identification exacte, puis relancer les contrôles publics. La sauvegarde Git locale du 10 décembre est `refonte-8c04681.bundle`. Aucune restauration de production n’a été nécessaire pendant la préparation.

## DNS et messagerie

Le pipeline ne modifie aucun enregistrement DNS, MX, SPF ou redirection e-mail, aucune fiche Google et aucun horaire. La remise en service DNSSEC nécessite une action coordonnée Cloudflare et OVH avec le nouveau DS exact. Ne pas publier l’ancien DS OVH.
