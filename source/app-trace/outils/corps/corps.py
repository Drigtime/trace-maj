#!/usr/bin/env python3
"""Fabrique www/corps.js : les corps femme et homme du personnage 3D et leurs vêtements.
Usage : python3 -I corps.py <dossier makehuman/data> <www/corps.js>
Source : maillage de base, cibles et poids de MakeHuman, sous licence CC0 1.0 (LICENCE-MAKEHUMAN.md, partie C).
Unités : centimètres. Repère : x vers la gauche du corps, y vers le haut, z vers l'avant."""
import sys,json,base64,os
import numpy as np
D=sys.argv[1].rstrip('/')+'/';SORTIE=sys.argv[2]
ECH={'F':.98,'M':.93}
# ---------- lecture
V0=[];G={};g=None
for l in open(D+'3dobjs/base.obj'):
    a=l.split()
    if not a:continue
    if a[0]=='v':V0.append([float(x) for x in a[1:4]])
    elif a[0]=='g':g=a[1]
    elif a[0]=='f':G.setdefault(g,[]).append([int(x.split('/')[0])-1 for x in a[1:]])
V0=np.array(V0);G={k:np.array(v) for k,v in G.items()}
def cible(V,n,w):
    I=[];X=[]
    for l in open(D+'targets/'+n+'.target'):
        if l[0]=='#' or not l.strip():continue
        a=l.split();I.append(int(a[0]));X.append([float(x) for x in a[1:4]])
    if I:V[np.array(I)]+=w*np.array(X)
def corps(s,mus,poi,haut,ideal,plus=()):
    V=V0.copy()
    for m,wm in(('average',1-mus),('max',mus)):
        for p,wp in(('average',1-poi),('min',poi)):
            w=wm*wp;k='%s-young-%smuscle-%sweight'%(s,m,p)
            cible(V,'macrodetails/universal-'+k,w);cible(V,'macrodetails/height/'+k+'-maxheight',w*haut);cible(V,'macrodetails/proportions/'+k+'-idealproportions',w*ideal)
            if s=='female':cible(V,'breast/'+k+'-mincup-maxfirmness',w*.55)
    for r,w in(('caucasian',.55),('asian',.25),('african',.2)):cible(V,'macrodetails/%s-%s-young'%(r,s),w)
    for n,w in plus:cible(V,n,w)
    return V*10
# visage détendu, léger sourire
DOUX=[('mouth/mouth-angles-up',.3),('eyebrows/eyebrows-angle-up',.5),('eyebrows/eyebrows-trans-up',.25),('eyebrows/eyebrows-trans-backward',.35),('armslegs/l-hand-fingers-distance-decr',.7),('armslegs/r-hand-fingers-distance-decr',.7)]
V={'F':corps('female',.35,.55,.25,.8,[('head/head-oval',.35),('chin/chin-triangle',.25)]+DOUX)*ECH['F'],'M':corps('male',.4,.45,.2,.8,[('head/head-oval',.25)]+DOUX)*ECH['M']}
# ---------- squelette réduit
OS=['bassin','dos1','dos2','thorax','cou','tete']+[b+c for c in'gd' for b in('clav','bra','brb','ava','avb','main','cua','cub','tia','tib','pied')]
ix={b:i for i,b in enumerate(OS)}
MAP={'root':'bassin','pelvis':'bassin','spine05':('bassin','dos1'),'spine04':'dos1','spine03':'dos2','spine02':'thorax','spine01':'thorax','breast':'thorax','neck01':'cou','neck02':'cou','neck03':('cou','tete'),'clavicle':'clav','shoulder01':'clav','upperarm01':'bra','upperarm02':'brb','lowerarm01':'ava','lowerarm02':'avb','wrist':'main','upperleg01':'cua','upperleg02':'cub','lowerleg01':'tia','lowerleg02':'tib','foot':'pied'}
R=json.load(open(D+'rigs/default.mhskel'));PO=json.load(open(D+'rigs/default_weights.mhw'))['weights']
W=np.zeros((len(V0),len(OS)))
for b,l in PO.items():
    n,_,c=b.partition('.');c={'L':'g','R':'d'}.get(c,'')
    m=MAP.get(n) or('main' if n.startswith(('finger','metacarpal')) else 'pied' if n.startswith('toe') else 'bassin' if n.startswith('special') and False else 'tete')
    m=(m,) if isinstance(m,str) else m
    for q in m:
        k=ix.get(q+c,ix.get(q))
        for i,x in l:W[i,k]+=x/len(m)
print('sommets sans poids',(W.sum(1)==0).sum());W[W.sum(1)==0,ix['bassin']]=1;W/=W.sum(1,keepdims=True)
def joints(v):
    J={k:v[i].mean(0) for k,i in R['joints'].items()};h=lambda b:J[R['bones'][b]['head']]
    o={'hanches':(h('upperleg01.L')+h('upperleg01.R'))/2,'dos1':h('spine04'),'dos2':h('spine03'),'thorax':h('spine02'),'cou':h('neck01'),'tete':h('head')}
    for c,s in(('g','L'),('d','R')):
        for n,b in(('clav','clavicle'),('ep','upperarm01'),('co','lowerarm01'),('po','wrist'),('ma','finger3-1'),('ix','finger2-1'),('au','finger5-1'),('ha','upperleg01'),('ge','lowerleg01'),('ch','foot'),('oeil','eye')):o[n+c]=h(b+'.'+s)
    return o
J={s:joints(V[s]) for s in V}
# ---------- doigts détendus : chaque phalange se plie un peu vers la paume
REPOS_=((1,(4,8,10)),(2,(8,12,10)),(3,(13,16,12)),(4,(17,20,14)),(5,(20,22,16)))
def detend(v,angles=REPOS_,opp=0):   # opp : le pouce passe devant la paume
    v=v.copy();j={k:v[i].mean(0) for k,i in R['joints'].items()};h=lambda b:j[R['bones'][b]['head']]
    for c in'LR':
        t=h('finger2-1.'+c)-h('finger5-1.'+c);t/=np.linalg.norm(t);d=h('finger3-1.'+c)-h('wrist.'+c);pa=np.cross(d,t)*(1 if c=='L' else -1);sg=1 if np.dot(np.cross(t,d),-pa)>0 else -1
        for n,ang in angles:
            L=[];M4=np.eye(4)
            for k,a in enumerate(ang,1):
                o=h('finger%d-%d.%s'%(n,k,c));a=np.radians(a)*(1 if c=='L' else -1)*PLI;x,y,z=t;C,S=np.cos(a),np.sin(a)
                r=np.array([[C+x*x*(1-C),x*y*(1-C)-z*S,x*z*(1-C)+y*S],[y*x*(1-C)+z*S,C+y*y*(1-C),y*z*(1-C)-x*S],[z*x*(1-C)-y*S,z*y*(1-C)+x*S,C+z*z*(1-C)]])
                if n==1 and k==1 and opp:
                    x,y,z=d/np.linalg.norm(d);a=np.radians(opp)*(1 if c=='L' else -1);C,S=np.cos(a),np.sin(a);r=np.array([[C+x*x*(1-C),x*y*(1-C)-z*S,x*z*(1-C)+y*S],[y*x*(1-C)+z*S,C+y*y*(1-C),y*z*(1-C)-x*S],[z*x*(1-C)-y*S,z*y*(1-C)+x*S,C+z*z*(1-C)]])@r
                m=np.eye(4);m[:3,:3]=r;m[:3,3]=o-r@o;M4=M4@m;L.append((k,M4.copy()))
            w=np.zeros((3,len(v)));
            for k in(1,2,3):
                for i,x in PO['finger%d-%d.%s'%(n,k,c)]:w[k-1,i]=x
            dep=sum(w[k-1][:,None]*((v@m[:3,:3].T+m[:3,3])-v) for k,m in L);v=v+dep
    return v
PLI=-1;OPP=45
# mains refermées, pour tenir un patin : 'pince' serre une lame, 'coupe' épouse la bottine
MAINS={'pince':(((1,(6,22,24)),(2,(62,80,38)),(3,(66,84,40)),(4,(70,86,42)),(5,(74,86,42))),4),'coupe':(((1,(8,14,16)),(2,(30,38,24)),(3,(34,42,26)),(4,(38,44,28)),(5,(42,46,30))),OPP*.6)}
VM={n:{s:detend(V[s],*a) for s in V} for n,a in MAINS.items()}
V={s:detend(V[s]) for s in V}
# ---------- outils de maillage
def aretes(Q):
    E={};
    for f,q in enumerate(Q):
        for i in range(4):
            a,b=q[i],q[(i+1)%4]
            if a!=b:E.setdefault((min(a,b),max(a,b)),[]).append(f)
    return E
def lissage(Q,n):
    """subdivision de Catmull-Clark : rend une fonction linéaire (positions et poids) et les nouvelles faces"""
    E=aretes(Q);cle=list(E);ie={k:i for i,k in enumerate(cle)};A=np.array(cle);nf=len(Q)
    bo=np.array([len(E[k])<2 for k in cle]);F2=np.array([(E[k]*2)[:2] for k in cle]);val=np.zeros(n)
    np.add.at(val,Q.ravel(),1);bv=np.zeros(n,bool);bv[A[bo].ravel()]=True
    def f(X):
        fp=X[Q].mean(1);em=X[A].mean(1);ep=np.where(bo[:,None],em,(em*2+fp[F2].sum(1))/4)
        s=np.zeros_like(X);np.add.at(s,Q.ravel(),np.repeat(fp,4,0));e=np.zeros_like(X);c=np.zeros(n)
        for k in(0,1):np.add.at(e,A[:,k],em);np.add.at(c,A[:,k],1)
        v=np.maximum(val,1)[:,None];p=(s/v+2*e/np.maximum(c,1)[:,None]+(v-3)*X)/v
        be=np.zeros_like(X);bc=np.zeros(n)
        for k in(0,1):np.add.at(be,A[bo][:,k],em[bo]);np.add.at(bc,A[bo][:,k],1)
        b=(X+be/np.maximum(bc,1)[:,None])/2;p=np.where(bv[:,None],b,p);p=np.where((val==0)[:,None],X,p)
        return np.concatenate([p,ep,fp])
    N=[]
    for fi,q in enumerate(Q):
        for i in range(4):
            a,b,z=q[i],q[(i+1)%4],q[i-1];N.append([a,n+ie[(min(a,b),max(a,b))],n+len(cle)+fi,n+ie[(min(a,z),max(a,z))]])
    return f,np.array(N)
def compacte(Q,*X):
    I=np.unique(Q);r=np.full(Q.max()+1,-1);r[I]=np.arange(len(I));return(r[Q],)+tuple({k:v[I] for k,v in x.items()} if isinstance(x,dict) else x[I] for x in X)
def normales(P,Q):
    n=np.cross(P[Q[:,2]]-P[Q[:,0]],P[Q[:,3]]-P[Q[:,1]]);o=np.zeros_like(P)
    for i in range(4):np.add.at(o,Q[:,i],n)
    return o/np.maximum(np.linalg.norm(o,axis=1,keepdims=True),1e-9)
def voisins(Q,n):
    A=np.array(list(aretes(Q)));c=np.zeros(n);np.add.at(c,A.ravel(),1)
    def lap(X):
        o=np.zeros_like(X)
        np.add.at(o,A[:,0],X[A[:,1]]);np.add.at(o,A[:,1],X[A[:,0]]);return o/np.maximum(c,1)[:,None]
    return lap
def bords(Q):
    """boucles de bord, orientées"""
    E=aretes(Q);S={}
    for q in Q:
        for i in range(4):
            a,b=q[i],q[(i+1)%4]
            if len(E[(min(a,b),max(a,b))])<2:S[a]=b
    L=[]
    while S:
        a,b=S.popitem();l=[a]
        while b!=a and b in S:l.append(b);b=S.pop(b)
        L.append(l)
    return L
def ourlet(P,W,Q,garde,ep=.7,haut=2.5):
    """replie le bord du tissu vers l'intérieur, pour lui donner une épaisseur"""
    P={s:p.copy() for s,p in P.items()};QQ=[Q]
    for l in bords(Q):
        l=np.array(l);n=len(l)
        if not garde(P['F'][l].mean(0)):continue
        base=len(W)
        for s in P:
            p=P[s];c=p[l].mean(0);N=normales(p,Q)[l];pl=np.linalg.svd(p[l]-c)[2][2]
            som=p[np.unique(Q[np.isin(Q,l).any(1)])].mean(0)-c;pl=pl*np.sign(pl@som)
            r1=p[l]-N*ep-pl*.0;r2=r1+pl*haut;P[s]=np.concatenate([p,r1,r2])
        W=np.concatenate([W,W[l],W[l]])
        for r,(u,v) in enumerate(((l,base+np.arange(n)),(base+np.arange(n),base+n+np.arange(n)))):
            QQ.append(np.stack([u,v,np.roll(v,-1),np.roll(u,-1)],1)[:,::-1]*1)
    return P,W,np.concatenate(QQ)
pas=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1))
def segment(p,a,b):
    d=b-a;L=np.linalg.norm(d);d=d/L;t=(p-a)@d;return t/L,p-a-t[:,None]*d,d
# ---------- étoffe de base : l'enveloppe « tights », subdivisée
QT=G['helper-tights'];f,QT2=lissage(QT,len(V0));PT={s:f(V[s]) for s in V};WT=f(W);QT2,PT,WT=compacte(QT2,PT,WT)
def jambe(s,p):
    """pour chaque point : côté, position le long de la jambe (0 hanche, 1 genou, 2 cheville), rayon et direction"""
    j=J[s];c=np.where(p[:,0]>0,0,1);t=np.zeros(len(p));r=np.zeros_like(p);ax=np.zeros_like(p)
    for k,cc in enumerate('gd'):
        m=c==k;h,ge,ch=j['ha'+cc],j['ge'+cc],j['ch'+cc];t1,r1,d1=segment(p[m],h,ge);t2,r2,d2=segment(p[m],ge,ch)
        u=pas(-.12,.12,(p[m][:,1]-ge[1])/45*-1)[:,None];t[m]=np.where(p[m][:,1]>ge[1],np.minimum(t1,1.05),1+np.maximum(t2,-.05));r[m]=r1*(1-u)+r2*u;ax[m]=d1*(1-u)+d2*u
    return c,t,r,ax
def bras(s,p):
    j=J[s];t=np.full(len(p),-9.);
    for k,cc in enumerate('gd'):
        m=(p[:,0]>0)==(k==0);e,c,w=j['ep'+cc],j['co'+cc],j['po'+cc];t1,_,_=segment(p[m],e,c);t2,_,_=segment(p[m],c,w);t[m]=np.where(t1<1,t1,1+np.maximum(t2,0))
    return t
iB=[ix[b+c] for c in'gd' for b in('bra','brb','ava','avb','main')];iJ=[ix[b+c] for c in'gd' for b in('cua','cub','tia','tib','pied')]
def selection(P,W,Q,ok):
    return Q[ok[Q].all(1)]
def coupe(P,W,Q,ok):
    Q=selection(P,W,Q,ok);r=compacte(Q,P,W);return r[1],r[2],r[0]
def plan(P,Q,s,c,ou):
    """met à plat les bords de tissu : ou(centre) rend le nom de l'os de référence"""
# ---------- 1) collant complet (artistique) : ajusté ; l'homme a un pantalon à peine évasé
def artistique():
    P={};c=None
    for s in PT:
        p=PT[s].copy();N=normales(p,QT2);_,t,r,ax=jambe(s,p);wj=WT[:,iJ].sum(1);wb=WT[:,iB].sum(1)
        p+=N*.25
        if s=='M':
            lap=voisins(QT2,len(p));q=p+N*(.5+.5*wj)[:,None]
            for _ in range(8):q=q*.5+lap(q)*.5
            q+=N*.55;R0=np.linalg.norm(r,axis=1);cible_=np.interp(t,[0,.6,1,1.5,1.85,2.1],[0,8.2,7.1,6.9,7.6,8.2]);k=np.maximum(cible_-R0-.8,0)*pas(.35,.8,t)*(wj>.5);q+=r/np.maximum(R0,1)[:,None]*k[:,None]
            hd=pas(J[s]['cou'][1]-9,J[s]['cou'][1]-2,p[:,1])[:,None];p=q*(1-hd)+(p+N*.75)*hd
        P[s]=p
    y=np.minimum(P['F'][:,1]-J['F']['chg'][1],99);_,tF,_,_=jambe('F',PT['F']);ok=~((tF>2.02)&(WT[:,iJ].sum(1)>.5))
    P2,W2,Q2=coupe(P,WT,QT2,ok)
    for s in P2: # l'ourlet du pantalon descend sur la bottine
        _,t,r,ax=jambe(s,P2[s]);k=pas(1.5,2.02,t)*(W2[:,iJ].sum(1)>.5);P2[s]=P2[s]+ax*(k*(6.5 if s=='M' else 2))[:,None]
    return ourlet(P2,W2,Q2,lambda c:True,.35,1.5)
# ---------- 2) pantalon large
def pantalon():
    lap=voisins(QT2,len(WT));P={}
    for s in PT:
        p=PT[s].copy();N=normales(p,QT2);c,t,r,ax=jambe(s,p);q=p+N*1.2
        for _ in range(10):q=q*.5+lap(q)*.5
        q+=N*.9;_,t,r,ax=jambe(s,q);R0=np.maximum(np.linalg.norm(r,axis=1),1);k=ECH[s]/.95
        an=np.arctan2(r[:,2],r[:,0]*np.where(c==0,1,-1))
        but=np.interp(t,[-.2,.15,.45,.8,1,1.3,1.7,2.05],[0,9,11,10.6,10.3,10.1,9.9,9.8])*(1.04 if s=='M' else .98)
        but=but*(1+.05*np.sin(an)*pas(.9,1.6,t))
        m=pas(.1,.55,t)*pas(.3,.8,WT[:,iJ].sum(1));nr=np.logaddexp(R0*1.6,but*1.6)/1.6
        # plis : tissu qui casse au genou et s'empile sur le patin
        pli=.55*np.sin(t*34+2.2*np.sin(an+.6))*pas(1.55,1.9,t)+.32*np.sin(t*26+an*1.5)*pas(.8,.95,t)*(1-pas(1.1,1.3,t))+.22*np.sin(t*11+an*2)*pas(.2,.5,t)
        q=q+r/R0[:,None]*((nr-R0+pli)*m)[:,None];P[s]=q
    hF=J['F']['hanches'][1];_,tF,_,_=jambe('F',PT['F']);pF=PT['F'];ok=(WT[:,iB].sum(1)<.05)&(pF[:,1]<hF+14)&~((tF>2.02)&(WT[:,iJ].sum(1)>.5))
    P,W2,Q=coupe(P,WT,QT2,ok)
    for s in P:
        _,t,r,ax=jambe(s,P[s]);k=pas(1.3,2.02,t)*(W2[:,iJ].sum(1)>.5);P[s]=P[s]+ax*(k*5.5)[:,None]
    W2=W2.copy()
    for c in'gd':W2[:,ix['tib'+c]]+=W2[:,ix['pied'+c]];W2[:,ix['pied'+c]]=0
    return ourlet(P,W2,Q,lambda c:c[1]<0,.6,4)
# ---------- 3) sweat à capuche
def sweat():
    lap=voisins(QT2,len(WT));P={}
    for s in PT:
        p=PT[s].copy();N=normales(p,QT2);tb=bras(s,p);wb=pas(.3,.9,WT[:,iB].sum(1));j=J[s];ho=j['hanches'][1];h=(p[:,1]-ho)/(j['epg'][1]-ho)
        q=p+N*2.2
        for _ in range(45):q=q*.5+lap(q)*.5
        N=normales(q,QT2);e=np.interp(h,[-.1,.02,.1,.2,.45,.8,1.05],[1.6,1.7,3.6,4.1,3.3,2.6,1.3]);eb=np.interp(tb,[0,.3,.9,1.1,1.6,1.8,1.88,2],[1.6,2.3,2.7,2.7,3.1,2.9,1.1,.9])
        an=np.arctan2(p[:,2],p[:,0]);pt=.35*np.sin(h*30+2*np.sin(an*2))*pas(.02,.12,h)*(1-pas(.3,.5,h));pb=.38*np.sin(tb*30+p[:,2]*.25)*pas(.75,.95,tb)*(1-pas(1.82,1.9,tb))
        q=q+N*((e+pt)*(1-wb)+(eb+pb)*wb)[:,None];P[s]=q
    j=J['F'];p=PT['F'];ho=j['hanches'][1];tb=bras('F',p);wa=WT[:,iB].sum(1);ok=(p[:,1]>ho-1)&~((p[:,1]>j['cou'][1]+.5)&(wa<.2))&(WT[:,iJ].sum(1)<.75)
    P,W2,Q=coupe(P,WT,QT2,ok);lap=voisins(Q,len(W2));iC=[ix[b+c] for c in'gd' for b in('cua','cub')];W2=W2.copy();W2[:,0]+=.6*W2[:,iC].sum(1);W2[:,iC]*=.4
    for s in P: # bas du sweat à l'horizontale
        q=P[s];l=max((l for l in bords(Q)),key=len);l=max((np.array(b) for b in bords(Q)),key=lambda b:np.ptp(q[b][:,0])*(q[b][:,1].mean()<J[s]['hanches'][1]+12));y0=J[s]['hanches'][1]+1.5
        prox=q[:,1]-y0;d=np.zeros(len(q));d[l]=y0-q[l][:,1];f=np.zeros(len(q),bool);f[l]=True
        for _ in range(60):e=lap(d[:,None])[:,0];d=np.where(f,d,e*.93)
        d*=(W2[:,iB].sum(1)<.3);q=q.copy();q[:,1]+=d;P[s]=q
    return ourlet(P,W2,Q,lambda c:c[1]<j['cou'][1]-6,.6,3)
# ---------- 4) peau : tête, cou, haut de la poitrine, avant-bras et mains
def peau():
    Q=G['body'];jF=J['F'];w=W[Q].mean(1);cy=V['F'][Q].mean(1);t=bras('F',cy);tm=(w[:,[ix['tete'],ix['cou']]].sum(1)>.02)|((t>1.55)&(w[:,iB].sum(1)>.5))|((cy[:,1]>jF['epg'][1]-14)&(w[:,iB].sum(1)<.6))
    global PEAU_Q;Q=PEAU_Q=Q[tm];r=compacte(Q,V,W);return r[1],r[2],r[0]
# ---------- 5) crâne : surface radiale lissée, pour les cheveux et le bonnet
def rayons(O,Dv,P,Q):
    T=np.concatenate([Q[:,[0,1,2]],Q[:,[0,2,3]]]);a=P[T[:,0]];e1=P[T[:,1]]-a;e2=P[T[:,2]]-a;out=np.full(len(Dv),np.nan)
    for i,d in enumerate(Dv):
        h=np.cross(d,e2);dt=(e1*h).sum(1);dt=np.where(abs(dt)<1e-9,1e-9,dt);s=O-a;u=(s*h).sum(1)/dt;q=np.cross(s,e1);v=(q@d)/dt;t=(e2*q).sum(1)/dt
        k=(u>=-1e-6)&(v>=-1e-6)&(u+v<=1+1e-6)&(t>3);
        if k.any():out[i]=t[k].min()
    return out
def crane(s):
    b=G['body'];w=W[b].mean(1);Q=b[w[:,ix['tete']]>.3];P=V[s];j=J[s];O=np.array([0,j['oeilg'][1]+2.2,j['tete'][2]+1.5])
    cy=P[Q].mean(1);or_=(abs(cy[:,0])>7.2*ECH[s])&(cy[:,1]<O[1]+3);Q=Q[~or_]
    la=np.linspace(-1.25,np.pi/2,34);lo=np.linspace(0,2*np.pi,48,endpoint=False);R_=np.zeros((34,48))
    for i,a in enumerate(la):R_[i]=rayons(O,np.stack([np.sin(lo)*np.cos(a),np.full(48,np.sin(a)),np.cos(lo)*np.cos(a)],1),P,Q)
    for _ in range(60): # trous des oreilles
        m=np.isnan(R_)
        if not m.any():break
        v=np.stack([np.roll(R_,1,1),np.roll(R_,-1,1),np.pad(R_,((1,0),(0,0)),mode='edge')[:-1],np.pad(R_,((0,1),(0,0)),mode='edge')[1:]]);R_[m]=np.nanmean(np.where(np.isnan(v).all(0),np.nan,v),0)[m]
    return O,la,lo,R_
def b64(a):return base64.b64encode(a.tobytes()).decode()
def emballe(P,W,Q):
    o=np.argsort(-W,1)[:,:4];w=np.take_along_axis(W,o,1);w/=w.sum(1,keepdims=True);w8=np.round(w*255).astype(int);w8[:,0]+=255-w8.sum(1)
    tri=np.concatenate([Q[:,[0,1,2]],Q[:,[0,2,3]]]);tri=tri[(tri[:,0]!=tri[:,1])&(tri[:,1]!=tri[:,2])&(tri[:,0]!=tri[:,2])]
    print(len(W),'sommets',len(tri),'triangles');assert len(W)<65536
    return{'i':b64(tri.astype('<u2')),'o':b64(o.astype('u1')),'w':b64(w8.astype('u1')),**{s:b64(np.round(P[s]*100).astype('<i2')) for s in P}}
X={'os':OS,'j':{s:{k:[round(float(x),2) for x in v] for k,v in J[s].items()} for s in J},'m':{}}
for n,fn in(('peau',peau),('art',artistique),('pantalon',pantalon),('sweat',sweat)):print(n);X['m'][n]=emballe(*fn())
# mains refermées : écarts des sommets de la peau qui bougent, en centièmes de cm
Ip=np.unique(PEAU_Q);X['mains']={}
for n in VM:
    e={s:np.round((VM[n][s]-V[s])[Ip]*100).astype(int) for s in V};k=np.nonzero(sum(np.abs(e[s]).sum(1) for s in e))[0]
    X['mains'][n]={'k':b64(k.astype('<u2')),**{s:b64(e[s][k].astype('<i2')) for s in e}};print('main',n,len(k),'sommets')
X['crane']={}
for s in V:
    O,la,lo,R_=crane(s);X['crane'][s]={'o':[round(float(x),2) for x in O],'la':[round(float(x),4) for x in la],'n':48,'r':[round(float(x),2) for x in R_.ravel()]}
    e=np.unique(G['helper-l-eye']);c=V[s][e];X['j'][s]['ro']=round(float(np.ptp(c[:,0])/2),2);X['j'][s]['co']=[round(float(x),2) for x in(c.max(0)+c.min(0))/2]
    print(s,'crane',O,np.nanmin(R_),np.nanmax(R_),'haut',V[s][np.unique(G['body'])].max(0),'oeil',X['j'][s]['co'],X['j'][s]['ro'])
open(SORTIE,'w').write('/* Corps du personnage 3D. Fichier fabriqué par outils/corps/corps.py, ne pas modifier à la main.\n   Maillage, morphologies et poids : MakeHuman, licence CC0 1.0. */\nwindow.CORPS='+json.dumps(X,separators=(',',':'))+';\n')
print(os.path.getsize(SORTIE)//1024,'Ko')
