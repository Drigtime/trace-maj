"""Double Grapevine : trajectoires tirées des positions mesurées image par image (U4cfIdFkM48, version avant ralentie, lue à l'envers).
Relevé : fiches-mouvements/double-grapevine/releve-double-grapevine.json. 1 patin = U cm. Les deux côtés du mouvement sont le miroir
l'un de l'autre : on fait la moyenne des deux moitiés mesurées, puis on la rejoue en miroir. L'écart de côté est réduit (LAT), comme sur la vidéo Freestylepedia."""
import os,json
U=29;LAT=.45;RECUL=5
ICI=os.path.dirname(os.path.abspath(__file__))
R={round(r['t'],1):r for r in json.load(open(ICI+'/../../fiches-mouvements/double-grapevine/releve-double-grapevine.json'))['releve']}
def etat(t):   # interpolation linéaire entre deux images du relevé
    a=round(int(t*5+1e-6)/5,1);b=round(a+.2,1);k=(t-a)/.2;A=R[a];B=R.get(b,A)
    f=lambda g:g(A)*(1-k)+g(B)*k
    return [f(lambda r:r[c]['pos'][i]) if i<2 else f(lambda r:r[c]['pointe']) for c in('gauche','droit') for i in(0,1,2)]+[f(lambda r:r['bassin_estime'])]
N=10
A=[etat(110.6-2.0*i/N) for i in range(N+1)];B=[etat(108.6-2.2*i/N) for i in range(N+1)]
mir=lambda s:[-s[3],s[4],-s[5],-s[0],s[1],-s[2],-s[6]]
B=[mir(s) for s in B]
def coupe(s):   # milieu des pieds et demi-écart
    return [(s[0]+s[3])/2,(s[1]+s[4])/2,(s[3]-s[0])/2,(s[4]-s[1])/2,s[2],s[5],s[6]]
A=[coupe(s) for s in A];B=[coupe(s) for s in B]
for L in(A,B):   # départ à 0 ; la dérive avant / arrière de la caméra est retirée
    x0,y0=L[0][0],L[0][1];dy=L[-1][1]-y0
    for i,s in enumerate(L):s[0]-=x0;s[1]-=y0+dy*i/N
M=[[(a+b)/2 for a,b in zip(p,q)] for p,q in zip(A,B)]
# raccord : la fin d'un côté est le miroir du début
d,f=M[0],M[-1]
for j,sg in((2,1),(3,-1)):v=(d[j]+sg*f[j])/2;d[j]=v;f[j]=sg*v
v=(d[4]-f[5])/2;d[4]=v;f[5]=-v;v=(d[5]-f[4])/2;d[5]=v;f[4]=-v;d[6]=f[6]=0
M=[M[0]]+[[(M[i-1][j]+2*M[i][j]+M[i+1][j])/4 for j in range(7)] for i in range(1,N)]+[M[-1]]
T=[0,.34,.68,1,1.33,1.66,2,2.27,2.52,2.76,3]   # derrière, en file, devant : une étape chacun
D=M[-1][0]*LAT
G=[];Dr=[];P=[]
for k in(0,1):
    for i,s in enumerate(M):
        if k and not i:continue
        t=round(T[i]+3*k,2);x=s[0]*LAT;g=[x-s[2],s[1]-s[3],s[4]];r=[x+s[2],s[1]+s[3],s[5]];b=s[6]
        if k:g,r=[-r[0]+D,r[1],-r[2]],[-g[0]+D,g[1],-g[2]];b=-b
        z=RECUL*t/6;x0=D/2
        G.append([t,(g[0]-x0)*U,-g[1]*U+z,g[2]]);Dr.append([t,(r[0]-x0)*U,-r[1]*U+z,r[2]]);P.append([t,b])
r1=lambda K:[[k[0]]+[round(v,1) for v in k[1:]] for k in K]
G,Dr,P=r1(G),r1(Dr),r1(P)
if __name__=='__main__':
    import math
    for g,d,p in zip(G,Dr,P):print(g,d,p[1],round(math.dist(g[1:3],d[1:3])))
