"""Fabrique les mouvements freestyle ajoutés par lots dans www/moves.js.
Trajectoires : un repère (origine O, cap P) se déplace sur la glace ; chaque pied y est décrit en [t, avant, droite, cap relatif].
Un pied peut aussi suivre des points du sol : {'B':[[t,f,l,dh]], 'W':[[t,x,y,cap]], 'm':[[t,0 repère .. 1 sol]]}. cm, degrés, étapes ; y négatif = devant."""
import json,re
from art import I,cap,rel,pres,ar,g2
q=lambda s:json.dumps(s,ensure_ascii=False)
ob=lambda d:'{'+','.join(f"{c}:{ar(k) if isinstance(k,list) else k}" for c,k in d.items())+'}'
def anim(n,O,P,g,d,corps,bras,glace,leve,bassin=None,ep=None,vue=205,tangage={},roulis={},pointe={},saut=None,mains=None,derape=None,vers=None,tete=None,flip=None,cycles=0,zoom=None,libre=None,centre=None,extra='',monde=1):
    """O : [[t,x,y]] ou (direction [[t,psi]], vitesse [[t,cm par étape]]). corps : [t, hauteur, buste, poids droit, inclinaison, avance]. mains : {c:[[t,force,f,l,hauteur]]} dans le repère."""
    bassin=bassin or P;N=400*n
    if isinstance(O,tuple):
        T=[];x=y=0
        for i in range(N+1):
            t=i*n/N;T.append((x,y));a=cap(I(O[0],t));s=I(O[1],t)*n/N;x+=a[0]*s;y+=a[1]*s
        o=lambda t:T[min(N,int(round(t*N/n)))]
    else:o=lambda t:(I(O,t,1),I(O,t,2))
    ts=[0]
    while ts[-1]<n-1e-6:
        t=ts[-1];ts.append(min(n,round(t+(.05 if abs(I(P,t+.1)-I(P,t))>14 else .1),3)))
    if n-ts[-2]<.03:ts.pop(-2)
    out={}
    for c,F in(('g',g),('d',d)):
        F=F if isinstance(F,dict) else {'B':F};K=[];prev=None
        for t in ts:
            p=I(P,t);m=I(F['m'],t) if 'm' in F else (0 if 'B' in F else 1);X=None
            if 'B' in F:X=rel(o(t),p,I(F['B'],t,1),I(F['B'],t,2));h=p+I(F['B'],t,3)
            if 'W' in F:
                Y=(I(F['W'],t,1),I(F['W'],t,2));k=I(F['W'],t,3)
                if X is None:X=Y;h=k
                else:h=pres(h,k)*(1-m)+k*m;X=(X[0]*(1-m)+Y[0]*m,X[1]*(1-m)+Y[1]*m)
            if prev is not None:h=pres(h,prev)
            prev=h;K.append([t,*X,h])
        out[c]=K
    TT=sorted({k[0] for k in corps}|{k[0] for k in bassin}|({t for t in ts if abs(t*2-round(t*2))<1e-6} if abs(bassin[-1][1]-bassin[0][1])>200 else set()))
    kc=[[t,*[I(corps,t,i) for i in(1,2,3)],I(bassin,t),I(corps,t,4),I(corps,t,5)] for t in TT]
    ep=ep or [[t,h] for t,h in bassin]
    s="    "+(f"cycles:{cycles}, " if cycles else '')+(f"derape:{derape}, " if derape else '')+f"glace:{ob(glace)},"+(f" pointe:{ob(pointe)}," if pointe else '')+"\n"
    s+=f"    g:[{{k:{ar(out['g'])}}}],\n    d:[{{k:{ar(out['d'])}}}],\n    perso:{{leve:{ob(leve)},"
    for k,v in(('tangage',tangage),('roulis',roulis)):
        if v:s+=f"{k}:{ob(v)},"
    if mains:s+='mains:'+ob({c:[[t,I(K,t,1),*rel(o(t),I(P,t),I(K,t,2),I(K,t,3)),I(K,t,4)] for t in ts] for c,K in mains.items()})+','
    if saut:s+=f"saut:{ar(saut)},"
    if flip:s+=f"flip:{ar(flip)},"
    if centre:s+=("monde:1," if monde else "")+f"centre:{ar([[t,*rel(o(t),I(P,t),I(centre,t,1),I(centre,t,2))] for t in ts])},"
    s+=extra
    if vers:s+=f"vers:[{vers[0]},{vers[1]}],"
    if tete:s+=f"tete:{ar(tete)},"
    return s+(f"libre:{ar(libre)}," if libre else '')+(f"zoom:{zoom}," if zoom else '')+f"vue:{vue},corps:{ar(kc)},bras:{ar(bras)}}},\n    epaules:{{k:{ar(ep)}}}"
STD=dict(c=(-3,0),H=90,b=12,w=.5,inc=0,flip=(0,0),g=(0,-10,0),yg=0,tg=0,rg=0,d=(0,10,0),yd=0,td=0,rd=0,mg=(0,40,-30,8),md=(0,40,30,8),bras=(76,-30,76,-30,18),nez=0,ep=0,saut=0,rc=0)
def poses(n,L,P,v,ar_=0,cote=0,**k):
    """L : [(t, {changements})] ; chaque pose reprend la précédente, la première part de STD. c = bassin (avant, droite) ; H hauteur ; b buste ;
    flip (arrière, gauche) ; g, d = pied (avant, droite, cap relatif), y hauteur, t tangage, r roulis ; mg, md = main (force, avant, droite, hauteur) ; ep = épaules / bassin.
    P : cap du bassin ; v : vitesse [[t,cm par étape]] ; ar_=1 recule ; cote = angle entre le cap et la marche ; psi=[[t,direction]] sinon."""
    L=sorted([(round(t,3),x) for t,x in L],key=lambda x:x[0])
    A=[];q=dict(STD)   # rc=1 : pieds donnés par rapport au bassin (corps basculé)
    for t,x in L:q={**q,**x};A.append((t,{**q,**{c:(q[c][0]+q['c'][0],q[c][1]+q['c'][1],q[c][2]) for c in'gd'}} if q['rc'] else q))
    psi=k.pop('psi',None) or [[t,h+180*ar_+cote] for t,h in P]
    K=lambda f:[[t,*f(q)] for t,q in A]
    gl={}
    for c in'gd':
        z=[];
        for (t0,a),(t1,b_) in zip(A,A[1:]):
            if a['y'+c]==0 and b_['y'+c]==0 and a['saut']==0==b_['saut']:
                if z and z[-1][1]==t0:z[-1][1]=t1
                else:z.append([t0,t1])
        gl[c]=z
    pl=lambda c:[any(q[c]) if isinstance(q[c],tuple) else q[c] for _,q in A]
    vals={'mg':0,'md':0};m={}
    for c in'gd':
        if any(q['m'+c][0] for _,q in A):m[c]=K(lambda q:q['m'+c])
    tg={c:K(lambda q:(q['t'+c],)) for c in'gd' if any(q['t'+c] for _,q in A)};ro={c:K(lambda q:(q['r'+c],)) for c in'gd' if any(q['r'+c] for _,q in A)}
    ex='nez:%s,'%ar(K(lambda q:(q['nez'],))) if any(q['nez'] for _,q in A) else ''
    if any(q['ep'] for _,q in A):k['ep']=[[t,I(P,t)+q['ep']] for t,q in A]+[]
    if any(q['saut'] for _,q in A):k['saut']=K(lambda q:(q['saut'],))
    return anim(n,k.pop('O',None) or (psi,v),P,K(lambda q:q['g']),K(lambda q:q['d']),K(lambda q:(q['H'],q['b'],q['w'],q['inc'],0)),K(lambda q:q['bras']),gl,
      {c:K(lambda q:(q['y'+c],)) for c in'gd'},tangage=tg,roulis=ro,mains=m or None,flip=K(lambda q:q['flip']),centre=K(lambda q:q['c']),extra=ex,**k)
NIV={1:'Base',2:'Intermédiaire',3:'Intermédiaire',4:'Avancé',5:'Avancé'}
class Lot:
    def __init__(s,chemins,liste):
        s.F={f['id']:f for c in chemins for f in json.load(open(c))['fiches']};s.L={x['nom']:x for x in liste};s.out=[]
    def mouv(s,src,cotes,resume,avant,steps,an,conf,pre=[],nom=None,cat=None,erreurs=None,fp=1,videos=None,alerte=None):
        f=s.F[src];nm=nom or f['nom'];S=[]
        assert len(steps)==len(f['etapes']),(src,len(steps),len(f['etapes']))
        pied=lambda p:"{dir:%s,edge:%s,poids:%d,%sfait:%s}"%(q(p[0]),q(p[1]) if p[1] else 'null',p[2],'part:%s,'%q(p[4]) if len(p)>4 else '',q(p[3]))
        for t,d1,g,d,c,*dt in steps:S.append("    {t:%s, d1:%s,\n     g:%s,\n     d:%s,\n     corps:%s%s}"%(q(t),q(d1),pied(g),pied(d),q(c),', doute:'+q(dt[0]) if dt else ''))
        V=videos or [[nm+(', vidéo %d'%(i+1) if i else ', vidéo suivie par cette fiche'),u] for i,u in enumerate(f['videos'])]
        e=f['erreurs'] if erreurs is None else erreurs
        s.out.append("{\n  id:%s, nom:%s, niveau:%s, cat:%s, niveauF:%d,%s\n  resume:%s,\n  cotes:%s,\n  videos:%s,\n  avant:%s,\n%s  steps:[\n%s\n  ],\n  erreurs:%s,\n  confiance:%s,\n  sources:%s,\n  anim:{\n%s\n  }\n}"%(
          q(src),q(nm),q(NIV[f['niveau']]),q(cat or {'Footwork':'Pas et virages'}.get(f['categorie'],f['categorie'])),f['niveau'],(' prerequis:%s,'%q(pre) if pre else '')+(' alerte:%s,'%q(alerte) if alerte else ''),q(resume),q(cotes),q(V),q(avant),
          "  freestylepedia:%s,\n"%q([f['nom'],s.L[f['nom'].replace('Heel-Heel','Heel Heel')]['page']]) if fp else '',',\n'.join(S),q(e),q(conf+" Les angles et les distances du personnage sont estimés."),q(V[:2]),an))
    def ecrire(s,p,nom,auteur):
        t=open(p).read();A='/* %s : écrit par %s */\n'%(nom,auteur);B='/* fin %s */\n'%nom
        if A not in t:t=t.rstrip()+'\n'+A+B
        i=t.index(A);j=t.index(B);open(p,'w').write(t[:i]+A+'window.MOVES.push(\n'+',\n'.join(s.out)+'\n);\n'+t[j:])
        print(len(s.out),'mouvements')
