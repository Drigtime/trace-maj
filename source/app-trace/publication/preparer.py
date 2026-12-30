"""Prépare le zip à décompresser sur le PC : python3 publication/preparer.py <dossier de sortie>
depot/ est le contenu du dépôt public : docs/ (le site installable), source/ (le code et les fiches). La partie Android, arrêtée, et sa clé n'y vont jamais."""
import glob,json,os,re,shutil,sys,zipfile
I=os.path.dirname(os.path.abspath(__file__));A=os.path.dirname(I);R=os.path.dirname(A);S=sys.argv[1]
V=re.search(r"VERSION='([^']+)'",open(A+'/www/maj.js').read())[1]
N=json.load(open(I+'/nouveautes.json'));assert N['version']==V,'nouveautes.json est resté à '+N['version']
K=f'{S}/trace-publication-{V}';assert not os.path.exists(K),K+' existe déjà'
ign=shutil.ignore_patterns('__pycache__','*.jks','*.keystore','*.mdp','assets','obj','*.apk','*.zip','*.jpg','*.jpeg','*.png','*.webp','*.mp4')
B=K+'/depot';P=B+'/source';os.makedirs(P)
for d in('outils','publication'):shutil.copytree(f'{A}/{d}',f'{P}/app-trace/{d}',ignore=ign)
shutil.copytree(A+'/www',P+'/app-trace/www')
shutil.copy(A+'/LISEZMOI.md',P+'/app-trace/')
# seulement les fiches lues par les outils : pas les notes de travail, ni la liste de Freestylepedia (GPL-3.0), à prendre chez eux
for g in('fiches-artistique/fiches-lot-*.json','fiches-mouvements/lots/fiches-lot-*.json','fiches-mouvements/*/releve-triangle.json','fiches-mouvements/*/releve-double-grapevine.json'):
    L=glob.glob(f'{R}/{g}');assert L,g
    for f in L:z=os.path.join(P,os.path.relpath(f,R));os.makedirs(os.path.dirname(z),exist_ok=True);shutil.copy(f,z)
open(B+'/.gitignore','w').write('*.jks\n*.keystore\n*.mdp\n__pycache__/\nassets/\nobj/\n')
os.makedirs(B+'/.github/workflows');shutil.copy(I+'/nettoyage.yml',B+'/.github/workflows/');open(B+'/.gitattributes','w').write('* -text\n')   # nettoyage.yml : 0.37 seulement
sys.path.insert(0,A+'/outils');from site_pwa import site;site(B+'/docs')   # le site installable, servi par GitHub Pages
open(B+'/README.md','w').write(open(I+'/page-publique.md').read().replace('{VERSION}',V).replace('{NOUVEAUTES}','\n'.join('- '+x for x in N['nouveautes'])))
for f in('PUBLIER.bat','publier.sh','LISEZ-MOI.txt','depots.txt'):shutil.copy(f'{I}/{f}',K)
# tout est public : ni clé, ni tableau privé des signalements, ni adresse e-mail, ni information personnelle
PERSO=b'|'.join(re.escape(x) for x in open(I+'/interdits.mdp','rb').read().split())   # mots interdits, gardés hors du dépôt
for d,_,L in os.walk(K):
    for n in L:
        assert not n.lower().endswith(('.jks','.keystore','.mdp','.apk')),n
        b=open(os.path.join(d,n),'rb').read()
        assert not re.search(rb'google\.com/spreadsheets/(u/[0-9]+/)?d/',b),n
        assert n.endswith(('.apk','.woff2','.png')) or not re.search(PERSO,b.lower()),(n,re.search(PERSO,b.lower())[0])
        for m in re.findall(rb'[\w.+-]+@[\w-]+\.[a-z]{2,}(?:\.[a-z]{2,})?',b if not n.endswith(('.apk','.woff2','.png')) else b''):
            if m not in(b'git@github.com',b'moi@users.noreply.github.com'):print('adresse à vérifier :',n,m.decode())
Z=zipfile.ZipFile(K+'.zip','w',zipfile.ZIP_DEFLATED)
for d,_,L in os.walk(K):
    for n in L:p=os.path.join(d,n);Z.write(p,os.path.relpath(p,S))
Z.close();print(K+'.zip',os.path.getsize(K+'.zip')//1024,'Ko')
