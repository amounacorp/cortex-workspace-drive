# SPDX-FileCopyrightText: 2026 Amouna Corp
# SPDX-License-Identifier: GPL-2.0-or-later
"""Adapte la recette Craft « nextcloud-client » a Cortex Workspace Drive, juste avant la compilation.

La recette (depot nextcloud/craft-blueprints-nextcloud) ecrit en dur le nom « nextcloud » pour l'installateur
Windows et pour la liste des executables gardes. Usage : python patch_blueprint.py <dossier racine de Craft>
Rejouable : un fichier deja adapte est laisse tel quel.
"""
import pathlib
import re
import sys

root = pathlib.Path(sys.argv[1])
recipes = [p for p in root.rglob("nextcloud-client.py") if p.parent.name == "nextcloud-client"]
if not recipes:
    sys.exit(f"recette nextcloud-client introuvable sous {root}")

# Version affichee dans « Programmes et fonctionnalites » (sinon le nom de la branche) : celle de VERSION.cmake.
_v = (pathlib.Path(__file__).resolve().parents[2] / "VERSION.cmake").read_text(encoding="utf-8")
VERSION = ".".join(re.search(rf"MIRALL_VERSION_{k} +(\d+)", _v).group(1) for k in ("MAJOR", "MINOR", "PATCH"))

RECIPE = [
    ('self.description = "Nextcloud Desktop Client"', 'self.description = "Cortex Workspace Drive"'),
    ('self.displayName = "Nextcloud"', 'self.displayName = "Cortex Workspace Drive"'),
    ('self.webpage = "https://nextcloud.com"', 'self.webpage = "https://cortexworkspace.app"'),
    ('self.defines["appname"] = "nextcloud"', 'self.defines["appname"] = "cortexdrive"'),
    ('self.defines["company"] = "Nextcloud GmbH"',
     'self.defines["company"] = "Amouna Corp"\n'
     '        self.defines["productname"] = "Cortex Workspace Drive"\n'
     '        self.defines["display_name"] = "Cortex Workspace Drive"\n'
     '        self.defines["website"] = "https://cortexworkspace.app"\n'
     '        self.defines["icon"] = os.path.join(str(self.sourceDir()), "admin", "cortex", "cortex-drive.ico")\n'
     '        self.defines["executable"] = r"bin\\cortexdrive.exe"  # raccourci du menu Demarrer\n'
     f'        self.defines["version"] = "{VERSION}"'),
    ('self.applicationExecutable = "nextcloud"', 'self.applicationExecutable = "cortexdrive"'),
]
BLACKLIST = [("bin/(?!(nextcloud|nextcloudcmd|", "bin/(?!(cortexdrive|cortexdrivecmd|")]


def patch(path, pairs):
    text = path.read_text(encoding="utf-8")
    # La recette n'importe pas toujours os, utilise par le chemin de l'icone et la liste des exclusions.
    if path.suffix == ".py" and not any(l.strip() == "import os" for l in text.splitlines()):
        text = "import os" + chr(10) + text
    for old, new in pairs:
        if new in text:
            continue
        if old not in text:
            sys.exit(f"{path} : texte attendu absent, la recette a change : {old}")
        text = text.replace(old, new)
    path.write_text(text, encoding="utf-8")
    print("adapte :", path)


for recipe in recipes:
    patch(recipe, RECIPE)
    patch(recipe.parent / "blacklist.txt", BLACKLIST)
