---
title: "Argus · Un gestionnaire des tâches Windows rapide, moderne et complet"
description: "Argus est un gestionnaire des tâches Windows open source : interface native dessinée par le GPU, courbes au rythme de l’écran, ports, fichiers utilisés, I/O disque par processus, état des disques et 30 jours d’historique."
url: "https://argustask.com/fr/"
---

# Un gestionnaire de tâches pour Windows rapide, moderne et riche en informations

Remplace le Gestionnaire des tâches `Ctrl` `Shift` `Esc` ouvre Argus

Argus interroge directement Windows en Rust et dessine sa fenêtre sur le GPU. Processus, performances, services, démarrage, connexions réseau et fichiers utilisés sont réunis dans une interface fluide.

[Télécharger pour Windows](https://dl.argustask.com/v0.9.2/Argus_0.9.2_x64-setup.exe) [Version portable et sommes de contrôle](https://argustask.com/argus/fr/download/)

[**v0.9.2** Publié le 21 déc. 2026 · Nouveautés](https://argustask.com/fr/changelog/#v0.9.2)

Windows 10 / 11 · x64 · ARM64 · installateur de 15.3 MiB · Open source · AGPL-3.0

Sponsors [Devenir sponsor →](mailto:contact@argustask.com)

[Real official LLM APIs, clear pricing.](https://zhenapi.ai/p/argus)

## Démonstration de l’interface

- ![La page Processus passe de l’affichage par application à l’arborescence, puis une recherche de code ne garde que Visual Studio Code et ses processus enfants](https://argustask.com/assets/feature-stills/processes-fr-light.svg)![La page Processus passe de l’affichage par application à l’arborescence, puis une recherche de code ne garde que Visual Studio Code et ses processus enfants](https://argustask.com/assets/feature-stills/processes-fr-dark.svg)
  **Processus** : affichage par application, arborescence, liste ou répartition ; rechercher, trier et terminer une arborescence entière. Arrêt ou changement de priorité groupé, choix des cœurs du CPU et inspection du processus (handles, modules, threads). Des marques à côté du nom signalent les programmes 32 bits, non signés ou qui ne répondent pas, ainsi que les fuites de ressources.
- ![La page Performances affiche l’utilisation, la vitesse, la température et la puissance du CPU, avec un graphique par cœur P et E](https://argustask.com/assets/feature-stills/performance-fr-light.svg)![La page Performances affiche l’utilisation, la vitesse, la température et la puissance du CPU, avec un graphique par cœur P et E](https://argustask.com/assets/feature-stills/performance-fr-dark.svg)
  **Performances** : charge par cœur, vitesse, température et puissance du CPU, débit réseau, ainsi que détails de la mémoire, des disques (SMART) et du GPU
- ![Sur la page Historique, la plage 3 jours est choisie dans la liste, puis deux périodes du graphique sont sélectionnées tour à tour ; les processus les plus chargés de chacune s’affichent dessous](https://argustask.com/assets/feature-stills/history-fr-light.svg)![Sur la page Historique, la plage 3 jours est choisie dans la liste, puis deux périodes du graphique sont sélectionnées tour à tour ; les processus les plus chargés de chacune s’affichent dessous](https://argustask.com/assets/feature-stills/history-fr-dark.svg)
  **Historique** : après le choix d’une plage, un clic sur un instant du graphique affiche les processus les plus chargés à ce moment-là
- ![Après le dépôt d’un classeur sur la fenêtre, une boîte de dialogue indique qu’Excel et l’Explorateur Windows l’utilisent, et l’un d’eux est terminé](https://argustask.com/assets/feature-stills/files-fr-light.svg)![Après le dépôt d’un classeur sur la fenêtre, une boîte de dialogue indique qu’Excel et l’Explorateur Windows l’utilisent, et l’un d’eux est terminé](https://argustask.com/assets/feature-stills/files-fr-dark.svg)
  **Fichiers utilisés** : déposer un fichier ou un dossier sur la fenêtre affiche les processus qui l’utilisent
- ![Un clic droit sur HandBrake règle sa priorité sur Basse, puis active le mode d’efficacité](https://argustask.com/assets/feature-stills/rules-fr-light.svg)![Un clic droit sur HandBrake règle sa priorité sur Basse, puis active le mode d’efficacité](https://argustask.com/assets/feature-stills/rules-fr-dark.svg)
  **Menu contextuel** : définir la priorité, activer le mode d’efficacité ou ajouter une règle appliquée à chaque démarrage
- ![Une recherche de 8080 dans la page Connexions trouve le processus à l’écoute sur ce port et celui qui y est connecté, puis la connexion est fermée](https://argustask.com/assets/feature-stills/ports-fr-light.svg)![Une recherche de 8080 dans la page Connexions trouve le processus à l’écoute sur ce port et celui qui y est connecté, puis la connexion est fermée](https://argustask.com/assets/feature-stills/ports-fr-dark.svg)
  **Connexions et ports** : trouver les connexions et leurs processus par port, et les fermer

Tournez le téléphone pour voir le bureau entier

- Étoiles GitHub **35k** Au 24 déc.
- Téléchargements **445 247** Depuis GitHub Releases
- Versions **14** Depuis 16 oct.
- Commits **20** Depuis 22 déc.

Conçu pour trouver l’origine des problèmes. Les pages apparaissent en quelques dizaines de millisecondes et les courbes suivent l’écran. Ports, fichiers utilisés, I/O par processus, état des disques et 30 jours d’historique sont accessibles au même endroit.

## Rapide

Du clic à l’affichage de la page, Argus prend une fraction du temps nécessaire au Gestionnaire des tâches. Trier par PID : 52 ms contre 871 ms.

AMD Ryzen 9 9950X, environ 12 % de CPU utilisé pendant les mesures

Temps médian entre le clic (pour un démarrage à froid, le lancement du programme) et l’affichage complet du contenu demandé. [Données brutes](https://argustask.com/benchmarks/windows-interaction.json)

## Moderne

Une fenêtre native dessinée par le GPU, au rythme de chaque image de l’écran. L’apparence, la couleur d’accentuation et le thème suivent Windows.

### Des courbes fluides

La même charge enregistrée, dessinée de deux façons : Argus déplace la courbe à la fréquence de l’écran, le Gestionnaire des tâches avance à chaque actualisation.

### Suivre la couleur du système

Mica sous Windows 11. Choisissez une couleur d’accentuation pour modifier la fenêtre ci-dessus.

### Afficher ou masquer à tout moment

Le raccourci global peut être modifié ou désactivé. Masquée dans la zone de notification, la fenêtre cesse de se dessiner ; l’échantillonnage, l’historique et les règles continuent.

### Natif de bout en bout

L’interface repose sur Rust et GPUI Kit. Les données proviennent des interfaces NT et Win32 ; Direct3D 11 dessine la fenêtre et DirectComposition la compose.

## Riche en informations

Les informations que le Gestionnaire des tâches confie à d’autres outils ou n’affiche pas. Le tableau présente les différences.

| Besoin | Argus | Gestionnaire des tâches |
| --- | --- | --- |
| Quel processus utilise un port | La page Connexions liste les points de terminaison TCP et UDP et permet de rechercher un numéro de port exact ou de fermer une connexion | Nécessite le Moniteur de ressources ou la ligne de commande |
| Quel processus utilise un fichier | Déposer le fichier ou dossier sur la fenêtre, puis terminer le processus qui l’utilise | Nécessite le Moniteur de ressources |
| Processus parents et enfants | Vue en arborescence des processus | Groupés uniquement par application |
| Lectures et écritures disque | Débits de lecture, d’écriture et d’I/O distincts par processus | Une seule colonne Disque cumulée |
| État et usure des disques | La page de détails du disque affiche l’état de santé, la durée de vie restante, la température et les attributs SMART | Modèle, capacité et débits uniquement |
| Un pic d’activité d’hier | Courbes conservées 30 jours par défaut, avec les processus les plus actifs à chaque instant ou sur chaque période | L’historique des applications affiche des cumuls |
| Priorité et mode d’efficacité | Enregistrer une règle appliquée à chaque démarrage du programme | S’applique uniquement au processus en cours |
| Changer le type de démarrage d’un service | Passez-le en automatique, manuel ou désactivé depuis la page Services | Nécessite la console Services |
| Température et puissance du CPU | Température du package, puissance et mesures par cœur avec les capteurs du noyau optionnels | Non affiché |
| Cœurs performants et efficaces | Filtrer la vue par cœurs P et E avec leurs fréquences distinctes | Processeurs logiques sans distinction du type de cœur |
| Puissance et fréquences du GPU | La page Performances affiche la puissance du GPU, les fréquences du cœur et de la mémoire et la charge de chaque moteur | Utilisation, mémoire et température uniquement |
| État de santé de la batterie | La page Performances affiche l’état de santé, les cycles de charge, la capacité nominale et la puissance de charge ou de décharge | Non affiché |

## Accès IA

Les clients IA de cet ordinateur peuvent consulter en lecture seule les processus, les performances, l’historique, les services et les éléments de démarrage via MCP. Désactivé par défaut et sans port réseau ; les clients ne peuvent ni arrêter de processus ni modifier les paramètres.

### Lecture seule, sur cet ordinateur uniquement

- **Lecture seule**
  Les processus, les performances, l’historique, les services et les éléments de démarrage peuvent être consultés ; les clients ne peuvent ni arrêter de processus ni modifier les services, les éléments de démarrage ou les paramètres.
- **Sur cet ordinateur uniquement**
  Les clients joignent Argus par un canal nommé qui ne répond qu’aux programmes du même utilisateur Windows exécutés hors bac à sable ; aucun port réseau n’est ouvert.
- **Désactivé par défaut**
  À activer dans Paramètres → Accès IA ; la carte État de l’accès indique le client et l’heure de la dernière requête.
- **Non fournis**
  Lignes de commande, noms de compte, connexions réseau et adresses, numéros de série, détails des disques et données SMART. Les dossiers utilisateur des chemins apparaissent sous forme de variables d’environnement.

Un client IA peut transmettre les résultats des requêtes au service de modèles qu’il utilise ; vérifiez ses règles de confidentialité avant d’activer cette option. [Guide](https://argustask.com/en/docs/guide/settings/ai-access/)

### Ajouter Argus à un client IA

Activez l’accès IA dans les Paramètres, puis envoyez l’instruction à un client IA capable d’exécuter des commandes ou de modifier des fichiers, ou ajoutez la configuration à la main.

Ajoutez Argus comme serveur MCP local (nom argus, transport stdio, commande \`C:\\Program Files\\Argus\\argus.exe\`, arguments \`--mcp\`) à la configuration MCP de ce client IA, puis expliquez comment la recharger pour que la modification prenne effet.

Le chemin du programme est celui qu’affiche la carte des Paramètres ; pour la version portable, c’est l’emplacement du programme.

## En amélioration continue

14 versions depuis la première publication le 16 oct. 2026. Chaque modification figure dans l’historique.

1. [v0.9.2](https://argustask.com/argus/fr/changelog/#v0.9.2) 21 déc. 2026
   Dernière version
   La version v0.9.2 ajoute des indicateurs à côté des noms de processus, la vérification des signatures numériques, la vue « Répartition » dans Processus et le style « Courbes sur deux lignes » pour le moniteur de barre des tâches, et rend le défilement à la molette et au pavé tactile plus agréable. Cette version réduit aussi le risque de blocage complet de l’ordinateur après l’activation des capteurs du noyau sur certaines cartes mères, et corrige la position du moniteur de barre des tâches dans plusieurs dispositions de la barre des tâches. Si vous utilisez le service privilégié ou l’accès IA, lisez d’abord « Remarques sur la mise à jour ».
   - Indicateurs à côté des noms de processus
   - Indicateurs dans l’Historique et l’observation des processus
   - Vérification des signatures numériques
   - Vue Répartition
   - Défilement et gestes du pavé tactile
   - Utilisation du clavier dans l’Historique
   Nouvelles fonctionnalités 16 · Corrections 19
2. [v0.9.1](https://argustask.com/argus/fr/changelog/#v0.9.1) 17 déc. 2026
   Moniteur de barre des tâches sur la nouvelle barre des tâches: Les versions récentes de Windows 11 placent les icônes de notification et l’horloge dans la même zone que les boutons de la barre des tâches.
   - Moniteur de barre des tâches sur la nouvelle barre des tâches
   - Moniteur qui apparaît et disparaît
   - Exécution en tant qu’administrateur et version portable
   - Enregistrement des préférences de l’interface
   Corrections 4
3. [v0.9.0](https://argustask.com/argus/fr/changelog/#v0.9.0) 17 déc. 2026
   La version v0.9.0 ajoute des vues détaillées pour la mémoire et le GPU dans Performances, permettant de comparer les paramètres mémoire par emplacement et de consulter les timings mémoire actuels et les températures, ainsi que les capteurs GPU, les courbes de puissance, les durées de réduction d’horloge et la liaison PCIe. Les détails de disque lisent le mode de liaison USB ainsi que l’état de santé des SSD NVMe logés dans certains boîtiers USB. La page Processus accueille une fenêtre d’inspection des processus, le réglage des cœurs du CPU (jeux de CPU) sur les processeurs à architecture hybride, les processus suivis et la description des tâches des sous-processus de navigateur, tout en listant les fenêtres de la barre des tâches dans la vue Applications. Cette version prend également en charge la recherche dans Paramètres et Composants, l’importation et l’exportation de fichiers de configuration, le masquage de l’icône dans la zone de notification, le décalage et le déplacement par glisser-déposer du moniteur de barre des tâches, la graisse du texte et les couleurs personnalisées des moniteurs, ainsi que de nouvelles mesures et de nouveaux seuils. L’interface s’enrichit du turc, du portugais brésilien, de l’hébreu, de l’ukrainien et de l’arabe (avec une disposition en miroir de droite à gauche pour l’hébreu et l’arabe). L’historique et l’observation des processus adoptent un nouveau format compressé en colonnes qui réduit fortement l’empreinte sur disque et en mémoire tout en accélérant les requêtes. Si vous utilisez le service privilégié ou partagez le dossier d’historique avec une version antérieure, lisez d’abord la rubrique « Remarques sur la mise à jour ». L’utilisation détaillée de chaque fonctionnalité est décrite sur le site de documentation (en anglais).
   - Détails de la mémoire
   - Détails du GPU
   - Détails des disques USB et externes
   - Capteurs Intel et carte mère
   - Noms des périphériques dans Performances
   - Inspection des processus
   Nouvelles fonctionnalités 23 · Performances 6 · Corrections 22

[Historique complet](https://argustask.com/argus/fr/changelog/) [GitHub Releases](https://github.com/Ray-lea/Argus/releases)

## Open source

Argus est développé publiquement sur GitHub sous AGPL-3.0. Le code, les signalements et les versions sont publics ; les retours et contributions sont les bienvenus.

[Ray-lea / Argus](https://github.com/Ray-lea/Argus) Un gestionnaire des tâches Windows rapide, moderne et complet

- 34 831 étoiles
- 1 136 forks
- AGPL-3.0

- Rust
- GPUI
- Direct3D 11
- NT API
- Windows 11

[Ajouter une étoile sur GitHub](https://github.com/Ray-lea/Argus) [Créer un fork](https://github.com/Ray-lea/Argus/fork)

### Développement continu

20 commits depuis le début du développement le 22 déc..

22 déc. 23 déc.

### Compiler depuis les sources

Nécessite Visual Studio C++ Build Tools, Rust stable avec MSVC, Node.js et pnpm.

```
git clone https://github.com/Ray-lea/Argus.git
cd Argus
rustup override set stable-x86_64-pc-windows-msvc
pnpm install
start.bat build
# Génère target\release\argus.exe
```

[Development guide](https://argustask.com/en/docs/development/)

### Retours et assistance

- [**Serveur Discord officiel** Poser des questions, partager vos retours et échanger avec les utilisateurs](https://discord.gg/DUJzvrTNDq)
- [**Chaîne Telegram** Suivre les nouvelles versions et l’actualité du projet](https://t.me/argustask)
- [**Tickets GitHub** Signaler un bug ou proposer une fonction](https://github.com/Ray-lea/Argus/issues/new/choose)
- [**Rapports de sécurité** Signaler une vulnérabilité en privé](https://argustask.com/argus/fr/security/)

**Argus** Soutien au projet & remerciements particuliers [bronyaicu](https://github.com/bronyaicu)

Argus continue d’avancer grâce à ce soutien.

## Questions fréquentes

**Argus peut-il remplacer le Gestionnaire des tâches Windows ?**

Oui. Activez le remplacement dans Paramètres → Autorisations : Ctrl+Shift+Esc, le menu de la barre des tâches et taskmgr ouvriront Argus. Le service privilégié optionnel et une autorisation administrateur sont nécessaires. Désactiver l’option restaure le Gestionnaire des tâches.

[En savoir plus](https://argustask.com/en/docs/architecture/task-manager/)

**Pourquoi les logiciels de sécurité signalent-ils le remplacement du Gestionnaire des tâches ?**

Le remplacement transmet à Argus les lancements de taskmgr.exe via la valeur Debugger d’IFEO, un mécanisme qu’utilisent aussi certains logiciels malveillants : Kaspersky, Malwarebytes et d’autres peuvent donc signaler cette valeur du registre. Les exclusions de fichiers ou de dossiers ne couvrent pas cette détection. Signalez un faux positif à l’éditeur, ou restaurez le Gestionnaire des tâches dans Paramètres → Autorisations et ouvrez Argus avec son raccourci global, Ctrl+Alt+Esc par défaut.

[En savoir plus](https://argustask.com/en/docs/guide/settings/task-manager/#antivirus-interference)

**Faut-il l’exécuter en tant qu’administrateur ?**

Les droits standard suffisent pour consulter les processus et les ressources. Le service privilégié optionnel gère les opérations nécessitant des droits supplémentaires, comme le contrôle des services et la mesure du trafic par processus. Son installation demande une autorisation administrateur ; l’interface peut conserver ses droits standard.

[En savoir plus](https://argustask.com/en/docs/guide/settings/permissions/)

**Quelles versions de Windows sont prises en charge ?**

Windows 10 22H2 (build 19045) et versions ultérieures, dont Windows 11, en x64 et ARM64, avec matériel graphique et pilote compatibles DirectX 11.

[En savoir plus](https://argustask.com/en/docs/guide/hardware-data/#system-compatibility)

**Quelle est la consommation en arrière-plan ?**

Dans la zone de notification et réduit, l’intervalle par défaut est de 5 secondes et les caches d’interface sont libérés automatiquement lorsqu’il est masqué. Lorsque le moniteur de bureau ou de barre des tâches est actif, l’échantillonnage suit la fréquence d’actualisation au premier plan.

[En savoir plus](https://argustask.com/en/docs/guide/resident-mode/)

**Pourquoi la température du CPU n’apparaît-elle pas ?**

Windows ne fournit pas directement la température du processeur. Activez les capteurs du noyau dans Paramètres → Autorisations : Argus lit alors les températures, la puissance et les valeurs par cœur via le service privilégié et le pilote signé PawnIO.

[En savoir plus](https://argustask.com/en/docs/guide/hardware-data/)

**Quelles données les clients IA peuvent-ils lire ?**

Uniquement des données en lecture seule pour les processus, les performances, l’historique, les services et les éléments de démarrage lorsque Paramètres → Accès IA est activé. Les champs sensibles tels que les lignes de commande, noms de compte, connexions réseau et données SMART sont omis ; consultez le guide pour la liste complète.

[En savoir plus](https://argustask.com/en/docs/guide/settings/ai-access/)

**Argus envoie-t-il des données ?**

Les listes de processus, l’historique et les paramètres restent sur l’ordinateur. Argus n’intègre ni télémétrie d’usage, ni suivi publicitaire, ni rapport automatique de plantage. Le réseau sert aux mises à jour, au téléchargement optionnel de PawnIO et aux liens externes ouverts sur demande. La vérification des mises à jour peut être manuelle. Avec l’accès IA activé, l’envoi en ligne des données lues par un client IA dépend de ce client.

[En savoir plus](https://argustask.com/argus/fr/privacy/)

**Installateur ou version portable ?**

Choisissez l’installateur pour les mises à jour intégrées, les raccourcis du menu Démarrer et l’installation système ; choisissez la version portable pour un exécutable unique à mise à jour manuelle. Les deux partagent les paramètres et l’historique.

[En savoir plus](https://argustask.com/argus/fr/download/)

**Pourquoi des dossiers d’Argus se trouvent-ils dans Program Files alors qu’il est installé ailleurs ?**

Le service privilégié, « Exécuter en tant qu’administrateur » et les capteurs du noyau s’exécutent en tant que SYSTEM ou administrateur sans confirmation à chaque fois : quel que soit l’emplacement d’Argus, leurs fichiers restent donc dans Program Files, que seuls les administrateurs peuvent modifier. Ils ne sont créés qu’à l’activation de ces fonctions.

[En savoir plus](https://argustask.com/en/docs/guide/settings/permissions/)

## Obtenir Argus

Gratuit et open source. La version installée télécharge les mises à jour en arrière-plan et vérifie leur signature avant installation.

[Télécharger l’installateur](https://dl.argustask.com/v0.9.2/Argus_0.9.2_x64-setup.exe) [Version portable et sommes de contrôle](https://argustask.com/argus/fr/download/)

v0.9.2 · Windows 10 22H2, build 19045, ou version ultérieure, y compris Windows 11 ; architectures x64 et ARM64. · [Documentation](https://argustask.com/en/docs/)
