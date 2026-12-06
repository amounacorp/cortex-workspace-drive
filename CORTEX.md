# Cortex Workspace Drive

Client de synchronisation de bureau de [Cortex Workspace](https://cortexworkspace.app) (Amouna Corp), construit a partir
du [client de bureau Nextcloud](https://github.com/nextcloud/desktop), version `v35.0.5`, sous licence GPL-2.0.

Il synchronise les fichiers et dossiers de l'utilisateur avec son espace Cortex Workspace, dans les deux sens, avec les
fichiers a la demande de Windows (visibles dans l'Explorateur, telecharges a l'ouverture).

## Modifications apportees (branche `cortex`)

- Nom, editeur, identifiants Windows (extensions de l'Explorateur, MSI) et couleurs : `NEXTCLOUD.cmake`.
- Connexion : adresse fixe `https://app.cortexworkspace.app/drive`. L'utilisateur saisit son email professionnel dans le
  navigateur ; Cortex Workspace trouve l'espace de son entreprise et relaie le protocole de connexion Nextcloud
  (login flow v2). Le client bascule ensuite de lui-meme sur l'adresse de l'espace.
- Mise a jour automatique (serveur de Nextcloud) et liste des fournisseurs desactivees.
- Icones et logos : `theme/colored/CortexDrive-*`, `theme/colored/wizard_logo*`, `theme/cortexdrive.VisualElementsManifest.xml`,
  `admin/cortex/`.
- Chaine de compilation : `.github/workflows/cortex-drive-windows.yml` (Craft, comme la chaine Windows de Nextcloud ;
  `admin/cortex/patch_blueprint.py` adapte la recette d'installation : nom, editeur, icone, raccourci du menu Demarrer,
  version). Les chaines d'origine sont retirees de cette branche.
- Assistant de connexion : « Sign up » mene a l'inscription Cortex, « Self-host » est masque (`NEXTCLOUD.cmake`).
- Traductions sous Windows : cherchees aussi dans `i18n/` a cote de `bin/`, ou l'installateur NSIS les place
  (`src/gui/application.cpp`).

Le code source de cette application reste public, conformement a la licence GPL-2.0.
Nextcloud est une marque de Nextcloud GmbH ; cette application n'est ni affiliee ni approuvee par Nextcloud GmbH.
