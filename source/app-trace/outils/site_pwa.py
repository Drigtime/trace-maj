"""Prépare le site installable (PWA) à partir de www/ : python3 outils/site_pwa.py <dossier de sortie, à créer>
Chaque fichier reçoit son empreinte dans sw.js : un envoi incomplet ne remplace jamais la version déjà installée."""
import base64,hashlib,json,os,re,shutil,sys
W=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','www')
def site(S):
    shutil.copytree(W,S);open(S+'/.nojekyll','w').close()
    p=S+'/index.html';h=open(p,encoding='utf-8').read();h=re.sub(r'<meta name="claude:[^>]*>\n','',h);open(p,'w',encoding='utf-8',newline='\n').write(h)
    p=S+'/sw.js';s=open(p,encoding='utf-8').read();F=json.loads(re.search(r'F=(\[.*?\]);',s)[1].replace("'",'"'))
    vus={os.path.relpath(os.path.join(d,n),S).replace(os.sep,'/') for d,_,L in os.walk(S) for n in L}
    assert vus-set(F)=={'sw.js','.nojekyll','icon-maskable-512.png'},('fichiers absents de sw.js',vus-set(F))
    H={f:'sha256-'+base64.b64encode(hashlib.sha256(open(S+'/'+('index.html' if f=='./' else f),'rb').read()).digest()).decode() for f in F}
    v=re.search(r"VERSION='([^']+)'",open(S+'/maj.js',encoding='utf-8').read())[1];e=hashlib.sha256(json.dumps(H,sort_keys=True).encode()).hexdigest()[:8]
    s,a=re.subn(r"const V='[^']*'",f"const V='trace-{v}-{e}'",s);s,b=re.subn(r'const H=\{\};',lambda m:'const H='+json.dumps(H)+';',s);assert a==b==1
    open(p,'w',encoding='utf-8',newline='\n').write(s)
if __name__=='__main__':site(sys.argv[1])
