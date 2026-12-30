"""Écrit les figures hors tests officiels (lots 14 à 16) dans www/figures.js."""
import os,sys
ICI=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,ICI)
from art import anim as anim_,I
from fiche import Fiches
def haut(h):return h if h<=80 else 80+(h-80)*2.4 if h<=88 else max(h,min(103.5,99.2+(h-88)*.62))
anim=lambda n,psi,v,P,corps,*a,**k:anim_(n,psi,v,P,[[c[0],round(haut(c[1]),1),*c[2:]] for c in corps],*a,**k)
PRE={'course':['croise-avant'],'pivot':['citron-avant','slalom-avant'],'boucle-de-carre':['trois-dehors-avant','balance'],'volte':['double-trois-avant','double-trois-arriere'],
 'demi-lutz':['demi-flip','croise-arriere'],'tour-jete':['trois-dedans-avant','demi-flip'],'saut-de-biche':['demi-flip','flip'],'saut-ecarte':['demi-flip-ecarte','demi-lutz'],
 'biellmann':['arabesque-pied-main','arabesque-royale','pirouette-cambree'],'pirouette-biellmann':['biellmann','pirouette-cambree'],
 'echappee-de-la-mort':['pirouette-sautee','pirouette-assise-changee','saut-de-valse'],'salto-arriere':['flip','lutz']}
F=Fiches([ICI+'/../../fiches-artistique/fiches-lot-%d.json'%k for k in(14,15,16)])
for f in F.F.values():f['lame']='Hors tests officiels'
def fig(src,*a,**k):F.fig(src,*a,pre=PRE[src],**k)
Z=lambda n,v=0:[[0,v],[n,v]]
AV='Vers l’avant';AR='Vers l’arrière';LE='libre'
OUV=[84,-6,84,-6,8];b=lambda t,B:[t]+B
coupe=lambda K,n:[k for k in K if k[0]<n]+[[n,*[I(K,n,i) for i in range(1,len(K[0]))]]]
EST="Hauteur du pied libre et genou estimés."

# ================================================================ lot 14 : pas
C=[[0,4],[1,-30],[2,-45],[3,-75],[4,-105]]
fig('course',['Vers la gauche','Vers la droite'],"Enchaîner des poussées sur un cercle sans croiser les pieds.","Sache faire le croisé avant. Ici, le pied se pose devant, juste à côté de l'autre.",
 [("Pousse sur le dehors [g]","Glisse sur le pied [g], genou très plié, sur une courbe vers la [ge].",(AV,"ext",3,"milieu","Porte tout le poids, carre extérieure (dehors)."),("S’étend derrière",None,0,None,"Au ras de la glace."),"Buste droit, bras ouverts sur les côtés.",EST),
  ("Ramène et dépasse","Ramène le pied [d] tout près de l'autre, puis avance-le devant.",(AV,"ext",3,"milieu","Reste sur la carre extérieure."),("Frôle l'autre et passe devant",None,0,None,"Sans croiser."),"Buste droit, épaules à plat."),
  ("Pose le [d] et pousse","Pose le pied [d] sur la même courbe et plie bien le genou.",("Quitte la glace derrière",None,0,None,"Au ras, sans passer dessous."),(AV,"int",3,"milieu","Porte tout le poids, carre intérieure (dedans)."),"Buste droit, bras ouverts."),
  ("Reprends sur le [g]","Repose le pied [g] devant et repars sur le dehors.",(AV,"ext",3,"milieu","Porte tout le poids, carre extérieure (dehors)."),("S’étend derrière",None,0,None,"Au ras de la glace."),"Buste droit, bras ouverts.")],
 anim(4,C,[[0,84],[4,88]],C,[[0,77,16,0,6,-3,0],[1,79,14,0,6,-3,0],[1.7,83,12,0,5,-2,0],[2.1,79,14,.5,5,-3,0],[2.4,76,16,1,6,-4,0],[2.8,80,14,.8,6,-3,0],[3.1,78,15,.2,6,-3,0],[3.4,76,16,0,6,-4,0],[4,78,15,0,6,-3,0]],
  {'g':{'att':[[0,1],[2.2,1],[2.42,0],[2.85,0],[3.02,1]],'cap':C,'av':[[0,0],[1.9,0],[2.3,-20],[2.9,18],[3.1,16],[3.7,0]],'lat':[[0,0],[1.6,0],[2.2,-10],[3,-9],[3.6,0]],LE:[[2.2,-24,-12,-6],[2.45,-44,-17,-14],[2.65,-26,-17,-6],[2.85,8,-15,0],[3.02,16,-13,0]]},
   'd':{'att':[[0,0],[2,0],[2.18,1],[3.1,1],[3.3,0]],'cap':C,'av':[[0,18],[2.2,16],[2.7,0],[3,0],[3.25,-18]],'lat':[[0,10],[2.2,9],[2.6,0],[2.8,0],[3.2,11]],LE:[[0,-42,18,20],[.5,-56,15,20],[1,-40,16,10],[1.45,-6,15,0],[1.8,18,15,0],[2.05,18,13,0],[3.1,-18,12,6],[3.4,-48,18,20],[4,-54,17,20]]}},
  [b(0,OUV),b(4,OUV)],[[t,h-8] for t,h in C],{'g':[[0,2.24],[2.98,4]],'d':[[2.14,3.14]]},{'g':[[2.3,3],[2.5,8],[2.8,4]],'d':[[0,9],[.6,10],[1,6],[1.5,3],[1.9,3],[3.2,3],[3.5,9],[4,9]]},50,tangage={'d':[[0,-10],[.7,-10],[1.4,0],[3.1,0],[3.5,-10],[4,-10]]}))

P=[[0,0],[1,-45],[1.5,-58],[2,-78],[2.3,-150],[3,-435],[3.4,-510],[4,-540]]
fig('pivot',['Tourne à gauche','Tourne à droite'],"Planter une pointe dans la glace et tracer un cercle autour d'elle avec l'autre pied.","Sache faire le citron avant et le slalom avant.",
 [("Glisse en fente légère","Glisse sur deux pieds, le pied [g] devant, sur une courbe vers la [ge].",(AV,"ext",2,"milieu","Devant, carre extérieure (dehors)."),(AV,"int",2,"milieu","Un peu en arrière, carre intérieure (dedans)."),"Buste penché vers la [ge], bras ouverts.",EST),
  ("Ouvre et plante la pointe","Ouvre le pied [g] sur le côté et plante sa pointe : la glisse s'arrête.",("Plante la pointe",None,2,"avant","Talon tourné vers l'intérieur de l'autre pied."),(AV,"int",2,"milieu","Continue de glisser, carre intérieure (dedans)."),"Épaule, hanche et pointe [g] sur une même ligne. Bras [d] prêt à pousser."),
  ("Pousse et tourne autour","Pousse le bras [d] vers l'arrière et laisse le pied [d] tracer un cercle.",("Tourne sur la pointe",None,3,"avant","Reste au même endroit."),("Trace le cercle","int",1,"milieu","Carre intérieure (dedans), en avant."),"Poids en avant, au-dessus de la pointe plantée."),
  ("Resserre","Ramène peu à peu le pied [d] près de l'autre et redresse-toi.",("Tourne sur la pointe",None,2,"avant","Puis repose la lame."),("Se rapproche","int",2,"milieu","Le cercle se referme."),"Buste droit, bras ouverts sur les côtés.")],
 anim(4,P,[[0,70],[.8,52],[1.3,20],[1.55,0],[4,0]],P,[[0,82,12,.5,5,-2,0],[1,80,13,.5,5,-3,0],[1.5,79,14,.55,3,-3,8],[2,79,15,.45,2,-3,16],[2.5,79,16,.35,0,-3,17],[3,81,14,.4,0,-3,16],[4,87,8,.5,0,-2,12]],
  {'g':{'att':[[0,1],[.9,1],[1.25,0]],'cap':P,'av':[[0,18],[1.3,16]],'lat':[[0,-10],[1.3,-11]],LE:[[1,16,-12,-6],[1.3,8,-12,-46],[1.55,4,3,-80],[2,4,-3,-80],[3,4,-3,-80],[4,3,1,-62]],'plante':(1.55,4.2,13)},
   'd':{'att':[[0,1],[.9,1],[1.3,0]],'cap':P,'av':[[0,-16],[1.3,-14]],'lat':[[0,12],[1.3,14]],LE:[[1,-12,14,0],[1.55,-4,34,4],[2,0,40,4],[2.5,0,42,4],[3,0,40,3],[3.5,0,33,2],[4,0,28,0]]}},
  [b(0,OUV),[1.4,78,-6,84,-10,8],[2,72,-6,40,-12,12],[2.35,80,-6,104,-10,10],[3,84,-4,96,-6,8],b(4,OUV)],[[0,-6],[1,-52],[1.5,-60],[2,-62],[2.3,-156],[3,-440],[3.4,-514],[4,-542]],{'g':[[0,1.0],[1.45,4]],'d':[[0,4]]},{'g':[[1.05,2],[1.25,5],[1.45,2]],'d':0},60,
  tangage={'g':[[0,0],[1,0],[1.45,-38],[3.4,-42],[4,-28]]},pointe={'g':[[1.45,4]]}))

C=[[0,0],[.5,-24],[1,-60],[1.5,-118],[2,-200],[2.5,-318],[3,-430],[3.5,-498],[4,-540]]
fig('boucle-de-carre',['Sur le pied gauche','Sur le pied droit'],"Dessiner une petite boucle sur la glace en restant toujours en avant, sur la même carre.","Sache faire le trois dehors avant et le balancé. À ne pas confondre avec le saut du même nom.",
 [("Pousse et entre","Glisse sur le pied [g], genou très plié, sur une grande courbe vers la [ge].",(AV,"ext",3,"milieu","Porte tout le poids, carre extérieure (dehors)."),("Tendu derrière",None,0,None,"Au ras de la glace."),"Buste tourné vers l'intérieur du cercle, bras [d] devant, bras [g] derrière.",EST),
  ("Appuie et serre","Appuie fort sur la carre : la courbe se resserre vite.",(AV,"ext",3,"avant","Genou très plié, presse vers l'avant de la lame."),("Se rapproche",None,0,None,"Revient près de l'autre."),"Épaules tournées à fond dans le cercle."),
  ("Ferme la boucle","Reste plié et laisse la trace se recouper.",(AV,"ext",3,"milieu","Toujours en avant, toujours en dehors."),("Suit à côté",None,0,None,"Tranquille."),"Hanche [ge] sous toi, les bras commencent à changer de côté."),
  ("Ressors","Passe le pied [d] devant, monte sur la jambe et reprends la grande courbe.",(AV,"ext",3,"milieu","Le genou se tend enfin."),("Passe devant",None,0,None,"Presse vers l'avant."),"Buste droit, bras inversés.")],
 anim(4,C,[[0,112],[1,92],[1.7,62],[2.5,72],[3,74],[3.4,100],[4,116]],[[t,h-10] for t,h in C],[[0,77,16,0,7,-3,0],[1,75,16,0,9,-4,0],[2,73,16,0,11,-4,0],[3,75,15,0,9,-3,0],[3.6,84,10,0,6,-1,0],[4,85,9,0,6,-1,0]],
  {'g':{'att':Z(4,1),'cap':C},'d':{LE:[[0,-56,12,22],[1,-46,14,20],[1.6,-22,17,12],[2,-10,19,6],[2.7,0,22,4],[3.1,14,22,2],[3.6,38,13,4],[4,44,8,4]]}},
  [[0,100,-8,34,-8,10],[2,104,-8,30,-8,10],[3,70,-8,66,-8,12],[3.6,36,-8,96,-8,10],[4,34,-8,98,-8,10]],[[0,-28],[1,-94],[2,-244],[2.5,-352],[3,-458],[3.5,-508],[4,-546]],{'g':[[0,4]],'d':[]},{'g':0,'d':[[0,11],[1,9],[2,7],[3,7],[3.6,11],[4,12]]},40,tangage={'d':[[0,-14],[1.5,-6],[3,-2],[3.6,-8],[4,-10]]}))

P=[[0,-12],[1,-24],[1.7,-48],[2,-90],[2.25,-220],[2.75,-600],[3,-706],[3.25,-734],[4,-764]]
CV=[[0,-6],[1,-18],[1.7,-40],[2,-80],[2.25,-212],[2.75,-592],[3,-700],[3.25,-728],[4,-762]]
fig('volte',['Tourne à gauche','Tourne à droite'],"Faire deux tours rapides sur un pied en continuant d'avancer.","Sache faire les doubles trois avant et arrière.",
 [("Pousse","Glisse sur le pied [g], presque en ligne droite.",(AV,"ext",3,"milieu","Porte tout le poids, carre extérieure (dehors)."),("Tendu derrière",None,0,None,"Au ras de la glace."),"Buste droit, bras [d] devant, bras [g] derrière.",EST),
  ("Rassemble tout","Tends la jambe [g] et serre l'autre pied contre elle.",(AV,"ext",3,"milieu","Reste au milieu de la lame."),("Vient contre l'autre",None,0,None,"Serré, juste au-dessus de la glace."),"Grandis-toi, ventre serré, bras le long des jambes."),
  ("Tourne sans t'arrêter","Fais deux tours vers la [ge] sans pause, en avançant.",("Tourne et avance","change",3,"milieu","Presque à plat, au milieu de la lame."),("Serré contre l'autre",None,0,None,"Ne bouge pas."),"Les épaules tournent tout le temps, bras le long du corps."),
  ("Bloque et sors","Arrête la rotation et repars en avant sur le dehors.",(AV,"ext",3,"milieu","Genou souple, carre extérieure (dehors)."),("S’étend derrière",None,0,None,"Au ras de la glace."),"Buste droit, bras ouverts.","La sortie est déduite.")],
 anim(4,[[0,-6],[1,-16],[2,-22],[3,-24],[3.3,-26],[4,-48]],[[0,86],[2,92],[3,84],[4,78]],P,[[0,79,14,0,3,-3,0],[1,81,12,0,3,-2,0],[1.7,91,5,0,0,0,0],[3,92,4,0,0,0,0],[3.4,82,11,0,3,-2,0],[4,80,13,0,5,-3,0]],
  {'g':{'att':Z(4,1),'cap':CV},'d':{LE:[[0,-54,12,22],[.9,-46,13,20],[1.4,-14,13,6],[1.75,-2,11,0],[3.05,-2,11,0],[3.4,-26,13,12],[3.8,-52,12,20],[4,-56,12,20]]}},
  [[0,100,-8,34,-8,10],[1,96,-10,38,-10,10],[1.7,50,-62,50,-62,16],[3,50,-62,50,-62,16],[3.4,80,-14,80,-14,8],b(4,OUV)],[[t,h-(12 if t<1.8 else 16 if t<3 else 0)] for t,h in P],{'g':[[0,4]],'d':[]},{'g':0,'d':[[0,11],[.9,9],[1.6,4],[3.1,4],[3.6,11],[4,13]]},60,
  tangage={'d':[[0,-14],[1.4,-4],[3.1,0],[3.7,-14],[4,-14]]}))

# ================================================================ lot 15 : sauts d'un demi-tour
FINP=("Pousse, puis passe derrière",None,2,"avant","Touche la pointe, puis se tend.");FIND=("Se pose et glisse","int",3,"milieu","Prend le relais, carre intérieure (dedans).")
def demi(lutz,ag,ad,lg,ld,tg,td,h,bras,vue=60):
    if lutz:
        C=[[0,-16],[1,2],[1.55,8],[2,6],[3.2,0],[4,-14]]
        P=[[0,-196],[1,-178],[1.55,-172],[2,-182],[2.35,-226],[2.78,-272],[3.2,-332],[3.5,-354],[4,-370]]
        ep=[[0,-200],[1,-186],[1.55,-182],[2,-186],[2.35,-230],[2.78,-276],[3.2,-332],[3.5,-350],[4,-364]]
        g0={'att':[[0,1],[1.75,1],[2.05,0]],'cap':[[0,-194],[1,-178],[2,-172]],'lat':[[0,0],[1.4,-2],[1.9,-8]]};d0=[[0,-22,14,14],[.5,-54,11,16],[1,-46,8,10],[1.3,-62,4,6],[1.58,-62,2,3]]
        ld=[[0,6],[.5,11],[1,8],[1.55,3]]+ld;td=[[0,-6],[.6,-14],[1.1,-22],[1.55,-44]]+td;gd=[[1.58,2.35]];gg=[[0,1.95],[3.2,3.54]];ga=[[1.75,2,-11,0]]
        co=[[0,79,14,0,-3,-3,0],[1,79,14,0,-3,-3,0],[1.6,71,20,.05,-3,-6,0]];da=[[0,0],[3.5,0],[3.8,1]];dcap=[[0,-368],[3.55,-368],[4,-376]];dav=[[0,0],[4,0]]
        br=[[0,60,-20,60,-20,10],[.6,34,-8,104,-10,10],[1.7,34,-10,100,-12,12]]
    else:
        C=[[0,2],[1,-10],[2,-16],[3.2,-20],[4,-24]]
        P=[[0,-6],[.3,-62],[.6,-156],[1,-190],[1.55,-197],[2,-208],[2.35,-246],[2.78,-288],[3.2,-346],[3.5,-370],[4,-382]]
        ep=[[0,-10],[.3,-72],[.6,-150],[1,-180],[1.55,-188],[2,-206],[2.35,-248],[2.78,-290],[3.2,-344],[3.5,-364],[4,-374]]
        g0={'att':[[0,0],[.32,0],[.5,1],[1.75,1],[2.05,0]],'cap':[[0,-186],[1,-192],[2,-198]],'av':[[0,34],[.5,30],[.9,0]],'lat':[[0,-3],[1.4,-2],[1.9,-8]]};d0=[[.5,26,16,60],[.8,6,18,36],[1,-34,14,16],[1.3,-60,10,6],[1.58,-60,8,3]]
        ld=[[.62,2],[.9,12],[1.2,9],[1.55,3]]+ld;td=[[0,0],[.65,-4],[1.1,-20],[1.55,-44]]+td;gd=[[0,.6],[1.58,2.35]];gg=[[.46,1.95],[3.2,3.54]];ga=[[0,-16,-17,-40],[.3,-20,-26,-80],[.5,-8,-18,-40],[1.75,2,-11,0]]
        lg=[[0,5],[.4,2]]+lg
        co=[[0,79,13,1,2,-3,0],[.4,80,11,.7,0,-1,0],[.65,81,11,.1,0,-1,0],[1,80,13,0,-2,-3,0],[1.6,71,20,.05,-2,-6,0]];da=[[0,1],[.5,1],[.7,0],[3.5,0],[3.8,1]];dcap=[[0,0],[.5,-4],[.7,-60],[3.55,-380],[4,-386]];dav=[[0,0],[.25,0],[.55,22]]
        br=[b(0,OUV),[1,70,-8,84,-8,10],[1.7,40,-10,96,-12,12]]
    return anim(4,C,[[0,70],[1,66],[1.6,62],[2.35,50],[3.2,46],[4,54]],P,co+[[1.95,71,20,.5,0,-6,0],[2.33,102,6,1,0,0,0],[2.78,101,8,.5,0,0,0],[3.2,95,7,0,0,0,0],[3.55,82,11,.4,1,-1,0],[4,77,15,1,4,-3,0]],
     {'g':{**g0,LE:ga+[[2.05,6,-14,-4],[2.35,14,-20,-12]]+ag+[[3.2,8,-9,-6],[3.45,-14,-15,-6],[3.8,-54,-14,-22],[4,-60,-13,-24]],'plante':(3.2,3.52,13)},
      'd':{'att':da,'cap':dcap,'av':dav,LE:d0+[[2.35,-6,8,2]]+ad+[[3.2,4,18,8],[3.45,26,16,0],[3.6,18,14,0]],'plante':(1.58,2.35,13)}},
     br+bras+[[3.2,70,-2,84,-2,8],[3.6,40,-8,92,-8,10],[4,46,-8,90,-8,10]],ep,{'d':gd+[[3.5,4]],'g':gg},
     {'g':[*lg,[3.2,2],[3.6,5],[3.9,14],[4,15]],'d':ld+[[3.2,8],[3.48,2]]},vue,saut=[[0,0],[2.35,0],[2.78,h],[3.2,0],[4,0]],pointe={'g':[[3.2,3.54]],'d':[[1.58,2.35]]},
     tangage={'g':[[0,0],[2,0]]+tg+[[3.2,-40],[3.5,-46],[3.9,-20],[4,-18]],'d':td+[[3.1,-16],[3.45,0],[4,0]]})
REC=("Reçois et repars en avant","Touche avec la pointe [ge], pousse, puis glisse sur le pied [d].",FINP,FIND)
fig('demi-lutz',['Tourne à gauche','Tourne à droite'],"L'entrée du lutz, avec un demi-tour en l'air et une sortie en avant.","Sache faire le demi-flip et le croisé arrière.",
 [("Pose le dehors [g]","Après un croisé arrière, recule sur le pied [g], légère courbe vers la [de].",(AR,"ext",3,"milieu","Porte tout le poids, carre extérieure (dehors)."),("S’étend derrière",None,0,None,"Bas, près de la glace."),"Grandis-toi. Bras [g] devant, bras [d] derrière.",EST),
  ("Pique loin derrière","Plie bien le genou [g] et fais glisser la pointe [de] vers l'arrière, sans frapper.",(AR,"ext",3,"milieu","Reste en dehors jusqu'au bout."),("Pique la pointe",None,1,"avant","Loin derrière."),"Buste très droit, dos gainé."),
  ("Saute sans serrer","Monte et tourne d'un demi-tour vers la [ge].",("Passe devant",None,0,None,"Pointe tournée vers l'autre."),("Quitte la glace",None,0,None,"Pointe tournée vers l'autre."),"Les bras gardent leur place."),
  REC+("Buste droit, bloqué. Bras [g] devant, bras [d] sur le côté.",)],
 demi(1,[[2.55,14,-16,18],[2.78,16,-15,18],[3,14,-13,6]],[[2.6,-14,10,-14],[2.78,-14,11,-16],[2.95,-8,14,-6]],[[2.05,2],[2.35,5],[2.6,10],[2.78,11],[2.95,9]],[[2.38,3],[2.6,8],[2.78,10],[2.95,11]],[[2.35,-10],[2.78,-20],[3,-30]],[[2.33,-54],[2.6,-34],[2.78,-26]],20,[[2.35,40,-6,92,-8,12],[2.78,44,-6,92,-6,10]]))
fig('saut-ecarte',['Tourne à gauche','Tourne à droite'],"L'entrée du demi-lutz, avec un grand écart en l'air.","Sache faire le demi-flip écarté et le demi-lutz. Échauffe les jambes avant de chercher l'écart.",
 [("Pose le dehors [g]","Recule sur le pied [g], légère courbe vers la [de].",(AR,"ext",3,"milieu","Porte tout le poids, carre extérieure (dehors)."),("S’étend derrière",None,0,None,"Bas, près de la glace."),"Buste très droit, bras [g] devant, bras [d] derrière.",EST),
  ("Pique loin derrière","Plie bien le genou [g], pique la pointe [de], puis tire l'autre pied vers toi.",(AR,"ext",3,"milieu","Reste en dehors jusqu'au bout."),("Pique la pointe",None,1,"avant","Loin derrière."),"Buste gainé, prêt à te détendre. Les bras se rapprochent."),
  ("Ouvre le grand écart","Lance le pied [g] tendu devant, l'autre suit aussitôt derrière.",("Lancé devant",None,0,None,"Tendu, à hauteur de hanche."),("Lancé derrière",None,0,None,"Tendu."),"Tête un peu vers la [de] pour freiner la rotation, bras ouverts."),
  REC+("Buste droit, bloqué, bras ouverts sur les côtés.",)],
 demi(1,[[2.6,20,-66,-62],[2.78,20,-86,-70],[2.95,20,-68,-62]],[[2.6,-22,62,60],[2.78,-24,86,78],[2.95,-20,64,60]],[[2.05,2],[2.35,6],[2.6,36],[2.78,48],[2.95,34]],[[2.38,3],[2.6,34],[2.78,48],[2.95,34]],[[2.35,-10],[2.78,16],[3,-10]],[[2.33,-54],[2.6,-34],[2.78,-36]],28,[[1.95,44,-14,60,-14,20],[2.35,70,4,70,4,10],[2.78,90,10,90,10,4]]))
fig('saut-de-biche',['Tourne à gauche','Tourne à droite'],"Un demi-flip avec le genou de devant plié et la jambe arrière tendue en l'air.","Sache faire le demi-flip et le flip.",
 [("Entre par un long mohawk","Glisse sur le pied [d], puis change de pied et recule sur le [g], presque tout droit.",("Se pose et recule","int",3,"milieu","Carre intérieure (dedans)."),("Glisse, puis se lève",None,0,None,"Revient près de l'autre."),"Buste droit, bras [d] devant, puis bras [g] devant.",EST),
  ("Pique droit derrière","Plie bien le genou [g] et pique la pointe [de] loin derrière toi.",(AR,"int",3,"milieu","Porte le poids, puis revient vers toi."),("Pique la pointe",None,1,"avant","Dans l'axe du corps."),"Buste droit, bras [g] devant, bras [d] derrière."),
  ("Monte le genou, lance l'arrière","Monte le genou [g] plié devant, puis lance l'autre jambe tendue derrière.",("Plié devant",None,0,None,"Genou à hauteur de hanche."),("Lancé derrière",None,0,None,"Tendu, pointe étirée."),"Grandis-toi, le bras [g] suit le genou."),
  REC+("Buste droit, bloqué. Bras [g] devant, bras [d] sur le côté.",)],
 demi(0,[[2.55,20,-12,-4],[2.78,14,-11,-4],[2.98,20,-10,-4]],[[2.55,-46,10,8],[2.78,-92,10,12],[2.98,-50,14,14]],[[2.05,2],[2.35,14],[2.6,40],[2.78,46],[2.95,34]],[[2.38,3],[2.6,34],[2.78,58],[2.98,34]],[[2.35,-10],[2.78,-20],[3,-20]],[[2.33,-54],[2.6,-50],[2.78,-78],[2.98,-40]],27,[[2.35,40,10,80,4,10],[2.78,30,26,92,6,6]],50))

P=[[0,6],[1,-24],[1.7,-56],[2,-76],[2.2,-98],[2.6,-146],[3,-200],[3.3,-228],[4,-252]]
fig('tour-jete',['Tourne à gauche','Tourne à droite'],"Quitter une carre arrière, lancer une jambe puis l'autre comme au-dessus d'un obstacle, et repartir en avant.","Sache faire le trois dedans avant et le demi-flip.",
 [("Recule en dehors","Recule sur le pied [d], genou souple, sur une courbe vers la [ge].",("Devant, prêt à s'ouvrir",None,0,None,"Près de la glace."),(AR,"ext",3,"milieu","Porte tout le poids, carre extérieure (dehors)."),"Épaules et hanches alignées. Bras [g] devant, bras [d] derrière.",EST),
  ("Ouvre les épaules et plie","Plie bien le genou [d] et tourne-toi vers la [ge], hanches et épaules ensemble.",("S’écarte et contourne",None,0,None,"Sur le côté."),(AR,"ext",3,"avant","Genou très plié, monte vers la pointe."),"Les bras s'ouvrent."),
  ("Lance une jambe, puis l'autre","Lance le pied [g] tendu devant, puis l'autre derrière.",("Lancé tendu devant",None,0,None,"À hauteur de genou."),("Lancé derrière",None,0,None,"Juste après."),"Buste droit, bras ouverts."),
  REC+("Buste droit, bloqué. Bras [g] devant, bras [d] sur le côté.",)],
 anim(4,[[0,180],[1,154],[1.7,126],[2.2,112],[3,108],[4,90]],[[0,66],[1,64],[2.2,54],[3,48],[4,56]],P,[[0,80,13,1,-6,-3,0],[1,79,13,1,-6,-3,0],[1.8,72,17,1,-5,-4,0],[2,75,14,1,-3,-3,0],[2.2,102,6,1,0,0,0],[2.62,101,8,.5,0,0,0],[3,95,7,0,0,0,0],[3.35,82,11,.4,1,-1,0],[3.8,77,15,1,4,-3,0],[4,78,15,1,4,-3,0]],
  {'d':{'att':[[0,1],[2.2,1],[2.35,0],[3.3,0],[3.6,1]],'cap':[[0,0],[1,-27],[1.7,-55],[2.2,-76],[2.35,-90],[3.3,-256],[4,-271]],LE:[[2.2,-8,8,20],[2.4,-28,12,24],[2.66,-62,12,20],[2.85,-44,16,14],[3,-4,18,0],[3.25,28,18,-4],[3.45,24,17,-6],[3.6,8,12,-6]]},
   'g':{LE:[[0,37,-9,4],[1,37,-12,0],[1.4,30,-30,-20],[1.75,20,-46,-30],[2,30,-42,-20],[2.2,46,-28,-6],[2.5,66,-14,0],[2.7,56,-12,0],[3,8,-10,-6],[3.25,-16,-17,-6],[3.6,-54,-16,-22],[4,-62,-12,-24]],'plante':(3,3.32,13)}},
  [[0,34,-8,98,-10,10],[1,38,-8,94,-8,10],[1.8,76,-8,84,-8,10],[2.6,86,6,86,6,6],[3,70,-2,84,-2,8],[3.4,40,-8,92,-8,10],[4,44,-8,90,-8,10]],[[0,10],[1,-22],[1.7,-66],[2,-86],[2.2,-104],[2.6,-150],[3,-200],[3.3,-224],[4,-244]],
  {'d':[[0,2.2],[3.3,4]],'g':[[2.98,3.33]]},{'d':[[2.25,2],[2.45,18],[2.66,38],[2.85,26],[3.05,9],[3.28,2]],'g':[[0,6],[1,7],[1.6,12],[2,20],[2.2,28],[2.5,42],[2.7,30],[2.96,2],[3.4,5],[3.7,14],[4,16]]},60,
  saut=[[0,0],[2.2,0],[2.6,22],[3,0],[4,0]],pointe={'g':[[2.98,3.33]]},tangage={'d':[[0,0],[1.95,0],[2.18,-26],[2.66,-34],[3,-12],[3.28,0],[4,0]],'g':[[0,-2],[1.6,-10],[2.5,4],[2.75,-10],[3,-40],[3.3,-46],[3.7,-20],[4,-18]]}))

# ================================================================ lot 16
C=[[0,0],[1,-15],[2,-25],[3,-35],[4,-55],[5,-68]]
BID=[[0,-50,12,20],[.6,-75.1,15.6,16],[1.1,-56.6,12.6,10],[1.7,-55.6,13.3,6],[2.2,-54.6,12.4,2],[2.6,-42,2,0],[3.1,-28,-4,0],[3.5,-16,-6,0],[4,-16,-6,0],[4.25,-34,-2,0],[4.55,-44,11,6],[4.8,-14,14,4],[5,0,16,0]]
BIH=[[0,20],[.6,49.2],[1.1,112.9],[1.7,114.8],[2.2,131.9],[2.6,130],[3.1,172],[3.5,192],[4,192],[4.25,146],[4.55,56],[4.8,12],[4.92,2]]
BIT=[[0,-30],[.6,-88],[1.1,-146],[1.7,-146],[2.2,-154],[2.6,-146],[3.1,-172],[3.5,-184],[4,-184],[4.25,-150],[4.55,-70],[4.8,-14],[4.92,0],[5,0]]
fig('biellmann',['Appui pied gauche','Appui pied droit'],"Glisser en avant en tirant le pied libre au-dessus de la tête avec les deux mains.",
 "Sache faire l'arabesque pied-main, l'arabesque royale et la pirouette cambrée. Porte des gants : la main est contre la lame. Si ça fait mal, arrête.",
 [("Glisse et plie la jambe libre","Glisse sur le pied [g] et plie la jambe [d] derrière toi.",(AV,"ext",3,"milieu","Porte tout le poids, carre extérieure (dehors)."),("Se plie derrière",None,0,None,"Vient vers la main."),"Buste droit. Bras [d] derrière, paume ouverte, pouce vers l'arrière.","Toute courbe est possible : le dehors est un choix. Hauteurs estimées."),
  ("Prends la lame","Passe la main [de] entre la semelle et la lame.",(AV,"ext",3,"milieu","Genou souple."),("Plié, tenu",None,0,None,"À hauteur de hanche."),"Buste droit, regard vers la lame."),
  ("Retourne le coude","Fais passer le coude [d] du bas vers le haut : la jambe monte derrière.",(AV,"ext",3,"milieu","La jambe se tend."),("Monte derrière",None,0,None,"Tiré par la main."),"Dos creusé, poitrine haute."),
  ("Ajoute la main [ge] et étire","L'autre main prend le poignet de la première, et les deux tirent vers le haut.",(AV,"ext",3,"milieu","Jambe tendue."),("Tiré au-dessus de la tête",None,0,None,"Le corps dessine une goutte."),"Menton et épaules hauts, dos creusé."),
  ("Relâche","Redescends la jambe avec les mains, puis repose le pied.",(AV,"ext",2,"milieu","Genou souple."),("Redescend, puis se pose","plat",2,"milieu","Sans être lâché d'un coup."),"Le buste se redresse, bras ouverts.","La sortie est déduite.")],
 anim(5,C,[[0,74],[5,62]],C,[[0,82,12,0,4,-2,0],[.8,88,5,0,3,0,0],[1.25,90,-1,0,3,2,0],[1.7,92,0,0,3,3,0],[2.1,96,10,0,2,3,0],[2.6,102,26,0,2,5,0],[3.2,103,24,0,2,6,0],[4,103,22,0,2,7,0],[4.35,98,24,0,2,3,0],[4.7,88,12,.1,1,0,2],[5,85,9,.5,0,0,8]],
  {'g':{'att':Z(5,1),'cap':C},'d':{LE:BID}},
  [b(0,OUV),[.9,84,-6,140,-36,6],[1.6,84,-4,140,-20,6],[2.4,70,10,150,20,10],[3,40,50,150,60,20],[4,40,60,150,60,20],[4.5,80,0,100,-10,8],b(5,OUV)],[[0,-4],[1,-10],[1.7,-8],[2.4,-20],[3,-36],[4,-56],[5,-70]],{'g':[[0,5]],'d':[[4.92,5]]},
  {'g':0,'d':BIH},95,
  tangage={'d':BIT}).replace('perso:{',"perso:{zoom:1.3,nez:[[0,0],[2,0],[2.8,-16],[3.4,-26],[4,-26],[4.5,0],[5,0]],prise:{c:'d',main:'lame',main2:'poignet',k:[[0,0,0],[.6,0,1],[1.25,1,1],[4.3,1,1],[4.55,0,1],[4.75,0,0],[5,0,0]],k2:[[0,0],[2.9,0],[3.35,1],[4.05,1],[4.4,0],[5,0]]},"))

P=[[0,0],[.2,-45],[.5,-220],[1,-500],[2,-1040],[3,-1600],[3.75,-2060],[4,-2150],[4.3,-2195],[5,-2262]]
PBD=[[0,-50,22,40],[.7,-65.4,13.8,26],[1.2,-54,12.8,8],[1.7,-53.9,13.9,4],[2.1,-55.9,12.8,0],[2.5,-34,-2,0],[2.9,-16,-6,0],[3.5,-16,-6,0],[3.7,-38,2,0],[3.86,-38,14,6],[3.98,-8,17,4],[4.15,0,16,0]]
PBH=[[0,66],[.7,77.3],[1.2,112.4],[1.7,115.5],[2.1,131.6],[2.5,150],[2.9,192],[3.5,192],[3.7,130],[3.86,58],[4.05,4]]
PBT=[[0,-70],[.7,-116],[1.2,-144],[1.7,-146],[2.1,-154],[2.5,-160],[2.9,-184],[3.5,-184],[3.7,-140],[3.86,-60],[4.08,0],[5,0]]
fig('pirouette-biellmann',['Tourne à gauche','Tourne à droite'],"Tourner sur un pied en tirant l'autre au-dessus de la tête avec les deux mains.",
 "Sache tenir la Biellmann et la pirouette cambrée. Porte des gants. Si ça fait mal, arrête.",
 [("Tourne en attitude","Tourne sur le pied [g], la jambe [d] pliée derrière.",("Tourne sur place","int",3,"avant","Jambe tendue, sur l'avant arrondi de la lame."),("Plié derrière",None,0,None,"À hauteur de hanche."),"Buste droit, bien centré. Le bras [d] descend derrière, paume ouverte.","Hauteurs estimées. L'app montre moins de tours qu'une vraie pirouette."),
  ("Prends la lame","La main [de] prend la lame, pouce vers l'arrière.",("Tourne sur place","int",3,"avant","Reste centré."),("Plié, tenu",None,0,None,"À hauteur de hanche."),"Buste droit, regard vers la lame."),
  ("Retourne le coude, ajoute l'autre main","Le coude [d] monte et la main [ge] prend le poignet de l'autre.",("Tourne sur place","int",3,"avant","Jambe tendue."),("Monte derrière",None,0,None,"Tiré par les mains."),"Dos creusé, poitrine haute."),
  ("Étire et tourne","Les deux mains tirent la jambe vers le haut.",("Tourne sur place","int",3,"avant","Jambe tendue."),("Tiré au-dessus de la tête",None,0,None,"Le corps s'étire en goutte."),"Menton haut, dos creusé. Vise 4 tours."),
  ("Relâche et sors","Redescends la jambe, pose le pied [d] en arrière et ouvre l'autre derrière.",("S’ouvre derrière",None,0,None,"Quitte la glace et s'allonge."),(AR,"ext",3,"milieu","Longue courbe, genou souple."),"Rotation bloquée, bras ouverts.","La sortie est déduite.")],
 anim(5,[[0,-1995],[4,-1995],[5,-2085]],[[0,0],[3.98,0],[4.3,46],[5,56]],P,
  [[0,101,5,0,0,0,0],[1,102,1,0,0,1,0],[1.7,102,0,0,0,2,0],[2.2,102,16,0,0,3,0],[2.8,103,20,0,0,6,0],[3.5,103,18,0,0,7,0],[3.8,100,14,0,0,3,0],[4.15,88,10,.6,0,0,8],[4.45,79,14,1,-7,-3,0],[5,80,14,1,-8,-3,0]],
  {'g':{'att':[[0,1],[4.08,1],[4.3,0]],'cap':P[:-3]+[[4,-2152],[4.2,-2180]],'av':Z(5,-5),LE:[[4.08,0,-8,0],[4.27,-16,-14,-6],[4.5,-50,-11,-20],[5,-70,-9,-22]]},
   'd':{'att':[[0,0],[3.98,0],[4.15,1]],'cap':[[0,-2176],[4.15,-2176],[5,-2266]],'lat':[[0,16],[4.18,16],[4.7,0]],LE:PBD}},
  [[0,60,-10,60,-10,20],[.8,84,-6,140,-30,10],[1.5,84,-4,140,-20,8],[2.2,60,20,150,20,10],[2.8,40,60,150,60,20],[3.5,40,60,150,60,20],[3.85,70,0,90,0,16],[4.3,82,-4,82,-4,10],[5,86,-2,86,-2,6]],
  [[t,h+(0 if t<=.6 or t>=3.7 else 8 if t<=1 else 6)] for t,h in P[:-2]]+[[4.3,-2189],[5,-2252]],{'g':[[0,4.1]],'d':[[4.13,5]]},{'g':[[4.12,1],[4.5,12],[5,18]],'d':PBH},35,
  tangage={'d':PBT,'g':[[0,0],[4.1,0],[4.6,-14],[5,-16]]}).replace('perso:{',"perso:{zoom:1.3,nez:[[0,0],[1.8,0],[2.6,-20],[3,-26],[3.5,-26],[3.8,0],[5,0]],prise:{c:'d',main:'lame',main2:'poignet',k:[[0,0,1],[.8,0,1],[1.35,1,1],[3.6,1,1],[3.8,0,1],[3.98,0,0],[5,0,0]],k2:[[0,0],[2.2,0],[2.6,1],[3.55,1],[3.75,0],[5,0]]},"))

P=[[0,-6],[1,-70],[1.6,-112],[2,-158],[2.5,-262],[3,-400],[3.4,-560],[4,-850],[5,-1396],[5.3,-1448],[6,-1520]]
G=[3+k/10 for k in range(0,23)]
fig('echappee-de-la-mort',['Tourne à gauche','Tourne à droite'],"Une pirouette sautée où le corps passe à plat en l'air, avant de retomber directement en assise.",
 "Sache faire la pirouette sautée, la pirouette assise changée de pied et le saut de valse.",
 [("Avance sur le dehors [g]","Glisse sur le pied [g], genou très plié, sur une courbe qui se resserre vers la [ge].",(AV,"ext",3,"milieu","Porte tout le poids, carre extérieure (dehors)."),("Derrière",None,0,None,"Prêt à être lancé."),"Poitrine haute, bras derrière.",EST),
  ("Lance la jambe [d]","Lance la jambe [d] loin devant et autour, comme pour enjamber une barrière.",("Pousse, puis décolle","ext",3,"avant","Finit sur ses pointes."),("Lancé devant et autour",None,0,None,"À hauteur de hanche."),"Buste encore droit, les bras passent vers l'avant."),
  ("Passe à plat","Lance l'autre jambe derrière, aussi haut que la tête, pendant que le pied [d] passe dessous.",("Lancé derrière",None,0,None,"Aussi haut que la tête."),("Passe dessous",None,0,None,"Prépare la réception."),"Corps face à la glace, dos creusé, bras ouverts."),
  ("Reçois et tombe assis","Pose la pointe [de], puis la lame, et descends tout de suite.",("Passe devant",None,0,None,"Par le côté."),("Reçoit, puis tourne","ext",3,"avant","Genou très plié, carre extérieure (dehors)."),"Reste bas, nombril au-dessus du pied [d]."),
  ("Tourne en assise arrière","Tiens la position assise, le pied [g] devant.",("Tendu devant",None,0,None,"Près de la glace."),("Tourne sur place","ext",3,"avant","Genou très plié."),"Buste penché, bras devant. Vise 4 tours."),
  ("Remonte et sors","Remonte, bloque la rotation et ouvre la jambe [ge] derrière.",("S’ouvre derrière",None,0,None,"Se tend."),(AR,"ext",3,"milieu","Longue courbe, genou souple."),"Buste droit, bras ouverts.","La sortie est déduite.")],
 anim(6,[[0,0],[1,-66],[1.6,-104],[2,-130],[3,-135],[3.05,-1291],[5.2,-1291],[6,-1360]],[[0,90],[1,74],[1.6,64],[2,52],[2.8,36],[3.04,0],[5.2,0],[5.5,42],[6,52]],P,
  [[0,79,12,0,7,-3,0],[1,73,16,0,8,-4,0],[1.6,76,16,0,6,-4,0],[2,100,28,0,0,-2,0],[2.45,101,82,.5,0,0,0],[2.8,98,80,1,0,-4,0],[3.02,90,66,1,0,-10,0],[3.4,54,56,1,0,-28,0],[3.9,49,51,1,0,-28,0],[4.85,49,51,1,0,-28,0],[5.2,80,24,1,0,-8,0],[5.5,81,13,1,-5,-3,0],[6,80,14,1,-8,-3,0]],
  {'g':{'att':[[0,1],[2,1],[2.12,0]],'cap':[[0,0],[1,-68],[1.6,-108],[2,-150],[2.2,-200]],LE:[[0,0,-8,0],[2,-4,-9,0],[2.2,-46,-14,-14],[2.5,-92,-10,-16],[2.75,-88,-22,-20],[3,-52,-48,-40],[3.2,2,-68,-50],[3.4,42,-66,-42],[3.57,64,-58,-40],[3.77,80,-38,-24],[3.92,84,-10,0],[4.85,82,-9,0],[5.08,50,-20,0],[5.28,8,-19,-4],[5.48,-26,-18,-12],[5.74,-56,-11,-20],[6,-68,-9,-22]]},
   'd':{'att':[[0,0],[2.95,0],[3.04,1]],'cap':[[0,I(P,3)-7]]+[[t,I(P,t)-7] for t in G]+[[5.4,-1468],[5.6,-1486],[6,-1540]],'av':[[0,-5],[5.1,-5],[5.4,0]],LE:[[0,-60,12,24],[.9,-68,18,30],[1.25,-46,48,50],[1.55,8,66,40],[1.82,48,50,18],[2.05,58,24,0],[2.3,42,8,0],[2.65,14,6,0],[3.02,0,5,-7]]}},
  [[0,120,-14,120,-14,8],[1,124,-16,124,-16,8],[1.6,70,-8,60,-8,10],[2,60,6,50,6,10],[2.45,92,4,92,4,4],[2.9,80,-4,80,-4,8],[3.4,30,-10,30,-10,10],[3.9,8,-14,8,-14,8],[4.85,8,-14,8,-14,8],[5.15,50,-10,50,-10,14],[5.5,80,-4,80,-4,12],[6,86,-2,86,-2,6]],
  [[t,h-(0 if t<=1 else 6)] for t,h in P[:-2]]+[[5.3,-1440],[6,-1504]],{'g':[[0,2]],'d':[[3,6]]},{'g':[[2.02,3],[2.2,58],[2.5,122],[2.75,106],[3,62],[3.2,38],[3.45,24],[4.85,22],[5.1,18],[5.4,14],[6,18]],'d':[[0,18],[.9,26],[1.25,46],[1.55,70],[1.82,88],[2.05,80],[2.3,46],[2.65,18],[2.97,2]]},35,
  saut=[[0,0],[2,0],[2.48,38],[3,0],[6,0]],tangage={'g':[[0,0],[1.7,0],[1.98,-26],[2.2,-60],[2.5,-96],[2.75,-84],[3,-40],[3.35,8],[3.7,24],[4.85,24],[5.2,-8],[5.6,-14],[6,-16]],'d':[[0,-24],[.9,-30],[1.3,-10],[1.82,20],[2.1,12],[2.6,-10],[2.98,-22],[3.2,0],[6,0]]}))

fig('salto-arriere',['Pique à droite','Pique à gauche'],"Un tour complet en arrière, tête en bas, avec réception sur deux pieds.","Cette fiche sert à comprendre la figure, pas à l'apprendre seul. Elle se travaille au trampoline, puis au sol, avec un entraîneur, un harnais et un casque.",
 [("Recule en ligne droite","Recule sur le pied [g], avec de la vitesse.",(AR,"plat",3,"milieu","Porte tout le poids."),("S’étend loin derrière",None,0,None,"Prêt à piquer."),"Buste penché, regard devant, bras vers le bas.","Le pied qui pique varie selon les patineurs. Hauteurs estimées."),
  ("Pique et lance les bras","Pique la pointe [de], l'autre la rejoint, et étire-toi vers le haut.",("Rejoint l'autre pointe",None,1,"avant","Pousse sur la pointe."),("Pique la pointe",None,2,"avant","Un piqué léger suffit."),"Bras lancés vers le haut et l'arrière."),
  ("Bascule tête en bas","Monte les deux genoux : ils entraînent la rotation vers l'arrière.",("Genou monté",None,0,None,"À côté de l'autre."),("Genou monté",None,0,None,"À côté de l'autre."),"Le corps fait un tour complet autour des hanches."),
  ("Reçois sur deux pieds","Pose les deux pieds et plie beaucoup les genoux.",(AR,"plat",2,"milieu","Genou très plié."),(AR,"plat",2,"milieu","Genou très plié."),"Buste très penché vers l'avant, bras devant."),
  ("Redresse-toi","Continue de reculer et remonte doucement.",(AR,"plat",2,"milieu","Genou souple."),(AR,"plat",2,"milieu","Genou souple."),"Le buste se redresse, bras ouverts.")],
 anim(5,Z(5,180),[[0,84],[1,82],[1.6,60],[2,44],[3,44],[5,52]],Z(5),[[0,80,22,0,0,-4,0],[1,77,26,0,0,-5,0],[1.5,73,26,.3,0,-8,0],[1.8,80,10,.5,0,-6,6],[2.02,102,0,.5,0,-2,8],[2.25,102,4,.5,0,0,8],[2.5,101,16,.5,0,0,8],[2.8,100,14,.5,0,0,8],[3,84,24,.5,0,-6,8],[3.3,64,46,.5,0,-14,8],[4,66,44,.5,0,-13,8],[4.6,79,20,.5,0,-5,8],[5,82,13,.5,0,-3,8]],
  {'g':{'att':[[0,1],[1.4,1],[1.65,0],[2.85,0],[3,1]],'cap':Z(5),'lat':[[0,0],[1.5,0],[2.9,-1],[5,-1]],LE:[[1.4,2,-10,0],[1.65,-6,-11,0],[1.85,-14,-10,0],[2.02,-8,-9,0],[2.25,14,-9,0],[2.45,24,-9,0],[2.65,22,-9,0],[2.85,4,-9,0],[3,0,-9,0]]},
   'd':{'att':[[0,0],[2.85,0],[3,1]],'cap':Z(5),'lat':[[0,18],[5,17]],LE:[[0,-40,12,8],[.6,-62,12,8],[1.2,-58,12,4],[1.45,-50,12,2],[2.02,-8,9,0],[2.25,14,9,0],[2.45,24,9,0],[2.65,22,9,0],[2.85,4,9,0],[3,0,9,0]],'plante':(1.45,2.02,13)}},
  [[0,60,-40,60,-40,8],[1.3,40,-50,40,-50,10],[1.75,20,20,20,20,10],[2.02,20,80,20,80,8],[2.3,40,60,40,60,16],[2.6,30,0,30,0,30],[2.95,40,0,40,0,20],[3.4,36,6,36,6,10],[4,44,2,44,2,10],b(5,OUV)],Z(5),{'g':[[0,1.45],[2.98,5]],'d':[[1.45,2.02],[2.98,5]]},
  {'g':[[1.5,2],[1.75,4],[2.02,3],[2.25,30],[2.45,46],[2.65,42],[2.85,14],[2.96,2]],'d':[[0,14],[.6,18],[1.2,9],[1.42,3],[2.05,3],[2.25,30],[2.45,46],[2.65,42],[2.85,14],[2.96,2]]},90,
  saut=[[0,0],[2.02,0],[2.5,54],[3,0],[5,0]],pointe={'d':[[1.45,2.02]]},tangage={'g':[[0,0],[1.45,0],[1.75,-46],[2,-54],[2.4,-20],[2.85,-10],[3,0],[5,0]],'d':[[0,-18],[1,-24],[1.42,-44],[2,-54],[2.4,-20],[2.85,-10],[3,0],[5,0]]}).replace('perso:{',"perso:{zoom:1.2,flip:[[0,0],[2.02,0],[2.14,34],[2.5,180],[2.88,336],[3,360],[5,360]],"))
F.out[-1]=F.out[-1].replace("disc:'artistique',","disc:'artistique', alerte:\"Figure de spectacle à haut risque : une rotation incomplète peut faire tomber sur la tête. Cette fiche sert à comprendre la figure, pas à l'apprendre seul.\",",1)
F.ecrire(ICI+'/../www/figures.js','HORS TESTS','outils/figures-hors-tests.py')
