#!/bin/sh
# Envoie depot/ dans le dépôt public : site, code et APK. Lancé par PUBLIER.bat, avec le shell fourni par git.
# Aucun réglage git du PC n'est modifié : tout passe par des variables qui disparaissent à la fin.
PATH=/usr/bin:/bin:/mingw64/bin:$PATH; export PATH   # sous Windows, find et sort de Windows ne sont pas les bons
unset GIT_DIR GIT_WORK_TREE
ici=$(cd "${TRACE_DIR:-$(dirname "$0")}" && pwd) || exit 1
API=${TRACE_API:-https://api.github.com}; HOTE=${TRACE_HOTE:-}; WEB=${TRACE_WEB:-https://github.com}
stop(){ echo; echo "ARRÊT : $1"; [ -n "$2" ] && echo "$2"; exit 1; }
lit(){ sed -n "s/^$1=//p" "$ici/depots.txt" | tr -d ' \r' | head -n 1; }
# accepte https://github.com/moi/depot, git@github.com:moi/depot.git ou moi/depot
court(){ printf %s "$1" | sed -E 's#^(https?://([^/@]*@)?github\.com/|git@github\.com:|ssh://git@github\.com/)##; s#/+$##; s#\.git$##'; }
valide(){ printf %s "$1" | grep -Eq '^[A-Za-z0-9][A-Za-z0-9-]*/[A-Za-z0-9._-]+$'; }

pub=$(court "$(lit PUBLIC)")
valide "$pub" || stop "l'adresse du dépôt public manque dans depots.txt."
ver=$(sed -n 's/.*"version" *: *"\([0-9.]*\)".*/\1/p' "$ici/depot/version.json")
[ -n "$ver" ] || stop "le numéro de version est illisible."
moi=${pub%%/*}
echo "Tracé $ver"; echo "Dépôt : $pub (public : site, code et APK)"; echo

# 1. rien de secret dans ce qui part
[ -z "$(find "$ici/depot" \( -iname '*.jks' -o -iname '*.keystore' -o -iname '*.mdp' \) -print)" ] || stop "une clé de signature se trouve dans le dossier." "Rien n'a été envoyé."
if grep -rqIE 'google\.com/spreadsheets/(u/[0-9]+/)?d/' "$ici/depot"; then stop "un lien vers un tableau Google se trouve dans le dossier." "Rien n'a été envoyé."; fi

# 2. le dépôt doit exister et être public, sinon ni site ni mises à jour
code(){ curl -s -o /dev/null -m 20 -A trace -w '%{http_code}' "$API/repos/$1"; }
c=$(code "$pub"); case $c in 200) ;; 404) stop "le dépôt public $pub est introuvable, ou il est privé." "Crée-le sur https://github.com/new, en « Public ».";; *) stop "GitHub ne répond pas (code $c)." "Vérifie la connexion, puis réessaie dans une heure.";; esac

# 3. identité propre à ces envois : pseudo GitHub et adresse anonyme de GitHub
id=$(curl -s -m 20 -A trace "$API/users/$moi" | grep -o '"id": *[0-9]*' | head -n 1 | tr -dc 0-9)
GIT_AUTHOR_NAME=$moi; GIT_AUTHOR_EMAIL="${id:+$id+}$moi@users.noreply.github.com"
GIT_COMMITTER_NAME=$GIT_AUTHOR_NAME; GIT_COMMITTER_EMAIL=$GIT_AUTHOR_EMAIL
export GIT_AUTHOR_NAME GIT_AUTHOR_EMAIL GIT_COMMITTER_NAME GIT_COMMITTER_EMAIL
echo "Auteur des envois : $GIT_AUTHOR_NAME <$GIT_AUTHOR_EMAIL>"
g(){ git -c core.autocrlf=false -c core.safecrlf=false -c commit.gpgsign=false -c advice.detachedHead=false "$@"; }
adresse(){ if [ -n "$HOTE" ]; then echo "$HOTE/$1.git"; else echo "https://${1%%/*}@github.com/$1.git"; fi; }

tmp=$(mktemp -d) || exit 1; trap 'rm -rf "$tmp"' EXIT
prend(){ # dépôt, dossier : récupère la dernière version, ou prépare un dépôt vide
  t=$(g ls-remote --heads "$(adresse "$1")" main) || stop "accès refusé à $1." "Une fenêtre GitHub a pu s'ouvrir : connecte-toi avec le compte $moi, pas avec un compte professionnel, puis relance."
  if [ -n "$t" ]; then g clone -q --depth 1 --branch main "$(adresse "$1")" "$tmp/$2" || stop "impossible de lire $1."
  else g init -q "$tmp/$2" && g -C "$tmp/$2" symbolic-ref HEAD refs/heads/main && g -C "$tmp/$2" remote add origin "$(adresse "$1")" || exit 1; fi; }
envoie(){ # dépôt, dossier
  if g -C "$tmp/$2" diff --cached --quiet; then echo "$1 : déjà à jour."; return; fi
  g -C "$tmp/$2" commit -q -m "Tracé $ver" || stop "l'enregistrement a échoué pour $1."
  g -C "$tmp/$2" push -q origin HEAD:refs/heads/main || stop "l'envoi a échoué pour $1." "Connecte-toi avec le compte $moi, puis relance : le script reprend sans rien casser."
  echo "$1 : envoyé."; }
prend "$pub" depot

# 4. ne jamais remplacer une version par une plus ancienne
if [ -f "$tmp/depot/version.json" ]; then
  la=$(sed -n 's/.*"version" *: *"\([0-9.]*\)".*/\1/p' "$tmp/depot/version.json")
  if [ -n "$la" ] && [ "$la" != "$ver" ] && [ "$(printf '%s\n%s\n' "$la" "$ver" | sort -t. -k1,1n -k2,2n -k3,3n | tail -n 1)" = "$la" ]; then stop "la version en ligne ($la) est plus récente que celle-ci ($ver)." "Utilise le dernier fichier zip."; fi
fi

# docs et source sont remplacés en entier ; le reste du dépôt ne bouge pas
for d in docs source; do rm -rf "$tmp/depot/$d" && cp -R "$ici/depot/$d" "$tmp/depot/$d" && g -C "$tmp/depot" add -A -f "$d" || exit 1; done
mkdir -p "$tmp/depot/.github/workflows"
for f in README.md version.json trace.apk .gitattributes .gitignore .github/workflows/release.yml; do cp "$ici/depot/$f" "$tmp/depot/$f" && g -C "$tmp/depot" add -f "$f" || exit 1; done
envoie "$pub" depot

# 5. GitHub crée la release tout seul (release.yml) : on attend qu'elle soit téléchargeable
la(){ [ "$(curl -sIL -o /dev/null -m 20 -A trace -w '%{http_code}' "$WEB/$pub/releases/download/v$ver/trace.apk")" = 200 ]; }
echo; echo "GitHub prépare la release $ver, moins d'une minute en général..."
n=0; until la; do n=$((n+1)); if [ $n -gt 24 ]; then
  echo "La release n'est pas encore là. L'envoi a bien marché : regarde ce que dit https://github.com/$pub/actions"; exit 1; fi; sleep "${TRACE_PAUSE:-10}"; done
echo "Release prête : https://github.com/$pub/releases/latest"

# 6. le site (GitHub Pages) : à activer une seule fois, à la main
SITE=${TRACE_SITE:-https://$(printf %s "$moi" | tr A-Z a-z).github.io/${pub#*/}/}
site(){ curl -s -m 20 -A trace -w '\n%{http_code}' "${SITE}sw.js"; }
r=$(site); echo
if [ "$(printf '%s' "$r" | tail -n 1)" != 200 ]; then
  echo "Dernière chose, à faire une seule fois : activer le site."
  echo "1. Ouvre https://github.com/$pub/settings/pages"
  echo "2. Sous « Branch », choisis main, puis le dossier /docs, et clique sur Save."
  echo "3. Attends deux minutes, puis ouvre $SITE sur ton téléphone."; exit 0; fi
veut=$(sed -n "s/^const V='\([^']*\)'.*/\1/p" "$ici/depot/docs/sw.js")
echo "GitHub met le site à jour, une minute en général..."
n=0; until printf %s "$r" | grep -qF "'$veut'"; do n=$((n+1)); if [ $n -gt 24 ]; then
  echo "Le site montre encore l'ancienne version. L'envoi a bien marché : regarde ce que dit https://github.com/$pub/actions"; exit 1; fi; sleep "${TRACE_PAUSE:-10}"; r=$(site); done
echo "Terminé. Adresse à partager, iPhone et Android : $SITE"
