---
title: "Confidentialité · Argus"
description: "Stockage des données et connexions d’Argus aux services de mise à jour."
url: "https://argustask.com/fr/privacy/"
---

# Confidentialité

Stockage des données et connexions d’Argus aux services de mise à jour.

Argus traite localement les informations sur les processus, le matériel, les connexions et les ressources. Les paramètres, l’historique (conservé 30 jours par défaut), les résultats de la vérification des signatures numériques des fichiers de programme et les journaux de diagnostic restent sur l’appareil. Argus n’intègre ni télémétrie d’usage, ni traceurs publicitaires, ni rapports automatiques de plantage, et n’envoie automatiquement ni listes de processus, ni lignes de commande, ni noms de comptes, ni contenu de fichiers, ni historique.

### Fonctions réseau et contrôles

| Fonction | Quand la connexion a lieu, destinataires et données envoyées | Contrôles |
| --- | --- | --- |
| Vérification et téléchargement des mises à jour | Les vérifications automatiques sont activées par défaut : environ 1 minute après le démarrage, puis chaque jour ; un échec entraîne une nouvelle tentative après environ 6 heures. Argus demande les manifestes et installateurs à GitHub Releases et à ses domaines de distribution ; la version installée télécharge automatiquement les nouveautés. Les versions compatibles avec le miroir officiel essaient GitHub, update.argustask.com et dl.argustask.com hébergés par Cloudflare, puis le proxy choisi et `gh-proxy.com`, `gh-proxy.org`, `ghfast.top`. Ces services voient l’adresse IP, l’heure, l’URL et le User-Agent `Argus/<version>` ; l’URL identifie le canal, la version ou la langue des notes de version. | Désactivez Paramètres → Mises à jour → Rechercher automatiquement les mises à jour pour passer aux vérifications manuelles ; les téléchargements en cours peuvent se terminer. Sélectionnez Source de téléchargement → GitHub uniquement pour désactiver le repli vers les proxys, ou choisissez un proxy. La version portable vérifie aussi les mises à jour et ouvre le navigateur pour les télécharger. |
| Installation ou mise à niveau de PawnIO | Lorsque les capteurs du noyau sont activés manuellement et l’installation ou la mise à niveau du pilote autorisée, Argus télécharge les installateurs depuis les GitHub Releases officiels de PawnIO et leurs domaines de distribution. Les services voient l’IP, l’heure, l’URL du fichier et la version d’Argus. | Les capteurs du noyau sont optionnels ; les laisser désactivés évite ce téléchargement. Restaurer les paramètres n’entraîne aucune installation ni aucun téléchargement automatique de pilote. |
| Liens externes et retours | Les liens vers le projet, les versions, PawnIO, un groupe QQ, le serveur Discord ou la chaîne Telegram ouvrent le navigateur ou l’application associée. Envoyer un signalement, un message de groupe, un journal ou une capture partage le contenu soumis et les informations de compte associées avec le destinataire. À l’ouverture du formulaire GitHub depuis le rapport de prise en charge du matériel, l’adresse contient le nom du processeur et le code matériel, pas le rapport. | L’utilisateur ouvre les liens, choisit les pièces jointes et envoie le contenu. Les journaux peuvent contenir des informations système et matérielles ainsi que des chemins liés aux erreurs, dont des noms de dossiers utilisateur ; les informations sensibles peuvent être retirées avant l’envoi. Le rapport de prise en charge du matériel contient les modèles de matériel, la version du BIOS et les données brutes des capteurs, sans numéro de série, nom de compte ni chemin. Pour un disque pas encore pris en charge, il contient aussi les attributs SMART, comme les heures de fonctionnement et le total des données écrites. Il est affiché en entier avant la copie et c’est l’utilisateur qui le colle. Les signalements publics et leurs pièces jointes sont visibles par les autres. |

L’accès IA est désactivé par défaut. Une fois activé, les clients IA exécutés par le même utilisateur Windows sur cet ordinateur peuvent lire les données des processus, des performances, de l’historique, des services et des éléments de démarrage. Argus ne fournit ni lignes de commande, ni noms de compte, ni connexions réseau ou adresses. Les clients IA peuvent transmettre ce qu’ils lisent aux services de modèles qu’ils utilisent, selon les règles de confidentialité de chaque client. Voir [Accès IA](https://github.com/Ray-lea/Argus/blob/main/docs/guide/settings/ai-access.md) (en chinois simplifié).

Cloudflare fournit le site officiel, la documentation et les téléchargements. Il peut traiter l’IP, l’heure, le chemin et l’identifiant du navigateur ou client. La recherche documentaire fonctionne dans le navigateur. Cloudflare transfère les courriels du projet au responsable. Voir la [Politique de confidentialité Cloudflare](https://www.cloudflare.com/privacypolicy/).

Une fois une page du site chargée, le navigateur lit directement auprès de l’API GitHub le nombre d’étoiles et de forks du projet. GitHub peut voir l’adresse IP, l’heure de la requête et l’identifiant du navigateur ; la requête ne transmet ni cookies ni l’adresse de la page d’origine.

Les services tiers traitent les données selon leurs propres règles :

- Téléchargements de mises à jour GitHub, installateurs PawnIO, étoiles et forks affichés sur le site et signalements : [Déclaration de confidentialité GitHub](https://docs.github.com/en/site-policy/privacy-policies/github-general-privacy-statement).
- `gh-proxy.com` et `gh-proxy.org`, qui redirige actuellement vers ce service : [Politique de confidentialité GH-Proxy](https://gh-proxy.com/privacy). Le [site de l’exploitant](https://ghfast.top/) décrit `ghfast.top` ; les exploitants de proxys personnalisés publient leurs propres règles et gèrent leur service. Choisir GitHub uniquement évite les requêtes vers les proxys.
- Groupes et services QQ : les règles de confidentialité QQ liées depuis les [politiques des produits Tencent](https://www.tencent.com/zh-cn/policies/).
- [Politique de confidentialité de Discord](https://discord.com/privacy).
- Chaîne Telegram : [Politique de confidentialité Telegram](https://telegram.org/privacy). Les autres sites ouverts manuellement appliquent leurs propres politiques.

Consultez [paramètres de mise à jour](https://github.com/Ray-lea/Argus/blob/main/docs/guide/settings/updates.md) et [capteurs du noyau](https://github.com/Ray-lea/Argus/blob/main/docs/guide/settings/kernel-sensors.md) pour les instructions en chinois simplifié. Contactez le responsable via [Tickets GitHub](https://github.com/Ray-lea/Argus/issues) pour la confidentialité, ou utilisez un [rapport de sécurité privé](https://github.com/Ray-lea/Argus/security/advisories/new) pour les vulnérabilités et éléments sensibles.
