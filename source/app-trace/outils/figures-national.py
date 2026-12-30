"""Écrit les figures du Patin d'acier et du Patin national (lots 6 et suivants) dans www/figures.js."""
import os,sys
ICI=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,ICI)
from art import anim as anim_,I
from fiche import Fiches
# mêmes hauteurs de bassin que dans figures-lots-2-5.py : 88 écrit = debout
def haut(h):return h if h<=80 else 80+(h-80)*2.4 if h<=88 else max(h,min(103.5,99.2+(h-88)*.62))
anim=lambda n,psi,v,P,corps,*a,**k:anim_(n,psi,v,P,[[c[0],round(haut(c[1]),1),*c[2:]] for c in corps],*a,**k)
PRE={'pas-de-valse':['trois-dehors-avant','croise-arriere'],'salchow':['trois-dehors-avant','saut-de-valse'],'boucle':['trois-dedans-avant','boucle-pique'],
 'mohawk-dehors-avant':['mohawk-dedans-avant','balance'],'arabesque-pied-main':['arabesque-avant'],
 'trois-arriere':['trois-dehors-avant','trois-dedans-avant','croise-arriere'],'pirouette-debout-changee':['pirouette-un-pied','pirouette-dehors-arriere'],'flip':['demi-flip','boucle'],
 'double-trois-avant':['trois-dehors-avant','trois-arriere'],'lutz':['flip','croise-arriere'],
 'dedans-giletti':['fente-avant','trois-dedans-avant'],'pirouette-allongee':['arabesque-avant','pirouette-assise'],'double-trois-arriere':['trois-arriere','double-trois-avant'],
 'arabesque-royale':['arabesque-pied-main'],'pirouette-assise-changee':['pirouette-assise','pirouette-debout-changee'],'axel':['saut-de-valse','boucle','pirouette-dehors-arriere'],
 'accolade-avant':['trois-dehors-avant','trois-arriere'],'double-salchow':['salchow','boucle','axel'],'pirouette-combinee':['pirouette-allongee','pirouette-assise-changee'],
 'accolade-arriere':['accolade-avant','trois-arriere'],'double-boucle-pique':['boucle-pique','double-salchow'],'pirouette-sautee':['pirouette-allongee','pirouette-dehors-arriere'],
 'pirouette-cambree':['pirouette-attitude'],'ina-bauer':['petit-aigle','croise-arriere'],
 'contre-rocking':['accolade-avant','accolade-arriere'],'double-boucle':['boucle','double-boucle-pique'],'thoren':['boucle','saut-de-valse'],'pirouette-attitude':['pirouette-un-pied','arabesque-avant'],
 'demi-flip-ecarte':['demi-flip','mohawk-dedans-avant'],'double-flip':['flip','double-boucle'],'rocker':['contre-rocking','trois-dehors-avant'],'walley':['boucle','contre-rocking'],
 'double-lutz':['lutz','double-flip'],'choctaw':['mohawk-dehors-avant','mohawk-dedans-avant'],'araignee':['dedans-giletti'],'grand-aigle':['petit-aigle','ina-bauer'],'y-avant':['arabesque-pied-main'],
 'pirouette-royale':['pirouette-attitude','arabesque-royale']}
F=Fiches([ICI+'/../../fiches-artistique/fiches-lot-%d.json'%k for k in(6,7,8,9,10,11,12,13)])
for f in F.F.values():f['lame']=f['lame'].replace('Patin National','Patin national')
def fig(src,*a,**k):F.fig(src,*a,pre=PRE[src],**k)
Z=lambda n,v=0:[[0,v],[n,v]]
AV='Vers l’avant';AR='Vers l’arrière';LE='libre'
OUV=[84,-6,84,-6,8];b=lambda t,B:[t]+B

# ================================================================ lot 6 : Patin d'acier, 1er et 2e degré
C=[[0,0],[1,-32],[2,-56],[3,-74],[4,-98],[5,-125]]
P=[[0,-6],[1,-34],[1.3,-62],[1.6,-140],[2,-222],[3,-248],[4,-290],[4.4,-352],[4.7,-430],[5,-476]]
fig('pas-de-valse',['Cercle à gauche','Cercle à droite'],"Tourner sur un cercle à trois temps : un trois dehors avant, un pas en arrière, et tu repars en avant.",
 "Sache faire le trois dehors avant et le croisé arrière.",
 [("Pousse sur le dehors [g]","Pars sur le pied [g], genou souple, sur une courbe vers la [ge].",(AV,"ext",3,"milieu","Porte tout le poids, carre extérieure (dehors)."),("Tendu derrière",None,0,None,"Au-dessus de la glace."),"Buste tourné vers le centre du cercle, bras [d] devant, bras [g] derrière."),
  ("Passe le trois","Tends le genou [g] et fais demi-tour vers l'intérieur du cercle.",("Demi-tour, puis recule","change",3,"avant","Carre dehors, puis dedans arrière."),("Vient tout près",None,0,None,"Contre l'autre pied."),"La tête tourne d'abord, les hanches restent gainées sous toi."),
  ("Bloque et grandis-toi","Recule un instant sur le pied [g], sans continuer à tourner.",(AR,"int",3,"milieu","Carre intérieure (dedans), genou souple."),("S’étend derrière",None,0,None,"Au-dessus de la glace."),"Buste droit, épaules bloquées, bras sur les côtés."),
  ("Change de pied","Pose le pied [d] en arrière, sur le même cercle.",("Quitte la glace",None,0,None,"S'étend après la poussée."),(AR,"ext",3,"milieu","Porte tout le poids, carre extérieure (dehors)."),"Regarde par-dessus l'épaule, vers le cercle. Les bras passent près du corps.","Le côté exact des bras n'est pas précisé par les sources."),
  ("Repars en avant","Ouvre le corps vers l'avant et pose le pied [g] : un autre pas peut commencer.",("Se pose vers l’avant","ext",3,"milieu","Reprend le poids, carre extérieure (dehors)."),("Pousse, puis se tend","ext",1,"milieu","Quitte la glace derrière."),"Bras ouverts sur les côtés.")],
 anim(5,C,[[0,72],[5,66]],P,[[0,79,14,0,6,-3,0],[1,77,14,0,6,-3,0],[1.4,86,9,0,3,0,0],[1.7,88,8,0,0,0,0],[2.1,82,11,0,-4,-2,0],[2.8,83,11,0,-5,-2,0],[3.15,79,13,.7,-5,-3,0],[3.5,80,13,1,-6,-3,0],[4.2,81,12,1,-4,-2,0],[4.65,79,13,.5,2,-2,0],[5,79,14,0,5,-3,0]],
  {'g':{'att':[[0,1],[3.1,1],[3.35,0],[4.4,0],[4.62,1]],'cap':[[0,0],[1,-34],[1.3,-52],[1.6,-140],[1.9,-222],[2,-234],[3,-254],[3.35,-260],[4.4,-468],[5,-487]],'av':[[0,0],[1.1,0],[1.4,-7],[1.8,-7],[2.05,0],[3.3,0],[4.3,24],[4.65,22],[5,2]],'lat':[[0,0],[2.8,0],[3.2,-9],[4.5,-12],[5,-1]],LE:[[3,-4,-11,0],[3.35,16,-16,-4],[3.6,34,-15,-4],[3.85,26,-20,-10],[4,10,-27,-24],[4.3,-12,-30,-44],[4.6,-2,-16,-30],[5,0,-10,0]]},
   'd':{'att':[[0,0],[2.95,0],[3.15,1],[4.72,1],[4.92,0]],'cap':[[0,-252],[3,-253],[4,-280],[4.5,-293],[4.8,-302],[5,-310]],'lat':[[0,11],[3.1,10],[3.4,0],[4.4,0],[4.7,7],[5,8]],'av':[[0,0],[4.3,0],[4.8,16],[5,20]],LE:[[0,-60,10,24],[.9,-58,11,22],[1.3,-16,14,8],[1.9,-10,14,4],[2.3,-42,11,14],[2.7,-38,11,10],[3,-8,13,2],[4.7,-24,14,40],[4.9,-40,13,34],[5,-50,12,28]]}},
  [[0,105,-10,30,-8,10],[1,96,-10,40,-8,10],[1.6,66,-12,60,-12,20],[2.1,82,-4,82,-4,8],[3,82,-4,82,-4,8],[3.6,55,-16,60,-14,20],[4.2,50,-12,88,-8,12],[5,96,-8,50,-8,10]],
  [[0,-24],[1,-58],[1.3,-92],[1.6,-158],[2,-222],[3,-246],[4,-304],[4.4,-368],[4.7,-436],[5,-482]],{'g':[[0,3.2],[4.6,5]],'d':[[3.1,4.8]]},{'g':[[3.2,1],[3.7,12],[4,10],[4.5,4]],'d':[[0,14],[.9,13],[1.3,8],[1.9,7],[2.4,11],[3,2],[4.8,1],[5,10]]},50,
  tangage={'d':[[0,-14],[.9,-12],[1.5,-2],[2.4,-10],[3,0],[4.7,0],[5,-10]]}))

C=[[0,-2],[1,-14],[2,-26],[2.5,-42],[3,-78],[3.35,-92],[4.2,-96],[5,-104],[6,-132]]
P=[[0,-4],[1,-22],[1.3,-55],[1.55,-125],[2,-198],[2.5,-216],[3,-256],[3.35,-325],[3.8,-472],[4.2,-606],[4.5,-630],[5,-636],[6,-662]]
fig('salchow',['Tourne à gauche','Tourne à droite'],"Reculer sur une carre dedans, passer l'autre jambe devant en grand arc et faire un tour en l'air.",
 "Sache faire le trois dehors avant et le saut de valse, réception tenue.",
 [("Entre sur une longue courbe","Glisse sur le pied [g], genou souple, presque tout droit.",(AV,"ext",3,"milieu","Porte tout le poids, carre extérieure (dehors)."),("Tendu derrière",None,0,None,"Au-dessus de la glace."),"Buste droit, un bras devant, un bras derrière."),
  ("Passe le trois et bloque","Fais demi-tour sur le pied [g], puis recule sans laisser le corps continuer à tourner.",("Demi-tour, puis recule","change",3,"avant","Carre dehors, puis dedans arrière."),("Reste derrière",None,0,None,"Tendu."),"Épaules bloquées, bras [g] devant, bras [d] derrière."),
  ("Plie et ramène la jambe","Plie bien le genou [g]. La jambe [d] fait un grand arc par le côté, talon en premier.",(AR,"int",3,"milieu","Genou très plié, carre intérieure (dedans)."),("Grand arc par le côté",None,0,None,"Le talon mène, pas la pointe."),"Buste droit au-dessus du pied [g], les bras se rapprochent."),
  ("Monte sur la pointe et saute","Déroule le pied [g] jusqu'à la pointe et monte. L'autre pied ne pique pas.",("Déroule, puis décolle","int",3,"avant","Pousse jusqu'au bout de la lame."),("Monte devant",None,0,None,"Le genou monte, puis la jambe passe sous toi."),"Bras serrés devant la poitrine.","La position des bras en vol est déduite."),
  ("Reçois sur le pied [d]","Pose la pointe, puis la lame, et plie le genou.",("S’ouvre derrière",None,0,None,"Passe derrière toi."),(AR,"ext",3,"milieu","Pointe d'abord, puis la lame. Genou très plié."),"Bloque le buste et ouvre les bras."),
  ("Tiens la sortie","Reste sur la longue courbe arrière.",("Tendu derrière",None,0,None,"Loin derrière."),(AR,"ext",3,"milieu","Carre extérieure (dehors), genou souple."),"Buste droit, bras ouverts sur les côtés.")],
 anim(6,C,[[0,82],[1,72],[2,64],[3,52],[3.35,46],[4.2,46],[5,54],[6,54]],P,[[0,80,13,0,5,-3,0],[.9,80,12,0,5,-2,0],[1.3,86,9,0,2,0,0],[1.6,92,7,0,0,0,0],[2,80,13,0,-3,-2,0],[2.6,72,16,0,-6,-4,0],[3,74,14,0,-5,-3,0],[3.35,102,4,.1,0,0,0],[3.8,101,3,.6,0,0,0],[4.15,94,5,1,0,0,0],[4.5,73,17,1,-6,-4,0],[5,78,14,1,-8,-3,0],[6,80,13,1,-8,-3,0]],
  {'g':{'att':[[0,1],[3.35,1],[3.6,0]],'cap':[[0,-2],[1,-16],[1.25,-32],[1.55,-130],[1.85,-198],[2,-206],[2.5,-222],[3,-258],[3.2,-286],[3.35,-315],[3.6,-380]],'av':[[0,0],[1,0],[1.35,-7],[1.75,-7],[2,0]],LE:[[3.3,-6,-9,0],[3.6,-14,-16,-10],[3.9,8,-20,-6],[4.15,14,-18,-4],[4.4,-4,-17,-10],[4.75,-44,-11,-20],[5.1,-74,-10,-24],[6,-77,-11,-24]]},
   'd':{'att':[[0,0],[3.95,0],[4.18,1]],'cap':[[0,-636],[4.2,-636],[5,-644],[6,-672]],LE:[[0,-60,10,24],[1,-58,12,22],[1.4,-34,15,16],[2,-60,12,18],[2.35,-66,14,20],[2.6,-52,38,34],[2.8,-22,56,42],[3,14,50,34],[3.2,40,30,14],[3.4,42,15,2],[3.75,16,12,2],[4.18,0,8,0]]}},
  [[0,40,-8,100,-8,10],[1,60,-10,80,-8,10],[1.6,50,-8,84,-8,12],[2,32,-8,100,-8,10],[2.5,38,-10,96,-10,10],[3,50,-22,56,-22,18],[3.35,24,-6,24,-6,45],[3.75,18,-14,18,-14,95],[4.1,32,-12,32,-12,60],[4.5,82,-3,82,-3,10],[6,86,-2,86,-2,6]],
  [[0,-14],[1,-40],[1.3,-70],[1.6,-120],[2,-184],[2.5,-202],[3,-250],[3.35,-330],[3.8,-474],[4.2,-600],[4.5,-622],[5,-628],[6,-652]],
  {'g':[[0,3.35]],'d':[[4.18,6]]},{'g':[[0,0],[3.35,2],[3.7,8],[4.1,14],[4.6,14],[5.1,18],[6,18]],'d':[[0,14],[1,13],[1.5,10],[2,12],[2.6,14],[3,18],[3.25,36],[3.45,36],[3.8,12],[4.15,2]]},60,
  saut=[[0,0],[3.35,0],[3.77,27],[4.18,0],[6,0]],tangage={'g':[[0,0],[3.05,0],[3.33,-26],[3.6,-30],[4.4,-16],[6,-16]],'d':[[0,-14],[1.5,-6],[2.3,-12],[2.7,8],[3.3,6],[3.8,-18],[4.15,-20],[4.35,0],[6,0]]}))

C=[[0,0],[1,-30],[2,-52],[2.6,-82],[3,-128],[3.3,-150],[4.2,-152],[5,-158],[6,-184]]
P=[[0,-6],[1,-36],[1.25,-66],[1.5,-135],[2,-222],[2.6,-252],[3,-302],[3.3,-354],[3.75,-516],[4.2,-662],[4.5,-684],[5,-690],[6,-714]]
fig('boucle',['Tourne à gauche','Tourne à droite'],"Sauter d'une carre dehors arrière, faire un tour jambes croisées et se recevoir sur le même pied.",
 "Sache faire le trois dedans avant et la boucle piqué, réception tenue.",
 [("Entre en dedans avant","Glisse sur le pied [d], genou souple, sur une courbe vers la [ge].",("Derrière",None,0,None,"Au-dessus de la glace."),(AV,"int",3,"milieu","Porte tout le poids, carre intérieure (dedans)."),"Buste droit, un bras devant, un bras derrière."),
  ("Passe le trois et croise","Fais demi-tour sur le pied [d], puis laisse l'autre pied venir devant.",("Vient devant",None,0,None,"Légèrement croisé devant l'autre."),("Demi-tour, puis recule","change",3,"avant","Carre dedans, puis dehors arrière."),"Garde le côté [g] devant, bras [d] en arrière."),
  ("Attends le crochet","Plie bien le genou [d] et laisse la trace se refermer vers la [ge].",("Reste croisé devant",None,0,None,"Ne bouge pas."),(AR,"ext",3,"milieu","Genou très plié, carre extérieure (dehors)."),"Buste gainé : les hanches guident la courbe."),
  ("Saute sans décroiser","Déroule le pied [d] jusqu'à la pointe et monte.",("Monte devant",None,0,None,"Genou levé, toujours croisé."),("Déroule, puis décolle","ext",3,"avant","Pousse jusqu'au bout de la lame."),"Buste droit au-dessus du côté [d]. Les bras se serrent devant."),
  ("Reçois sur le même pied","Pose la pointe [de], puis la lame, et plie le genou.",("Encore devant",None,0,None,"Ne s'ouvre pas tout de suite."),(AR,"ext",3,"milieu","Pointe d'abord, puis la lame. Genou très plié."),"Bloque le buste, bras encore devant."),
  ("Ouvre la sortie","Passe la jambe [ge] derrière et tiens la courbe.",("Se tend derrière",None,0,None,"S'allonge au-dessus de la trace."),(AR,"ext",3,"milieu","Longue courbe, genou souple."),"Buste droit, bras ouverts sur les côtés.")],
 anim(6,C,[[0,76],[1,68],[2,58],[3,42],[3.3,32],[4.2,32],[5,46],[6,50]],P,[[0,80,13,1,7,-3,0],[1,79,13,1,7,-2,0],[1.25,84,10,1,4,0,0],[1.5,91,7,1,0,0,0],[2,81,12,1,-6,-2,0],[2.7,71,17,1,-9,-4,0],[3,72,16,1,-7,-4,0],[3.3,102,4,.9,0,0,0],[3.75,102,3,.9,0,0,0],[4.15,94,5,1,0,0,0],[4.5,73,17,1,-6,-4,0],[5,76,15,1,-7,-4,0],[6,80,13,1,-8,-3,0]],
  {'d':{'att':[[0,1],[3.3,1],[3.5,0],[4,0],[4.2,1]],'cap':[[0,0],[1,-32],[1.25,-58],[1.5,-140],[1.8,-214],[2,-229],[2.6,-260],[3,-310],[3.3,-348],[4,-690],[4.2,-692],[5,-698],[6,-724]],'av':[[0,0],[.95,0],[1.25,-7],[1.6,-7],[1.85,0]],LE:[[0,0,8,0],[3.3,0,4,0],[3.75,-2,5,0],[4.2,0,4,0]]},
   'g':{LE:[[0,-56,-9,-24],[.9,-50,-11,-22],[1.25,-18,-15,-12],[1.6,8,-16,0],[2,30,-4,10],[2.6,34,0,12],[3,32,1,12],[3.3,30,2,12],[3.75,28,8,14],[3.95,29,8,14],[4.2,26,6,14],[4.6,30,1,12],[5,28,-3,10],[5.25,6,-18,-6],[5.5,-32,-16,-18],[5.8,-68,-11,-24],[6,-75,-10,-24]]}},
  [[0,40,-8,100,-8,10],[.9,46,-8,92,-8,10],[1.5,44,-8,84,-8,12],[2,30,-8,100,-8,10],[3,30,-10,96,-12,10],[3.3,26,-6,30,-8,45],[3.75,18,-14,18,-14,98],[4.15,24,-12,24,-12,75],[4.7,46,-8,46,-8,30],[5.3,80,-4,80,-4,10],[6,86,-2,86,-2,6]],
  [[0,-16],[1,-50],[1.5,-124],[2,-206],[2.6,-232],[3,-280],[3.3,-346],[3.75,-516],[4.2,-656],[4.5,-676],[5,-682],[6,-704]],
  {'d':[[0,3.3],[4.18,6]],'g':[]},{'d':[[0,0],[3.3,2],[3.7,4],[4.15,2]],'g':[[0,14],[.9,13],[1.4,8],[2,12],[3,14],[3.3,28],[3.75,16],[4.2,14],[4.7,16],[5.2,14],[6,18]]},60,
  saut=[[0,0],[3.3,0],[3.74,27],[4.18,0],[6,0]],tangage={'d':[[0,0],[3,0],[3.28,-26],[3.75,-30],[4.12,-20],[4.35,0],[6,0]],'g':[[0,-14],[1.4,-4],[2,-10],[3.3,-8],[3.75,-24],[4.2,-18],[5,-10],[6,-16]]}))

C=[[0,4],[1,18],[2,36],[3,58],[4,84]]
P=[[0,14],[.6,16],[1,8],[1.6,-24],[2,-44],[2.4,-82],[2.75,-122],[3,-136],[4,-106]]
fig('mohawk-dehors-avant',['Départ pied droit','Départ pied gauche'],"Passer d'avant en arrière en changeant de pied, les deux fois sur la carre dehors.",
 "Sache faire le mohawk dedans avant et le balancé. Il demande une bonne ouverture des hanches.",
 [("Pars sur le dehors [d]","Glisse sur le pied [d], sur une courbe douce vers la [de].",("Derrière",None,0,None,"Au-dessus de la glace."),(AV,"ext",3,"milieu","Porte tout le poids, carre extérieure (dehors)."),"Épaule [de] en avant, bras [d] devant, bras [g] derrière."),
  ("Cache le pied [g] derrière","Ouvre la hanche et amène la pointe [ge] juste derrière le talon [d].",("Ouvert derrière le talon",None,0,None,"Un peu plus ouvert qu'un angle droit."),(AV,"ext",3,"milieu","Garde la courbe."),"Le buste s'ouvre vers la [ge], dos au centre du cercle."),
  ("Tourne et change de pied","Pose le pied [g] en arrière, dans la direction où tu glisses déjà.",("Se pose et recule","ext",3,"milieu","Prend le poids, carre extérieure (dehors)."),("S’écarte","ext",1,"milieu","Pivote un peu, puis quitte la glace."),"Le buste tourne vers la [ge], puis se bloque avec les bras."),
  ("Tiens la sortie","Recule sur le pied [g], jambes proches.",(AR,"ext",3,"milieu","Carre extérieure (dehors), genou souple."),("Devant",None,0,None,"Près de l'autre jambe."),"Buste droit, regard hors du cercle, bras ouverts.")],
 anim(4,C,[[0,66],[4,58]],P,[[0,79,14,1,-6,-3,0],[1,79,13,1,-6,-3,0],[2,80,12,1,-5,-1,0],[2.4,80,12,.7,-1,-1,0],[2.7,79,13,.1,4,-2,0],[3,79,13,0,6,-3,0],[4,81,12,0,6,-2,0]],
  {'d':{'att':[[0,1],[2.6,1],[2.9,0]],'cap':[[0,4],[1,18],[2,34],[2.3,28],[2.6,8],[2.9,-40]],'lat':[[0,0],[2.2,0],[2.6,6]],'av':[[0,0],[2.1,0],[2.6,20],[2.9,24]],LE:[[2.6,18,18,40],[2.9,40,20,18],[3.3,40,13,10],[4,38,11,8]]},
   'g':{'att':[[0,0],[2.15,0],[2.4,1]],'cap':[[0,-136],[2.3,-136],[3,-122],[4,-96]],'av':[[0,27],[2.35,27],[2.7,18],[3.1,0]],'lat':[[0,-4],[2.4,-4],[2.8,0]],LE:[[0,-58,-9,-22],[.6,-56,-10,-22],[1.1,-38,-16,-34],[1.7,-20,-16,-46],[2,-19,-14,-46],[2.35,-10,-20,-50]]}},
  [[0,100,-8,28,-8,10],[1,100,-8,34,-8,10],[2,86,-8,62,-8,10],[2.6,66,-10,70,-10,14],[3,80,-5,80,-5,8],[4,86,-4,86,-4,6]],
  [[0,-10],[.6,-8],[1,-14],[1.6,-46],[2,-70],[2.4,-104],[2.75,-134],[3,-142],[4,-116]],{'d':[[0,2.7]],'g':[[2.35,4]]},{'d':[[2.7,1],[3.1,8],[3.5,11],[4,11]],'g':[[0,14],[.7,13],[1.4,8],[2,5],[2.3,2]]},150,
  tangage={'g':[[0,-14],[1.4,-4],[2.2,0],[4,0]],'d':[[0,0],[2.7,0],[3.4,-10],[4,-10]]}))

fig('arabesque-pied-main',['Appui pied gauche','Appui pied droit'],"Glisser sur un pied en tenant l'autre patin au-dessus de la tête : la jambe et le bras dessinent une fenêtre.",
 "Sache tenir l'arabesque avant. Échauffe le dos, les épaules et les hanches, et essaie d'abord à la balustrade.",
 [("Prends de la vitesse","Glisse tout droit sur le pied [g], jambe [d] derrière.",(AV,"plat",3,"milieu","Porte tout le poids, genou souple."),("Derrière",None,0,None,"Bas, au-dessus de la glace."),"Buste droit, bras ouverts sur les côtés.","Le règlement ne précise pas la carre."),
  ("Attrape la jambe","Plie le genou [d] derrière toi et prends le patin par le talon avec la main [de], pouce vers le haut.",(AV,"plat",3,"milieu","Reste stable."),("Monte, genou plié",None,0,None,"Le patin vient à la main."),"Le buste commence à basculer. Le règlement accepte aussi une prise au genou."),
  ("Monte et ouvre la fenêtre","Tends la jambe d'appui et monte le patin [d] au-dessus de la tête.",(AV,"plat",3,"milieu","Jambe tendue."),("Monte au-dessus de la tête",None,0,None,"Pousse dans la main pour ouvrir."),"Dos creusé, tête relevée, bras [g] tendu devant."),
  ("Tiens la position","Laisse glisser sans bouger.",(AV,"plat",3,"milieu","Jambe tendue."),("Tenu au-dessus de la tête",None,0,None,"La jambe et le bras dessinent la fenêtre."),"Buste penché, dos creusé, regard devant."),
  ("Relâche doucement","Redescends la jambe avec la main, puis lâche et repose le pied.",(AV,"plat",2,"milieu","Genou souple."),("Redescend, puis se pose","plat",2,"milieu","Revient à côté."),"Le buste se redresse, les bras s'ouvrent.","La descente n'est décrite par aucune source : elle est déduite.")],
 anim(5,Z(5),[[0,74],[5,62]],Z(5),[[0,84,11,0,0,-2,0],[.9,85,12,0,0,-2,0],[1.5,92,22,0,0,0,0],[2,98,28,0,0,2,0],[2.6,103,42,0,0,4,0],[3,103,38,0,0,4,0],[4,103,38,0,0,4,0],[4.4,98,28,0,0,2,0],[4.7,88,14,.1,0,0,2],[5,85,9,.5,0,0,8]],
  {'g':{'att':Z(5,1),'cap':Z(5)},'d':{LE:[[0,-62,9,18],[.8,-60,9,16],[1.2,-54,10,10],[1.6,-46,11,4],[2,-42,12,0],[2.5,-42,12,0],[3,-27,10,0],[4,-27,10,0],[4.35,-44,12,0],[4.6,-42,11,6],[4.8,-14,14,6],[5,0,16,0]]}},
  [b(0,OUV),[1.2,84,-6,110,-20,8],[2,50,-2,120,-20,8],[2.7,10,6,120,-20,6],[4,10,6,120,-20,6],[4.5,60,-4,110,-20,8],b(5,OUV)],[[0,0],[1.6,14],[2.2,14],[3,8],[4,8],[5,0]],{'g':[[0,5]],'d':[[4.9,5]]},
  {'g':0,'d':[[0,13],[.8,16],[1.2,52],[1.6,96],[2,112],[2.5,142],[3,181],[4,181],[4.35,118],[4.6,60],[4.8,14],[4.9,2]]},95,
  tangage={'d':[[0,-14],[.8,-20],[1.2,-75],[1.6,-125],[2,-140],[3,-170],[4,-170],[4.35,-135],[4.6,-70],[4.8,-14],[4.9,0],[5,0]]}).replace('perso:{',"perso:{zoom:1.12,prise:{c:'d',k:[[0,0,0],[.7,0,0],[1.2,.5,1],[1.6,1,1],[4.3,1,1],[4.6,0,1],[4.8,0,0],[5,0,0]]},"))

# ================================================================ lot 7 : 3e et 4e degré
C=[[0,180],[1,153],[2,128],[3,106],[4,82]]
P=[[0,4],[1,-24],[2,-62],[2.25,-86],[2.5,-150],[2.8,-228],[3,-244],[4,-270]]
fig('trois-arriere',['Sur le pied droit','Sur le pied gauche'],"Passer d'arrière en avant sur le même pied. L'app montre le départ en dehors arrière.",
 "Sache faire les trois dehors et dedans avant, et tenir une carre dehors arrière. Au test, il se fait en dehors et en dedans.",
 [("Installe la courbe","Recule sur le pied [d], genou souple, carre extérieure (dehors).",("Près de l’autre jambe",None,0,None,"Tranquille."),(AR,"ext",3,"milieu","Porte tout le poids."),"Buste droit, bras ouverts sur les côtés.","Pour le trois dedans, tu recules en dedans sur le pied [g], même cercle et même rotation, et tu sors en dehors."),
  ("Tourne la tête et les épaules","Regarde derrière toi, vers l'extérieur du cercle, avant de bouger le pied.",("Contre le talon [d]",None,0,None,"Reste serré."),(AR,"ext",3,"milieu","Garde la courbe."),"Les épaules s'arment vers la [ge], les bras suivent."),
  ("Bascule et tourne","Tends le genou, monte à peine vers le talon et fais demi-tour.",("Contre le talon [d]",None,0,None,"Tourne avec toi."),("Demi-tour, puis avance","change",3,"talon","Carre dehors arrière, puis dedans avant."),"Buste droit au-dessus du pied."),
  ("Appuie et bloque","Repose toute la lame et avance sur la même courbe.",("Se tend derrière",None,0,None,"Au-dessus de la trace."),(AV,"int",3,"milieu","Carre intérieure (dedans), genou souple."),"Retiens les épaules dans l'autre sens, bras ouverts.")],
 anim(4,C,[[0,64],[2,58],[4,54]],P,[[0,80,13,1,-6,-3,0],[1,79,13,1,-6,-3,0],[2,78,12,1,-5,-2,0],[2.25,86,8,1,-2,0,0],[2.6,92,6,1,1,1,0],[2.9,82,10,1,4,0,0],[3.2,78,13,1,5,-3,0],[4,81,13,1,5,-3,0]],
  {'d':{'att':Z(4,1),'cap':[[0,0],[1,-27],[2,-51],[2.25,-68],[2.5,-148],[2.75,-236],[3,-253],[4,-278]],'av':[[0,0],[2,0],[2.3,7],[2.7,7],[2.95,0]]},
   'g':{LE:[[0,6,-15,-4],[1,-2,-14,-10],[1.4,-19,-14,-18],[1.7,-22,-13,-18],[2.8,-22,-13,-18],[3.2,-40,-11,-24],[3.6,-60,-10,-24],[4,-64,-10,-24]]}},
  [[0,84,-6,84,-6,8],[1.2,84,-6,84,-6,8],[2,92,-6,62,-6,10],[2.6,80,-6,70,-6,10],[3.2,60,-6,92,-6,8],[4,76,-6,88,-6,8]],
  [[0,0],[1,-38],[1.6,-86],[2,-112],[2.25,-128],[2.5,-168],[2.8,-214],[3,-226],[4,-262]],{'d':[[0,4]],'g':[]},{'d':0,'g':[[0,8],[1.7,9],[2.8,9],[3.4,13],[4,15]]},200,
  tangage={'g':[[0,-4],[2.8,-6],[3.4,-14],[4,-14]]}).replace('perso:{','perso:{tete:[[0,0],[1,-25],[2,-40],[2.6,-15],[3,0],[4,0]],'))

P=[[0,0],[.2,-60],[.5,-290],[1,-690],[1.5,-930],[2,-1085],[2.5,-1220],[3,-1370],[3.4,-1560],[3.95,-1905],[4.3,-1948],[5,-2008]]
G=[k/10 for k in range(0,40)]
fig('pirouette-debout-changee',['Tourne à gauche','Tourne à droite'],"Tourner debout sur un pied, puis passer sur l'autre sans arrêter la rotation.",
 "Sache faire la pirouette debout sur un pied et la pirouette debout dehors arrière.",
 [("Tourne sur le pied [g]","Entre comme pour la pirouette debout sur un pied, et tourne bien centré.",("Tourne sur place","int",3,"avant","Sur l'avant arrondi de la lame."),("Genou levé devant",None,0,None,"Près de l'autre jambe."),"Tête, épaule et hanche au-dessus du pied [g], bras serrés.","Au test, vise 4 tours sur chaque pied. Le personnage en montre moins, pour rester lisible."),
  ("Ouvre et pose le pied [d]","Ouvre les bras et pose le pied [d] à largeur de hanches.",("Tourne sur place","plat",2,"avant","Pointe légèrement rentrée."),("Se pose à côté","plat",2,"avant","Pointe légèrement rentrée."),"Buste droit, poids au milieu."),
  ("Déplace l'axe","Amène tout le corps au-dessus du pied [d], puis décolle l'autre.",("Quitte la glace",None,0,None,"Se lève à côté."),("Prend tout le poids","ext",3,"avant","Carre extérieure (dehors)."),"Hanche rentrée, épaules à plat, bras encore ouverts."),
  ("Referme la position","Croise la jambe [ge] devant, puis serre les bras.",("Croisé devant",None,0,None,"Pied contre l'autre jambe."),("Tourne sur place","ext",3,"avant","Reste sur le dehors."),"Buste droit et gainé."),
  ("Sors","Bloque la rotation, ouvre la jambe [ge] derrière et recule.",("S’ouvre derrière",None,0,None,"Se tend au-dessus de la trace."),(AR,"ext",3,"milieu","Longue courbe, genou souple."),"Ouvre les bras.")],
 anim(5,[[0,-1755],[4,-1755],[5,-1850]],[[0,0],[3.95,0],[4.25,44],[5,56]],P,
  [[0,103,2,0,0,0,0],[.9,103,2,0,0,0,0],[1.45,85,6,.5,0,0,0],[2,84,6,.55,0,0,0],[2.4,86,5,1,0,0,0],[2.9,98,3,1,0,0,0],[3.85,100,3,1,0,0,0],[4.3,82,12,1,-5,-2,0],[5,80,14,1,-8,-3,0]],
  {'g':{'att':[[0,1],[2.2,1],[2.45,0]],'cap':[[t,I(P,t)+7*min(1,max(0,t-.9)*2)] for t in G],'lat':[[0,0],[1,0],[1.5,-10],[2.5,-12]],'av':[[0,-5],[5,-5]],LE:[[2.2,0,-12,0],[2.45,8,-20,-4],[2.75,28,-18,0],[3,33,-4,8],[3.3,21,4,10],[3.8,19,4,10],[4.02,10,-14,0],[4.22,-12,-18,-8],[4.6,-54,-11,-20],[5,-68,-9,-22]]},
   'd':{'att':[[0,0],[1.3,0],[1.5,1]],'cap':[[t,I(P,t)-7] for t in G]+[[4.1,-1935],[4.3,-1954],[5,-2030]],'lat':[[0,12],[1.5,10],[2,9],[2.4,0],[5,0]],'av':[[0,-5],[3.95,-5],[4.2,0]],LE:[[0,22,9,10],[.9,22,9,10],[1.15,16,16,4],[1.4,0,14,-6]]}},
  [[0,20,-20,20,-20,95],[.8,20,-20,20,-20,95],[1.3,84,-4,84,-4,10],[2.7,84,-4,84,-4,10],[3.3,30,-20,30,-20,85],[3.85,20,-20,20,-20,95],[4.25,80,-4,80,-4,12],[5,86,-2,86,-2,6]],
  [[t,h] for t,h in P[:-2]]+[[4.3,-1944],[5,-2000]],{'g':[[0,2.25]],'d':[[1.48,5]]},{'g':[[2.25,1],[2.5,8],[2.8,22],[3,26],[3.3,17],[3.8,16],[4.05,10],[4.5,12],[5,18]],'d':[[0,44],[.9,42],[1.2,20],[1.45,3]]},35,
  tangage={'d':[[0,-30],[.9,-28],[1.3,0],[5,0]],'g':[[0,0],[2.3,0],[2.7,-10],[3.2,-26],[3.8,-28],[4.2,-8],[5,-16]]}))

def double(n,C,v,P,co,pieds,bras,ep,glace,leve,vue,saut,pointe,tangage):
    W=lambda t:round(next(b+(t-a)*(d-b)/(c-a) for (a,b),(c,d) in zip(WK,WK[1:]) if t<=c+1e-9),3)
    w=lambda K:[[W(k[0]),*k[1:]] for k in K] if isinstance(K,list) else K
    iv=lambda D:{c:[[W(a),W(z)] for a,z in K] for c,K in D.items()};wd=lambda D:{c:w(K) for c,K in D.items()}
    pi={c:{k:tuple([W(x[0]),W(x[1]),x[2]]) if k=='plante' else w(x) for k,x in D.items()} for c,D in pieds.items()}
    return anim(5,w(C),w(v),w(P),w(co),pi,w(bras),w(ep),iv(glace),wd(leve),vue,saut=[[t,h*1.34] for t,h in w(saut)],pointe=iv(pointe),tangage=wd(tangage))
WK=[(0,0),(2,1),(3.02,1.62),(3.75,2.35),(4.45,3.6),(5,4.15),(6,5)]
def pique(lutz,dbl=0):
    """Flip et lutz : même saut piqué, mais la carre d'appel et la courbe changent."""
    if lutz:
        C=[[0,180],[1,189],[2,199],[3,206],[3.75,208],[4.45,207],[5,198],[6,172]]
        P=[[0,-4],[1,8],[2,19],[3,25],[3.3,18],[3.75,-36],[4.1,-184],[4.45,-308],[4.7,-330],[5,-338],[6,-364]]
        v=[[0,72],[3,62],[3.75,54],[4.45,46],[5,54],[6,54]]
        co=[[0,79,14,0,5,-3,0],[1,81,13,0,5,-2,0],[2,82,13,0,5,-2,0]]
        g={'cap':[[0,0],[1,9],[2,19],[3,26],[3.3,24],[3.5,8],[3.7,-20]],'av':Z(6)}
        d0=[[0,12,14,4],[.5,-18,15,14],[1,-42,13,20],[1.6,-58,11,16],[2.4,-62,6,10],[3.02,-60,-5,2]];ld=[[0,1],[.6,8],[1.2,13],[2,18],[2.6,12],[3,3]]
        ep=[[0,8],[1,14],[2,30],[3,40],[3.3,26],[3.75,-40]];br=[[0,50,-20,60,-20,24],[.8,50,-10,84,-8,12],[1.6,32,-8,100,-8,10]];cd=-333;fin=[[4.45,cd],[5,-342],[6,-368]]
    else:
        C=[[0,-2],[1,-11],[2,-18],[3,-22],[3.75,-26],[4.45,-31],[5,-40],[6,-66]]
        P=[[0,-4],[1,-20],[1.3,-52],[1.55,-122],[2,-194],[3,-200],[3.3,-208],[3.75,-262],[4.1,-410],[4.45,-544],[4.7,-566],[5,-575],[6,-600]]
        v=[[0,84],[1,72],[2,68],[3,62],[3.75,54],[4.45,46],[5,54],[6,54]]
        co=[[0,80,13,0,5,-3,0],[.9,80,12,0,5,-2,0],[1.3,86,9,0,2,0,0],[1.6,92,7,0,0,0,0],[2,80,13,0,-2,-3,0]]
        g={'cap':[[0,-2],[1,-14],[1.25,-30],[1.55,-130],[1.85,-194],[2,-199],[3,-203],[3.3,-210],[3.7,-246]],'av':[[0,0],[1,0],[1.35,-7],[1.75,-7],[2,0]]}
        d0=[[0,-56,10,22],[.9,-46,12,18],[1.3,-20,14,8],[1.6,-22,14,4],[2,-54,11,8],[2.6,-64,9,6],[3.02,-60,8,2]];ld=[[0,14],[.9,11],[1.4,8],[2,12],[2.6,12],[3,3]]
        ep=[[0,-16],[1,-42],[1.3,-70],[1.6,-116],[2,-174],[2.5,-184],[3,-186],[3.3,-200],[3.75,-266]];br=[[0,105,-10,30,-8,10],[1,100,-10,35,-8,10],[1.6,70,-8,70,-8,12],[2,32,-8,100,-8,10]];cd=-571;fin=[[4.45,cd],[5,-580],[6,-606]]
    k=I(P,4.45)
    if dbl:
        P,ep=([[t,h-(0 if t<4 else 175 if t<4.3 else 360)] for t,h in K] for K in(P,ep));k-=360;cd-=360;fin=[[t,h-360] for t,h in fin]
    return (double if dbl else anim)(6,C,v,P,co+[[2.6,73,17,0,-2 if not lutz else 5,-4,0],[3,72,17,.05,-2 if not lutz else 4,-4,0],[3.35,82,11,.5,0,-1,0],[3.75,102,4,1,0,0,0],[4.1,101,3,.7,0,0,0],[4.42,94,5,1,0,0,0],[4.75,73,17,1,-6,-4,0],[5.2,78,14,1,-8,-3,0],[6,80,13,1,-8,-3,0]],
     {'g':{'att':[[0,1],[3.25,1],[3.55,0]],'lat':[[0,0],[2.8,0],[3.3,-9],[6,-9]],**g,LE:[[3.2,2,-11,0],[3.55,10,-18,-4],[3.85,22,-10,6],[4.1,26,2,14],[4.45,26,0,12],[4.7,18,-14,0],[4.95,-22,-17,-16],[5.3,-64,-11,-24],[6,-76,-10,-24]]},
      'd':{'att':[[0,0],[4.2,0],[4.42,1]],'cap':[[0,cd]]+fin,LE:d0+[[3.75,-4,8,0],[4.1,-2,6,0],[4.45,0,4,0]],'plante':(3.02,3.75,13)}},
     br+[[3,34,-8,98,-8,10],[3.35,50,-10,60,-10,25],[3.75,22,-14,22,-14,70],[4.1,18,-15,18,-15,98],[4.4,30,-12,30,-12,60],[4.75,82,-3,82,-3,10],[6,86,-2,86,-2,6]],
     ep+[[4.1,I(P,4.1)-2],[4.45,k+2],[4.7,I(P,4.7)+6],[5,I(P,5)+7],[6,I(P,6)+8]],{'g':[[0,3.35]],'d':[[3.02,3.75],[4.43,6]]},{'g':[[3.35,1],[3.8,8],[4.1,14],[4.5,14],[4.9,14],[5.3,17],[6,18]],'d':ld+[[3.8,2],[4.1,5],[4.4,2]]},60,
     saut=[[0,0],[3.75,0],[4.1,29],[4.43,0],[6,0]],pointe={'d':[[3.02,3.75]]},
     tangage={'g':[[0,0],[3.3,0],[3.8,-24],[4.4,-16],[6,-16]],'d':[[0,-12],[1.6,-8],[2.4,-30],[3,-44],[3.4,-48],[3.75,-54],[4,-30],[4.38,-20],[4.6,0],[6,0]]})
SAUT=("Pique et saute","Pique la pointe [de] derrière toi, passe au-dessus et referme les jambes comme des ciseaux.",("Quitte la glace","change",1,"milieu","Vient se serrer, puis se croise devant."),("Pique, puis décolle",None,2,"avant","Pointe droite : elle sert de levier vers le haut."),"Buste au-dessus du côté [d], bras serrés.","Le vol n'a pas été vérifié en image.")
FIN=[("Reçois sur le pied [d]","Pose la pointe, puis la lame, et plie le genou.",("S’ouvre derrière",None,0,None,"Passe derrière toi."),(AR,"ext",3,"milieu","Pointe d'abord, puis la lame. Genou très plié."),"Bloque le buste et ouvre les bras."),
  ("Tiens la sortie","Reste sur la longue courbe arrière.",("Tendu derrière",None,0,None,"Loin derrière."),(AR,"ext",3,"milieu","Carre extérieure (dehors), genou souple."),"Buste droit, bras ouverts sur les côtés.")]
fig('flip',['Tourne à gauche','Tourne à droite'],"Reculer sur une carre dedans, piquer l'autre pointe loin derrière et faire un tour en l'air.",
 "Sache faire le demi-flip et la boucle, réception tenue.",
 [("Entre presque tout droit","Glisse sur le pied [g], genou souple, sur une courbe à peine marquée.",(AV,"ext",3,"milieu","Porte tout le poids, carre extérieure (dehors)."),("Derrière",None,0,None,"Au-dessus de la glace."),"Bras [d] devant, bras [g] derrière."),
  ("Passe le trois et bloque","Fais demi-tour sur le pied [g], puis recule presque en ligne droite.",("Demi-tour, puis recule","change",3,"avant","Carre dehors, puis dedans arrière."),("Tendu derrière",None,0,None,"Dans l'axe."),"Bras [g] devant, bras [d] derrière, buste bloqué."),
  ("Va chercher loin derrière","Plie bien le genou [g] et allonge la jambe [d] dans l'axe de ta trace.",(AR,"int",3,"milieu","Carre intérieure (dedans), genou très plié."),("S’allonge loin derrière",None,0,None,"Pointe vers le bas."),"Buste droit."),
  SAUT]+FIN,pique(False))
fig('lutz',['Tourne à gauche','Tourne à droite'],"Reculer sur une carre dehors, piquer l'autre pointe derrière et sauter dans le sens opposé à la courbe.",
 "Sache faire le flip et le croisé arrière.",
 [("Installe la longue courbe","Après des croisés arrière, recule sur le pied [g], presque en ligne droite.",(AR,"ext",3,"milieu","Carre extérieure (dehors), courbe légère vers la [de]."),("Quitte la glace",None,0,None,"Passe derrière."),"Buste droit, regard par-dessus l'épaule. Les bras passent près du corps."),
  ("Appuie sur le petit orteil","Laisse glisser longtemps sans quitter la carre dehors.",(AR,"ext",3,"milieu","Pression côté petit orteil."),("Se lève derrière",None,0,None,"Tendu."),"Buste très droit. Un bras devant, un bras derrière.","Le côté exact des bras reste à confirmer."),
  ("Croise loin derrière","Plie bien le genou [g] et allonge la jambe [d] derrière, en travers de ta trace.",(AR,"ext",3,"milieu","Reste sur le dehors jusqu'au bout."),("Croise la trace",None,0,None,"Loin derrière, pointe vers le bas."),"Bras [g] devant, bras [d] derrière, buste gainé."),
  SAUT]+FIN,pique(True))

C=[[0,0],[1,-36],[2,-70],[3,-102],[4,-134],[5,-165]]
P=[[0,-4],[1,-40],[1.25,-68],[1.5,-145],[1.8,-228],[2,-240],[3,-274],[3.25,-308],[3.5,-386],[3.8,-470],[4,-484],[5,-515]]
fig('double-trois-avant',['Sur le pied gauche','Sur le pied droit'],"Deux demi-tours de suite sur le même pied et le même demi-cercle : avant, arrière, puis avant.",
 "Sache faire le trois dehors avant et les trois arrière.",
 [("Pousse sur le dehors [g]","Glisse sur le pied [g], genou souple, sur une courbe vers la [ge].",(AV,"ext",3,"milieu","Porte tout le poids, carre extérieure (dehors)."),("Vient près de l’autre",None,0,None,"Pointe tendue."),"Le buste se tourne vers le centre, bras ouverts."),
  ("Passe le premier trois","Tends le genou et fais demi-tour vers le centre du cercle.",("Demi-tour, puis recule","change",3,"avant","Carre dehors, puis dedans arrière."),("Contre l’autre jambe",None,0,None,"Ne bouge pas."),"Bras calmes, ouverts sur les côtés."),
  ("Prépare le second","Replie le genou et recule. Seul le haut du corps commence à tourner.",(AR,"int",3,"milieu","Carre intérieure (dedans)."),("Contre l’autre jambe",None,0,None,"Reste serré."),"Les épaules tournent vers l'extérieur du cercle, les hanches restent droites. Bras près des hanches."),
  ("Passe le second trois","Tends le genou et fais demi-tour vers l'extérieur du cercle.",("Demi-tour, puis avance","change",3,"talon","Carre dedans arrière, puis dehors avant."),("Contre l’autre jambe",None,0,None,"Tourne avec toi."),"Bras près des hanches.","L'appui vers l'arrière de la lame vient du tutoriel des trois arrière."),
  ("Tiens la sortie","Avance jusqu'à la fin du demi-cercle.",(AV,"ext",3,"milieu","Carre extérieure (dehors), genou souple."),("Près de l’autre jambe",None,0,None,"Tranquille."),"Bloque les épaules, bras ouverts.")],
 anim(5,C,[[0,66],[5,56]],P,[[0,79,14,0,6,-3,0],[1,78,13,0,6,-2,0],[1.35,88,8,0,2,0,0],[1.7,90,7,0,-1,0,0],[2.1,80,12,0,-4,-2,0],[3,78,12,0,-4,-2,0],[3.35,88,7,0,-1,0,0],[3.7,90,6,0,2,1,0],[4.1,80,11,0,5,-1,0],[5,81,12,0,5,-2,0]],
  {'g':{'att':Z(5,1),'cap':[[0,0],[1,-37],[1.25,-56],[1.5,-145],[1.75,-236],[2,-251],[3,-282],[3.25,-298],[3.5,-388],[3.75,-478],[4,-493],[5,-524]],'av':[[0,0],[1,0],[1.3,-7],[1.7,-7],[1.95,0],[3,0],[3.3,7],[3.7,7],[3.95,0]]},
   'd':{LE:[[0,-56,11,24],[.5,-34,13,18],[1,-15,13,14],[4.2,-15,13,14],[5,-20,13,16]]}},
  [[0,90,-8,60,-8,10],[1,84,-8,84,-8,10],[2,80,-8,80,-8,10],[2.8,56,-34,56,-34,16],[3.8,56,-34,56,-34,16],[4.4,82,-8,82,-8,10],[5,84,-8,84,-8,10]],
  [[0,10],[.5,-34],[1,-64],[1.25,-88],[1.5,-148],[1.8,-214],[2,-226],[2.6,-288],[3,-318],[3.25,-338],[3.5,-398],[3.8,-458],[4,-468],[5,-500]],{'g':[[0,5]],'d':[]},{'g':0,'d':[[0,13],[.5,10],[1,9],[4.2,9],[5,9]]},50,
  tangage={'d':[[0,-14],[1,-16],[5,-16]]}))

# ================================================================ lot 8 : 4e et 5e degré
C=[[0,0],[1,24],[2,55],[3,92],[4,122]]
fig('dedans-giletti',['Appui pied gauche','Appui pied droit'],"Tenir une longue courbe dedans, très bas sur une jambe, l'autre croisée derrière, buste droit.",
 "Sache faire la fente avant et le trois dedans avant. L'effort est important pour le genou.",
 [("Entre sur la courbe","Glisse sur le pied [g], genou souple, sur une courbe vers la [de].",(AV,"int",3,"milieu","Porte tout le poids, carre intérieure (dedans)."),("Derrière",None,0,None,"Au-dessus de la glace."),"Buste droit, bras ouverts sur les côtés.","L'entrée n'est pas décrite par la source : elle est déduite."),
  ("Descends et croise derrière","Plie bien le genou [g] et allonge la jambe [d] derrière, en travers de ta trace.",(AV,"int",3,"milieu","Genou très plié."),("Se croise derrière",None,0,None,"Tendu, au ras de la glace."),"Le buste reste droit.","La source dit seulement « croisée ». Derrière, au ras de la glace, est une déduction."),
  ("Tiens le cygne","Reste en bas et laisse glisser.",(AV,"int",3,"milieu","Garde la courbe."),("Croisé loin derrière",None,0,None,"Tendu."),"Buste droit, étiré vers le haut, bras allongés.","La source ne décrit pas les bras."),
  ("Remonte","Pousse dans le genou [g] et ramène le pied [d] à côté.",(AV,"int",2,"milieu","Le genou se tend peu à peu."),("Revient à côté","plat",2,"milieu","Se pose en douceur."),"Buste droit, bras ouverts.","La remontée est déduite.")],
 anim(4,C,[[0,66],[4,54]],C,[[0,80,11,0,-5,-3,0],[.9,79,11,0,-6,-3,0],[1.7,60,-2,0,-7,-13,0],[2.2,56,-10,0,-7,-15,0],[3.1,56,-10,0,-7,-15,0],[3.6,72,11,.05,-5,-6,0],[4,85,10,.45,-1,-1,7]],
  {'g':{'att':Z(4,1),'cap':C},'d':{LE:[[0,-58,10,22],[.8,-62,8,22],[1.3,-70,-6,26],[1.8,-76,-22,34],[3.1,-78,-24,34],[3.5,-52,2,22],[3.8,-16,14,6],[4,0,15,0]]}},
  [b(0,OUV),[1.8,88,2,88,2,4],[3.1,88,4,88,4,3],b(4,OUV)],C,{'g':[[0,4]],'d':[[3.92,4]]},{'g':0,'d':[[0,13],[1,11],[1.8,8],[3.1,8],[3.5,8],[3.9,1]]},120,
  tangage={'d':[[0,-14],[1.8,-24],[3.1,-24],[3.7,-4],[4,0]]}))

C=[[0,180],[1,150],[1.5,118],[2,62],[2.4,20],[3.95,20],[4,-935],[5,-1010]]
P=[[0,-4],[1,-36],[1.3,-126],[1.6,-222],[2,-288],[2.4,-352],[2.6,-412],[3,-565],[3.95,-1070],[4.3,-1112],[5,-1180]]
fig('pirouette-allongee',['Tourne à gauche','Tourne à droite'],"Tourner sur un pied dans la position de l'arabesque, buste et jambe à l'horizontale.",
 "Sache tenir l'arabesque avant et faire la pirouette assise.",
 [("Prends l'élan","Recule sur le pied [d], genou souple, sur une courbe vers la [ge].",("Prêt à avancer",None,0,None,"Près de l'autre."),(AR,"ext",3,"milieu","Porte tout le poids, carre extérieure (dehors)."),"Buste droit, enroulé vers la [de], bras [g] devant."),
  ("Avance, buste déjà à plat","Pose le pied [g] vers l'avant, genou très plié, le buste parallèle à la glace.",("Avance","ext",3,"milieu","Carre extérieure (dehors), courbe qui se resserre."),("Se tend derrière",None,0,None,"Quitte la glace."),"Bras [g] allongé devant. Ne pars pas debout pour basculer ensuite."),
  ("Monte sur la jambe","Tends seulement le genou [g] : le pied avance sous le ventre et la rotation part.",("Petit trois, puis tourne","change",3,"avant","Carre dehors, puis dedans arrière."),("Monte derrière",None,0,None,"Jusqu'à hauteur de hanche."),"Le buste reste à plat, l'épaule [ge] pousse dans le sens de la rotation."),
  ("Tourne à l'horizontale","Garde la ligne, de la tête au pied [d].",("Tourne sur place","int",3,"avant","Sur l'avant arrondi de la lame, sous le ventre."),("Tendu derrière",None,0,None,"Un peu au-dessus de la hanche."),"Dos légèrement creusé, bras ouverts. Vise 3 tours."),
  ("Sors","Redresse le buste, pose le pied [d] en arrière et ouvre les bras.",("S’ouvre derrière",None,0,None,"Se tend."),(AR,"ext",3,"milieu","Longue courbe, genou souple."),"Bloque la rotation.","La sortie se voit mal sur les images : elle est en partie déduite.")],
 anim(5,C,[[0,70],[1,66],[1.9,56],[2.4,8],[2.6,0],[3.95,0],[4.3,44],[5,54]],P,
  [[0,80,13,1,-6,-3,0],[1,77,18,1,-5,-4,0],[1.35,68,42,.4,3,-8,0],[1.65,65,62,0,6,-9,0],[2,66,68,0,6,-9,0],[2.5,96,71,0,0,-5,0],[2.9,103,71,0,0,-4,0],[3.65,103,70,0,0,-4,0],[3.95,97,48,0,0,-2,2],[4.3,81,20,.95,-5,-3,2],[5,80,14,1,-8,-3,0]],
  {'g':{'att':[[0,0],[1.05,0],[1.25,1],[4.05,1],[4.3,0]],'cap':[[0,-212],[1.2,-216],[1.5,-242],[2,-299],[2.4,-356],[2.6,-424],[3,-580],[3.95,-1085],[4.2,-1108]],'av':[[0,32],[1.25,30],[1.7,0],[2,0],[2.4,-5],[4,-5]],LE:[[0,8,-15,-4],[.6,2,-17,-14],[1.05,-22,-20,-66],[1.25,-10,-14,-50],[4.05,0,-10,0],[4.3,-14,-16,-8],[4.6,-52,-11,-20],[5,-68,-9,-22]]},
   'd':{'att':[[0,1],[1.25,1],[1.5,0],[4,0],[4.2,1]],'cap':[[0,0],[1,-30],[1.4,-44],[4.2,-1120],[5,-1190]],'av':[[0,0],[1,0],[1.4,14]],'lat':[[0,0],[1,0],[1.4,8],[4.2,12],[4.7,0]],LE:[[1.3,-30,14,30],[1.6,-62,12,24],[2,-82,9,18],[2.4,-100,8,14],[2.8,-107,7,12],[3.6,-107,7,12],[3.85,-66,12,18],[4.05,-18,18,4],[4.2,0,14,0]]}},
  [[0,30,-8,100,-10,10],[1,26,-10,104,-14,10],[1.6,16,4,100,-6,8],[2.1,20,2,96,-6,8],[2.7,88,-4,88,-4,6],[3.65,90,-4,90,-4,6],[4.3,86,-4,86,-4,8],[5,86,-2,86,-2,6]],
  [[0,14],[1,-10],[1.3,-104],[1.6,-206],[2,-286],[2.4,-362],[2.6,-428],[3,-575],[3.95,-1078],[4.3,-1106],[5,-1170]],{'d':[[0,1.38],[4.18,5]],'g':[[1.22,4.08]]},
  {'g':[[0,2],[.6,3],[1.1,3],[4.1,1],[4.5,12],[5,18]],'d':[[1.4,2],[1.7,18],[2,34],[2.4,82],[2.8,106],[3.6,106],[3.85,54],[4.1,8]]},35,
  tangage={'d':[[0,0],[1.4,-4],[1.7,-30],[2,-44],[2.4,-72],[2.8,-80],[3.6,-80],[3.9,-44],[4.15,0],[5,0]],'g':[[0,0],[4.1,0],[4.6,-14],[5,-16]]}))

C=[[0,180],[1,148],[2,114],[3,82],[4,50],[5,19]]
P=[[0,2],[1,-34],[1.25,-62],[1.5,-138],[1.8,-220],[2,-236],[3,-272],[3.25,-306],[3.5,-386],[3.8,-466],[4,-480],[5,-512]]
fig('double-trois-arriere',['Sur le pied droit','Sur le pied gauche'],"Deux demi-tours de suite sur le même pied et le même demi-cercle : arrière, avant, puis arrière.",
 "Sache faire les trois arrière et le double trois avant.",
 [("Pousse en arrière","Recule sur le pied [d], genou souple, sur une courbe.",("Près du pied d’appui",None,0,None,"Derrière, tranquille."),(AR,"ext",3,"milieu","Porte tout le poids, carre extérieure (dehors)."),"Le buste commence à tourner vers l'extérieur du cercle, bras ouverts."),
  ("Passe le premier trois","Tends le genou et fais demi-tour vers l'extérieur du cercle.",("Contre l’autre jambe",None,0,None,"Ne bouge pas."),("Demi-tour, puis avance","change",3,"talon","Carre dehors arrière, puis dedans avant."),"Épaules à la même hauteur."),
  ("Prépare le second","Bloque un instant, replie le genou, puis tourne le haut du corps vers le centre.",("Contre l’autre jambe",None,0,None,"Reste serré."),(AV,"int",3,"milieu","Carre intérieure (dedans)."),"Les hanches restent au-dessus du pied."),
  ("Passe le second trois","Tends le genou et fais demi-tour vers le centre du cercle.",("Contre l’autre jambe",None,0,None,"Tourne avec toi."),("Demi-tour, puis recule","change",3,"avant","Carre dedans avant, puis dehors arrière."),"Bras ouverts, calmes."),
  ("Tiens la sortie","Recule jusqu'à la fin du demi-cercle.",("Près de l’autre jambe",None,0,None,"Tranquille."),(AR,"ext",3,"milieu","Carre extérieure (dehors), genou souple."),"Bloque les épaules, bras ouverts.")],
 anim(5,C,[[0,64],[5,54]],P,[[0,79,13,1,-6,-3,0],[1,78,13,1,-6,-2,0],[1.35,88,8,1,-2,0,0],[1.7,90,7,1,1,1,0],[2.1,80,12,1,5,-1,0],[3,78,12,1,5,-2,0],[3.35,88,7,1,2,0,0],[3.7,90,6,1,-1,0,0],[4.1,80,11,1,-5,-2,0],[5,81,12,1,-6,-2,0]],
  {'d':{'att':Z(5,1),'cap':[[0,0],[1,-31],[1.25,-50],[1.5,-138],[1.75,-228],[2,-245],[3,-277],[3.25,-295],[3.5,-384],[3.75,-474],[4,-489],[5,-520]],'av':[[0,0],[1,0],[1.3,7],[1.7,7],[1.95,0],[3,0],[3.3,-7],[3.7,-7],[3.95,0]]},
   'g':{LE:[[0,-20,-14,-16],[1,-21,-13,-16],[5,-21,-13,-16]]}},
  [b(0,OUV),b(5,OUV)],[[0,-14],[1,-76],[1.25,-98],[1.5,-152],[1.8,-212],[2,-222],[2.5,-262],[3,-312],[3.25,-334],[3.5,-398],[3.8,-456],[4,-466],[5,-498]],{'d':[[0,5]],'g':[]},{'d':0,'g':9},200,tangage={'g':Z(5,-12)}))

C=[[0,0],[1,-20],[2,-42],[3,-72],[4,-92]]
fig('arabesque-royale',['Appui pied gauche','Appui pied droit'],"Glisser en arabesque et courbe, en tenant le patin derrière soi avec la main opposée.",
 "Sache faire l'arabesque pied-main. Échauffe le dos, les épaules et les hanches, et essaie d'abord à la balustrade.",
 [("Entre en arabesque","Glisse sur le pied [g] en courbe vers la [ge], la jambe [d] monte derrière.",(AV,"ext",3,"milieu","Carre extérieure (dehors), jambe tendue."),("Monte derrière",None,0,None,"À hauteur de hanche."),"Buste penché et gainé, bras [d] tendu devant, bras [g] prêt.","La vidéo le montre en ligne droite. La courbe dehors vient du règlement."),
  ("Attrape le pied opposé","Plie le genou [d] et passe la main [ge] derrière ton dos : elle prend le talon du patin, pouce vers le haut.",(AV,"ext",3,"milieu","Reste au milieu de la lame."),("Plie vers la main",None,0,None,"Le talon vient à la main opposée."),"Le buste tourne légèrement vers la [ge], ventre gainé."),
  ("Monte la jambe","Pousse le pied [d] vers le haut, tenu par la main [ge].",(AV,"ext",3,"milieu","Jambe tendue."),("Monte vers le plafond",None,0,None,"Tenu par la main [ge]."),"Dos creusé, bras [d] devant pour faire contrepoids."),
  ("Relâche","Redescends la jambe avec la main, lâche, puis repose le pied.",(AV,"plat",2,"milieu","Genou souple."),("Redescend, puis se pose","plat",2,"milieu","Revient à côté."),"Le buste se redresse, les bras s'ouvrent.","La sortie est déduite.")],
 anim(4,C,[[0,72],[4,60]],C,[[0,92,28,0,4,-1,0],[.7,102,56,0,4,0,0],[1.4,101,42,0,4,1,0],[2,102,38,0,3,3,0],[2.5,103,42,0,3,4,0],[3.1,103,42,0,3,4,0],[3.4,98,28,0,3,2,0],[3.75,88,14,.1,1,0,2],[4,85,9,.5,0,0,8]],
  {'g':{'att':Z(4,1),'cap':C},'d':{LE:[[0,-88,9,20],[.65,-105,8,14],[1.1,-74,4,8],[1.5,-44,0,0],[2,-36,-4,-4],[2.5,-30,-3,-4],[3.1,-30,-3,-4],[3.4,-40,3,0],[3.65,-42,12,6],[3.82,-14,14,6],[4,0,16,0]]}},
  [[0,84,-6,40,0,8],[.8,110,-14,14,4,8],[1.4,130,-20,12,6,6],[3.1,130,-20,12,6,6],[3.6,110,-20,60,-4,8],b(4,OUV)],[[0,0],[1,-34],[1.5,-54],[2,-62],[3,-86],[4,-92]],{'g':[[0,4]],'d':[[3.92,4]]},
  {'g':0,'d':[[0,48],[.65,92],[1.1,104],[1.5,110],[2,128],[2.5,164],[3.1,164],[3.4,116],[3.65,56],[3.82,12],[3.92,2]]},95,
  tangage={'d':[[0,-48],[.65,-78],[1.1,-108],[1.5,-134],[2,-148],[2.5,-166],[3.1,-166],[3.4,-135],[3.65,-70],[3.82,-14],[3.92,0],[4,0]]}).replace('perso:{',"perso:{zoom:1.1,prise:{c:'d',croise:1,k:[[0,0,0],[.65,0,0],[1.1,.4,1],[1.55,1,1],[3.35,1,1],[3.6,0,1],[3.8,0,0],[4,0,0]]},"))

P=[[0,0],[.2,-45],[.5,-215],[.8,-440],[1.3,-690],[2,-910],[2.5,-1060],[3,-1250],[3.9,-1770],[4.25,-1885],[4.6,-1925],[5,-1980]]
G=[k/10 for k in range(0,43)]
fig('pirouette-assise-changee',['Tourne à gauche','Tourne à droite'],"Tourner assis sur un pied, passer sur l'autre et se rasseoir sans arrêter la rotation.",
 "Sache faire la pirouette assise et la pirouette debout changée de pied. L'effort est important pour les deux genoux.",
 [("Tourne assis sur le pied [g]","Entre comme pour la pirouette assise, cuisse à l'horizontale.",("Tourne sur place","int",3,"avant","Sur l'avant arrondi de la lame, genou très plié."),("Tendu devant",None,0,None,"Bas, au-dessus de la glace."),"Buste penché en avant, bras devant.","Au test, vise 4 tours sur chaque pied. Le personnage en montre moins, pour rester lisible."),
  ("Ouvre et pose la pointe [de]","La jambe [de] s'ouvre sur le côté et sa pointe se pose.",("Tourne sur place","int",2,"avant","Commence à remonter."),("La pointe se pose","plat",1,"avant","À côté, elle devient le pivot."),"Le buste se relève un peu, bras vers l'intérieur de la rotation."),
  ("Change de côté","Le poids passe sur le pied [d]. Le pied [g] pousse autour, puis quitte la glace.",("Pousse, puis se lève",None,0,None,"Tourne autour de l'autre."),("Prend tout le poids","ext",3,"avant","De la pointe à l'avant arrondi de la lame."),"Les bras se referment.","La longueur exacte du pivot varie selon les exercices."),
  ("Rassieds-toi sur le pied [d]","Rapproche les genoux d'un coup sec et redescends.",("Croisé devant",None,0,None,"Genoux proches."),("Tourne sur place","ext",3,"avant","Genou très plié, carre extérieure (dehors)."),"Buste penché, bras devant."),
  ("Remonte et sors","Remonte, bloque la rotation et ouvre la jambe [ge] derrière.",("S’ouvre derrière",None,0,None,"Se tend au-dessus de la trace."),(AR,"ext",3,"milieu","Longue courbe, genou souple."),"Le buste se redresse, les bras s'ouvrent.","La sortie est déduite.")],
 anim(5,[[0,-1745],[4.3,-1745],[5,-1812]],[[0,0],[4.25,0],[4.55,42],[5,54]],P,
  [[0,48,52,0,0,-28,0],[.8,48,52,0,0,-28,0],[1.4,72,26,.35,0,-9,0],[1.9,74,22,.6,0,-6,0],[2.4,72,26,1,0,-9,0],[2.95,49,51,1,0,-28,0],[3.7,49,51,1,0,-28,0],[4.2,88,12,1,0,-2,0],[4.55,80,14,1,-5,-3,0],[5,80,14,1,-8,-3,0]],
  {'g':{'att':[[0,1],[2.15,1],[2.4,0]],'cap':[[t,I(P,t)+7*min(1,max(0,t-.9)*2)] for t in G],'lat':[[0,0],[.9,0],[1.6,-11],[2.4,-14]],'av':Z(5,-5),LE:[[2.15,-4,-15,-8],[2.4,22,-42,-20],[2.65,62,-30,-10],[2.95,82,-9,0],[3.65,82,-9,0],[3.95,46,-16,-4],[4.2,8,-19,-6],[4.4,-20,-18,-12],[4.7,-56,-11,-20],[5,-68,-9,-22]]},
   'd':{'att':[[0,0],[1.35,0],[1.55,1]],'cap':[[t,I(P,t)-7] for t in G]+[[4.4,-1921],[4.6,-1936],[5,-1992]],'lat':[[0,16],[1.6,13],[2,10],[2.45,0],[5,0]],'av':[[0,-5],[4.25,-5],[4.5,0]],LE:[[0,84,12,14],[.75,84,12,14],[1.05,54,50,24],[1.3,12,34,4],[1.5,0,15,-6]]}},
  [[0,8,-14,8,-14,8],[.8,8,-14,8,-14,8],[1.4,70,-8,70,-8,12],[2,66,-8,50,-8,16],[2.5,24,-10,24,-10,20],[3,8,-14,8,-14,8],[3.7,8,-14,8,-14,8],[4.15,24,-18,24,-18,70],[4.55,84,-2,84,-2,8],[5,86,-2,86,-2,6]],
  P[:-2]+[[4.6,-1920],[5,-1972]],{'g':[[0,2.2]],'d':[[1.5,5]]},{'g':[[2.2,1],[2.45,10],[2.7,24],[3,24],[3.7,22],[4.1,16],[4.5,14],[5,18]],'d':[[0,22],[.75,22],[1.05,24],[1.3,8],[1.48,2]]},35,
  tangage={'d':[[0,24],[.8,24],[1.25,-10],[1.5,-16],[1.8,-10],[2,0],[5,0]],'g':[[0,0],[2.2,0],[2.6,10],[3,24],[3.7,24],[4.1,0],[4.5,-10],[5,-16]]}))

C=[[0,180],[1,155],[2,128],[3,112],[4,108],[5,96],[6,70]]
P=[[0,-4],[1,-30],[1.3,-118],[1.6,-202],[2,-228],[2.7,-244],[3,-276],[3.3,-402],[3.7,-636],[4,-774],[4.3,-788],[5,-794],[6,-820]]
fig('axel',['Tourne à gauche','Tourne à droite'],"Le seul saut simple qui part vers l'avant : un tour et demi, réception en arrière.",
 "Sache faire le saut de valse, la boucle et la pirouette debout dehors arrière.",
 [("Recule sur le dehors [d]","Recule sur le pied [d], genou souple, sur une courbe.",("Prêt à avancer",None,0,None,"Près de l'autre."),(AR,"ext",3,"milieu","Porte tout le poids, carre extérieure (dehors)."),"Buste droit, regard par-dessus l'épaule."),
  ("Avance sur le dehors [g]","Pose le pied [g] vers l'avant et plie bien le genou.",("Avance","ext",3,"milieu","Carre extérieure (dehors), genou très plié."),("Se tend derrière",None,0,None,"Après la poussée."),"Épaule [ge] en avant, bras tirés vers l'arrière.","Les bras en arrière sont lus sur peu d'images."),
  ("Lance le genou [d]","Le genou [d] monte haut devant pendant que tu déroules le pied [g] jusqu'aux pointes.",("Déroule jusqu’à la pointe","ext",3,"avant","Pousse vers le haut, sans glisser sur le talon."),("Monte haut devant",None,0,None,"Genou à hauteur de hanche."),"Les bras montent devant, buste droit."),
  ("Passe sur le côté [d] et serre","En montant, amène ton axe sur le côté [d] et croise le pied [g] devant.",("Se croise devant",None,0,None,"Contre l'autre jambe."),("Descend sous toi",None,0,None,"Devient l'axe."),"Bras serrés devant la poitrine.","Le vol n'a pas été vérifié en image.")]+FIN,
 anim(6,C,[[0,62],[2,64],[3,58],[4,48],[5,52],[6,52]],P,[[0,80,13,1,-6,-3,0],[1,79,13,1,-5,-3,0],[1.35,78,14,.4,1,-3,0],[1.65,75,16,0,6,-4,0],[2,71,17,0,6,-4,0],[2.5,76,13,0,5,-3,0],[3,103,4,0,0,1,0],[3.5,102,3,.7,0,0,0],[3.97,94,5,1,0,0,0],[4.3,73,17,1,-6,-4,0],[5,78,14,1,-8,-3,0],[6,80,13,1,-8,-3,0]],
  {'g':{'att':[[0,0],[1.08,0],[1.28,1],[3,1],[3.2,0]],'cap':[[0,-208],[1.25,-211],[2,-231],[2.7,-244],[3,-262],[3.2,-330]],'av':[[0,32],[1.28,30],[1.75,0]],LE:[[0,8,-15,-4],[.6,2,-17,-14],[1.08,-30,-20,-70],[1.28,-10,-14,-50],[3,-6,-9,0],[3.2,-6,-15,-6],[3.45,16,-13,2],[3.7,28,-2,12],[3.88,28,-7,10],[4.02,26,-13,4],[4.25,10,-21,0],[4.5,-22,-18,-16],[4.85,-64,-11,-24],[6,-76,-10,-24]]},
   'd':{'att':[[0,1],[1.3,1],[1.5,0],[3.8,0],[4,1]],'cap':[[0,0],[1,-25],[1.4,-38],[4,-792],[5,-804],[6,-830]],'av':[[0,0],[1,0],[1.45,16]],'lat':[[0,0],[1,0],[1.4,8],[3,0],[6,0]],LE:[[1.3,-26,14,36],[1.6,-52,11,26],[2,-64,10,24],[2.35,-26,15,12],[2.65,20,13,4],[2.95,42,10,0],[3.2,36,8,0],[3.5,8,7,0],[4,0,4,0]]}},
  [[0,84,-6,84,-6,8],[1,84,-8,84,-8,8],[1.6,116,-28,116,-28,8],[2.1,128,-34,128,-34,8],[2.6,62,-30,62,-30,12],[3,22,-4,22,-4,30],[3.3,18,-14,18,-14,95],[3.85,20,-14,20,-14,95],[4.3,80,-3,80,-3,14],[5,86,-2,86,-2,6],[6,86,-2,86,-2,6]],
  [[0,-10],[1,-44],[1.3,-126],[1.6,-206],[2,-230],[2.7,-248],[3,-284],[3.3,-406],[3.7,-630],[4,-754],[4.3,-778],[5,-786],[6,-812]],{'d':[[0,1.42],[3.98,6]],'g':[[1.25,3]]},
  {'g':[[0,2],[1.1,3],[3.1,2],[3.45,14],[3.7,17],[4,15],[4.4,14],[4.85,18],[6,18]],'d':[[1.45,2],[1.7,12],[2,14],[2.35,9],[2.65,26],[2.95,52],[3.2,42],[3.5,12],[3.95,2]]},50,
  saut=[[0,0],[3,0],[3.48,32],[3.98,0],[6,0]],tangage={'g':[[0,0],[2.65,0],[2.97,-26],[3.2,-30],[4,-16],[6,-16]],'d':[[0,0],[1.45,0],[1.9,-14],[2.4,-4],[2.95,-4],[3.4,-20],[3.93,-20],[4.15,0],[6,0]]}))

# ================================================================ lots 9 et 10 : 6e et 7e degré
fig('accolade-avant',['Sur le pied gauche','Sur le pied droit'],"Un demi-tour sur un pied, comme un trois, mais en tournant vers l'extérieur du cercle.",
 "Sache faire le trois dehors avant et les trois arrière.",
 [("Entre dos au cercle","Glisse sur le pied [g], genou souple, sur une courbe peu inclinée.",(AV,"ext",3,"milieu","Porte tout le poids, carre extérieure (dehors)."),("Juste derrière le talon",None,0,None,"Près de l'autre."),"Buste tourné vers l'extérieur du cercle, bras [g] devant, bras [d] derrière."),
  ("Tourne vers l'extérieur","Tends le genou et fais demi-tour vers la [de], hors du cercle.",("Demi-tour, puis recule","change",3,"avant","Carre dehors, puis dedans arrière."),("Reste du même côté",None,0,None,"Tu tournes, lui passe du talon à la pointe."),"Épaules retenues : les bras freinent la rotation."),
  ("Bloque la sortie","Recule sur le même cercle.",(AR,"int",3,"milieu","Carre intérieure (dedans), genou souple."),("Devant la pointe",None,0,None,"Tranquille."),"Épaules bloquées, bras ouverts.")],
 anim(3,[[0,0],[1,-34],[2,-70],[3,-104]],[[0,66],[3,54]],[[0,6],[1,-6],[1.2,6],[1.5,54],[1.8,106],[2,108],[3,76]],[[0,80,13,0,4,-3,0],[1,78,12,0,4,-2,0],[1.35,88,8,0,1,0,0],[1.65,90,7,0,-1,0,0],[2,80,12,0,-4,-2,0],[3,80,12,0,-4,-2,0]],
  {'g':{'att':Z(3,1),'cap':[[0,0],[1,-33],[1.25,-34],[1.5,46],[1.75,114],[2,109],[3,77]],'av':[[0,0],[1,0],[1.3,-7],[1.7,-7],[1.95,0]]},
   'd':{LE:[[0,-34,12,18],[.7,-28,12,12],[1,-32,16,12],[1.25,-31,24,12],[1.5,-4,28,8],[1.8,28,9,2],[3,30,9,4]]}},
  [[0,34,-8,98,-8,10],[1,32,-8,100,-8,10],[1.6,60,-8,84,-8,10],[2.2,84,-6,84,-6,8],[3,84,-6,84,-6,8]],[[0,26],[1,30],[1.3,42],[1.6,66],[1.9,86],[2.2,84],[3,56]],{'g':[[0,3]],'d':[]},{'g':0,'d':9},50,tangage={'d':[[0,-14],[1.2,-10],[1.8,-6],[3,-8]]}))
fig('accolade-arriere',['Sur le pied droit','Sur le pied gauche'],"Passer d'arrière en avant en tournant vers l'intérieur du cercle, à l'inverse du trois arrière.",
 "Sache faire l'accolade avant et les trois arrière.",
 [("Entre face au cercle","Recule sur le pied [d], genou souple, sur une courbe peu inclinée.",("Près de la pointe [de]",None,0,None,"Devant l'autre."),(AR,"ext",3,"milieu","Porte tout le poids, carre extérieure (dehors)."),"Buste tourné vers le centre du cercle, bras [g] devant, bras [d] bien tenu derrière."),
  ("Lève la pointe et tourne","Tends le genou et fais demi-tour vers la [de], sur l'arrière de la lame.",("Reste du même côté",None,0,None,"Tu tournes, lui passe de la pointe au talon."),("Demi-tour, puis avance","change",3,"talon","Carre dehors arrière, puis dedans avant."),"Buste gainé, les bras freinent la rotation."),
  ("Bloque la sortie","Avance sur le même cercle.",("Juste derrière le talon",None,0,None,"Tranquille."),(AV,"int",3,"milieu","Carre intérieure (dedans), genou souple."),"Épaules bloquées, bras ouverts.")],
 anim(3,[[0,180],[1,147],[2,111],[3,78]],[[0,64],[3,52]],[[0,12],[1,-10],[1.2,4],[1.5,56],[1.8,110],[2,113],[3,82]],[[0,80,13,1,-4,-3,0],[1,78,12,1,-4,-2,0],[1.35,88,8,1,-1,0,0],[1.65,90,7,1,1,1,0],[2,80,12,1,4,-1,0],[3,80,13,1,4,-2,0]],
  {'d':{'att':Z(3,1),'cap':[[0,0],[1,-32],[1.25,-32],[1.5,46],[1.75,117],[2,111],[3,78]],'av':[[0,0],[1,0],[1.3,7],[1.7,7],[1.95,0]]},
   'g':{LE:[[0,38,-13,-4],[.7,37,-14,-2],[1.1,38,-20,-2],[1.3,30,-26,-4],[1.5,2,-28,-8],[1.8,-27,-12,-12],[3,-32,-11,-14]]}},
  [[0,30,-8,100,-8,10],[1,30,-8,102,-8,10],[1.6,60,-8,84,-8,10],[2.2,84,-6,84,-6,8],[3,84,-6,84,-6,8]],[[0,30],[1,20],[1.3,36],[1.6,70],[1.9,94],[2.2,90],[3,60]],{'d':[[0,3]],'g':[]},{'d':0,'g':9},200,tangage={'g':[[0,-4],[1.2,-4],[1.8,-10],[3,-12]]}))

DBL=[("Reçois et tiens","Pose la pointe, puis la lame, plie le genou et tiens la courbe.",("S’ouvre et se tend derrière",None,0,None,"Loin derrière."),(AR,"ext",3,"milieu","Pointe d'abord, puis la lame. Carre extérieure (dehors)."),"Bloque le buste et ouvre les bras.")]
SERRE=("Serre vite","Amène ton axe sur le côté [d] et croise le pied [g] devant.",("Se croise devant",None,0,None,"Pieds serrés, chevilles fléchies."),("Descend sous toi",None,0,None,"Devient l'axe."),"Bras serrés devant la poitrine.","Le vol n'a pas été vérifié en image.")
GV=lambda a,z:[[a+.2,-8,-15,-6],[a+.45,16,-12,2],[a+.65,28,-2,12],[z-.22,28,-3,12],[z-.06,27,-10,6],[z+.12,10,-21,0],[z+.32,-24,-18,-16],[z+.62,-66,-11,-24],[5,-76,-10,-24]]
P=[[0,-4],[.35,-34],[.55,-112],[1,-198],[1.5,-216],[2,-254],[2.5,-345],[2.8,-480],[3.4,-815],[3.75,-974],[4,-994],[5,-1026]]
fig('double-salchow',['Tourne à gauche','Tourne à droite'],"Le même appel que le salchow, avec deux tours serrés.",
 "Sache faire le salchow, la boucle et l'axel, réceptions tenues.",
 [("Prends la même entrée que le simple","Fais un trois peu serré sur le pied [g], puis recule sur la carre dedans.",("Demi-tour, puis recule","change",3,"avant","Carre dehors, puis dedans arrière."),("Tendu derrière",None,0,None,"Au-dessus de la glace."),"Buste bloqué, bras [g] devant, bras [d] derrière."),
  ("Ramène la jambe et plie","Plie bien le genou [g] pendant que la jambe [d] fait un arc vers l'avant.",(AR,"int",3,"milieu","Genou très plié, carre intérieure (dedans)."),("Grand arc par le côté",None,0,None,"Passe devant."),"Buste droit au-dessus du pied [g], les bras se rapprochent."),
  ("Monte genou devant","Déroule le pied [g] jusqu'aux pointes et monte le genou [d].",("Déroule, puis décolle","int",3,"avant","Pousse jusqu'au bout de la lame."),("Monte haut devant",None,0,None,"Pointe tirée vers le haut."),"Les bras montent devant."),SERRE]+DBL,
 anim(5,[[0,-2],[.5,-16],[1,-26],[1.5,-42],[2,-76],[2.5,-92],[3.75,-98],[4,-102],[5,-135]],[[0,82],[1,66],[2,52],[2.5,46],[3.75,44],[5,54]],P,[[0,80,13,0,4,-2,0],[.35,86,9,0,2,0,0],[.6,92,7,0,0,0,0],[1,80,13,0,-3,-2,0],[1.55,72,16,0,-6,-4,0],[2,74,14,0,-5,-3,0],[2.5,102,4,.1,0,0,0],[3,101,3,.7,0,0,0],[3.72,94,5,1,0,0,0],[4.05,73,17,1,-6,-4,0],[4.5,78,14,1,-8,-3,0],[5,80,13,1,-8,-3,0]],
  {'g':{'att':[[0,1],[2.5,1],[2.7,0]],'cap':[[0,-2],[.3,-20],[.55,-126],[.85,-198],[1,-206],[1.5,-222],[2,-256],[2.35,-296],[2.5,-325],[2.7,-420]],'av':[[0,0],[.1,0],[.35,-7],[.75,-7],[1,0]],LE:[[2.4,-6,-9,0]]+GV(2.5,3.75)},
   'd':{'att':[[0,0],[3.55,0],[3.75,1]],'cap':[[0,-998],[3.75,-998],[4,-1003],[5,-1037]],LE:[[0,-56,12,22],[.4,-36,15,16],[1,-62,12,18],[1.25,-66,14,20],[1.5,-52,38,34],[1.75,-22,56,42],[1.95,14,50,34],[2.2,40,28,12],[2.5,43,12,0],[2.8,27,9,0],[3.1,6,6,0],[3.75,0,4,0]]}},
  [[0,60,-10,80,-8,10],[.5,50,-8,84,-8,12],[1,32,-8,100,-8,10],[1.5,38,-10,96,-10,10],[2,50,-22,56,-22,18],[2.5,24,0,24,0,40],[2.8,18,-14,18,-14,98],[3.6,18,-14,18,-14,98],[4.05,80,-3,80,-3,12],[5,86,-2,86,-2,6]],
  [[0,-14],[.35,-50],[.55,-108],[1,-184],[1.5,-202],[2,-250],[2.5,-350],[2.8,-484],[3.4,-818],[3.75,-968],[4,-986],[5,-1016]],{'g':[[0,2.5]],'d':[[3.74,5]]},
  {'g':[[2.55,2],[2.95,14],[3.2,17],[3.6,16],[3.9,14],[4.3,17],[5,18]],'d':[[0,13],[.5,10],[1,12],[1.55,14],[1.95,18],[2.2,38],[2.5,54],[2.8,42],[3.1,12],[3.7,2]]},60,
  saut=[[0,0],[2.5,0],[3.1,39],[3.74,0],[5,0]],tangage={'g':[[0,0],[2.2,0],[2.48,-26],[2.7,-30],[3.2,-10],[4,-16],[5,-16]],'d':[[0,-14],[1.2,-12],[1.6,8],[2.5,10],[3,-14],[3.7,-20],[3.9,0],[5,0]]}))

P=[[0,-6],[.35,-30],[.6,-110],[1,-204],[2,-226],[2.4,-240],[2.95,-330],[3.3,-510],[3.8,-800],[4.15,-924],[4.4,-940],[5,-966]]
fig('double-boucle-pique',['Tourne à gauche','Tourne à droite'],"Le même appel que la boucle piqué, avec deux tours serrés.",
 "Sache faire la boucle piqué et le double salchow, réceptions tenues.",
 [("Passe le trois","Sur le pied [d], passe d'avant en arrière et bloque les épaules.",("Reste derrière",None,0,None,"Près de la trace."),("Avant, puis arrière","change",3,"avant","Carre dedans avant, puis dehors arrière."),"Un bras devant, un bras derrière."),
  ("Va chercher droit derrière","Plie bien le genou [d] et allonge la jambe [g] dans l'axe de ta trace.",("S’allonge derrière",None,0,None,"Droit derrière, sans contourner."),(AR,"ext",3,"milieu","Carre extérieure (dehors), genou très plié."),"Bras [g] devant, bras [d] sur le côté."),
  ("Pique et fais passer le pied [d]","Pique la pointe [ge], puis fais glisser le pied [d] et monte-le devant toi.",("Pique la pointe",None,1,"avant","Reste fixe : tu montes dessus."),("Glisse, puis monte devant","ext",2,"milieu","Pointe tirée vers le haut."),"Les bras montent devant. Ne te tourne pas vers l'avant avant de décoller."),SERRE]+DBL,
 anim(5,[[0,0],[.5,-24],[1,-40],[2,-58],[3,-66],[4,-72],[5,-100]],[[0,92],[1,72],[2,72],[2.4,84],[2.9,46],[3,44],[4,46],[5,50]],P,
  [[0,80,13,1,8,-3,0],[.35,82,11,1,5,-1,0],[.6,92,7,1,0,0,0],[1,80,13,1,-7,-2,0],[2,75,15,1,-7,-3,0],[2.3,72,16,.9,-4,-6,0],[2.7,84,10,.4,0,0,0],[2.95,103,3,.2,0,0,0],[3.5,102,2,.7,0,0,0],[4.12,94,5,1,0,0,0],[4.45,73,17,1,-6,-4,0],[5,79,14,1,-8,-3,0]],
  {'d':{'att':[[0,1],[2.66,1],[2.88,0],[3.9,0],[4.15,1]],'cap':[[0,0],[.35,-22],[.6,-120],[.85,-212],[1,-220],[2,-238],[2.4,-244],[2.75,-268],[2.9,-310],[4.1,-934],[4.2,-936],[5,-974]],'av':[[0,0],[.3,0],[.45,-7],[.75,-7],[.95,0]],LE:[[0,0,8,0],[2.6,6,9,0],[2.95,36,10,0],[3.2,28,8,0],[3.5,6,6,0],[4.15,0,4,0]]},
   'g':{LE:[[0,-40,-9,-24],[.4,-16,-12,-14],[.8,-16,-12,-14],[1.3,-70,-9,-20],[2,-72,-9,-14],[2.3,-77,-9,-8],[2.95,2,-9,0],[3.2,10,-13,0],[3.5,28,-3,12],[3.92,28,-4,12],[4.09,27,-11,6],[4.27,10,-21,0],[4.45,-24,-18,-16],[4.75,-66,-11,-24],[5,-76,-10,-24]],'plante':(2.28,2.95,13)}},
  [[0,100,-10,35,-8,10],[.6,70,-8,50,-8,12],[1,40,-8,96,-8,10],[2,35,-8,96,-8,10],[2.5,40,-14,60,-14,25],[2.95,22,0,22,0,45],[3.25,18,-15,18,-15,98],[4,18,-15,18,-15,98],[4.45,80,-3,80,-3,12],[5,86,-2,86,-2,6]],
  [[0,-10],[.35,-60],[.6,-122],[1,-186],[2,-210],[2.4,-232],[2.95,-330],[3.3,-512],[3.8,-802],[4.15,-918],[4.4,-932],[5,-956]],{'d':[[0,2.72],[4.13,5]],'g':[[2.28,2.95]]},
  {'d':[[2.72,1],[2.95,34],[3.2,30],[3.5,8],[4.08,2]],'g':[[0,14],[.5,9],[1,10],[2,9],[2.95,4],[3.2,10],[3.5,17],[4,16],[4.3,14],[4.7,17],[5,18]]},60,
  saut=[[0,0],[2.95,0],[3.53,39],[4.13,0],[5,0]],pointe={'g':[[2.28,2.95]]},
  tangage={'g':[[0,-10],[1.6,-14],[2.2,-34],[2.6,-38],[2.95,-52],[3.2,-34],[3.5,-10],[4.2,-14],[5,-16]],'d':[[0,0],[2.72,0],[2.95,12],[3.4,-12],[4.08,-20],[4.3,0],[5,0]]}))

P=[[0,0],[.2,-45],[.5,-225],[1,-530],[2,-1150],[2.5,-1410],[3,-1630],[4,-2210],[5,-2800],[5.25,-2890],[5.6,-2930],[6,-2978]]
G=[k/10 for k in range(0,53)]
fig('pirouette-combinee',['Tourne à gauche','Tourne à droite'],"Enchaîner plusieurs positions et un changement de pied sans arrêter la rotation.",
 "Sache faire la pirouette allongée et la pirouette assise changée de pied.",
 [("Commence allongée","Entre comme pour la pirouette allongée et stabilise-toi.",("Tourne sur place","int",3,"avant","Jambe tendue, sur l'avant arrondi de la lame."),("Tendu derrière",None,0,None,"À hauteur de hanche."),"Buste à l'horizontale, bras ouverts.","Cette suite est un exemple composé à partir des fiches de chaque position. D'autres suites sont possibles."),
  ("Passe assis","Plie le genou [g] pendant que la jambe [d] passe par le côté jusque devant.",("Tourne sur place","int",3,"avant","Genou très plié."),("Passe devant",None,0,None,"Par le côté, puis tendu."),"Le buste se redresse, puis se penche en avant."),
  ("Change de pied","Pose la pointe [de] à côté, mets-y tout le poids et décolle le pied [g].",("Pousse, puis se lève","int",1,"avant","Tourne autour de l'autre."),("Prend le poids","ext",2,"avant","De la pointe à l'avant arrondi de la lame."),"Les bras s'ouvrent, puis se referment."),
  ("Rassieds-toi","Redescends sur le pied [d], genoux proches.",("Tendu devant",None,0,None,"Genoux proches."),("Tourne sur place","ext",3,"avant","Genou très plié, carre extérieure (dehors)."),"Buste penché en avant, bras devant."),
  ("Finis debout","Remonte sur la jambe [d] et croise le pied [g] devant.",("Croisé devant",None,0,None,"Contre l'autre jambe."),("Tourne sur place","ext",3,"avant","Jambe tendue."),"Buste droit, bras serrés. Au test, vise 4 tours sur chaque pied."),
  ("Sors","Bloque la rotation, ouvre la jambe [ge] derrière et recule.",("S’ouvre derrière",None,0,None,"Se tend."),(AR,"ext",3,"milieu","Longue courbe, genou souple."),"Ouvre les bras.")],
 anim(6,[[0,-2745],[5.2,-2745],[6,-2812]],[[0,0],[5.2,0],[5.5,42],[6,52]],P,
  [[0,103,71,0,0,-4,0],[.75,103,71,0,0,-4,0],[1.1,84,34,0,0,-8,0],[1.5,49,51,0,0,-28,0],[1.95,49,51,0,0,-28,0],[2.45,72,26,.4,0,-9,0],[2.95,73,24,1,0,-8,0],[3.4,49,51,1,0,-28,0],[3.95,49,51,1,0,-28,0],[4.45,96,10,1,0,-2,0],[4.8,100,3,1,0,0,0],[5.15,99,3,1,0,0,0],[5.5,81,13,1,-5,-3,0],[6,80,14,1,-8,-3,0]],
  {'g':{'att':[[0,1],[2.95,1],[3.2,0]],'cap':[[t,I(P,t)+7*min(1,max(0,t-1.9)*2)] for t in G],'lat':[[0,0],[1.95,0],[2.6,-11],[3.2,-14]],'av':Z(6,-5),LE:[[2.95,-4,-15,-8],[3.15,22,-42,-20],[3.38,40,-64,-40],[3.55,64,-58,-40],[3.75,80,-38,-24],[3.9,84,-10,0],[3.95,82,-9,0],[4.3,50,-10,4],[4.7,20,4,10],[5.1,19,4,10],[5.28,8,-15,0],[5.45,-16,-18,-10],[5.7,-54,-11,-20],[6,-68,-9,-22]]},
   'd':{'att':[[0,0],[2.4,0],[2.6,1]],'cap':[[t,I(P,t)-7] for t in G]+[[5.4,-2924],[5.6,-2940],[6,-2992]],'lat':[[0,14],[2.6,13],[2.9,9],[3.3,0],[6,0]],'av':[[0,-5],[5.2,-5],[5.45,0]],LE:[[0,-107,7,12],[.7,-107,7,12],[.95,-58,54,30],[1.2,14,76,24],[1.45,74,42,16],[1.65,85,14,14],[1.95,85,12,14],[2.15,56,48,24],[2.38,12,34,4],[2.55,0,15,-6]]}},
  [[0,90,-4,90,-4,6],[.75,90,-4,90,-4,6],[1.4,12,-10,12,-10,8],[1.95,8,-14,8,-14,8],[2.45,70,-8,70,-8,12],[3,60,-8,50,-8,16],[3.5,8,-14,8,-14,8],[3.95,8,-14,8,-14,8],[4.5,30,-18,30,-18,60],[4.85,20,-20,20,-20,95],[5.15,20,-20,20,-20,95],[5.5,80,-4,80,-4,12],[6,86,-2,86,-2,6]],
  P[:-2]+[[5.6,-2924],[6,-2970]],{'g':[[0,3]],'d':[[2.55,6]]},{'g':[[3,1],[3.2,10],[3.45,24],[3.95,22],[4.35,22],[4.7,17],[5.1,16],[5.4,12],[6,18]],'d':[[0,106],[.7,106],[.95,66],[1.2,46],[1.5,26],[1.95,22],[2.15,22],[2.38,8],[2.53,2]]},35,
  tangage={'d':[[0,-80],[.7,-80],[1.05,-30],[1.4,16],[1.95,24],[2.3,-8],[2.55,-14],[2.8,0],[6,0]],'g':[[0,0],[3,0],[3.35,10],[3.65,24],[3.95,24],[4.4,-10],[5.1,-26],[5.5,-10],[6,-16]]}))

C=[[0,0],[1,-80],[1.4,-122],[1.9,-140],[3.95,-140],[4,-1095],[5,-1184]]
P=[[0,0],[1,-86],[1.4,-152],[1.9,-296],[2.4,-446],[3,-706],[3.95,-1240],[4.3,-1284],[5,-1352]]
SP=[k/10 for k in range(19,40)]
fig('pirouette-sautee',['Tourne à gauche','Tourne à droite'],"Entrer en pirouette par un petit saut. L'app montre l'allongée sautée : tu pars d'un pied et tu tournes sur l'autre.",
 "Sache faire la pirouette allongée et la pirouette debout dehors arrière.",
 [("Tiens la carre, buste bas","Glisse sur le pied [g], genou très plié, sur une courbe qui se resserre vers la [ge].",(AV,"ext",3,"milieu","Porte tout le poids, carre extérieure (dehors)."),("Derrière",None,0,None,"Tendu."),"Poitrine basse, bras [g] devant.","Le règlement laisse le choix de la pirouette sautée. L'entrée peut aussi partir d'un trois dedans avant."),
  ("Balaie et saute","Le bras [g] balaie à plat vers la [ge], la jambe [d] suit et tu sautes par-dessus ta trace.",("Pousse, puis décolle","ext",3,"avant","Finit sur ses pointes."),("Contourne",None,0,None,"Suit le bras, à hauteur de hanche."),"Le buste reste bas."),
  ("Pose le pied [d]","Pose la pointe, puis l'avant arrondi de la lame.",("Monte peu à peu",None,0,None,"Comme dans un escalier en colimaçon."),("Tourne sur place","ext",3,"avant","Carre extérieure (dehors), genou souple."),"Buste parallèle à la glace, bras ouverts."),
  ("Tourne à l'horizontale","Tends la jambe d'appui et garde la ligne.",("Tendu derrière",None,0,None,"À hauteur de hanche."),("Tourne sur place","ext",3,"avant","Jambe tendue."),"Buste à plat, bras ouverts. Au test, vise 6 tours."),
  ("Sors","Redresse le buste, bloque la rotation et recule.",("Redescend derrière",None,0,None,"Reste tendu."),(AR,"ext",3,"milieu","Longue courbe, genou souple."),"Bras ouverts sur les côtés.")],
 anim(5,C,[[0,92],[1,78],[1.4,62],[1.9,46],[2.25,6],[2.5,0],[3.95,0],[4.25,44],[5,54]],P,
  [[0,76,42,0,8,-5,0],[.6,68,58,0,9,-8,0],[1.05,67,62,0,8,-8,0],[1.4,92,60,0,3,-6,0],[1.65,96,60,.5,0,-6,0],[1.88,90,62,1,0,-6,0],[2.15,72,66,1,0,-8,0],[2.7,100,70,1,0,-4,0],[3.65,102,70,1,0,-4,0],[4.0,92,42,1,-2,-3,0],[4.3,80,20,1,-6,-3,0],[5,80,14,1,-8,-3,0]],
  {'g':{'att':[[0,1],[1.4,1],[1.55,0]],'cap':[[0,0],[1,-80],[1.4,-126],[1.6,-180]],LE:[[0,0,0,0],[1.4,-4,-8,0],[1.65,-26,-15,-12],[1.9,-52,-13,-20],[2.3,-82,-10,-18],[2.8,-106,-7,-12],[3.65,-106,-7,-12],[3.95,-88,-9,-18],[4.4,-72,-10,-22],[5,-70,-10,-22]]},
   'd':{'att':[[0,0],[1.75,0],[1.9,1]],'cap':[[0,I(P,1.9)-7]]+[[t,I(P,t)-7] for t in SP]+[[4.1,-1272],[4.3,-1290],[5,-1364]],'av':[[0,-5],[3.95,-5],[4.2,0]],LE:[[0,-72,10,24],[.9,-80,14,26],[1.15,-66,44,40],[1.4,-14,66,30],[1.62,20,36,6],[1.9,0,5,-7]]}},
  [[0,24,-6,96,-10,8],[1,20,2,100,-8,8],[1.4,70,0,84,-4,8],[1.9,90,-4,88,-4,6],[3.65,90,-4,90,-4,6],[4.3,86,-4,86,-4,8],[5,86,-2,86,-2,6]],
  [[0,4],[1,-84],[1.4,-166],[1.9,-310],[2.4,-456],[3,-714],[3.95,-1246],[4.3,-1278],[5,-1342]],{'g':[[0,1.4]],'d':[[1.88,5]]},
  {'g':[[1.45,2],[1.65,16],[1.9,28],[2.3,58],[2.8,104],[3.65,104],[3.95,62],[4.4,26],[5,18]],'d':[[0,18],[.9,30],[1.15,48],[1.4,52],[1.62,24],[1.85,2]]},35,
  saut=[[0,0],[1.4,0],[1.64,18],[1.88,0],[5,0]],tangage={'g':[[0,0],[1.15,0],[1.38,-24],[1.7,-30],[2.3,-54],[2.8,-78],[3.65,-78],[4,-46],[4.4,-20],[5,-16]],'d':[[0,-22],[1,-34],[1.4,-14],[1.85,-20],[2.05,0],[5,0]]}))

P=[[0,0],[.2,-45],[.5,-220],[1,-520],[2,-1110],[3,-1700],[3.7,-2080],[3.95,-2182],[4.3,-2220],[5,-2288]]
fig('pirouette-cambree',['Tourne à gauche','Tourne à droite'],"Tourner debout, une jambe repliée haut derrière, hanches en avant et dos cambré.",
 "Sache faire la pirouette debout sur un pied, bien centrée. Échauffe le dos avant, et apprends la position avec un entraîneur.",
 [("Installe l'attitude","Tourne sur le pied [g] et plie la jambe [d] haut derrière toi.",("Tourne sur place","int",3,"avant","Jambe tendue, sur l'avant arrondi de la lame."),("Plié haut derrière",None,0,None,"Lame parallèle à la glace."),"Buste droit, bras en rond devant toi. Centre-toi d'abord."),
  ("Tourne le buste à l'opposé de la jambe","L'épaule [ge] tire vers l'arrière, à l'opposé de la jambe [de].",("Tourne sur place","int",3,"avant","Ne tombe pas sur la carre."),("Reste haut derrière",None,0,None,"Ne descend pas."),"Buste tourné vers la [ge], bras en rond."),
  ("Pousse les hanches devant","Avance les hanches au-delà de la pointe [ge].",("Tourne sur place","int",3,"avant","Jambe bien tendue."),("Reste haut derrière",None,0,None,"Ne descend pas."),"Le dos s'ouvre à partir des hanches, menton encore rentré."),
  ("Laisse partir la tête","Une fois les hanches en place, laisse la tête aller en arrière, en dernier.",("Tourne sur place","int",3,"avant","Reste centré."),("Reste haut derrière",None,0,None,"Ne descend pas."),"Dos cambré, bras en rond. Au test, vise 6 tours."),
  ("Remonte et sors","Redresse la tête et le buste, puis pose le pied [d] en arrière.",("S’ouvre derrière",None,0,None,"Quitte la glace et s'allonge."),(AR,"ext",3,"milieu","Longue courbe, genou souple."),"Bloque la rotation et ouvre les bras.","La sortie est peu détaillée par la source.")],
 anim(5,[[0,-2020],[4,-2020],[5,-2115]],[[0,0],[3.95,0],[4.3,46],[5,56]],P,
  [[0,101,5,0,0,0,0],[1,102,3,0,0,0,0],[2,102,0,0,0,2,0],[2.8,101,-16,0,0,11,0],[3.2,100,-40,0,0,14,0],[3.55,100,-42,0,0,14,0],[3.85,99,-8,0,0,4,0],[4.15,88,10,.6,0,0,8],[4.45,79,14,1,-7,-3,0],[5,80,14,1,-8,-3,0]],
  {'g':{'att':[[0,1],[4.05,1],[4.3,0]],'cap':P[:-3]+[[3.95,-2184],[4.2,-2206]],'av':Z(5,-5),LE:[[4.05,0,-8,0],[4.25,-16,-14,-6],[4.5,-50,-11,-20],[5,-70,-9,-22]]},
   'd':{'att':[[0,0],[3.95,0],[4.12,1]],'cap':[[0,-2200],[4.12,-2200],[5,-2296]],'lat':[[0,16],[4.15,16],[4.7,0]],LE:[[0,-44,20,36],[.6,-46,22,44],[2.2,-46,22,44],[3,-56,22,44],[3.55,-58,22,44],[3.8,-34,20,24],[4,-4,17,4],[4.12,0,16,0]]}},
  [[0,60,-10,60,-10,20],[.6,34,-4,34,-4,46],[2.8,34,0,34,0,46],[3.3,30,30,30,30,40],[3.6,30,30,30,30,40],[4,60,0,60,0,20],[4.3,82,-4,82,-4,10],[5,86,-2,86,-2,6]],
  [[t,h-(0 if t<=1 else 24 if t<=3 else 18 if t<=3.7 else 0)] for t,h in P[:-2]]+[[4.3,-2214],[5,-2278]],{'g':[[0,4.08]],'d':[[4.1,5]]},{'g':[[4.1,1],[4.5,12],[5,18]],'d':[[0,54],[.6,66],[3.55,68],[3.8,34],[4.06,3]]},35,
  tangage={'d':[[0,-60],[.6,-74],[3.55,-78],[3.8,-36],[4.08,0],[5,0]],'g':[[0,0],[4.1,0],[4.6,-14],[5,-16]]}).replace('perso:{',"perso:{zoom:1.1,nez:[[0,0],[2.9,0],[3.25,-38],[3.55,-38],[3.85,0],[5,0]],prise:{c:'d',k:[[0,0,1],[3.6,0,1],[3.95,0,0],[5,0,0]]},"))

C=[[0,180],[1,215],[1.7,236],[2,242],[3,262],[4,294]]
P=[[0,-8],[1,24],[1.3,12],[1.75,-32],[2,-28],[3,-8],[3.4,18],[4,98]]
fig('ina-bauer',['Pied gauche devant','Pied droit devant'],"Glisser de côté sur deux lames parallèles, une jambe pliée devant et l'autre tendue derrière.",
 "Sache faire le petit aigle et le croisé arrière. Travaille l'ouverture des hanches à la balustrade : si elle force sur tes genoux, arrête.",
 [("Prends de la vitesse en arrière","Après des croisés arrière, recule sur le pied [d].",("Prêt à s'ouvrir",None,0,None,"Derrière, au-dessus de la glace."),(AR,"int",3,"milieu","Porte le poids, carre intérieure (dedans)."),"Buste tourné vers le centre du cercle, bras ouverts."),
  ("Ouvre et pose le pied [g]","Ouvre la hanche et pose le pied [g] dans le sens du déplacement.",("Se pose devant","int",2,"milieu","Pointe vers l'avant de la trace."),("Reste derrière","int",2,"milieu","Pointe à l'opposé."),"Buste face au centre du cercle."),
  ("Charge la jambe avant","Plie bien le genou [g] et tends la jambe [d] derrière.",("Porte les deux tiers du poids","int",3,"milieu","Genou très plié, dans l'axe du pied."),("Glisse derrière","int",1,"milieu","Jambe tendue, lame parallèle à l'autre."),"Buste droit ou légèrement cambré, épaule [ge] tirée en arrière."),
  ("Reviens en arrière","Remets le poids sur le pied [d] et ramène l'autre.",("Se lève et se rapproche",None,0,None,"Revient à côté."),(AR,"int",3,"milieu","Reprend le poids."),"Bras ouverts.","La sortie n'est pas décrite par la source : elle est déduite.")],
 anim(4,C,[[0,70],[2,68],[4,60]],P,
  [[0,80,13,1,4,-3,0],[1,80,12,1,4,-3,0],[1.4,79,10,.85,0,-1,0],[1.8,74,3,.45,0,0,-8],[2.15,71,-4,.35,0,0,-10],[3,71,-4,.35,0,0,-10],[3.35,79,6,.8,0,0,0],[3.7,80,12,1,4,-2,0],[4,81,13,1,4,-3,0]],
  {'d':{'att':Z(4,1),'cap':[[0,0],[1,35],[1.4,46],[1.8,42],[2.1,46],[3,64],[3.4,90],[4,114]],'lat':[[0,0],[1.2,0],[1.8,46],[2.15,64],[3,64],[3.4,24],[3.65,0],[4,0]]},
   'g':{LE:[[0,8,-16,-8],[.6,-10,-18,-20],[1.1,-20,-26,-70],[1.5,4,-30,-92],[1.8,10,-32,-81],[2.1,10,-32,-79],[3,10,-32,-79],[3.25,8,-28,-70],[3.5,-4,-18,-36],[4,-6,-14,-10]]}},
  [b(0,OUV),[1.4,88,-2,88,-2,6],[3,90,2,90,0,5],b(4,OUV)],[[0,-18],[1,8],[1.4,-4],[1.8,-42],[2,-40],[3,-20],[3.4,6],[4,88]],{'d':[[0,4]],'g':[[1.52,3.22]]},{'d':0,'g':[[0,6],[.8,10],[1.3,8],[1.5,1],[3.25,1],[3.5,8],[4,6]]},180))

# ================================================================ lots 11 à 13 : 8e au 10e degré
for id_,co,titre,res,av_,buste,sens,P_,E_,LE_,err in (
 ('contre-rocking',['Sur le pied gauche','Sur le pied droit'],"Tourne vers le nouveau cercle","Un demi-tour sur un pied qui garde la même carre et change de cercle, en tournant à l'inverse du premier cercle.",
  "Sache faire les accolades avant et arrière.","Buste tourné vers l'extérieur du premier cercle, bras [g] devant, bras [d] derrière.","la [de]",
  [[0,6],[1,-8],[1.2,4],[1.5,56],[1.8,128],[2,144],[3,182]],[[0,26],[1,28],[1.3,42],[1.6,76],[1.9,116],[2.2,130],[3,162]],[[0,-52,12,20],[.7,-28,12,12],[1,-32,16,12],[1.25,-31,24,12],[1.5,-4,28,8],[1.8,28,9,2],[3,40,9,4]],1),
 ('rocker',['Sur le pied gauche','Sur le pied droit'],"Tourne vers l'intérieur","Un demi-tour sur un pied qui garde la même carre et change de cercle, en tournant dans le sens du premier cercle.",
  "Sache faire le contre-rocking et le trois dehors avant.","Buste tourné vers l'intérieur du premier cercle, bras [d] devant, bras [g] derrière.","la [ge]",
  [[0,-4],[1,-48],[1.25,-82],[1.5,-150],[1.8,-214],[2,-208],[3,-174]],[[0,-14],[1,-70],[1.25,-102],[1.5,-158],[1.8,-200],[2,-198],[3,-168]],[[0,-52,12,20],[.8,-20,14,14],[1.8,-16,14,10],[2.3,-26,13,12],[3,-46,12,18]],-1)):
    fig(id_,co,res,av_,
     [("Entre en dehors","Glisse sur le pied [g], genou souple, sur une courbe vers la [ge].",(AV,"ext",3,"milieu","Porte tout le poids, carre extérieure (dehors)."),("Derrière",None,0,None,"Au-dessus de la trace."),buste),
      (titre,"Juste sur l'axe entre les deux cercles, tends le genou et fais demi-tour vers "+sens+".",("Demi-tour, puis recule","ext",3,"avant","Reste sur la carre extérieure."),("Aide la rotation",None,0,None,"Reste près de l'autre."),"Les épaules tournent, puis se bloquent.","L'angle de la carre et du corps est en partie déduit."),
      ("Tiens la même carre","Recule sur un nouveau cercle, vers la [de].",(AR,"ext",3,"milieu","Toujours la carre extérieure (dehors)."),("Tendu",None,0,None,"Tranquille."),"Buste droit, épaules bloquées, bras ouverts.")],
     anim(3,[[0,0],[1,-36],[1.45,-46],[2,-32],[3,6]],[[0,66],[3,54]],P_,[[0,80,13,0,5,-3,0],[1,78,12,0,4,-2,0],[1.35,88,8,0,1,0,0],[1.65,90,7,0,1,0,0],[2.05,80,12,0,4,-1,0],[3,80,12,0,5,-2,0]],
      {'g':{'att':Z(3,1),'cap':[[0,0],[1,-35],[1.25,-42],[1.5,-44+90*err],[1.75,-40+180*err],[2,-32+180*err],[3,6+180*err]],'av':[[0,0],[1,0],[1.3,-7],[1.7,-7],[1.95,0]]},'d':{LE:LE_}},
      ([[0,34,-8,98,-8,10],[1,32,-8,100,-8,10]] if err>0 else [[0,100,-8,34,-8,10],[1,100,-8,32,-8,10]])+[[1.6,64,-8,64,-8,10],[2.2,84,-6,84,-6,8],[3,84,-6,84,-6,8]],E_,{'g':[[0,3]],'d':[]},{'g':0,'d':[[0,13],[.8,9],[2,9],[3,12]]},50,tangage={'d':[[0,-14],[1.2,-10],[1.8,-6],[3,-12]]}))

P=[[0,-6],[.45,-38],[.6,-68],[.75,-135],[1,-222],[1.6,-252],[2,-302],[2.3,-360],[2.7,-560],[3.2,-862],[3.6,-1028],[3.85,-1044],[4.2,-1050],[5,-1074]]
fig('double-boucle',['Tourne à gauche','Tourne à droite'],"Le même appel que la boucle, avec deux tours serrés et la réception sur le même pied.",
 "Sache faire la boucle et la double boucle piqué, réceptions tenues.",
 [("Prends la même entrée que la simple","Passe le trois dedans sur le pied [d] et laisse le pied [g] croisé devant.",("Vient croiser devant",None,0,None,"Reste près de l'autre."),("Demi-tour, puis recule","change",3,"avant","Carre dedans, puis dehors arrière."),"Garde le côté [g] devant, bras [d] en arrière."),
  ("Attends le crochet","Plie bien le genou [d] et laisse la trace se refermer.",("Reste croisé devant",None,0,None,"Ne bouge pas."),(AR,"ext",3,"milieu","Genou très plié, carre extérieure (dehors)."),"Buste gainé, bras [d] poussé vers l'arrière."),
  ("Monte puis serre","Déroule le pied [d] jusqu'à la pointe, monte, puis serre aussitôt.",("Monte, puis se serre",None,0,None,"Croisé contre l'autre jambe."),("Déroule, puis décolle","ext",3,"avant","Pousse jusqu'au bout de la lame."),"Le bras [d] passe par le bas et remonte, puis tout se serre.","Le vol et la réception sont repris des autres doubles."),
  ("Reçois sur le même pied","Pose la pointe [de], puis la lame, et plie le genou.",("Encore devant, puis s'ouvre",None,0,None,"Passe derrière ensuite."),(AR,"ext",3,"milieu","Pointe d'abord, puis la lame. Genou très plié."),"Bloque le buste."),
  ("Tiens la sortie","Reste sur la longue courbe arrière.",("Tendu derrière",None,0,None,"Loin derrière."),(AR,"ext",3,"milieu","Carre extérieure (dehors), genou souple."),"Buste droit, bras ouverts sur les côtés.")],
 anim(5,[[0,0],[.45,-30],[1,-52],[1.6,-82],[2,-128],[2.3,-150],[3.6,-152],[4,-156],[5,-184]],[[0,80],[1,58],[2,42],[2.3,32],[3.6,32],[4.1,46],[5,50]],P,
  [[0,80,13,1,7,-3,0],[.45,79,13,1,7,-2,0],[.6,84,10,1,4,0,0],[.75,91,7,1,0,0,0],[1.05,81,12,1,-6,-2,0],[1.65,71,17,1,-9,-4,0],[2,72,16,1,-7,-4,0],[2.3,102,4,.9,0,0,0],[3,102,3,.9,0,0,0],[3.55,95,5,1,0,0,0],[3.9,73,17,1,-6,-4,0],[4.3,77,15,1,-7,-4,0],[5,80,13,1,-8,-3,0]],
  {'d':{'att':[[0,1],[2.3,1],[2.5,0],[3.4,0],[3.6,1]],'cap':[[0,0],[.45,-32],[.58,-58],[.75,-140],[.92,-214],[1,-229],[1.6,-260],[2,-310],[2.3,-348],[2.5,-450],[3.5,-1050],[3.6,-1052],[4,-1057],[5,-1084]],'av':[[0,0],[.4,0],[.6,-7],[.82,-7],[1,0]],LE:[[0,0,8,0],[2.3,0,4,0],[2.9,-2,5,0],[3.6,0,4,0]]},
   'g':{LE:[[0,-54,-9,-24],[.4,-46,-11,-22],[.62,-18,-15,-12],[.82,8,-16,0],[1.05,30,-4,10],[1.6,34,0,12],[2,32,1,12],[2.3,31,2,12],[2.7,28,4,12],[3.45,28,3,12],[3.8,30,-2,12],[4.05,26,-6,8],[4.22,6,-19,-6],[4.42,-32,-16,-18],[4.7,-68,-11,-24],[5,-75,-10,-24]]}},
  [[0,40,-8,100,-8,10],[.75,44,-8,84,-8,12],[1,30,-8,100,-8,10],[2,30,-10,104,-16,10],[2.3,26,0,30,-4,45],[2.65,18,-14,18,-14,98],[3.45,18,-14,18,-14,98],[3.9,64,-6,64,-6,20],[4.3,82,-4,82,-4,10],[5,86,-2,86,-2,6]],
  [[0,-16],[.45,-52],[.75,-124],[1,-206],[1.6,-232],[2,-280],[2.3,-352],[2.7,-562],[3.2,-864],[3.6,-1022],[3.85,-1036],[4.2,-1042],[5,-1064]],{'d':[[0,2.3],[3.58,5]],'g':[]},{'d':[[0,0],[2.3,2],[2.9,4],[3.5,2]],'g':[[0,14],[.4,13],[.65,8],[1,12],[2,14],[2.3,32],[2.7,17],[3.6,15],[4,16],[4.25,14],[5,18]]},60,
  saut=[[0,0],[2.3,0],[2.93,38],[3.58,0],[5,0]],tangage={'d':[[0,0],[2.03,0],[2.28,-26],[2.9,-24],[3.52,-20],[3.75,0],[5,0]],'g':[[0,-14],[.65,-4],[1,-10],[2.3,-8],[2.7,-14],[3.6,-14],[4.2,-10],[5,-16]]}))

P=[[0,4],[1,-22],[2,-74],[2.3,-114],[2.6,-270],[2.95,-420],[3.2,-444],[4,-462],[5,-490]]
fig('thoren',['Tourne à gauche','Tourne à droite'],"Partir comme pour une boucle et se recevoir sur l'autre pied, prêt à enchaîner un saut.",
 "Sache faire la boucle et le saut de valse.",
 [("Installe la position de boucle","Recule sur le pied [d], genou souple, l'autre pied légèrement croisé devant.",("Croisé devant",None,0,None,"Au ras de la glace."),(AR,"ext",3,"milieu","Porte tout le poids, carre extérieure (dehors)."),"Épaule [de] en arrière, bras [g] devant."),
  ("Plie et lève le pied avant","Plie bien le genou [d], tête au-dessus du talon.",("Se lève devant",None,0,None,"Quitte à peine la glace."),(AR,"ext",3,"milieu","La courbe se resserre."),"Les épaules s'ouvrent d'abord."),
  ("Saute et change de pied","Fais un petit saut, presque un tour, et prépare le pied [g] sous toi.",("Se prépare dessous",None,0,None,"Devient la jambe de réception."),("Pousse, puis passe derrière","ext",3,"avant","Finit sur ses pointes."),"Buste droit, bras près du corps."),
  ("Reçois sur le pied [g]","Pose le milieu de la lame et plie le genou.",(AR,"int",3,"milieu","Carre intérieure (dedans)."),("Derrière",None,0,None,"Au-dessus de la trace."),"Épaules alignées avec la trace, bras [g] devant, bras [d] derrière."),
  ("Enchaîne","Tiens la courbe : tu es placé pour un salchow ou un flip.",(AR,"int",3,"milieu","Genou souple."),("Tendu derrière",None,0,None,"Loin derrière."),"Buste droit, bras ouverts.")],
 anim(5,[[0,180],[1,152],[2,106],[2.3,92],[2.95,90],[4,72],[5,44]],[[0,60],[2,48],[2.3,42],[2.95,42],[4,52],[5,54]],P,
  [[0,80,13,1,-6,-3,0],[1,79,13,1,-7,-3,0],[1.8,72,16,1,-8,-4,0],[2.05,75,14,1,-6,-3,0],[2.3,101,4,.9,0,0,0],[2.65,100,4,.4,0,0,0],[2.93,94,6,0,0,0,0],[3.25,74,16,0,-4,-4,0],[4,79,14,0,-5,-3,0],[5,80,13,0,-5,-3,0]],
  {'d':{'att':[[0,1],[2.3,1],[2.45,0]],'cap':[[0,0],[1,-28],[2,-74],[2.3,-104],[2.5,-200]],LE:[[0,0,8,0],[2.3,0,6,0],[2.6,-10,15,8],[2.95,-34,15,16],[3.3,-66,11,22],[4,-74,10,24],[5,-76,10,24]]},
   'g':{'att':[[0,0],[2.75,0],[2.95,1]],'cap':[[0,-450],[2.95,-450],[4,-468],[5,-496]],LE:[[0,36,-3,8],[1,36,-2,8],[2,34,-2,12],[2.3,28,-5,8],[2.6,10,-12,0],[2.95,0,-6,0]]}},
  [[0,30,-8,96,-10,10],[1,30,-8,100,-10,10],[2,44,-12,90,-14,12],[2.35,40,-10,40,-10,45],[2.85,40,-10,60,-10,40],[3.3,32,-8,100,-8,10],[4,40,-8,98,-8,10],[5,60,-8,90,-8,10]],
  [[0,22],[1,0],[2,-70],[2.3,-120],[2.6,-274],[2.95,-412],[3.2,-430],[4,-446],[5,-476]],{'d':[[0,2.3]],'g':[[2.94,5]]},{'d':[[2.35,1],[2.6,10],[2.95,16],[3.4,17],[5,18]],'g':[[0,7],[1,8],[2,14],[2.3,18],[2.6,8],[2.9,2]]},60,
  saut=[[0,0],[2.3,0],[2.62,15],[2.94,0],[5,0]],tangage={'d':[[0,0],[2.05,0],[2.28,-24],[2.7,-22],[3.3,-16],[5,-16]],'g':[[0,-8],[2,-6],[2.6,-14],[2.92,-8],[3.1,0],[5,0]]}))

C=[[0,180],[1,150],[1.5,118],[2,62],[2.4,20],[3.95,20],[4,-935],[5,-1010]]
P=[[0,-4],[1,-36],[1.3,-126],[1.6,-222],[2,-288],[2.4,-352],[2.6,-412],[3,-565],[3.95,-1070],[4.3,-1112],[5,-1180]]
fig('pirouette-attitude',['Tourne à gauche','Tourne à droite'],"Tourner debout, buste droit, une jambe levée et pliée derrière à hauteur de hanche.",
 "Sache faire la pirouette debout sur un pied et l'arabesque avant. Elle prépare la pirouette cambrée.",
 [("Prends l'élan","Recule sur le pied [d], genou bien plié, sur une courbe vers la [ge].",("Prêt à avancer",None,0,None,"Près de l'autre."),(AR,"ext",3,"milieu","Porte tout le poids, carre extérieure (dehors)."),"Buste enroulé vers la [de], bras armés."),
  ("Avance sur le dehors [g]","Pose le pied [g] vers l'avant sur une courbe qui se resserre.",("Avance","ext",3,"milieu","Carre extérieure (dehors)."),("Se tend derrière",None,0,None,"Quitte la glace."),"Buste droit, bras [g] devant."),
  ("Ouvre le bras et monte","Le bras [g] pousse vers la [ge], tu te redresses et la jambe [d] s'élève derrière.",("Petit trois, puis tourne","change",3,"avant","Carre dehors, puis dedans arrière."),("S’élève derrière",None,0,None,"Pas sur le côté."),"Le bras [d] monte en arrondi au-dessus de la tête."),
  ("Tourne en attitude","Garde le genou et le pied [d] à la même hauteur.",("Tourne sur place","int",3,"avant","Sur l'avant arrondi de la lame, jambe tendue."),("Plié derrière",None,0,None,"À plat, comme posé sur une table."),"Buste droit, bras [d] arrondi en haut, bras [g] ouvert. Au test, vise 6 tours."),
  ("Sors","Pose le pied [d] en arrière et ouvre les bras.",("S’ouvre derrière",None,0,None,"Se tend."),(AR,"ext",3,"milieu","Longue courbe, genou souple."),"Buste droit, rotation bloquée.")],
 anim(5,C,[[0,70],[1,66],[1.9,56],[2.4,8],[2.6,0],[3.95,0],[4.3,44],[5,54]],P,
  [[0,79,14,1,-6,-3,0],[1,75,16,1,-5,-4,0],[1.35,76,15,.4,3,-4,0],[1.65,75,15,0,8,-4,0],[2,78,14,0,8,-3,0],[2.5,97,8,0,0,0,0],[2.9,103,6,0,0,2,0],[3.65,103,6,0,0,2,0],[3.95,97,8,0,0,0,2],[4.3,81,13,.95,-5,-3,2],[5,80,14,1,-8,-3,0]],
  {'g':{'att':[[0,0],[1.05,0],[1.25,1],[4.05,1],[4.3,0]],'cap':[[0,-212],[1.2,-216],[1.5,-242],[2,-299],[2.4,-356],[2.6,-424],[3,-580],[3.95,-1085],[4.2,-1108]],'av':[[0,32],[1.25,30],[1.7,0],[2,0],[2.4,-5],[4,-5]],LE:[[0,8,-15,-4],[.6,2,-17,-14],[1.05,-30,-20,-66],[1.25,-10,-14,-50],[4.05,0,-10,0],[4.3,-14,-16,-8],[4.6,-52,-11,-20],[5,-68,-9,-22]]},
   'd':{'att':[[0,1],[1.25,1],[1.5,0],[4,0],[4.2,1]],'cap':[[0,0],[1,-30],[1.4,-44],[4.2,-1120],[5,-1190]],'av':[[0,0],[1,0],[1.4,14]],'lat':[[0,0],[1,0],[1.4,8],[4.2,12],[4.7,0]],LE:[[1.3,-30,14,30],[1.6,-60,12,24],[2,-66,13,28],[2.4,-60,22,44],[2.8,-52,30,56],[3.65,-52,30,56],[3.9,-34,20,30],[4.07,-8,16,4],[4.2,0,14,0]]}},
  [[0,30,-8,100,-10,10],[1,26,-10,104,-14,10],[1.6,18,-2,100,-8,8],[2.1,24,-2,96,-8,8],[2.6,86,-2,60,30,16],[2.95,92,-2,34,62,28],[3.65,92,-2,34,62,28],[4.3,86,-4,86,-4,8],[5,86,-2,86,-2,6]],
  [[0,14],[1,-10],[1.3,-104],[1.6,-206],[2,-286],[2.4,-362],[2.6,-428],[3,-575],[3.95,-1078],[4.3,-1106],[5,-1170]],{'d':[[0,1.38],[4.18,5]],'g':[[1.22,4.08]]},
  {'g':[[0,2],[.6,3],[1.1,3],[4.1,1],[4.5,12],[5,18]],'d':[[1.4,2],[1.7,14],[2,18],[2.4,46],[2.8,72],[3.65,72],[3.9,30],[4.12,5]]},35,
  tangage={'d':[[0,0],[1.4,-4],[1.7,-16],[2,-26],[2.4,-60],[2.8,-82],[3.65,-82],[3.9,-34],[4.15,0],[5,0]],'g':[[0,0],[4.1,0],[4.6,-14],[5,-16]]}).replace('perso:{',"perso:{zoom:1.15,prise:{c:'d',k:[[0,0,0],[1.9,0,0],[2.6,0,1],[3.7,0,1],[4,0,0],[5,0,0]]},"))

C=[[0,2],[1,-10],[2,-16],[3.2,-20],[4,-24],[5,-46]]
P=[[0,-6],[.3,-62],[.6,-156],[1,-190],[1.55,-197],[2,-208],[2.35,-246],[2.78,-288],[3.2,-346],[3.5,-370],[4,-382],[5,-402]]
fig('demi-flip-ecarte',['Tourne à gauche','Tourne à droite'],"Un demi-flip avec un grand écart en l'air.",
 "Sache faire le demi-flip et le mohawk dedans avant ouvert. Travaille le grand écart au sol.",
 [("Entre en ligne droite","Fais un mohawk presque sans courbe, puis recule sur le pied [g].",("Se pose et recule","int",3,"milieu","Carre intérieure (dedans)."),("S’étend derrière",None,0,None,"Quitte la glace après le mohawk."),"Buste droit, bras ouverts sur les côtés."),
  ("Pique loin et plie","Pique la pointe [de] loin derrière et ramasse-toi.",("Recule et revient vers toi","int",2,"milieu","Genou très plié."),("Pique la pointe",None,1,"avant","Loin derrière, dans l'axe."),"Bras rapprochés, prêt à te détendre."),
  ("Ouvre le grand écart","Lance le pied [g] devant et l'autre derrière, presque en même temps.",("Lancé vers l'avant de la trace",None,0,None,"Pointe vers le haut."),("Lancé derrière",None,0,None,"Presque en même temps."),"Tourne vers la [ge], buste droit, bras ouverts."),
  ("Reçois et repars en avant","Touche avec la pointe [ge], puis glisse sur le pied [d].",("Touche la pointe",None,2,"avant","Pousse aussitôt."),("Se pose et glisse","int",2,"milieu","Prend le relais, carre intérieure (dedans)."),"Buste droit, bras ouverts."),
  ("Tiens la sortie","Glisse sur le pied [d], genou souple.",("Derrière",None,0,None,"Tendu."),(AV,"int",3,"milieu","Courbe vers la [ge]."),"Bras ouverts sur les côtés.","Beaucoup ajoutent un trois dedans pour absorber l'élan.")],
 anim(5,C,[[0,70],[1,66],[1.6,62],[2.35,50],[3.2,46],[4,54],[5,56]],P,
  [[0,79,13,1,2,-3,0],[.4,80,11,.7,0,-1,0],[.65,81,11,.1,0,-1,0],[1,80,13,0,-2,-3,0],[1.6,71,20,.05,-2,-6,0],[1.95,71,20,.5,0,-6,0],[2.33,102,6,1,0,0,0],[2.78,101,10,.5,0,0,0],[3.2,95,7,0,0,0,0],[3.55,82,11,.4,1,-1,0],[3.95,76,15,1,4,-3,0],[5,80,13,1,5,-3,0]],
  {'g':{'att':[[0,0],[.32,0],[.5,1],[1.75,1],[2.05,0]],'cap':[[0,-186],[1,-192],[2,-198]],'av':[[0,34],[.5,30],[.9,0]],'lat':[[0,-3],[1.4,-2],[1.9,-8]],LE:[[0,-16,-17,-40],[.3,-20,-26,-80],[.5,-8,-18,-40],[1.75,2,-11,0],[2.05,6,-14,-4],[2.35,14,-24,-30],[2.6,20,-66,-62],[2.78,20,-84,-70],[2.95,20,-68,-62],[3.2,8,-9,-6],[3.45,-14,-15,-6],[3.8,-58,-13,-22],[5,-66,-10,-26]],'plante':(3.2,3.52,13)},
   'd':{'att':[[0,1],[.5,1],[.7,0],[3.5,0],[3.8,1]],'cap':[[0,0],[.5,-4],[.7,-60],[3.55,-380],[4,-386],[5,-408]],'av':[[0,0],[.25,0],[.55,22]],LE:[[.5,26,16,60],[.8,6,18,36],[1,-34,14,16],[1.3,-60,10,6],[1.58,-60,8,3],[2.35,-6,8,2],[2.6,-22,62,60],[2.78,-24,84,78],[2.95,-20,64,60],[3.2,4,18,8],[3.45,26,16,0],[3.6,18,14,0]],'plante':(1.58,2.35,13)}},
  [b(0,OUV),[1,70,-8,84,-8,10],[1.7,44,-14,60,-14,20],[2.35,70,4,70,4,10],[2.78,90,10,90,10,4],[3.2,84,0,84,0,8],b(5,OUV)],
  [[0,-10],[.3,-72],[.6,-150],[1,-180],[1.55,-188],[2,-206],[2.35,-248],[2.78,-290],[3.2,-344],[3.5,-364],[4,-374],[5,-392]],{'d':[[0,.6],[1.58,2.35],[3.5,5]],'g':[[.46,1.95],[3.2,3.54]]},
  {'g':[[0,5],[.4,2],[2.05,2],[2.35,6],[2.6,32],[2.78,42],[2.95,30],[3.2,2],[3.6,5],[3.9,14],[5,18]],'d':[[.62,2],[.9,12],[1.2,9],[1.55,3],[2.38,3],[2.6,30],[2.78,42],[2.95,30],[3.2,8],[3.48,2]]},60,
  saut=[[0,0],[2.35,0],[2.78,28],[3.2,0],[5,0]],pointe={'g':[[3.2,3.54]],'d':[[1.58,2.35]]},
  tangage={'g':[[0,0],[2,0],[2.35,-10],[2.78,16],[3,-10],[3.2,-40],[3.5,-46],[3.9,-20],[5,-16]],'d':[[0,0],[.65,-4],[1.1,-20],[1.55,-44],[2.33,-54],[2.6,-34],[2.78,-36],[3.1,-16],[3.45,0],[5,0]]}))

FIN2=("Reçois et tiens","Pose la pointe, puis la lame, plie le genou et tiens la courbe.",("S’ouvre et se tend derrière",None,0,None,"Loin derrière."),(AR,"ext",3,"milieu","Pointe d'abord, puis la lame. Carre extérieure (dehors)."),"Bloque le buste et ouvre les bras.")
CIS=("Monte en ciseaux","Passe au-dessus de la pointe [de], referme les jambes et monte.",("Quitte la glace","change",1,"milieu","Vient se croiser devant."),("Pique, puis décolle",None,2,"avant","Pointe droite : elle sert de levier."),"Les bras montent, puis se serrent.","Appel repris du saut simple, vol repris des autres doubles. À faire confirmer.")
SER2=("Serre vite","Garde l'axe sur le côté [d], le pied [g] croisé devant.",("Croisé devant",None,0,None,"Pieds serrés, chevilles fléchies."),("Sous toi",None,0,None,"C'est l'axe."),"Bras serrés devant la poitrine.")
fig('double-flip',['Tourne à gauche','Tourne à droite'],"Le même appel que le flip, avec deux tours serrés.","Sache faire le flip et la double boucle, réceptions tenues.",
 [("Prends la même entrée que le simple","Fais un trois presque droit sur le pied [g], puis recule en ligne.",("Demi-tour, puis recule","change",3,"avant","Carre dehors, puis dedans arrière."),("Tendu derrière",None,0,None,"Dans l'axe."),"Bras [g] devant, bras [d] derrière, buste bloqué."),
  ("Pique loin derrière","Plie bien le genou [g] et pique la pointe [de] droit derrière toi.",(AR,"int",3,"milieu","Carre intérieure (dedans), genou très plié."),("Pique la pointe",None,1,"avant","Loin derrière, dans l'axe."),"Buste droit."),CIS,SER2,FIN2],pique(False,1))
fig('double-lutz',['Tourne à gauche','Tourne à droite'],"Le même appel que le lutz, avec deux tours serrés.","Sache faire le lutz et le double flip, réceptions tenues.",
 [("Prends la même entrée que le simple","Recule longtemps sur la carre dehors du pied [g], presque en ligne droite.",(AR,"ext",3,"milieu","Pression côté petit orteil."),("Se lève derrière",None,0,None,"Tendu."),"Buste très droit, un bras devant, un bras derrière."),
  ("Pique en croisant","Plie bien le genou [g] et pique la pointe [de] derrière, en travers de ta trace.",(AR,"ext",3,"milieu","Reste sur le dehors jusqu'au bout."),("Pique la pointe",None,1,"avant","Loin derrière, croisée."),"Bras [g] devant, bras [d] derrière, buste gainé."),CIS,SER2,FIN2],pique(True,1))

P=[[0,-6],[1,-18],[1.6,-4],[2,12],[2.3,-8],[2.6,-130],[3.1,-320],[3.4,-346],[4,-358],[5,-382]]
fig('walley',['Tourne à gauche','Tourne à droite'],"Sauter d'une carre dedans arrière en tournant contre la courbe, réception sur le même pied.",
 "Sache faire la boucle et le contre-rocking, et changer de carre en arrière sur un pied.",
 [("Recule en dehors","Recule sur le pied [d], genou souple, carre extérieure (dehors).",("Derrière",None,0,None,"Ou un peu sur le côté."),(AR,"ext",3,"milieu","Porte tout le poids."),"Buste droit, bras tournés vers la [de]."),
  ("Change pour le dedans et plie","Passe sur la carre dedans et plie bien le genou [d].",("Reste derrière",None,0,None,"Tranquille."),(AR,"int",3,"milieu","Carre intérieure (dedans) : la courbe change de côté."),"Buste tourné à fond vers la [de], au-dessus du pied [d]."),
  ("Claque et saute","Tourne d'un coup vers la [ge] et déroule le pied [d] jusqu'à la pointe.",("Se rapproche",None,0,None,"Près de l'autre."),("Déroule, puis décolle","int",3,"avant","Pousse jusqu'au bout de la lame."),"Les bras se serrent, l'axe reste sur le côté [d]."),
  ("Reçois sur le même pied","Pose la pointe [de], puis la lame, et plie le genou.",("S’ouvre derrière",None,0,None,"Passe derrière toi."),(AR,"ext",3,"milieu","Carre extérieure (dehors), genou très plié."),"Bloque le buste et ouvre les bras."),
  ("Tiens la sortie","Reste sur la longue courbe arrière.",("Tendu derrière",None,0,None,"Loin derrière."),(AR,"ext",3,"milieu","Genou souple."),"Buste droit, bras ouverts sur les côtés.")],
 anim(5,[[0,180],[.6,164],[1,160],[1.6,166],[2,180],[2.3,188],[3.1,188],[4,176],[5,150]],[[0,62],[2,54],[2.3,44],[3.1,42],[4,52],[5,54]],P,
  [[0,80,13,1,-5,-3,0],[.9,80,12,1,-3,-3,0],[1.5,74,15,1,3,-4,0],[2,71,17,1,4,-4,0],[2.3,102,4,.95,0,0,0],[2.7,102,3,1,0,0,0],[3.06,94,5,1,0,0,0],[3.4,73,17,1,-6,-4,0],[4,78,14,1,-8,-3,0],[5,80,13,1,-8,-3,0]],
  {'d':{'att':[[0,1],[2.3,1],[2.5,0],[2.9,0],[3.1,1]],'cap':[[0,0],[.6,-16],[1,-20],[1.6,-14],[2,0],[2.2,0],[2.32,-20],[2.5,-90],[3.1,-352],[4,-364],[5,-390]],LE:[[0,0,8,0],[2.3,0,5,0],[3.1,0,4,0]]},
   'g':{LE:[[0,-38,-14,-18],[1,-36,-16,-18],[2,-34,-17,-18],[2.3,-14,-14,-10],[2.55,8,-12,0],[2.75,22,-5,6],[3,22,-8,6],[3.2,10,-19,0],[3.4,-24,-18,-16],[3.7,-66,-11,-24],[5,-76,-10,-24]]}},
  [[0,40,-8,96,-8,10],[1,30,-8,104,-8,10],[2,22,-8,112,-10,10],[2.3,40,-6,60,-6,30],[2.6,18,-14,18,-14,95],[2.95,24,-12,24,-12,75],[3.4,80,-3,80,-3,12],[5,86,-2,86,-2,6]],
  [[0,12],[1,8],[1.6,26],[2,48],[2.3,4],[2.6,-136],[3.1,-316],[3.4,-338],[4,-350],[5,-372]],{'d':[[0,2.3],[3.09,5]],'g':[]},{'d':[[0,0],[2.3,2],[2.7,4],[3.05,2]],'g':[[0,11],[2,11],[2.3,8],[2.75,14],[3.05,14],[3.4,14],[3.7,17],[5,18]]},60,
  saut=[[0,0],[2.3,0],[2.7,25],[3.09,0],[5,0]],tangage={'d':[[0,0],[2.03,0],[2.28,-26],[2.7,-28],[3.04,-20],[3.25,0],[5,0]],'g':[[0,-10],[2,-10],[2.7,-18],[3.4,-14],[5,-16]]}))

C=[[0,0],[1,28],[1.7,44],[2.3,40],[3,16],[4,-20]]
P=[[0,6],[1,34],[1.6,62],[2,86],[2.35,128],[2.7,186],[3,204],[4,168]]
fig('choctaw',['Départ pied gauche','Départ pied droit'],"Changer en un pas de pied, de sens, de carre et de cercle : la trace dessine un S.",
 "Sache faire les mohawks dehors avant et dedans avant.",
 [("Entre en dedans","Glisse sur le pied [g], genou souple, sur une courbe vers la [de].",(AV,"int",3,"milieu","Porte tout le poids, carre intérieure (dedans)."),("Derrière",None,0,None,"Au-dessus de la glace."),"Buste tourné vers la hanche [de], un bras devant, un bras derrière."),
  ("Tourne le haut du corps","Amène le pied [d] devant, ouvert en triangle avec l'autre.",(AV,"int",3,"milieu","La courbe revient vers la ligne."),("Passe devant, ouvert",None,0,None,"Prêt à se poser."),"Le buste se tourne vers la hanche [ge] avant le pas, les bras changent de côté."),
  ("Pose le pied [d]","Pose le pied [d] en arrière en traversant la ligne, et penche-toi sur le nouveau cercle.",("Quitte la glace","int",1,"milieu","Pousse, puis se lève."),("Se pose et recule","ext",3,"milieu","Prend le poids, carre extérieure (dehors)."),"Buste bloqué, tourné vers la hanche [ge]."),
  ("Tiens la nouvelle carre","Recule sur le pied [d], sur une courbe de l'autre côté.",("Derrière",None,0,None,"Juste au-dessus de la glace."),(AR,"ext",3,"milieu","Carre extérieure (dehors), genou souple."),"Buste gainé, épaule [ge] ouverte, bras ouverts.")],
 anim(4,C,[[0,66],[4,56]],P,[[0,79,14,0,-6,-3,0],[1,79,13,0,-6,-3,0],[2,79,13,0,-3,-2,0],[2.4,79,12,.5,0,-1,0],[2.75,78,13,1,-3,-2,0],[3.1,79,13,1,-6,-3,0],[4,80,13,1,-7,-3,0]],
  {'g':{'att':[[0,1],[2.5,1],[2.8,0]],'cap':[[0,0],[1,27],[1.7,44],[2.3,46],[2.6,66],[2.8,110]],'av':[[0,0],[2.1,0],[2.55,20],[2.8,24]],'lat':[[0,0],[2.2,0],[2.6,-5]],LE:[[2.5,-18,-16,-40],[2.8,-34,-18,-26],[3.2,-52,-13,-20],[4,-60,-10,-20]]},
   'd':{'att':[[0,0],[2.1,0],[2.35,1]],'cap':[[0,218],[2.35,218],[3,196],[4,160]],'av':[[0,34],[2.35,34],[2.7,22],[3.1,0]],'lat':[[0,4],[2.4,4],[2.8,0]],LE:[[0,-58,10,22],[.8,-44,14,22],[1.3,-6,22,40],[1.7,8,28,80],[2.1,-20,34,104],[2.35,-16,26,92]]}},
  [[0,90,-8,40,-8,10],[1,96,-8,34,-8,10],[1.9,50,-8,80,-8,12],[2.5,40,-8,92,-8,12],[3.1,74,-5,84,-5,8],[4,84,-5,84,-5,8]],
  [[0,22],[1,56],[1.6,52],[2,60],[2.35,96],[2.7,152],[3,172],[4,142]],{'g':[[0,2.62]],'d':[[2.32,4]]},{'g':[[2.65,1],[3.1,10],[3.5,9],[4,9]],'d':[[0,14],[.8,11],[1.4,6],[2,5],[2.28,2]]},150,
  tangage={'d':[[0,-14],[1.2,-2],[2.2,0],[4,0]],'g':[[0,0],[2.6,0],[3.2,-14],[4,-14]]}))

C=[[0,0],[1,24],[2,55],[3,92],[4,122]]
fig('araignee',['Appui pied gauche','Appui pied droit'],"Le dedans Giletti, buste couché au ras de la glace, bras écartés.",
 "Sache tenir le dedans Giletti. L'effort est important pour le genou et le dos.",
 [("Entre comme pour le cygne","Glisse sur le pied [g], genou souple, sur une courbe vers la [de].",(AV,"int",3,"milieu","Porte tout le poids, carre intérieure (dedans)."),("Derrière",None,0,None,"Au-dessus de la glace."),"Buste droit, bras ouverts sur les côtés.","L'entrée n'est pas décrite par la source : elle est déduite."),
  ("Descends et croise","Plie bien le genou [g] et allonge la jambe [d] derrière, en travers de ta trace.",(AV,"int",3,"milieu","Genou très plié."),("Se croise derrière",None,0,None,"Tendu, au ras de la glace."),"Le buste commence à se pencher, les bras descendent.","La source dit seulement « croisée ». Derrière est une déduction."),
  ("Couche-toi vers la glace","Descends le buste très bas et écarte les bras.",(AV,"int",3,"milieu","Porte le poids : les mains ne font qu'effleurer."),("Croisé loin derrière",None,0,None,"Tendu."),"Buste couché vers l'avant, mains au ras de la glace."),
  ("Remonte","Redresse le buste, pousse dans le genou [g] et ramène le pied [d].",(AV,"int",2,"milieu","Le genou se tend peu à peu."),("Revient à côté","plat",2,"milieu","Se pose en douceur."),"Bras ouverts.","La remontée est déduite.")],
 anim(4,C,[[0,66],[4,54]],C,[[0,80,11,0,-5,-3,0],[.8,78,12,0,-6,-3,0],[1.5,60,20,0,-7,-13,0],[2,54,48,0,-7,-20,0],[2.4,50,76,0,-6,-24,0],[3,50,76,0,-6,-24,0],[3.4,62,38,0,-6,-15,0],[3.7,76,14,.1,-4,-5,2],[4,85,10,.45,-1,-1,7]],
  {'g':{'att':Z(4,1),'cap':C},'d':{LE:[[0,-58,10,22],[.8,-62,8,22],[1.3,-70,-6,26],[1.8,-74,-22,34],[3,-74,-26,34],[3.4,-54,0,22],[3.75,-16,14,6],[4,0,15,0]]}},
  [b(0,OUV),[1.4,80,-14,80,-14,6],[2,64,-36,64,-36,6],[2.4,62,-46,62,-46,6],[3,62,-46,62,-46,6],[3.5,80,-12,80,-12,8],b(4,OUV)],C,{'g':[[0,4]],'d':[[3.92,4]]},{'g':0,'d':[[0,13],[1,11],[1.8,8],[3,8],[3.4,8],[3.9,1]]},120,
  tangage={'d':[[0,-14],[1.8,-24],[3,-24],[3.7,-4],[4,0]]}))

C=[[0,180],[1,150],[1.6,130],[2,118],[3,88],[4,58]]
P=[[0,0],[1,-32],[1.35,-72],[1.75,-140],[2,-153],[3,-183],[3.3,-184],[3.7,-140],[4,-124]]
fig('grand-aigle',['Pied gauche devant','Pied droit devant'],"Glisser de côté sur deux pieds, talons face à face, le dos vers le centre du cercle.",
 "Sache faire le petit aigle et la fente Ina Bauer. L'ouverture vient des hanches : si elle force sur tes genoux ou tes chevilles, arrête.",
 [("Recule en dehors","Après des croisés arrière, recule sur le pied [d].",("Prêt à s'ouvrir",None,0,None,"Au-dessus de la glace."),(AR,"ext",3,"milieu","Porte le poids, carre extérieure (dehors)."),"Dos fort vers le cercle, bras [d] derrière."),
  ("Ouvre et pose le talon [g]","La jambe [g] s'ouvre comme une porte et se pose du talon vers la pointe.",("Se pose devant","ext",2,"milieu","Pointe dans le sens du déplacement."),("Mène derrière","ext",2,"milieu","Pointe à l'opposé."),"Dos au centre du cercle, bras ouverts."),
  ("Tiens le grand aigle","Tends les jambes et penche tout le corps vers le centre.",("Glisse devant","ext",2,"milieu","Carre extérieure (dehors)."),("Glisse derrière","ext",2,"milieu","Sur la même courbe que l'autre."),"Bassin rentré, fessiers serrés, bras ouverts."),
  ("Reviens en arrière","Remets le poids sur le pied [d] et lève l'autre.",("Se lève et se rapproche",None,0,None,"Revient à côté."),(AR,"ext",3,"milieu","Reprend le poids."),"Bras ouverts.","La sortie n'est pas décrite par la source : elle est déduite.")],
 anim(4,C,[[0,72],[2,76],[4,66]],P,[[0,80,13,1,-5,-3,0],[1,79,12,1,-5,-3,0],[1.35,81,9,.85,-2,-2,0],[1.75,96,1,.55,0,-6,0],[2.2,107,-7,.5,0,-9,0],[3,107,-7,.5,0,-9,0],[3.3,92,2,.8,0,-3,6],[3.65,80,11,1,-4,-3,0],[4,81,13,1,-6,-3,0]],
  {'d':{'att':Z(4,1),'cap':[[0,0],[1,-30],[1.6,-50],[2,-63],[3,-93],[4,-122]],'lat':[[0,0],[1.1,0],[1.8,18],[3,18],[3.4,8],[3.7,0],[4,0]]},
   'g':{'att':[[0,0],[1.4,0],[1.6,1],[3.05,1],[3.3,0]],'cap':[[0,-222],[1.5,-224],[2,-241],[3,-271],[3.3,-270]],'lat':[[0,-24],[1.6,-22],[2.1,-18],[3.1,-19],[3.3,-30]],LE:[[0,8,-16,-8],[.6,-8,-18,-20],[1.05,-18,-24,-60],[1.35,-6,-28,-90],[1.6,2,-22,-88],[3.05,8,-21,-86],[3.3,2,-32,-70],[3.55,-12,-23,-30],[4,-14,-14,-14]]}},
  [[0,60,-8,96,-8,10],[1.2,84,-4,90,-4,8],[2.2,90,2,90,2,5],[3,90,2,90,2,5],b(4,OUV)],[[0,14],[1,-20],[1.35,-64],[1.75,-138],[2,-153],[3,-183],[3.3,-182],[3.7,-138],[4,-120]],{'d':[[0,4]],'g':[[1.58,3.08]]},{'d':0,'g':[[0,7],[.8,10],[1.3,6],[1.55,1],[3.1,1],[3.4,8],[4,8]]},20))

# Y avant : pied libre [t, devant, côté, cap], hauteur, bascule. Prise relevée sur OR1IJDaS3ss 2:44 et kyE6jiSTiEo 0:11
YD=[[0,-6,14,8],[.5,6,17,12],[.9,7.1,44.9,26],[1.2,13.5,45.1,34],[1.5,18,52.5,44],[1.75,15.7,66.2,64],[2,3.5,73.3,82],[2.3,-4.7,63.3,90],[2.6,1.2,37.8,92],[3.1,1.2,37.8,92],[3.3,4.9,79.8,90],[3.5,6,113.3,86],[3.7,1,92.1,60],[3.88,-6,50.7,20],[4,0,16,0]]
YH=[[0,6],[.5,18],[.9,55.1],[1.2,59.2],[1.5,65.1],[1.75,79.9],[2,110],[2.3,162.3],[2.6,201.5],[3.1,201.5],[3.3,172.6],[3.5,97.6],[3.7,62],[3.88,42],[3.95,1]]
YT=[[0,-6],[.5,-6],[.9,0],[1.2,10],[1.5,26],[1.75,56],[2,94],[2.3,140],[2.6,164],[3.1,164],[3.3,134],[3.5,92],[3.7,52],[3.88,22],[4,0]]
YR='flip:[[0,0,0],[.8,0,0],[1.2,0,-7],[1.6,0,-9],[2,0,-5],[2.3,0,8],[2.6,0,20],[3.1,0,20],[3.5,0,8],[3.8,0,0],[4,0,0]],monde:1,'
fig('y-avant',['Appui pied gauche','Appui pied droit'],"Glisser sur un pied, l'autre jambe tendue vers le haut sur le côté et tenue par la main : le corps dessine un Y.",
 "Sache faire l'arabesque pied-main. Assouplis les hanches et l'arrière des cuisses, et essaie d'abord à la balustrade.",
 [("Prends de la vitesse","Glisse tout droit sur le pied [g].",(AV,"plat",3,"milieu","Porte tout le poids."),("Prêt à monter",None,0,None,"Près de l'autre."),"Buste droit, bras ouverts sur les côtés.","Le règlement ne précise pas la carre. L'entrée est déduite."),
  ("Attrape le pied","Monte le genou [d] plié devant toi, ouvert sur le côté. Passe le bras [d] à l'intérieur de la jambe et prends le talon dans la paume, doigts sous la semelle.",(AV,"plat",3,"milieu","Genou souple."),("Pend sous le genou",None,0,None,"Devant et sur le côté, jamais derrière."),"Buste un peu penché vers l'avant, l'autre bras ouvert."),
  ("Déplie sur le côté","Tends la jambe d'appui, puis déplie la jambe [d] sur le côté et vers le haut.",(AV,"plat",3,"milieu","Jambe tendue."),("Se tend vers le haut",None,0,None,"Sur le côté, talon tenu par la main."),"Le buste penche un peu du côté [g] pour garder l'équilibre. Bras [g] ouvert."),
  ("Relâche","Lâche le talon en haut et laisse redescendre la jambe tendue sur le côté, puis repose le pied.",(AV,"plat",2,"milieu","Genou souple."),("Redescend tendu, puis se pose","plat",2,"milieu","Par le côté."),"Le buste se redresse, bras ouverts.")],
 anim(4,Z(4),[[0,72],[4,60]],Z(4),[[0,85,9,0,0,-1,0],[.8,84,14,0,1,0,0],[1.25,83,29,0,1,-2,0],[1.65,87,25,0,1,-2,0],[2.05,96,14,0,2,0,0],[2.5,100,3,0,3,0,0],[3.1,100,3,0,3,0,0],[3.45,97,5,0,2,0,0],[3.8,88,9,.1,0,0,3],[4,85,9,.5,0,0,8]],
  {'g':{'att':Z(4,1),'cap':Z(4)},'d':{LE:YD}},
  [b(0,OUV),[1.2,88,0,30,-40,14],[1.8,90,4,50,10,10],[2.5,92,10,60,50,8],[3.1,92,10,60,50,8],[3.5,88,4,86,30,8],b(4,OUV)],Z(4),{'g':[[0,4]],'d':[[3.92,4]]},
  {'g':0,'d':YH},200,
  tangage={'d':YT}).replace('perso:{',"perso:{zoom:1.42,"+YR+"prise:{c:'d',main:'verre',k:[[0,0,0],[.5,0,0],[.85,0,-1],[1.2,1,-1],[3.05,1,-1],[3.2,0,-1],[3.7,0,0],[4,0,0]]},"))

P=[[0,0],[.2,-45],[.5,-220],[1,-520],[2,-1080],[2.75,-1500],[3,-1610],[3.3,-1655],[4,-1722]]
fig('pirouette-royale',['Tourne à gauche','Tourne à droite'],"Tourner debout en tenant derrière soi le patin avec la main opposée.",
 "Sache faire la pirouette attitude et l'arabesque royale. Échauffe le dos et les épaules.",
 [("Installe la pirouette attitude","Tourne sur le pied [g], la jambe [d] pliée derrière.",("Tourne sur place","int",3,"avant","Jambe tendue, sur l'avant arrondi de la lame."),("Plié derrière",None,0,None,"À hauteur de hanche."),"Buste droit. Centre-toi avant d'aller chercher le pied.","L'entrée est déduite."),
  ("Prends le pied opposé","La main [ge] passe derrière le dos et prend le talon du patin, pouce vers le haut.",("Tourne sur place","int",3,"avant","Reste centré."),("Vient vers la main",None,0,None,"Genou plié."),"Buste légèrement tourné vers la [ge]."),
  ("Tourne en royale","Garde la prise et creuse le dos.",("Tourne sur place","int",3,"avant","Jambe tendue."),("Tenu derrière",None,0,None,"Par la main [ge]."),"Bras [d] arrondi. Au test, vise 6 tours.","La hauteur du pied n'est pas précisée par la source."),
  ("Lâche et sors","Lâche le pied, puis pose-le en arrière.",("S’ouvre derrière",None,0,None,"Quitte la glace et s'allonge."),(AR,"ext",3,"milieu","Longue courbe, genou souple."),"Bloque la rotation et ouvre les bras.","La sortie est déduite.")],
 anim(4,[[0,-1455],[3,-1455],[4,-1545]],[[0,0],[2.98,0],[3.3,46],[4,56]],P,
  [[0,101,5,0,0,0,0],[1,102,5,0,0,1,0],[1.6,102,6,0,0,3,0],[2.5,102,3,0,0,5,0],[2.8,99,6,0,0,2,0],[3.15,88,10,.6,0,0,8],[3.45,79,14,1,-7,-3,0],[4,80,14,1,-8,-3,0]],
  {'g':{'att':[[0,1],[3.08,1],[3.3,0]],'cap':P[:-3]+[[3,-1612],[3.2,-1640]],'av':Z(4,-5),LE:[[3.08,0,-8,0],[3.27,-16,-14,-6],[3.5,-50,-11,-20],[4,-70,-9,-22]]},
   'd':{'att':[[0,0],[2.98,0],[3.15,1]],'cap':[[0,-1636],[3.15,-1636],[4,-1726]],'lat':[[0,16],[3.18,16],[3.7,0]],LE:[[0,-50,26,50],[.7,-50,26,50],[1.2,-44,12,20],[1.6,-38,2,4],[2.5,-38,2,4],[2.75,-36,14,12],[2.98,-6,17,4],[3.15,0,16,0]]}},
  [[0,60,-10,60,-10,20],[.8,84,-10,60,20,20],[1.4,130,-20,50,30,30],[2.5,130,-20,50,30,30],[3,60,0,60,0,20],[3.3,82,-4,82,-4,10],[4,86,-2,86,-2,6]],
  [[t,h-(0 if t<=1 else 10 if t<=2.75 else 0)] for t,h in P[:-2]]+[[3.3,-1649],[4,-1712]],{'g':[[0,3.1]],'d':[[3.13,4]]},{'g':[[3.12,1],[3.5,12],[4,18]],'d':[[0,66],[.7,72],[1.2,88],[1.6,102],[2.5,102],[2.75,52],[3.08,3]]},35,
  tangage={'d':[[0,-70],[.7,-82],[1.2,-110],[1.6,-130],[2.5,-130],[2.75,-60],[3.1,0],[4,0]],'g':[[0,0],[3.1,0],[3.6,-14],[4,-16]]}).replace('perso:{',"perso:{prise:{c:'d',croise:1,k:[[0,0,1],[.9,0,1],[1.45,1,1],[2.55,1,1],[2.75,0,1],[3,0,0],[4,0,0]]},"))
F.ecrire(ICI+'/../www/figures.js','PATIN NATIONAL','outils/figures-national.py')
