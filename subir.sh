#!/bin/bash
# Clasificacion LA28: sube (o actualiza) la página en GitHub Pages con un solo comando.
# Uso, desde la Terminal del Mac:
#   bash "$HOME/Mi unidad /UCAM/ASIGNATURAS/HISTORIA DEL DEPORTE/Claude outputs/Clasificacion LA28/subir.sh"
# Los resultados de España (espana.json) se actualizan cada semana directamente en GitHub.
# Este comando no pisa unos resultados más recientes que los del Mac.
set -e
ORIGEN="$(cd "$(dirname "$0")" && pwd)"
DESTINO="$HOME/clasificacion-la28"
REPO="clasificacion-la28"

echo "==> Clasificacion LA28: publicar en GitHub Pages"
command -v git >/dev/null 2>&1 || { echo "Falta git. Instálalo con:  xcode-select --install"; exit 1; }
command -v gh >/dev/null 2>&1 || { echo "Falta la herramienta de GitHub (gh). Descárgala de https://cli.github.com"; exit 1; }
gh auth status >/dev/null 2>&1 || gh auth login --web --git-protocol https
USUARIO="$(gh api user --jq .login)"
echo "==> Usuario de GitHub: $USUARIO"

# Copia de trabajo fuera de Google Drive, siempre al día con GitHub
if [ -d "$DESTINO/.git" ]; then
  cd "$DESTINO"; git pull -q --rebase --autostash origin main
else
  gh repo clone "$USUARIO/$REPO" "$DESTINO" -- -q; cd "$DESTINO"
fi
git config user.name >/dev/null 2>&1 || git config user.name "$USUARIO"
git config user.email >/dev/null 2>&1 || git config user.email "$USUARIO@users.noreply.github.com"

rsync -a --exclude ".git" --exclude ".DS_Store" --exclude "espana.json" "$ORIGEN/" "$DESTINO/"
# espana.json: gana el de fecha más reciente; con la misma fecha, el del Mac
fecha() { [ -f "$1" ] && sed -n 's/.*"actualizado": *"\([0-9-]*\)".*/\1/p' "$1" | head -1 || true; }
if [ ! "$(fecha "$ORIGEN/espana.json")" \< "$(fecha espana.json)" ]; then cp "$ORIGEN/espana.json" espana.json; else echo "==> Los resultados de España de GitHub son más recientes: se conservan."; fi
touch .nojekyll
git add -A
if git diff --cached --quiet; then echo "==> No hay cambios nuevos que subir."
else git commit -q -m "Clasificacion LA28 $(date '+%Y-%m-%d %H:%M')"; fi
echo "==> Subiendo…"
git push -u origin main
if ! gh api "repos/$USUARIO/$REPO/pages" >/dev/null 2>&1; then
  gh api -X POST "repos/$USUARIO/$REPO/pages" -f build_type=legacy -f "source[branch]=main" -f "source[path]=/" >/dev/null
fi
echo
echo "Listo. En uno o dos minutos estará en:"
echo "   https://$USUARIO.github.io/$REPO/"
