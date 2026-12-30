#!/bin/sh
# Envoie version.tar.gz dans le dépôt public : site et code. Lancé par PUBLIER.bat, avec le shell fourni par git.
# Aucun réglage git du PC n'est modifié : tout passe par des variables qui disparaissent à la fin.
PATH=/usr/bin:/bin:/ucrt64/bin:/mingw64/bin:$PATH; export PATH   # sous Windows, find et sort de Windows ne sont pas les bons ; ucrt64 : Git récent, mingw64 : Git plus ancien
unset GIT_DIR GIT_WORK_TREE
ici=$(cd "${TRACE_DIR:-$(dirname "$0")}" && pwd) || exit 1
API=${TRACE_API:-https://api.github.com}; HOTE=${TRACE_HOTE:-}; 
stop(){ echo; echo "ARRÊT : $1"; [ -n "$2" ] && echo "$2"; exit 1; }
lit(){ sed -n "s/^$1=//p" "$ici/depots.txt" | tr -d ' \r' | head -n 1; }
# accepte https://github.com/moi/depot, git@github.com:moi/depot.git ou moi/depot
court(){ printf %s "$1" | sed -E 's#^(https?://([^/@]*@)?github\.com/|git@github\.com:|ssh://git@github\.com/)##; s#/+$##; s#\.git$##'; }
valide(){ printf %s "$1" | grep -Eq '^[A-Za-z0-9][A-Za-z0-9-]*/[A-Za-z0-9._-]+$'; }

pub=$(court "$(lit PUBLIC)")
valide "$pub" || stop "l'adresse du dépôt public manque dans depots.txt."
version(){ sed -n "s/^const VERSION='\([0-9.]*\)'.*/\1/p" "$1/docs/maj.js"; }
tmp=$(mktemp -d) || exit 1; trap 'rm -rf "$tmp"' EXIT
# 0. la version arrive en un seul fichier, avec son empreinte : une copie incomplète ou mélangée à une autre ne part pas
D=$tmp/neuf; mkdir "$D"
[ -f "$ici/version.tar.gz" ] && [ -f "$ici/version.sha256" ] || stop "il manque version.tar.gz ou version.sha256." "Rien n'a été envoyé."
[ "$(sha256sum < "$ici/version.tar.gz" | cut -c1-64)" = "$(tr -dc 0-9a-f < "$ici/version.sha256")" ] || stop "la copie de la version n'est pas finie, ou elle est abîmée." "Rien n'a été envoyé. Attends une minute, puis relance."
tar -xzf - -C "$D" < "$ici/version.tar.gz" || stop "la version est illisible." "Rien n'a été envoyé."
ver=$(version "$D")
[ -n "$ver" ] || stop "le numéro de version est illisible."
echo "Tracé $ver"; echo

# 1. rien de secret dans ce qui part
[ -z "$(find "$D" \( -iname '*.jks' -o -iname '*.keystore' -o -iname '*.mdp' \) -print)" ] || stop "une clé de signature se trouve dans le dossier." "Rien n'a été envoyé."
if grep -rqIE 'google\.com/spreadsheets/(u/[0-9]+/)?d/' "$D"; then stop "un lien vers un tableau Google se trouve dans le dossier." "Rien n'a été envoyé."; fi

# 2. le dépôt doit exister et être public, sinon ni site ni mises à jour
# un dépôt renommé répond encore à son ancien nom : GitHub donne alors le nouveau
r=$(curl -sL -m 20 -A trace -w '\n%{http_code}' "$API/repos/$pub"); c=$(printf '%s' "$r" | tail -n 1)
case $c in 200) ;; 404) stop "le dépôt public $pub est introuvable, ou il est privé." "Vérifie son nom sur https://github.com/${pub%%/*}?tab=repositories, puis corrige depots.txt.";; *) stop "GitHub ne répond pas (code $c)." "Vérifie la connexion, puis réessaie dans une heure.";; esac
nom=$(printf '%s' "$r" | grep -o '"full_name": *"[^"]*"' | head -n 1 | sed 's/.*"\([^"]*\)"$/\1/')
valide "$nom" && pub=$nom
moi=${pub%%/*}; echo "Dépôt : $pub (public)"
pages=$(printf '%s' "$r" | grep -c '"has_pages": *true')
vieux=$(lit ANCIEN)
if [ -n "$vieux" ] && [ "${pub#*/}" = "$vieux" ]; then stop "le dépôt s'appelle encore $vieux." "Renomme-le d'abord : https://github.com/$pub/settings, champ « Repository name », bouton Rename. Puis relance PUBLIER.bat, il trouvera le nouveau nom tout seul."; fi

# 3. identité propre à ces envois : pseudo GitHub et adresse anonyme de GitHub
id=$(curl -s -m 20 -A trace "$API/users/$moi" | grep -o '"id": *[0-9]*' | head -n 1 | tr -dc 0-9)
GIT_AUTHOR_NAME=$moi; GIT_AUTHOR_EMAIL="${id:+$id+}$moi@users.noreply.github.com"
GIT_COMMITTER_NAME=$GIT_AUTHOR_NAME; GIT_COMMITTER_EMAIL=$GIT_AUTHOR_EMAIL
export GIT_AUTHOR_NAME GIT_AUTHOR_EMAIL GIT_COMMITTER_NAME GIT_COMMITTER_EMAIL
echo "Auteur des envois : $GIT_AUTHOR_NAME <$GIT_AUTHOR_EMAIL>"
g(){ git -c core.autocrlf=false -c core.safecrlf=false -c commit.gpgsign=false -c advice.detachedHead=false "$@"; }
adresse(){ if [ -n "$HOTE" ]; then echo "$HOTE/$1.git"; else echo "https://${1%%/*}@github.com/$1.git"; fi; }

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
if [ -f "$tmp/depot/docs/maj.js" ]; then
  la=$(version "$tmp/depot")
  if [ -n "$la" ] && [ "$la" != "$ver" ] && [ "$(printf '%s\n%s\n' "$la" "$ver" | sort -t. -k1,1n -k2,2n -k3,3n | tail -n 1)" = "$la" ]; then stop "la version en ligne ($la) est plus récente que celle-ci ($ver)." "Demande à Claude de déposer la dernière."; fi
fi

# l'adresse du site suit le nom du dépôt
SITE=${TRACE_SITE:-https://$(printf %s "$moi" | tr A-Z a-z).github.io/${pub#*/}/}
# docs, source et .github sont remplacés en entier ; l'ancienne partie APK est retirée ; le reste du dépôt ne bouge pas
g -C "$tmp/depot" rm -rqf --ignore-unmatch .github trace.apk version.json || exit 1
for d in docs source .github; do [ -d "$D/$d" ] || continue; rm -rf "$tmp/depot/$d" && cp -R "$D/$d" "$tmp/depot/$d" && g -C "$tmp/depot" add -A -f "$d" || exit 1; done
for f in README.md .gitattributes .gitignore; do sed "s#{SITE}#$SITE#g" "$D/$f" > "$tmp/depot/$f" && g -C "$tmp/depot" add -f "$f" || exit 1; done
envoie "$pub" depot

# 5. le site (GitHub Pages) : à activer une seule fois, à la main
site(){ curl -s -m 20 -A trace -w '\n%{http_code}' "${SITE}sw.js"; }
r=$(site); echo
if [ "$pages" = 0 ] && [ "$(printf '%s' "$r" | tail -n 1)" != 200 ]; then
  echo "Dernière chose, à faire une seule fois : activer le site."
  echo "1. Ouvre https://github.com/$pub/settings/pages"
  echo "2. Sous « Branch », choisis main, puis le dossier /docs, et clique sur Save."
  echo "3. Attends deux minutes, puis ouvre $SITE sur ton téléphone."; exit 0; fi
veut=$(sed -n "s/^const V='\([^']*\)'.*/\1/p" "$D/docs/sw.js")
echo "GitHub met le site à jour, une minute en général..."
n=0; until printf %s "$r" | grep -qF "'$veut'"; do n=$((n+1)); if [ $n -gt 24 ]; then
  echo "Le site montre encore l'ancienne version. L'envoi a bien marché : regarde ce que dit https://github.com/$pub/actions"; exit 1; fi; sleep "${TRACE_PAUSE:-10}"; r=$(site); done
echo "Terminé. Adresse à partager, iPhone et Android : $SITE"
