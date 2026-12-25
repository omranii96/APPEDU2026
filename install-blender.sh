#!/usr/bin/env bash
# Installe Blender (Linux x64) depuis le site officiel, avec contrôle SHA-256, pour les skills de la
# catégorie « blender ». Réseau : download.blender.org doit être autorisé.
# Usage : bash install-blender.sh            (BLENDER_VERSION=5.3.1 par défaut)
set -euo pipefail
V="${BLENDER_VERSION:-5.3.1}"; F="blender-$V-linux-x64"; DEST="/opt/$F"
U="https://download.blender.org/release/Blender${V%.*}"
if [ ! -x "$DEST/blender" ]; then
  W="$(mktemp -d)"; trap 'rm -rf "$W"' EXIT; cd "$W"
  if [ -n "${BLENDER_ARCHIVE:-}" ]; then cp "$BLENDER_ARCHIVE" "$F.tar.xz"; else curl -fsS --retry 3 -O "$U/$F.tar.xz"; fi
  curl -fsS --retry 3 "$U/blender-$V.sha256" | grep " $F.tar.xz\$" | sha256sum -c -
  mkdir x && tar -xJf "$F.tar.xz" -C x
  mv "x/$F" "$DEST"
fi
ln -sf "$DEST/blender" /usr/local/bin/blender
# Bibliothèques graphiques absentes d'un conteneur minimal
if ldd "$DEST/blender" | grep -q 'not found'; then
  apt-get update -qq && apt-get install -y -qq libxi6 libxkbcommon0 libxxf86vm1 libxfixes3 libxrender1 libgl1 libegl1 libsm6 >/dev/null
fi
blender --version | head -1

# Extensions Blender des deux serveurs MCP déclarés dans .mcp.json (mêmes versions)
A="$(mktemp -d)/blender_mcp_addon.py"
uvx --from mcp-for-blender==2.7.0 python -c "import blender_mcp,os,shutil,sys; shutil.copy(os.path.join(os.path.dirname(blender_mcp.__file__),'bundled','addon.py'), sys.argv[1])" "$A"
blender -b --python-exit-code 1 --python-expr "
import bpy
bpy.ops.preferences.addon_install(filepath='$A', overwrite=True)
bpy.ops.preferences.addon_enable(module='blender_mcp_addon')
bpy.ops.wm.save_userpref()" >/dev/null
npx -y @el4cteo/rust-blender-mcp@0.7.0 install | head -2
echo "Prêt. Sans interface : blender -b fichier.blend …"
echo "Pour les serveurs MCP, ouvrir Blender : DISABLE_TELEMETRY=true xvfb-run -a -s '-screen 0 1280x800x24' blender &"
