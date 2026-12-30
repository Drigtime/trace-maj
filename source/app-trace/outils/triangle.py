"""Triangle : écrit d'après les positions mesurées image par image dans la vidéo de référence
(nMyNphKbk4A, de 2:19,6 à 2:32,8 ; relevé : fiches-mouvements/triangle/releve-triangle.json). Unité du plan : 1 patin = U cm."""
import os,sys,json
ICI=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,ICI)
from pas import anim
U=29
R=[r for r in json.load(open(ICI+'/../../fiches-mouvements/triangle/releve-triangle.json'))['releve'] if r['t']<=152.81]
# temps de la vidéo -> temps de l'app (la pause de démonstration 141,8 à 146 est retirée)
TV=[(139.6,0),(141.7,1),(141.8,1.04),(146,1.1),(147.1,2),(148.9,3),(151,4),(152.8,5)]
def tv(v):
    for (a,b),(c,d) in zip(TV,TV[1:]):
        if v<=c+1e-6:return round(b+(v-a)/(c-a)*(d-b),3)
    return 5
def lisse(k):
    n=len(k);return [[k[i][0]]+[k[i][j] if i in(0,n-1) else (k[i-1][j]+2*k[i][j]+k[i+1][j])/4 for j in range(1,len(k[0]))] for i in range(n)]
pied=lambda c:lisse([[tv(r['t']),*r[c]['pos'],r[c]['pointe']] for r in R])
G=pied('gauche');D=pied('droit')
W=lambda K:{'W':[[t,x*U,-y*U,h] for t,x,y,h in K]}
an=lambda corps,bras,glace,leve,ep,**k:anim(5,[[0,0,0],[5,0,0]],P,W(G),W(D),corps,bras,glace,leve,ep=ep,vue=205,cycles=3,zoom=1.12,**k)
P=[k for i,k in enumerate(lisse([[tv(r['t']),r['bassin']] for r in R])) if i%3==0 or i==len(R)-1]
# posture relevée sur la vidéo : presque debout, buste droit, bras bas, pied levé au ras de la glace
A=an([[0,91,9,.12,0,0],[.5,93,9,.08,0,0],[1,96,8,.5,0,0],[1.5,97,7,.88,0,0],[2,97,7,.5,0,0],[2.4,97,7,.08,0,0],[2.8,96,8,.3,0,0],[3.15,97,8,.94,0,0],[3.5,97,8,.94,0,0],[3.9,96,8,.8,0,0],[4.4,93,9,.4,0,0],[5,91,9,.12,0,0]],
 [[0,72,-46,72,-46,20],[1,66,-52,66,-52,24],[2,66,-54,66,-54,24],[3,64,-54,80,-34,20],[3.8,64,-54,82,-32,20],[5,72,-46,72,-46,20]],
 {'g':[[0,3.14],[3.9,5]],'d':[[0,2.06],[2.84,5]]},{'g':4,'d':3},[[t,h+3] for t,h in P])
if __name__=='__main__':
    p=ICI+'/../www/moves.js';t=open(p).read()
    i=t.index("id:'triangle',");a=t.index("  anim:{\n",i)+len("  anim:{\n");b=t.index("\n  }\n}",a);t=t[:a]+A+t[b:]
    open(p,'w').write(t);print('triangle écrit')
