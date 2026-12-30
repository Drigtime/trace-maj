"""Sweep et Crazy Legs, refaits après le contrôle sur vidéo. Remplace leurs étapes et leur animation dans www/moves.js."""
import os,sys,json,re
ICI=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,ICI)
from pas import anim,q
p=ICI+'/../www/moves.js';T=open(p).read()
def entree(id):
    i=T.index("id:'%s',"%id);return i,T.index('\n}',i)
def etapes(S):
    pied=lambda f:"{dir:%s,edge:%s,poids:%d,%sfait:%s}"%(q(f[0]),q(f[1]) if f[1] else 'null',f[2],'part:%s,'%q(f[4]) if len(f)>4 else '',q(f[3]))
    return 'steps:[\n'+',\n'.join("    {t:%s, d1:%s,\n     g:%s,\n     d:%s,\n     corps:%s}"%(q(t),q(d),pied(g),pied(r),q(c)) for t,d,g,r,c in S)+'\n  ],\n'
def ecrit(id,S,A,rempl=[]):
    global T
    i,j=entree(id);e=T[i:j]
    a=e.index('steps:[');b=e.index('  erreurs:');e=e[:a]+etapes(S)+e[b:]
    a=e.index('  anim:{');e=e[:a]+'  anim:{\n'+A+'\n  }'
    for x,y in rempl:e=re.sub(x,lambda _:y,e,count=1)
    T=T[:i]+e+T[j:]
_=None;AR='Vers l’arrière'
mir=lambda K:[[t,f,-l,-h] for t,f,l,h in K]
dec=lambda K,d:[[k[0]+d,*k[1:]] for k in K]
# SWEEP (P_f0_DF3Qbo, 0:25,1 à 0:29,6) : chaque pied part de derrière, se pose loin sur son côté, balaye et croise DEVANT
libre=[[0,-26,-8,-10],[.3,-22,10,6],[.6,-10,34,32],[.9,-2,48,46],[1.15,4,48,48],[1.5,22,34,26],[1.8,29,8,-6],[2,26,-10,-20]]
appui=[[0,26,10,20],[.5,14,4,8],[1,0,0,0],[1.5,-16,3,6],[2,-26,8,10]]
D=libre+mir(dec(appui,2))[1:];G=appui+mir(dec(libre,2))[1:]
ecrit('sweep',[
 ("Pose le pied [d] loin sur le côté","Tu recules sur le pied [g]. Lève le pied [d] de derrière et pose-le loin à [de], pointe vers l'extérieur.",(AR,_,3,"Porte le poids et recule."),("Se pose loin sur le côté",_,1,"À une longueur et demie de patin, pointe dehors."),"Presque debout, bras ouverts. Vérifie que la glace est libre derrière toi."),
 ("Balaye et croise devant","Balaye la glace avec le pied [d], en arc vers l'avant, et croise-le devant l'autre.",("Passe derrière",_,2,"S'allège."),("Balaye et croise devant",_,2,"Prend le poids à la fin."),"Les deux pieds finissent loin l'un de l'autre."),
 ("Pose le pied [g] loin sur le côté","Tu recules sur le pied [d]. Lève le pied [g] de derrière et pose-le loin à [ge], pointe vers l'extérieur.",("Se pose loin sur le côté",_,1,"À une longueur et demie de patin, pointe dehors."),(AR,_,3,"Porte le poids et recule."),"Presque debout, bras ouverts."),
 ("Balaye et croise devant","Balaye la glace avec le pied [g], en arc vers l'avant, et croise-le devant l'autre. Recommence.",("Balaye et croise devant",_,2,"Prend le poids à la fin."),("Passe derrière",_,2,"S'allège."),"Compte un peu moins de deux secondes par pied.")],
 anim(4,[[0,0,0],[4,0,200]],[[0,-8],[1,10],[2,8],[3,-10],[4,-8]],G,D,
  [[0,88,10,.3,0,0],[.5,90,9,.08,0,0],[1,88,10,.22,0,0],[1.5,87,11,.4,0,0],[2,88,10,.7,0,0],[2.5,90,9,.92,0,0],[3,88,10,.78,0,0],[3.5,87,11,.6,0,0],[4,88,10,.3,0,0]],
  [[0,78,-18,78,-18,14],[1,70,-14,88,-14,12],[2,78,-18,78,-18,14],[3,88,-14,70,-14,12],[4,78,-18,78,-18,14]],
  {'g':[[0,2.12],[2.85,4]],'d':[[0,.12],[.85,4]]},{'g':6,'d':6},ep=[[0,0],[4,0]],vue=205,cycles=2),
 [(r'resume:"[^"]*"','resume:"Tu recules en balayant : chaque pied se pose loin sur le côté, puis revient en arc se croiser devant."'),
  (r"cotes:\[[^\]]*\]","cotes:['Pied droit d’abord','Pied gauche d’abord']"),
  (r'erreurs:\[[^\]]*\]','erreurs:["Tu croises derrière : le pied qui balaye passe toujours devant.","Tu poses le pied trop près : sans écart, il n\'a rien à balayer."]'),
  (r'confiance:"[^"]*"','confiance:"Bonne pour l\'ordre et le trajet des pieds, relus deux fois sur les vidéos. Les angles et les distances exactes sont estimés, et les erreurs indiquées sont en partie déduites."')])
# CRAZY LEGS (2_lpG_YI3JY 0:34 à 0:43) : pied avant plus loin, pied arrière sur la pointe, bassin qui pivote d'environ 45°
i,j=entree('crazy-legs')
S=[("Pose le pied [d] en diagonale","Pose le pied [d] loin devant toi, pointe tournée vers la [ge], et monte sur la pointe du pied [g].",("Pousse, talon levé",_,3,"Sur l'avant de la lame.",'avant'),("Se pose devant, en diagonale",'int',1,"Mini-dérapage sur la carre intérieure."),"Le bassin pivote nettement vers la [ge], les bras partent à l'opposé."),
 ("Trace un demi-cercle du pied [d]","Mets le poids sur le pied [d] et laisse-le partir vers l'extérieur, puis vers l'arrière.",("Se lève",_,0,"Revient en l'air près de l'autre, genou plié."),("Demi-cercle vers l’arrière",_,3,"Porte tout le poids et passe derrière toi."),"Le bassin revient de face, genoux rentrés."),
 ("Pose le pied [g] en diagonale","Pose le pied [g] loin devant toi, pointe tournée vers la [de], et monte sur la pointe du pied [d].",("Se pose devant, en diagonale",'int',1,"Mini-dérapage sur la carre intérieure."),("Pousse, talon levé",_,3,"Sur l'avant de la lame.",'avant'),"Le bassin pivote nettement vers la [de]."),
 ("Trace un demi-cercle du pied [g]","Mets le poids sur le pied [g] et laisse-le partir vers l'extérieur, puis vers l'arrière. Recommence.",("Demi-cercle vers l’arrière",_,3,"Porte tout le poids et passe derrière toi."),("Se lève",_,0,"Revient en l'air près de l'autre, genou plié."),"Garde les bras à hauteur de hanches.")]
W=lambda K:{'W':K}
d=[[0,9,2,-8],[.4,7,-16,-30],[.75,4,-30,-48],[1,6,-32,-50],[1.35,18,-22,-24],[1.65,23,-3,-4],[2,14,17,6]]
g=[[0,-11,19,-8],[.5,-10,21,-14],[1,-10,23,-20],[1.35,-10,19,-6],[1.65,-9,12,4],[2,-9,2,8]]
mx=lambda K:[[t+2,-x,y,-h] for t,x,y,h in K]
D=d+mx(g)[1:];G=g+mx(d)[1:]
ecrit('crazy-legs',S,anim(4,[[0,0,0],[4,0,0]],[[0,0],[.5,-24],[1,-45],[1.4,-24],[2,0],[2.5,24],[3,45],[3.4,24],[4,0]],W(G),W(D),
  [[0,84,10,.06,0,0],[.5,84,11,.1,0,0],[1,84,11,.4,0,0],[1.35,84,10,.85,0,0],[2,84,10,.94,0,0],[2.5,84,11,.9,0,0],[3,84,11,.6,0,0],[3.35,84,10,.15,0,0],[4,84,10,.06,0,0]],
  [[0,60,-45,60,-45,25],[1,40,-35,95,-35,22],[2,60,-45,60,-45,25],[3,95,-35,40,-35,22],[4,60,-45,60,-45,25]],
  {'g':[[0,1.35],[2.75,4]],'d':[[.75,3.35]]},{'g':9,'d':9},ep=[[0,0],[1,-10],[2,0],[3,10],[4,0]],vue=205,cycles=2,
  tangage={'g':[[0,0],[.4,-12],[1,-32],[1.4,-28],[2,0],[4,0]],'d':[[0,0],[2,0],[2.4,-12],[3,-32],[3.4,-28],[4,0]]}),
 [(r'confiance:"[^"]*"','confiance:"Bonne pour l\'ordre et l\'écart des pieds, relus deux fois sur deux vidéos. Le rythme et les angles sont estimés, et les erreurs indiquées sont déduites. Un autre mouvement porte parfois le même nom."')])
open(p,'w').write(T);print('sweep et crazy-legs écrits')
