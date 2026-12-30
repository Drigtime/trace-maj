"""Fabrique les trajectoires des figures artistiques (www/figures.js).
On décrit : la trace T du corps sur la glace (direction psi, vitesse), le cap de chaque pied d'appui,
le bassin et les pieds libres dans le repère du bassin (f vers l'avant, l vers la droite). Unités : cm, degrés, étapes."""
import math
rad=math.pi/180
def I(k,t,i=1):
    if t<=k[0][0]:return k[0][i]
    n=len(k)-1
    if t>=k[n][0]:return k[n][i]
    a=0
    while k[a+1][0]<t:a+=1
    s=lambda j:(k[j+1][i]-k[j][i])/(k[j+1][0]-k[j][0])
    def m(j):
        if j==0:return s(0)
        if j==n:return s(n-1)
        p,q=s(j-1),s(j);return 0 if p*q<=0 else 2*p*q/(p+q)
    h=k[a+1][0]-k[a][0];u=(t-k[a][0])/h
    return (2*u**3-3*u*u+1)*k[a][i]+(u**3-2*u*u+u)*h*m(a)+(3*u*u-2*u**3)*k[a+1][i]+(u**3-u*u)*h*m(a+1)
def cap(h):return math.sin(h*rad),-math.cos(h*rad)
def rel(B,P,f,l):
    a,b=cap(P);c,d=cap(P+90);return B[0]+a*f+c*l,B[1]+b*f+d*l
def pres(a,ref):return a+360*round((ref-a)/360)
g2=lambda v:('%.1f'%v).rstrip('0').rstrip('.') if abs(v)>=.05 else '0'
ar=lambda K:'['+','.join('['+','.join('%g'%round(x,3) for x in k[:1])+','+','.join(g2(x) for x in k[1:])+']' for k in K)+']'
def anim(n,psi,v,P,corps,pieds,bras,ep,glace,leve,vue,tangage={},roulis={},saut=None,pointe=None,extra='',ofs=(0,0)):
    """pieds[c] = {att:[[t,0..1]], cap:[[t,h]], av:[[t,décalage le long du pied]], lat:[[t,décalage vers la droite du corps]], libre:[[t,f,l,dh]], plante:(t0,t1,longueur pointe)}
    corps : [t, hauteur, buste, poids droit, inclinaison vers la gauche, bassin f, bassin l]"""
    N=400*n;T=[];x,y=ofs
    for i in range(N+1):
        t=i*n/N;T.append((x,y));a=cap(I(psi,t));s=I(v,t)*n/N;x+=a[0]*s;y+=a[1]*s
    out={}
    ts=[0]
    while ts[-1]<n-1e-6:
        t=ts[-1];d=.1
        r=max(abs(I(P,t+.1)-I(P,t)),*[abs(I(p['cap'],t+.1)-I(p['cap'],t)) for p in pieds.values() if 'cap' in p] or [0])
        if r>14:d=.05
        ts.append(min(n,round(t+d,3)))
    if n-ts[-2]<.03:ts.pop(-2)
    def base(t):
        q=T[min(N,int(round(t*N/n)))];p=I(P,t);H=I(corps,t,1)
        return q,rel(q,p,I(corps,t,5),I(corps,t,6)-math.tan(I(corps,t,4)*rad)*H*.8),p
    def foot(p,t):
        q,B,ca=base(t);a=I(p['att'],t) if 'att' in p else 0
        f,l,dh=(I(p['libre'],t,i) for i in(1,2,3)) if 'libre' in p else (0,0,0)
        X=rel(B,ca,f,l);h=ca+dh
        if a>0:
            hs=I(p['cap'],t);o=I(p['av'],t) if 'av' in p else 0;c=cap(hs);Y=rel((q[0]+c[0]*o,q[1]+c[1]*o),ca,0,I(p['lat'],t) if 'lat' in p else 0);h=pres(h,hs)
            X=(X[0]*(1-a)+Y[0]*a,X[1]*(1-a)+Y[1]*a);h=h*(1-a)+hs*a
        return X,h
    for c,p in pieds.items():
        K=[];prev=None
        for t in ts:
            X,h=foot(p,t)
            if 'plante' in p:
                t0,t1,L=p['plante'];Z,z=foot(p,t0);k=cap(z);toe=(Z[0]+k[0]*L,Z[1]+k[1]*L)
                b=0 if t<t0 else 1 if t<=t1 else max(0,1-(t-t1)/.35)
                b=b*b*(3-2*b);k=cap(h);X=(X[0]*(1-b)+(toe[0]-k[0]*L)*b,X[1]*(1-b)+(toe[1]-k[1]*L)*b)
            if prev is not None:h=pres(h,prev)
            prev=h;K.append([t,X[0],X[1],h])
        out[c]=K
    C=[[t,*base(t)[1]] for t in ts]
    kc=[[k[0],k[1],k[2],k[3],I(P,k[0]),k[4],0] for k in corps]
    have={k[0] for k in kc}
    for k in P:
        if k[0] not in have:kc.append([k[0],*[I(corps,k[0],i) for i in(1,2,3)],k[1],I(corps,k[0],4),0])
    kc.sort()
    ob=lambda d:'{'+','.join(f"{c}:{ar(k) if isinstance(k,list) else k}" for c,k in d.items())+'}'
    s=f"    glace:{ob(glace)},"+(f"pointe:{ob(pointe)}," if pointe else '')+extra+"\n"
    s+=f"    g:[{{k:{ar(out['g'])}}}],\n    d:[{{k:{ar(out['d'])}}}],\n"
    s+=f"    perso:{{leve:{ob(leve)},"+(f"tangage:{ob(tangage)}," if tangage else '')+(f"roulis:{ob(roulis)}," if roulis else '')+(f"saut:{ar(saut)}," if saut else '')
    s+=f"vue:{vue},centre:{ar(C)},corps:{ar(kc)},bras:{ar(bras)}}},\n    epaules:{{k:{ar(ep)}}}"
    return s
