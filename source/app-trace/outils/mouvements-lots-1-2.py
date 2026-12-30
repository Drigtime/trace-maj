"""Écrit les pas et freinages freestyle des fiches 1 et 2 dans www/moves.js."""
import os,sys,json
ICI=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,ICI)
from pas import anim as anim_,Lot
from art import I
R=ICI+'/../../fiches-mouvements/'
F=Lot([R+'lots/fiches-lot-%d.json'%k for k in(1,2)],json.load(open(R+'liste-freestylepedia.json'))['mouvements'])
m=F.mouv;_=None
AV='Vers l’avant';AR='Vers l’arrière';PL='Sur place';AIR='En l’air'
OUV=[76,-30,76,-30,18];b=lambda t,B:[t]+B
br=lambda n,B=OUV:[b(0,B),b(n,B)]
def haut(h):return h if h<=74 else 74+(h-74)*2 if h<=81 else 88+(h-81)*1.2   # « debout, genoux souples » : 86 à 94
def anim(n,O,P,g,d,corps,*a,droit=1,**k):return anim_(n,O,P,g,d,[[c[0],round(haut(c[1]),1),*c[2:]] for c in corps] if droit else corps,*a,**k)
S1="La vidéo n'a pas d'explication orale : tout est lu sur les images."

# ---------------------------------------------------------------- lot 1 : pas
m('huit-avant',['Demi-tour à gauche d’abord','Demi-tour à droite d’abord'],"Un demi-tour autour d'un pied, puis un demi-tour autour de l'autre : les pieds dessinent un 8, presque sur place.","Sache pivoter à l'arrêt sur un pied, l'autre à peine posé. Ce sont les épaules qui lancent le tour.",
 [("Mets les pieds en ligne","Place le pied [d] devant l'autre, pointe tournée vers la [ge]. Garde ton poids sur le pied [g].",(PL,_,3,"Sous ton bassin, il porte presque tout."),("Devant, pointe vers la [ge]",_,1,"À peine posé."),"Genoux souples, bras ouverts."),
  ("Fais passer le pied [d] devant","Tourne les épaules vers la [ge], puis les hanches, et laisse le pied [d] faire le tour.",("Pivote sur place",_,3,"Porte presque tout le poids."),("Tourne autour de l'autre",_,0,"Au ras de la glace, ou posé sans poids."),"Buste un peu en arrière."),
  ("Finis le demi-tour","Laisse le pied [d] arriver de l'autre côté, dans l'axe du pied [g].",("A pivoté d'un demi-tour",_,3,"Reste au même endroit."),("Arrive dans l'axe",_,1,"Prêt à prendre le poids."),"Bras ouverts pour freiner la rotation."),
  ("Change d'appui","Passe ton poids sur le pied [d] : sa carre extérieure arrête l'élan.",("S'allège",_,1,"Prêt à partir."),("Prend le poids",'ext',3,"Bloque la rotation sur la carre extérieure."),"C'est très court."),
  ("Fais passer le pied [g] devant","Relance les épaules vers la [de] et laisse le pied [g] faire le tour.",("Tourne autour de l'autre",_,0,"Au ras de la glace."),("Pivote sur place",_,3,"Porte presque tout le poids."),"Les épaules partent avant les hanches."),
  ("Finis l'autre demi-tour","Laisse le pied [g] arriver dans l'axe du pied [d], puis recommence.",("Arrive dans l'axe",_,1,"Prêt à reprendre le poids."),("A pivoté d'un demi-tour",_,3,"Reste au même endroit."),"Prêt à repartir dans l'autre sens.")],
 anim(6,[[0,0,0],[3,0,0],[4,-3,28],[6,-3,28]],[[0,0],[1,-8],[2,-95],[3,-180],[3.9,-184],[5,-90],[6,0]],
  {'W':[[0,0,0,0],[1,0,0,-8],[2,0,0,-92],[3,0,0,-180],[4,0,0,-184]],'B':[[4,-28,-5,0],[4.35,-20,-20,2],[4.7,-4,-28,6],[5.1,16,-24,14],[5.5,27,-13,24],[6,28,-3,34]],'m':[[0,1],[4,1],[4.1,0]]},
  {'B':[[0,28,4,-86],[1,28,6,-80],[1.5,27,9,-66],[2,28,8,-54],[3,28,3,-34]],'W':[[3,-3,28,-214],[4,-3,28,-208],[5,-3,28,-105],[6,-3,28,0]],'m':[[0,0],[2.95,0],[3,1]]},
  [[0,81,10,.12,0,0],[1,80,6,.08,0,0],[2,82,4,.04,0,0],[3,82,8,.25,0,0],[3.6,79,11,.7,0,0],[4,80,7,.93,0,0],[5,82,4,.96,0,0],[6,82,9,.8,0,0]],
  [b(0,OUV),[1,70,-4,95,-4,8],[2,95,-2,75,-2,8],[3,80,-6,80,-6,8],[4,95,-4,70,-4,8],[5,75,-2,95,-2,8],b(6,OUV)],
  {'g':[[0,4.1],[5.85,6]],'d':[[0,1],[2.9,6]]},{'g':2.5,'d':2.5},ep=[[0,-2],[.7,-16],[1,-34],[2,-125],[3,-186],[3.7,-176],[4,-158],[5,-60],[6,0]],vue=205),
 "Bonne : deux tutoriels parlés et une vidéo concordent.",erreurs=["Ton poids passe sur le pied extérieur au lieu du pied qui pivote.","Tu pousses la glace avec le pied extérieur au lieu de lancer le tour avec les épaules.","Ton buste reste tout droit : penche-toi un peu en arrière."])

m('huit-arriere',['Cercle à droite d’abord','Cercle à gauche d’abord'],"Tu recules en dessinant un 8 : un cercle, puis un autre dans l'autre sens, en croisant les pieds.","Sache reculer et croiser en arrière des deux côtés.",
 [("Recule et entre dans le cercle","Recule sur deux pieds et penche-toi vers le cercle, du côté [d].",(AR,_,2,"À l'extérieur du cercle."),(AR,_,2,"À l'intérieur, prêt à se lever."),"Regarde par-dessus ton épaule [de]."),
  ("Lève le pied [d] en premier","Lève le pied [d] et pose-le plus en arrière, vers l'intérieur du cercle.",(AR,_,3,"Recule en courbe, il porte le poids."),("Se pose dans le cercle",_,1,"Loin vers l'intérieur."),"Bras ouverts, corps penché vers l'intérieur.","Une jambe peut se lever plus ou moins : le style est libre."),
  ("Le pied [g] suit","Passe le pied [g] devant l'autre et pose-le vers l'intérieur du cercle.",("Croise devant",_,1,"Se lève, puis se pose croisé."),(AR,_,3,"Recule en courbe, il porte le poids."),"Toujours penché vers l'intérieur."),
  ("Reviens au croisement","Décroise le pied [d] et recule sur deux pieds, presque droit.",(AR,_,2,"À plat."),(AR,_,2,"Revient à côté."),"Redresse-toi : tu es au milieu du 8."),
  ("Change de cercle","Cette fois, c'est le pied [g] qui se pose en premier, dans l'autre cercle.",("Se pose dans l'autre cercle",_,1,"Loin vers l'intérieur."),(AR,_,3,"Recule en courbe, il porte le poids."),"Penche-toi de l'autre côté."),
  ("Le pied [d] suit","Passe le pied [d] devant l'autre et continue ce cercle.",(AR,_,3,"Recule en courbe, il porte le poids."),("Croise devant",_,1,"Se lève, puis se pose croisé."),"Prêt à recommencer.")],
 (lambda P:anim(6,([[t,h+180] for t,h in P],[[0,62],[6,66]]),P,
  [[0,0,-10,0],[1,2,-10,-4],[2,3,-7,-4],[2.2,18,-3,-6],[2.5,22,14,-8],[2.8,16,22,-8],[3.2,15,14,-5],[3.45,18,4,-3],[3.8,5,-10,0],[4,2,-10,0],[4.3,-4,-16,0],[4.7,-16,-25,2],[5,-15,-20,2],[5.3,-14,-8,3],[5.6,-13,0,3],[6,-15,6,4]],
  [[0,0,10,0],[1,2,11,0],[1.3,-6,18,0],[1.7,-17,25,-2],[2,-15,20,-2],[2.3,-14,8,-3],[2.6,-13,0,-3],[3,-17,-6,-4],[3.45,-20,1,-2],[3.8,-4,11,0],[4,0,10,2],[5,3,7,4],[5.2,18,3,6],[5.5,22,-14,8],[5.8,17,-21,8],[6,16,-17,7]],
  [[0,80,16,.5,8,0],[1,78,17,.3,11,0],[1.5,77,17,.08,14,0],[2,77,17,.45,14,0],[2.5,77,17,.94,14,0],[3,78,16,.45,11,0],[3.6,80,14,.4,2,0],[4,80,15,.7,-4,0],[4.5,77,17,.93,-13,0],[5,77,17,.5,-14,0],[5.5,77,17,.06,-14,0],[6,78,16,.5,-12,0]],
  br(6),{'g':[[0,2.08],[2.85,4.15],[4.85,6]],'d':[[0,1.15],[1.85,3.05],[3.65,5.08],[5.85,6]]},{'g':7,'d':7},ep=[[0,2],[1,12],[2,-26],[3,-90],[4,-150],[5,-128],[6,-62]],vue=35,tete=[[0,40],[3,45],[3.8,0],[4.6,-45],[6,-45]]))([[0,0],[1,-22],[2,-72],[3,-128],[3.7,-152],[4,-153],[4.5,-138],[5,-108],[6,-48]]),
 "Moyenne : le principe et l'ordre des pieds sont dits dans une vidéo. Le sens de rotation du bassin est déduit du cercle.",erreurs=["Tu changes de cercle avec le même pied : change de jambe au croisement."])

from double_grapevine import G as DG,Dr as DD,P as DP   # trajectoires mesurées sur la vidéo
F.F['double-grapevine']['etapes'].pop(0)   # le départ en V est réuni avec le premier passage derrière
m('double-grapevine',['Vers la droite d’abord','Vers la gauche d’abord'],"Une moitié de Grapevine, répétée d'un côté puis de l'autre : un pied passe derrière, puis l'autre fait un grand arc devant.","Sache faire le Grapevine des deux côtés.",
 [("Du V, passe le pied [d] derrière","Pars pieds ouverts en V, poids sur le pied [g]. Glisse le pied [d] derrière lui, pointe vers la [de].",("Pivote, pointe vers la [de]",_,3,"Porte le poids et tourne sur place."),("Passe derrière",_,1,"Au ras de la glace, pointe vers la [de]."),"Les hanches tournent vers la [de], le buste moins."),
  ("Mets les pieds en file","Tourne-toi vers la [de], le pied [g] devant et l'autre derrière sur la même ligne, puis passe ton poids sur le pied [d].",("Devant, pointe vers la [de]",_,1,"S'allège."),("Derrière, pointe vers la [de]",_,3,"Prend le poids."),"Une courte glisse vers l'arrière, bras ouverts."),
  ("Passe le pied [g] devant","Envoie le pied [g] en grand arc devant l'autre jusqu'à revenir à [ge], pieds en V.",("Grand arc devant",_,0,"Au ras de la glace. Sa pointe fait environ un demi-tour."),("Revient vers l'avant",_,3,"Porte le poids, bouge à peine."),"Les hanches reviennent de face."),
  ("Passe le pied [g] derrière","Sans t'arrêter, glisse le pied [g] derrière l'autre, pointe vers la [ge].",("Passe derrière",_,1,"Au ras de la glace, pointe vers la [ge]."),("Pivote, pointe vers la [ge]",_,3,"Porte le poids et tourne sur place."),"Les hanches tournent vers la [ge], le buste moins."),
  ("Mets les pieds en file","Tourne-toi vers la [ge], le pied [d] devant et l'autre derrière sur la même ligne, puis passe ton poids sur le pied [g].",("Derrière, pointe vers la [ge]",_,3,"Prend le poids."),("Devant, pointe vers la [ge]",_,1,"S'allège."),"Une courte glisse vers l'arrière, bras ouverts."),
  ("Passe le pied [d] devant","Envoie le pied [d] en grand arc devant l'autre jusqu'à revenir à [de], pieds en V, puis recommence.",("Revient vers l'avant",_,3,"Porte le poids, bouge à peine."),("Grand arc devant",_,0,"Au ras de la glace. Sa pointe fait environ un demi-tour."),"Les hanches reviennent de face.")],
 anim_(6,[[0,0,0],[6,0,0]],DP,{'W':DG},{'W':DD},
  [[0,90,10,.2,0,0],[.5,91,9,.1,0,0],[1,92,9,.3,0,0],[1.5,92,8,.7,0,0],[1.9,92,8,.9,0,0],[2.5,91,9,.92,0,0],[3,90,10,.8,0,0],[3.5,91,9,.9,0,0],[4,92,9,.7,0,0],[4.5,92,8,.3,0,0],[4.9,92,8,.1,0,0],[5.5,91,9,.08,0,0],[6,90,10,.2,0,0]],
  [[0,70,-34,70,-34,20],[1,60,-30,78,-34,20],[2,60,-34,74,-34,20],[3,70,-34,70,-34,20],[4,78,-34,60,-30,20],[5,74,-34,60,-34,20],[6,70,-34,70,-34,20]],
  {'g':[[0,2],[2.95,3.05],[3.8,6]],'d':[[0,.05],[.8,5],[5.95,6]]},{'g':3,'d':3},ep=[[t,round(h*.6,1)] for t,h in DP],vue=205,cycles=3,zoom=1.1),
 "Bonne pour l'ordre, le trajet et l'angle des pieds : positions mesurées image par image sur une version ralentie, et ordre vérifié sur la vidéo de Freestylepedia. L'écart de côté est réduit et les hanches sont estimées.",pre=['grapevine'])

m('scissors',['Appui sur le pied droit','Appui sur le pied gauche'],"Une jambe se balance d'avant en arrière pendant que l'autre balaye la glace dans l'autre sens.","Sache faire Insanity. Pars toujours d'un pas en mouvement, jamais de l'arrêt.",
 [("Pars d'un pas","Avance doucement et mets ton poids sur la carre intérieure du pied [d].",(AV,_,1,"Prêt à se lever."),(AV,'int',3,"Prend le poids sur la carre intérieure."),"Bras ouverts, genoux souples."),
  ("Balaye vers l'avant","Fais glisser le pied [d] vers l'avant et envoie la jambe [ge] derrière, genou plié.",("Monte derrière",_,0,"Genou plié, pied à hauteur du genou ou plus."),("Balaye vers l'avant",'int',3,"Avance d'environ 40 cm, sans pousser."),"Bras opposés aux jambes."),
  ("Croise le retour","Redescends la jambe [ge] près de l'autre pendant que le pied [d] change de sens.",("Redescend",_,0,"Passe près de l'autre sans toucher."),("Inverse son balayage",_,3,"La pointe tourne vers l'extérieur."),"Buste stable."),
  ("Balaye vers l'arrière","Fais glisser le pied [d] vers l'arrière et envoie la jambe [ge] devant, presque tendue.",("Monte devant",_,0,"À hauteur de genou ou de hanche."),("Balaye vers l'arrière",'int',3,"Recule d'environ 40 cm."),"Buste un peu en arrière."),
  ("Reviens","Redescends la jambe [ge] et recommence le balayage vers l'avant.",("Redescend",_,0,"Repasse près de l'autre."),("Inverse encore",_,3,"Prêt à repartir vers l'avant."),"Garde le rythme : environ une seconde et demie l'aller-retour.")],
 anim(5,[[0,0,0],[.6,0,-22],[1,0,-32],[2,0,-52],[3,0,-54],[4,0,-46],[5,0,-50]],[[0,0],[5,0]],
  [[0,-10,-11,0],[.6,-14,-11,0],[1,-24,-11,0],[1.6,-46,-12,0],[2,-50,-13,0],[2.5,-24,-15,0],[3,4,-15,0],[3.6,46,-12,0],[4,54,-11,0],[4.5,28,-14,0],[5,-2,-15,0]],
  [[0,4,9,0],[.5,2,9,8],[1,2,8,20],[1.5,14,7,2],[2,22,5,-22],[2.5,18,4,-14],[3,6,5,14],[3.5,-8,7,24],[4,-16,8,14],[4.5,-10,8,-8],[5,4,7,-14]],
  [[0,80,14,.6,0,0],[1,77,16,.95,0,0],[2,78,18,1,0,2],[3,79,10,1,0,0],[4,79,0,1,0,-4],[5,79,10,1,0,0]],
  [[0,70,-8,70,-8,14],[1,50,-6,90,-6,14],[2,24,-6,110,-6,14],[3,70,-8,70,-8,14],[4,105,-6,30,-6,14],[5,70,-8,70,-8,14]],
  {'g':[[0,.75]],'d':[[0,5]]},{'g':[[0,0],[.75,1],[1.4,26],[2,46],[2.5,18],[3,5],[3.6,34],[4,56],[4.5,24],[5,5]],'d':0},vue=250,tangage={'g':[[0,0],[.8,0],[1.5,-36],[2,-62],[2.6,-20],[3,0],[4,26],[5,0]]}),
 "Bonne : un tutoriel parlé et deux vidéos. L'angle exact du pied d'appui n'est pas visible.",pre=['insanity'],erreurs=["Tu pars à l'arrêt.","Tu pousses au lieu de balayer.","Tu poses la jambe libre : elle ne sert qu'à l'équilibre."])

m('scissors-moonwalk',['Appui sur le pied droit','Appui sur le pied gauche'],"Comme Scissors, mais tu recules tout le temps sur un pied pendant que l'autre jambe se balance.","Sache faire Scissors sans perdre l'équilibre.",
 [("Jambe [ge] derrière","Recule sur le pied [d], la jambe [ge] pliée derrière toi.",("Derrière, en l’air",_,0,"Genou plié, pied à hauteur du genou."),(AR,_,3,"À plat, il commence à reculer."),"Bras ouverts à l'horizontale."),
  ("Ramène la jambe","Fais passer le pied [g] au ras de la glace, près de l'autre.",("Passe près de l'autre",_,0,"Au ras de la glace."),(AR,_,3,"Continue de reculer."),"Genou d'appui plié, bras vers l'avant.","La poussée du pied d'appui ne se voit pas : c'est sans doute le même balayage que dans Scissors."),
  ("Jambe [ge] devant","Laisse monter la jambe [ge] devant, tendue.",("Devant, en l’air",_,0,"Tendue, à hauteur de hanche."),(AR,_,3,"Continue de reculer."),"Buste droit ou un peu en arrière."),
  ("Ramène-la derrière","Redescends la jambe [ge] et fais-la repasser près de l'autre.",("Repasse près de l'autre",_,0,"Prêt à repartir derrière."),(AR,_,3,"Continue de reculer."),"Genou d'appui plié.")],
 anim(4,[[0,0,0],[4,0,190]],[[0,0],[4,0]],
  [[0,-46,-12,0],[.5,-48,-12,0],[1,-30,-13,0],[1.5,2,-15,0],[2,40,-12,0],[2.5,68,-10,0],[3,48,-12,0],[3.5,6,-15,0],[4,-28,-13,0]],
  [[0,0,6,8],[.5,0,7,18],[1,0,8,6],[1.5,0,6,-14],[2,0,5,-8],[2.5,0,7,16],[3,0,8,8],[3.5,0,6,-14],[4,0,6,-4]],
  [[0,79,17,1,0,0],[1,78,16,1,0,0],[1.5,77,13,1,0,0],[2.5,80,0,1,0,-4],[3.5,77,10,1,0,-1],[4,78,15,1,0,0]],
  [[0,85,0,85,0,8],[1.5,45,-8,45,-8,14],[2.5,82,0,82,0,8],[4,80,-4,80,-4,10]],
  {'g':[],'d':[[0,4]]},{'g':[[0,46],[.5,46],[1,22],[1.5,5],[2,38],[2.5,72],[3,42],[3.5,6],[4,22]],'d':0},vue=250,tangage={'g':[[0,-58],[.6,-52],[1.5,0],[2.5,28],[3.5,0],[4,-30]]}),
 "Moyenne : une seule vidéo, sans explication.",pre=['scissors'])

m('toe-donut',['Tourne à gauche','Tourne à droite'],"Accroupi sur la pointe d'un patin, tu tournes sur toi-même pendant que l'autre jambe, tendue sur le côté, fait un grand cercle.","Entraîne-toi d'abord à t'accroupir sur une jambe, l'autre tendue, à la balustrade.",
 [("Lance le tour","Pivote sur le pied [g] et écarte la jambe [de] tendue pour lancer la rotation vers la [ge].",("Pivote",_,3,"Porte le poids."),("S'écarte et fait le tour",_,1,"Jambe tendue."),"Bras ouverts."),
  ("Assieds-toi","Descends sur le pied [g], talon levé, la jambe [de] tendue sur le côté.",("Sous les fesses, talon levé",_,3,"Sur l'avant de la lame.",'avant'),("Tendu sur le côté",_,1,"Lame posée."),"Buste penché en avant, mains devant toi."),
  ("Tourne","Reste groupé et laisse la jambe [de] faire un grand cercle.",("Pivote sur place",_,3,"Sur l'avant de la lame.",'avant'),("Grand cercle",_,1,"Jambe tendue, au ras de la glace."),"Mains au-dessus de la jambe [de].","On ne voit pas si la lame [de] est à plat ou couchée."),
  ("Continue","Garde la position pendant encore un tour.",("Pivote sur place",_,3,"Sur l'avant de la lame.",'avant'),("Grand cercle",_,1,"Continue sur le même cercle."),"La vitesse baisse petit à petit."),
  ("Relève-toi","Ramène le pied [d] à côté et pousse sur la jambe [ge] pour remonter.",("Se pose à plat",_,2,"Pousse pour remonter."),("Revient à côté",_,2,"À plat."),"Redresse-toi.","La sortie est déduite.")],
 anim(5,[[0,0,0],[5,0,0]],[[0,0],[1,-90],[2,-270],[3,-630],[4,-990],[5,-1080]],
  [[0,-13,-9,0],[1,-13,-6,0],[2,-13,-3,0],[4,-13,-3,0],[5,-13,-9,0]],[[0,-10,12,0],[.5,-4,34,4],[1,0,50,6],[2,8,72,6],[3,8,74,6],[4,8,72,6],[4.5,0,45,4],[5,-10,12,0]],
  [[0,81,12,.4,0,0],[.6,80,12,.2,0,0],[1,74,16,.1,0,0],[1.6,50,26,.06,0,0],[2,43,28,.05,0,0],[4,42,28,.05,0,0],[4.5,58,24,.2,0,0],[5,82,12,.5,0,0]],
  [b(0,OUV),[1,75,-6,85,-6,10],[2,38,-22,62,-26,14],[4,38,-22,62,-26,14],b(5,OUV)],
  {'g':[[0,5]],'d':[[0,.3],[1.6,4.4],[4.8,5]]},{'g':0,'d':[[0,2],[.8,8],[1.5,3],[4.4,2],[5,2]]},vue=205,tangage={'g':[[0,0],[1,-8],[1.7,-42],[2,-48],[4,-48],[4.8,0],[5,0]]},pointe={'g':[[1,4.7]]}),
 "Moyenne : une vidéo sans explication, mais très lisible.")

m('knee-kick',['Genou droit au sol','Genou gauche au sol'],"Tu descends sur un genou, tu poses une main et tu lances l'autre jambe en faisant un tour complet, avant de revenir sur le genou.","Genouillères et gants obligatoires. Sache faire le Knee Stop. Entraîne-toi d'abord à l'arrêt.",
 [("Glisse et descends","Glisse le pied [g] devant et laisse descendre le genou [d].",(AV,_,2,"Devant, à plat, genou plié."),("Derrière",_,2,"Le genou descend."),"Buste penché en avant, bras ouverts."),
  ("Pose le genou et la main","Pose le genou [d], puis la main [de] devant toi : la glisse devient une rotation vers la [ge].",("Devant, à plat",_,1,"Suit la rotation."),("Genou au sol",_,2,"La lame reste derrière."),"Buste presque à l'horizontale, main [de] à un bras devant l'épaule."),
  ("Remonte sur le pied [d]","Garde la main posée et remets le pied [d] à plat sous toi, genou très plié.",("Quitte la glace",_,0,"Commence à s'ouvrir."),("Se repose à plat",_,3,"Porte le poids avec la main."),"Ton bras [g] s'ouvre."),
  ("Lance la jambe [ge]","Lance la jambe [ge] tendue sur le côté, à hauteur d'épaule, en tournant.",("Lancé sur le côté",_,0,"Jambe tendue, à hauteur d'épaule."),("Pivote sous toi",_,3,"Jambe pliée."),"Appuie-toi sur la main [de], bras [g] levé."),
  ("Repose le genou","Quitte la glace de la main et repose le genou [d] pendant que l'autre jambe redescend.",("Redescend devant",_,1,"Finit son tour."),("Genou au sol",_,3,"La lame revient derrière."),"Bras [g] en haut."),
  ("De face, pied [g] devant","Retrouve la position de départ : genou [d] au sol, pied [g] à plat devant.",("À plat devant",_,2,"Genou plié."),("Genou au sol",_,2,"Glisse encore un peu."),"Buste droit, bras ouverts."),
  ("Relève-toi en tournant","Pousse sur le pied [g] et relève-toi avec un demi-tour, pour repartir en reculant.",("Pousse",_,3,"Te relève."),("Se pose",_,2,"Quitte le genou."),"Redresse-toi.")],
 anim(7,[[0,0,0],[1,0,-90],[2,0,-135],[3,0,-150],[4,0,-156],[5,0,-162],[6,0,-174],[7,0,-205]],[[0,0],[1,-8],[2,-90],[3,-180],[4,-240],[5,-330],[6,-360],[7,-540]],
  [[0,14,-9,0],[1,34,-11,0],[2,30,-16,0],[2.4,20,-36,-10],[2.7,8,-58,-18],[3,10,-68,-20],[3.6,18,-88,-30],[4,24,-84,-30],[4.6,46,-44,-16],[5,40,-18,-6],[6,34,-11,0],[6.5,16,-12,0],[7,0,-10,0]],
  [[0,-14,9,0],[1,-42,9,0],[2,-44,10,0],[2.5,-20,12,4],[2.9,-2,10,8],[4,-2,6,10],[4.5,-20,8,6],[5,-42,9,0],[6,-44,9,0],[6.5,-18,12,0],[7,0,10,0]],
  [[0,80,18,.5,0,0],[1,52,34,.45,0,0],[2,48,60,.4,0,2],[3,48,60,.85,-8,2],[3.6,50,52,.9,-20,4],[4,49,46,.9,-20,2],[4.6,47,26,.65,-6,0],[5,46,16,.5,0,0],[6,47,10,.5,0,0],[6.5,66,16,.4,0,0],[7,82,12,.5,0,0]],
  [[0,75,-15,75,-15,14],[1,80,-8,60,-20,12],[2,70,-10,30,-40,10],[3,90,16,30,-40,10],[4,92,42,30,-40,10],[5,80,56,60,-10,12],[6,82,-6,82,-6,10],[7,75,-12,75,-12,12]],
  {'g':[[0,2.25],[4.85,7]],'d':[[0,7]]},{'g':[[0,0],[2.2,0],[2.6,14],[3,42],[3.6,88],[4,84],[4.5,32],[4.85,2],[7,0]],'d':0},vue=200,
  tangage={'d':[[0,0],[.5,-24],[1,-68],[2,-72],[2.5,-40],[2.95,0],[4,0],[4.5,-40],[5,-70],[6,-70],[6.5,-34],[7,0]],'g':[[0,0],[2.4,0],[3.4,14],[4.2,14],[4.8,0],[7,0]]},
  mains={'d':[[0,0,50,18,30],[1.2,0,56,20,24],[1.75,1,56,18,4],[4.05,1,48,24,4],[4.6,0,46,26,22],[7,0,46,26,30]]}),
 "Bonne pour l'ordre des appuis, lu au ralenti sur une vidéo sans explication.",pre=['knee-stop'])

m('brush-avant',['Pied droit qui brosse','Pied gauche qui brosse'],"Un pied glisse vers l'avant pendant que l'autre brosse la glace devant lui, de l'extérieur vers l'intérieur, puis revient.","Sache faire le Brush et tenir une glisse sur un pied.",
 [("Ouvre le pied [d]","Glisse sur le pied [g] et ouvre le pied [d] sur le côté, pointe vers la [de].",(AV,_,3,"Glisse, il porte le poids."),("Ouvert sur le côté",_,1,"Pointe vers la [de], presque sans poids."),"Genoux souples, bras ouverts."),
  ("Brosse vers l'intérieur","Ramène le pied [d] vers l'autre en tournant sa pointe vers l'avant, puis vers la [ge].",(AV,_,3,"Continue de glisser."),("Glisse vers l'autre pied",_,1,"La pointe tourne vers la [ge]."),"Buste calme."),
  ("Croise devant","Croise le pied [d] devant l'autre, pointe basse vers la [ge].",(AV,_,3,"Derrière, pointe un peu vers la [de]."),("Croisé devant",_,1,"Pointe basse, vers la [ge].",'avant'),"Hanches presque de face."),
  ("Reviens","Refais le chemin à l'envers : le pied [d] repasse devant, la pointe retourne vers la [de].",(AV,_,3,"Continue de glisser."),("Repart vers la [de]",_,1,"Toujours sans poids."),"Buste calme."),
  ("Ouvre à nouveau","Finis le pied [d] ouvert à droite et recommence.".replace('à droite','sur le côté'),(AV,_,3,"Glisse encore."),("Ouvert sur le côté",_,0,"Peut se lever un peu."),"Prêt à recommencer.")],
 anim(5,[[0,0,0],[5,0,-160]],[[0,0],[5,0]],
  [[0,0,-8,0],[1,0,-7,0],[2,0,-3,8],[2.5,0,-2,16],[3,0,-3,10],[4,0,-7,0],[5,0,-8,0]],
  [[0,4,12,10],[.6,6,26,46],[1,8,28,54],[1.5,18,20,14],[2,33,6,-24],[2.5,34,-12,-52],[3,34,2,-34],[3.5,22,20,8],[4,10,28,48],[4.6,6,30,58],[5,4,26,46]],
  [[0,80,14,.3,0,0],[1,78,14,.1,0,0],[2.5,78,15,.1,0,0],[4,78,14,.1,0,0],[5,79,14,.05,0,0]],
  [b(0,OUV),[2.5,64,-8,96,-8,12],b(5,OUV)],{'g':[[0,5]],'d':[[0,4.4]]},{'g':0,'d':3},bassin=[[0,0],[1,10],[2.5,-10],[4,10],[5,8]],ep=[[0,0],[5,0]],vue=155,tangage={'d':[[0,0],[1.8,0],[2.5,-22],[3.2,0],[5,0]]}),
 "Bonne pour le trajet des pieds. "+S1,pre=['brush'])

m('double-brush',['Pied gauche d’abord','Pied droit d’abord'],"Deux Brush enchaînés : un pied brosse et croise devant, puis c'est le tour de l'autre.","Sache faire le Brush des deux côtés.",
 [("Ouvre le pied [g]","Pose ton poids sur le pied [d] et ouvre le pied [g] devant, pointe vers la [ge].",("Ouvert devant",_,1,"Pointe vers la [ge]."),("Glisse",_,3,"Porte le poids."),"Bras ouverts."),
  ("Brosse et croise le pied [g]","Ramène le pied [g] et croise-le devant, talon levé.",("Croise devant",_,1,"La pointe tourne vers la [de], talon levé.",'avant'),("Glisse dessous",_,3,"Porte le poids."),"Hanches souples, buste calme."),
  ("Change d'appui","Pose le pied [g] à plat à côté de l'autre et passe ton poids dessus.",("Se pose et prend le poids",_,3,"À plat."),("S'allège",_,1,"Prêt à partir."),"Pieds serrés."),
  ("Ouvre le pied [d]","Ouvre le pied [d] devant, pointe vers la [de].",("Glisse",_,3,"Porte le poids."),("Ouvert devant",_,1,"Pointe vers la [de]."),"Bras ouverts."),
  ("Brosse et croise le pied [d]","Ramène le pied [d] et croise-le devant, talon levé.",("Glisse dessous",_,3,"Porte le poids."),("Croise devant",_,1,"La pointe tourne vers la [ge], talon levé.",'avant'),"Hanches souples, buste calme."),
  ("Change d'appui","Pose le pied [d] à côté de l'autre, passe ton poids dessus et recommence.",("S'allège",_,1,"Prêt à partir."),("Se pose et prend le poids",_,3,"À plat."),"Prêt à recommencer.")],
 anim(6,[[0,0,0],[6,0,-120]],[[0,0],[6,0]],
  [[0,2,-10,0],[.6,16,-22,-40],[1,18,-24,-50],[1.5,26,-10,0],[2,27,8,44],[2.3,24,2,24],[2.6,12,-11,0],[3,0,-8,0],[4,0,-7,0],[5,0,-3,-8],[5.5,0,-7,0],[6,0,-9,0]],
  [[0,0,8,0],[1,0,7,0],[2,0,3,8],[2.6,0,7,0],[3,1,9,0],[3.6,16,22,40],[4,18,24,50],[4.5,26,10,0],[5,27,-8,-44],[5.3,24,-2,-24],[5.6,12,11,0],[6,0,8,0]],
  [[0,80,13,.8,0,0],[1,78,14,.93,0,0],[2,78,14,.9,0,0],[2.6,80,13,.6,0,0],[3,80,13,.2,0,0],[4,78,14,.07,0,0],[5,78,14,.1,0,0],[5.6,80,13,.4,0,0],[6,80,13,.8,0,0]],
  [b(0,OUV),[2,96,-8,64,-8,12],[3,80,-8,80,-8,10],[5,64,-8,96,-8,12],b(6,OUV)],{'g':[[0,2.1],[2.7,6]],'d':[[0,5.1],[5.7,6]]},{'g':3,'d':3},bassin=[[0,0],[1,-8],[2,10],[3,0],[4,8],[5,-10],[6,0]],ep=[[0,0],[6,0]],vue=155,cycles=2,
  tangage={'g':[[0,0],[1.5,0],[2,-26],[2.5,0],[6,0]],'d':[[0,0],[4.5,0],[5,-26],[5.5,0],[6,0]]}),
 "Moyenne : une vidéo de nuit, sans explication. Le sens de déplacement exact et l'angle de la pointe ne se voient pas.",pre=['brush'])

m('sweep-avant',['Vers la gauche','Vers la droite'],"Tu glisses en biais vers l'avant pendant que le pied de derrière balaye la glace en arc pour te pousser.","Sache faire le Sweep.",
 [("Pieds serrés","Glisse en biais vers la [ge], le pied [d] collé au talon du pied [g].",("Vers l’avant et la [ge]",_,2,"Devant, pointe vers la [ge]."),("Collé derrière",_,2,"Tout près du talon [g]."),"Genoux souples."),
  ("Écarte le pied [d]","Écarte le pied [d], pointe vers l'avant et l'extérieur.",("Glisse",_,3,"Porte le poids."),("S'écarte",_,1,"Sans quitter la glace."),"Le bassin s'ouvre un peu."),
  ("Balaye","Ramène le pied [d] en arc, pointe vers la [ge], en poussant la glace.",("Glisse",_,3,"Pointe vers la [ge]."),("Balaye en arc",_,2,"Pousse la glace."),"Buste stable.","Le moment exact de la poussée ne se voit pas bien."),
  ("Referme","Recolle le pied [d] derrière l'autre et recommence.",("Glisse",_,2,"À plat."),("Se recolle",_,2,"À plat."),"Prêt à recommencer.")],
 anim(4,([[0,-45],[4,-45]],[[0,34],[1,30],[2,32],[2.6,46],[4,40]]),[[0,-45],[4,-45]],
  [[0,12,0,-4],[1,12,0,-2],[2,12,-1,0],[3,12,0,-8],[4,12,0,-4]],[[0,-20,3,22],[.5,-22,8,30],[1,-22,18,44],[1.5,-14,38,58],[2,-14,46,50],[2.5,-28,38,22],[3,-34,16,0],[3.5,-26,5,14],[4,-20,3,22]],
  [[0,78,15,.45,0,0],[1,77,15,.25,0,0],[2,75,16,.18,0,0],[2.6,76,16,.3,0,0],[3,77,15,.3,0,0],[4,78,15,.45,0,0]],
  br(4),{'g':[[0,4]],'d':[[0,4]]},{'g':0,'d':0},cycles=3,bassin=[[0,-20],[1,-14],[2,-10],[3,-32],[4,-20]],ep=[[0,-22],[4,-22]],vue=120),
 "Moyenne : "+S1[0].lower()+S1[1:]+" Les deux lames restent sur la glace.",pre=['sweep'])

m('sweep-spin',['Tourne à gauche','Tourne à droite'],"Un Sweep dont le croisé se défait en tournant : tu finis par un tour sur place.","Sache faire le Sweep.",
 [("Balaye, pieds proches","Glisse lentement, le pied [d] devant l'autre.",("Derrière",_,2,"À plat."),("Devant",_,2,"À plat."),"Genoux pliés."),
  ("Croise largement","Croise le pied [d] loin devant l'autre et descends.",("Derrière, pointe vers la [ge]",_,2,"À plat."),("Croisé devant, pointe vers la [de]",_,2,"À plat."),"Bassin bas, prêt à tourner."),
  ("Décroise en tournant","Lance les épaules vers la [ge] : les jambes se décroisent toutes seules.",("Pivote et suit",_,1,"Se laisse entraîner."),("Pivote",_,3,"Porte surtout le poids."),"Les épaules lancent le tour.","On ne voit pas bien quel pied porte le poids au milieu du tour."),
  ("Pieds serrés","Rapproche les pieds et tourne, talons à peine levés.",("Serré, talon levé",_,2,"Tourne sur l'avant.",'avant'),("Serré, talon levé",_,2,"Tourne sur l'avant.",'avant'),"Corps droit, bras rapprochés."),
  ("Sors du tour","Écarte les pieds pour arrêter la rotation, puis recroise pour enchaîner.",("S'écarte",_,2,"À plat."),("S'écarte",_,2,"À plat."),"De face, bras ouverts.")],
 anim(5,[[0,0,0],[1,0,-20],[2,0,-30],[5,0,-34]],[[0,0],[2,0],[2.4,-20],[3,-130],[4,-270],[5,-360]],
  {'B':[[0,-12,-7,0],[.5,-17,-4,0],[1,-21,5,-8],[2,-22,19,-28],[2.45,-21,13,-10],[2.75,-19,-2,0],[3,-4,-13,4],[3.4,1,-8.5,2],[4,0,-8,0],[4.5,0,-12,-4],[5,0,-17,-8]]},
  {'B':[[0,12,7,0],[.5,17,4,0],[1,21,-5,8],[2,22,-19,28],[2.45,21,-13,22],[2.75,19,2,10],[3,4,13,4],[3.4,-1,8.5,2],[4,0,8,0],[4.5,0,12,4],[5,0,17,8]]},
  [[0,78,15,.5,0,0],[1,77,16,.5,0,0],[2,70,18,.5,0,0],[2.5,74,14,.6,0,0],[3,82,10,.62,0,0],[4,86,6,.5,0,0],[5,78,13,.5,0,0]],
  [b(0,OUV),[2,96,-6,56,-6,12],[3,70,-8,80,-8,16],[4,45,-28,45,-28,30],b(5,OUV)],{'g':[[0,5]],'d':[[0,5]]},{'g':0,'d':0},ep=[[0,0],[1.6,14],[2,8],[2.4,-40],[3,-152],[4,-278],[5,-360]],vue=155,
  tangage={'g':[[0,0],[2.9,0],[3.4,-14],[4.2,-14],[4.7,0],[5,0]],'d':[[0,0],[2.9,0],[3.4,-14],[4.2,-14],[4.7,0],[5,0]]}),
 "Moyenne : "+S1[0].lower()+S1[1:]+" La rotation totale est estimée.",pre=['sweep'])

m('drunken-sailor',['Départ pied droit','Départ pied gauche'],"Tu avances et tu recules en posant chaque fois le pied à angle droit de l'autre, comme un marin qui tangue.","Sache passer d'avant en arrière et glisser sur un pied des deux côtés.",
 [("Glisse sur le pied [d]","Glisse vers l'avant sur le pied [d], le pied [g] levé passe derrière.",("Levé, passe derrière",_,0,"Prêt à se poser."),(AV,_,3,"Porte tout le poids."),"Penche-toi du côté du pied libre."),
  ("Pose le pied [g] à angle droit","Pose le pied [g] derrière, à 90 degrés de l'autre. Touche d'abord avec l'avant de la lame.",("Posé derrière, en travers",_,3,"L'avant de la lame touche, puis la lame se pose à plat."),("Freine",_,1,"Appuie sur le talon.",'talon'),"Genou d'appui plié."),
  ("Forme un V et repars","Appuie sur le talon [g] pour changer de sens et laisse reculer le pied [d].",("Freine",_,1,"Appuie sur le talon.",'talon'),(AR,_,3,"Commence à reculer."),"Les pieds forment un V."),
  ("Croise le pied [g] devant","Passe le pied [g] devant l'autre et pose-le à angle droit.",("Passe devant",_,1,"Se pose à angle droit."),(AR,_,3,"Recule encore."),"Le bassin continue de tourner vers la [ge]."),
  ("Glisse sur le pied [g]","Glisse sur le pied [g], puis pose le pied [d] à angle droit.",("Glisse",_,3,"Porte tout le poids."),("Levé, puis se pose",_,1,"À angle droit."),"Les pieds forment encore un V."),
  ("Reviens sur le pied [d]","Repars vers l'avant sur le pied [d] et ramène le bassin de face.",("Se lève et repart derrière",_,0,"Prêt à recommencer."),(AV,_,3,"Porte tout le poids."),"Le bassin revient vers la [de].","Ce retour est en partie déduit.")],
 anim(6,[[0,0,0],[6,0,0]],[[0,0],[1,-12],[2,-60],[3,-118],[4,-158],[5,-180],[5.4,-130],[6,-10]],
  {'W':[[0,-14,16,0],[.6,-14,-26,-16],[1,-8,-40,-40],[1.6,-3,-52,-84],[2,-1,-52,-90],[3,-4,-50,-104],[3.4,-18,-52,-120],[3.8,-24,-62,-140],[4,-24,-62,-150],[4.6,-18,-40,-172],[5,-14,-24,-180],[5.4,-4,-16,-120],[6,-26,-34,-20]]},
  {'W':[[0,8,0,0],[1,8,-62,-2],[1.6,9,-86,-6],[2,9,-88,-10],[3,12,-80,-26],[4,14,-58,-48],[4.3,8,-62,-70],[4.6,-20,-76,-86],[4.85,-40,-54,-90],[5,-44,-44,-90],[5.4,-46,-52,-50],[6,-46,-92,-6]]},
  [[0,80,15,.95,-5,0],[1,78,16,.95,-5,0],[1.7,75,18,.5,0,0],[2,74,18,.3,0,0],[2.5,75,17,.35,0,0],[3,77,16,.85,0,0],[3.6,78,15,.95,0,0],[4,77,16,.4,0,0],[4.5,78,15,.05,0,0],[5,77,16,.35,0,0],[5.4,77,16,.9,0,0],[6,80,15,.95,-4,0]],
  [b(0,OUV),[2,60,-4,100,-4,12],[4,95,-4,65,-4,12],b(6,OUV)],{'g':[[1.7,3.15],[3.85,5.1]],'d':[[0,4.1],[4.9,6]]},{'g':4,'d':4},ep=[[0,-4],[1,-20],[2,-66],[3,-122],[4,-164],[5,-172],[5.4,-110],[6,0]],vue=250,
  tangage={'g':[[0,0],[1.2,-18],[1.68,-18],[1.95,0],[2.5,8],[3,8],[3.3,0],[6,0]],'d':[[0,0],[1.6,0],[1.9,8],[2.4,6],[2.8,0],[6,0]]}),
 "Bonne pour l'ordre des pieds, écrit à l'écran dans un tutoriel polonais. Le sens et l'ampleur des demi-tours varient d'une vidéo à l'autre.",erreurs=["Tu poses le pied [g] tout à plat : touche d'abord avec l'avant de la lame, puis reviens à plat."])

# jumped-x : les pieds s'échangent à chaque saut (contrôle vidéo JbvdGJe0XSs) ; un cycle = deux ouvertures
JX=[[0,38,9,4],[.6,38,9,4],[1.05,32,9,2],[1.5,8,9,0],[1.72,3,9,0],[2.12,-3,9,0],[2.4,-20,9,2],[2.75,-38,9,4],[3.25,-36,9,4],[3.7,-8,9,0],[3.92,-3,9,0],[4.3,3,9,0],[4.6,24,9,3],[4.85,38,9,4],[5,38,9,4]]
JG=[[t,-f,-l,-h] for t,f,l,h in JX]
sol=[[0,1.08],[1.68,2.16],[2.7,3.28],[3.88,4.33],[4.8,5]]
m('jumped-x',['Pied droit devant d’abord','Pied gauche devant d’abord'],"De petits sauts en avançant : pieds ouverts, puis serrés, puis ouverts avec l'autre pied devant.","Sache faire de petits sauts sur deux pieds en glissant.",
 [("Pieds ouverts, le [d] devant","Glisse le pied [d] loin devant sur le talon et le pied [g] loin derrière sur la pointe.",("Derrière, talon levé",_,2,"Sur l'avant de la lame.",'avant'),("Devant, pointe levée",_,2,"Sur le talon.",'talon'),"Buste droit, bras le long du corps."),
  ("Saute et resserre","Saute de quelques centimètres : les pieds se rejoignent sous toi, côte à côte et parallèles.",("Revient sous toi",_,2,"À plat, tout près de l'autre."),("Revient sous toi",_,2,"À plat, tout près de l'autre."),"Genoux souples.","On ne voit pas si les lames touchent la glace à ce moment."),
  ("Rouvre, le pied [g] devant","Ressaute et ouvre les pieds : le [g] part devant sur le talon, le [d] derrière sur la pointe.",("Devant, pointe levée",_,2,"Sur le talon.",'talon'),("Derrière, talon levé",_,2,"Sur l'avant de la lame.",'avant'),"Buste droit, garde le rythme."),
  ("Saute et resserre encore","Ramène de nouveau les pieds sous toi, côte à côte.",("Revient sous toi",_,2,"À plat, tout près de l'autre."),("Revient sous toi",_,2,"À plat, tout près de l'autre."),"Genoux souples."),
  ("Rouvre, le pied [d] devant","Retrouve la position de départ et recommence.",("Derrière, talon levé",_,2,"Sur l'avant de la lame.",'avant'),("Devant, pointe levée",_,2,"Sur le talon.",'talon'),"Une ouverture toutes les trois quarts de seconde environ.")],
 anim(5,[[0,0,0],[5,0,-230]],[[0,0],[5,0]],JG,JX,
  [[0,84,7,.5,0,0],[.8,80,8,.5,0,0],[1.35,87,6,.5,0,0],[1.9,81,8,.5,0,0],[2.45,87,6,.5,0,0],[3,83,8,.5,0,0],[3.5,87,6,.5,0,0],[4,81,8,.5,0,0],[4.55,87,6,.5,0,0],[5,84,7,.5,0,0]],
  [[0,40,-60,40,-60,14],[5,40,-60,40,-60,14]],{'g':sol,'d':sol},{'g':0,'d':0},vue=235,cycles=3,
  saut=[[0,0],[1.05,0],[1.39,7],[1.74,0],[2.15,0],[2.45,7],[2.72,0],[3.25,0],[3.59,7],[3.94,0],[4.3,0],[4.56,7],[4.82,0],[5,0]],
  tangage={'g':[[0,-28],[.8,-28],[1.5,0],[2.2,0],[2.7,20],[3.1,20],[3.7,0],[4.35,0],[4.85,-28],[5,-28]],'d':[[0,20],[.8,20],[1.5,0],[2.2,0],[2.7,-28],[3.1,-28],[3.7,0],[4.35,0],[4.85,20],[5,20]]}),
 "Moyenne : "+S1[0].lower()+S1[1:])

m('shuffle-side-step',['Vers la gauche','Vers la droite'],"Tu te déplaces de côté : un pied se pose loin, puis l'autre passe devant et se pose croisé.","Sache faire le Shuffle.",
 [("Appui sur le pied [d]","Mets ton poids sur le pied [d], croisé devant, et lève le pied [g] derrière toi.",("Se lève derrière",_,0,"Genou plié, prêt à partir de côté."),("Croisé devant",_,3,"À plat, pointe vers la [ge]."),"Bras ouverts."),
  ("Pose le pied [g] loin sur le côté","Sors le pied [g] et pose-le loin à [ge], pointe vers le déplacement.",("Se pose loin sur le côté",_,2,"Pointe vers la [ge], 45 degrés ou plus."),("Pousse",_,2,"Donne l'élan."),"Pieds écartés."),
  ("Lève le pied [d] derrière","Laisse glisser le pied [g] et lève l'autre derrière toi.",("Glisse vers la [ge]",_,3,"Porte le poids."),("Se lève derrière",_,0,"Genou plié."),"Petit rebond."),
  ("Croise le pied [d] devant","Fais passer le pied [d] devant l'autre et pose-le croisé.",("Porte, puis s'allège",_,2,"À plat."),("Passe devant et se pose croisé",_,2,"Pointe vers la [ge]."),"Le corps continue vers la [ge]."),
  ("Recommence","Passe ton poids sur le pied [d], lève le pied [g] derrière et repars.",("Se lève derrière",_,0,"Genou plié."),("Croisé devant",_,3,"Porte le poids."),"Petit rebond.","Le glissement talon-pointe propre au Shuffle ne se voit pas.")],
 anim(5,[[0,0,0],[5,0,0]],[[0,-20],[5,-20]],
  {'W':[[0,8,20,-30],[.5,0,20,-32],[1,-22,16,-38],[1.5,-48,8,-44],[2,-58,4,-46],[3,-66,4,-46],[4,-72,4,-45],[4.4,-76,9,-40],[5,-82,20,-30]]},
  {'W':[[0,0,-14,-42],[1,-6,-14,-43],[2,-12,-14,-43],[2.4,-14,-2,-40],[3,-26,24,-34],[3.3,-36,12,-34],[3.55,-46,-14,-38],[3.8,-66,-22,-42],[4,-78,-18,-44],[5,-90,-14,-42]]},
  [[0,82,11,1,0,0],[.6,81,11,.97,0,0],[1.2,80,12,.85,0,0],[2,79,12,.45,0,0],[2.6,82,11,.08,0,0],[3,83,11,.04,0,0],[3.6,81,12,.12,0,0],[4,80,12,.55,0,0],[4.5,82,11,.96,0,0],[5,82,11,1,0,0]],
  [b(0,OUV),[1.6,84,-14,66,-20,14],[3,72,-14,80,-10,14],b(5,OUV)],{'g':[[1.85,4.15]],'d':[[0,2.2],[3.9,5]]},{'g':[[0,24],[.6,20],[1.2,9],[1.9,0],[4.1,0],[4.6,12],[5,24]],'d':[[0,0],[2.2,0],[2.6,12],[3,26],[3.35,14],[3.7,7],[3.95,0],[5,0]]},bassin=[[0,-22],[2,-12],[3,-14],[4,-26],[5,-22]],ep=[[0,-8],[5,-8]],vue=180,cycles=3,
  tangage={'g':[[0,-40],[.7,-28],[1.6,0],[4.1,0],[5,-40]],'d':[[0,0],[2.2,0],[3,-44],[3.6,-12],[4,0],[5,0]]}),
 "Moyenne : une seule vidéo sans explication, et le pas n'y est pas toujours régulier. Le trajet des pieds y a été relu une deuxième fois.",pre=['shuffle'])

m('korean-arriere',['Tourne à droite','Tourne à gauche'],"Des tours en continu, jambes toujours croisées, en reculant sur un petit cercle.","Sache faire le Korean Spin.",
 [("Pars en reculant","Recule sur deux pieds, le pied [g] un peu devant l'autre.",("Devant",_,2,"À plat."),("Derrière",_,2,"À plat."),"Bras ouverts."),
  ("Croise","Croise le pied [g] devant et tourne vers la [de].",("Croisé devant",_,2,"À plat."),("Croisé derrière",_,2,"Talon levé.",'avant'),"Genoux pliés, bras [g] en avant."),
  ("Tourne jambes croisées","Continue de tourner et passe ton poids sur le pied [d].",("Pivote",_,1,"S'allège."),("Pivote",_,3,"Prend le poids."),"Le regard mène le tour.","On ne voit pas bien quel pied porte le poids à chaque quart de tour."),
  ("Écarte à peine et recroise","Écarte un peu le pied [g], puis repasse-le devant et reprends ton poids dessus.",("Repasse devant",_,3,"Prend le poids."),("Reste derrière",_,1,"Sur la pointe.",'avant'),"Reste bas."),
  ("Finis le tour","Garde les jambes croisées et enchaîne le tour suivant sans t'arrêter.",("Croisé devant",_,2,"À plat."),("Croisé derrière",_,2,"Talon levé.",'avant'),"Un tour dure un peu plus de deux secondes.")],
 (lambda P:anim(5,([[t,h+180] for t,h in P],[[0,44],[5,42]]),P,
  [[0,8,-9,0],[1,17,-7,0],[1.6,19,3,-6],[2,18,8,-10],[2.6,18,8,-8],[3,20,2,-4],[3.4,21,-2,0],[3.8,19,6,-8],[4,18,8,-10],[5,18,8,-10]],
  [[0,-8,9,0],[1,-16,7,4],[1.6,-18,-3,10],[2,-18,-8,14],[2.6,-18,-8,12],[3,-18,-5,8],[3.4,-18,-4,8],[4,-18,-8,14],[5,-18,-8,14]],
  [[0,80,14,.5,0,0],[1,77,16,.5,0,0],[2,76,16,.5,0,0],[2.6,77,15,.75,0,0],[3,77,15,.72,0,0],[3.6,76,16,.3,0,0],[4,76,16,.25,0,0],[5,76,16,.5,0,0]],
  [b(0,OUV),[1.6,44,-6,96,-6,12],[5,44,-6,96,-6,12]],{'g':[[0,5]],'d':[[0,5]]},{'g':0,'d':0},ep=[[t,h+14*min(1,t)] for t,h in P],vue=205,cycles=2,
  tangage={'d':[[0,0],[1,0],[1.7,-22],[2.3,-20],[2.8,-4],[3.3,-10],[3.9,-24],[5,-22]]}))([[0,0],[1,14],[2,100],[3,190],[4,280],[5,360]]),
 "Moyenne : une seule vidéo sans explication, mais le sens et le rythme sont nets.",pre=['korean-spin'])

m('triangle-inverse',['Tourne à gauche','Tourne à droite'],"Les talons se touchent, puis les pointes, puis les talons : à chaque cycle, tu tournes d'environ trois quarts de tour.","Sache faire le Triangle. Apprends les deux positions en V à l'arrêt avant de les relier.",
 [("Talons serrés, pointes ouvertes","Mets les pieds en V, talons ensemble, à angle droit. Garde ton poids sur le pied [g].",("Pointe vers la [ge]",_,3,"Porte le poids."),("Pointe vers la [de]",_,1,"Prêt à pivoter."),"Buste un peu en arrière, mains à hauteur de poitrine."),
  ("Tourne le pied [d]","Lève le talon [d] et fais pivoter le pied vers la [ge], sur l'avant de la lame.",("Recule un peu",_,3,"Porte le poids."),("Pivote, talon levé",_,1,"Sur l'avant de la lame.",'avant'),"Les genoux se rapprochent."),
  ("Pointes serrées, talons ouverts","Arrive en V inversé : les deux pointes ensemble, les talons écartés.",("Pointe vers l'intérieur",_,2,"À angle droit de l'autre."),("Pointe vers l'intérieur",_,2,"À angle droit de l'autre."),"Genoux serrés, buste un peu en avant."),
  ("Avance le pied [d]","Avance le pied [d] jusqu'à ce que son talon touche la pointe [ge].",("Pivote, talon levé",_,1,"Sur l'avant de la lame.",'avant'),("Avance",_,3,"Prend le poids."),"La rotation vers la [ge] continue."),
  ("Reviens talons serrés","Finis de pivoter le pied [g] pour retrouver les talons ensemble, puis recommence.",("Fini son pivot".replace('Fini','Finit'),_,3,"Reprend le poids."),("Pointe vers la [de]",_,1,"Talon contre talon."),"Buste un peu en arrière. Le trajet dessine un pentagone.")],
 anim(5,[[0,0,0],[5,0,0]],[[0,0],[.6,0],[1,-8],[2,-72],[3,-135],[4,-200],[5,-260]],
  {'W':[[0,-14.5,-10,-45],[1,-14.5,-9,-46],[2,-9,-3,-66],[3,0,0,-90],[3.3,0,0,-92],[3.6,-5,-6,-120],[4,-14,-20,-196],[4.4,-14,-21,-248],[4.7,-5,-16,-285],[5,.5,-10,-305]]},
  {'W':[[0,14.5,-10,45],[1,15,-11,40],[1.4,16,-24,0],[2,8,-37,-70],[2.5,-8,-34,-135],[3,-20,-23,-180],[3.5,-25.5,-4,-188],[4,-26,14,-200],[4.5,-25,20,-210],[5,-23,20,-215]]},
  [[0,83,3,.35,0,0],[1,81,6,.15,0,0],[2,79,11,.12,0,0],[3,78,16,.5,0,0],[4,80,11,.93,0,0],[4.6,81,6,.75,0,0],[5,83,3,.4,0,0]],
  [[0,42,-14,42,-14,26],[5,42,-14,42,-14,26]],{'g':[[0,5]],'d':[[0,5]]},{'g':0,'d':0},ep=[[0,0],[1,-14],[2,-78],[3,-141],[4,-206],[5,-262]],vue=155,cycles=3,
  tangage={'d':[[0,0],[1,0],[1.4,-20],[2.4,-20],[2.9,0],[5,0]],'g':[[0,0],[3.1,0],[3.6,-22],[4.4,-22],[4.9,0],[5,0]]}),
 "Bonne : un tutoriel parlé précis, confirmé par deux vidéos.",pre=['triangle'],erreurs=["Tu tournes beaucoup moins de 270 degrés par cycle : tes pieds restent trop serrés.","Tu tournes plus de 270 degrés : tu découpes des courbes au lieu de pivoter.","Tes mains sont trop près du corps : tu tournes trop vite."])

# ---------------------------------------------------------------- lot 2 : freinages
def recul(v0,n,f=1):return [[0,0,0],*[[i,0,round(v0*sum((1-j/n)**f for j in range(i)))] for i in range(1,n+1)]]
m('split-stop-talons',['Vue normale','Vue en miroir'],"En reculant, tu ouvres les jambes de chaque côté et tu freines sur les deux talons.","Sache faire le V-Stop, et sois assez souple pour ouvrir les jambes. Échauffe-toi bien.",
 [("Recule","Recule doucement sur deux pieds, sous ton bassin.",(AR,_,2,"À plat."),(AR,_,2,"À plat."),"Genoux souples."),
  ("Commence à ouvrir","Laisse les pieds s'écarter, pointes vers l'extérieur.",("S'écarte",_,2,"Pointe vers la [ge]."),("S'écarte",_,2,"Pointe vers la [de]."),"Buste droit."),
  ("Passe sur les talons","Lève les deux pointes et tends les jambes.",("Sur le talon",_,2,"Pointe levée.",'talon'),("Sur le talon",_,2,"Pointe levée.",'talon'),"Bras écartés.","On ne voit pas quelle partie du talon frotte."),
  ("Tiens l'écart","Garde les jambes ouvertes et laisse les talons freiner.",("Tendu sur le côté",_,2,"Le talon racle.",'talon'),("Tendu sur le côté",_,2,"Le talon racle.",'talon'),"Buste droit ou un peu en avant, bras ouverts."),
  ("Referme","Repose les lames à plat et ramène les pieds sous toi.",("Revient à plat",_,2,"Sous ton bassin."),("Revient à plat",_,2,"Sous ton bassin."),"Redresse-toi.")],
 (lambda A:anim(5,[[0,0,0],[1,0,90],[2,0,165],[3,0,218],[4,0,250],[5,0,254]],[[0,0],[5,0]],[[t,f,-l,-h] for t,f,l,h in A],A,
  [[0,82,12,.5,0,0],[1,80,13,.5,0,0],[2,84,12,.5,0,0],[2.6,84,10,.5,0,-3],[3,81,9,.5,0,-3],[4,79,9,.5,0,-3],[4.5,84,14,.5,0,0],[5,82,12,.5,0,0]],
  [b(0,OUV),[2,84,-2,84,-2,8],[3,88,8,88,8,5],[4,88,8,88,8,5],b(5,OUV)],{'g':[[0,5]],'d':[[0,5]]},{'g':0,'d':0},vue=180,derape='.9',
  tangage={k:[[0,0],[2,0],[2.6,24],[3,36],[4,36],[4.4,8],[4.6,0],[5,0]] for k in'gd'}))([[0,0,9,0],[1,0,11,8],[1.5,2,20,34],[2,2,34,48],[2.5,2,47,62],[3,2,57,72],[3.6,2,61,76],[4,2,61,76],[4.5,1,32,36],[5,0,9,0]]),
 "Bonne pour la position, lue sur une vidéo sans explication.",pre=['v-stop'])

m('split-stop-talon-pointe',['Pied droit devant','Pied gauche devant'],"Un freinage en grand écart avant : un talon devant, une pointe derrière, et une main sur la glace.","Gants obligatoires. Sois très souple et échauffé, et entraîne-toi d'abord à l'arrêt.",
 [("Glisse et baisse-toi","Glisse le pied [d] devant et penche-toi, une main vers la glace.",("Derrière",_,2,"À plat."),("Devant",_,2,"À plat."),"Buste penché en avant."),
  ("Ouvre les jambes","Avance le pied [d] sur le talon, recule le pied [g] sur la pointe et pose la main [ge].",("Recule sur la pointe",_,1,"Talon levé.",'avant'),("Avance sur le talon",_,1,"Pointe levée.",'talon'),"La main se pose devant ton bassin, entre les jambes.","On ne voit pas quelle main touche la glace. La gauche est déduite.".replace('La gauche','La main [ge]')),
  ("Tiens le grand écart","Laisse le talon et la pointe racler la glace, la main sert de troisième appui. Garde les deux jambes tendues, le bassin haut.",("Tendu derrière",_,1,"Sur la pointe.",'avant'),("Tendu devant",_,1,"Talon posé, pointe levée.",'talon'),"L'autre bras part vers le haut ou l'arrière."),
  ("Remonte","Pousse sur la main et ramène les deux pieds sous toi.",("Revient",_,2,"À plat."),("Revient à plat",_,2,"À plat."),"Redresse-toi.","La sortie est déduite.")],
 anim(4,[[0,0,0],[1,0,-80],[2,0,-135],[3,0,-160],[4,0,-163]],[[0,0],[4,0]],
  [[0,-16,-9,0],[1,-32,-8,0],[1.5,-60,-8,0],[2,-78,-7,0],[3,-80,-7,0],[3.4,-46,-8,0],[4,-10,-9,0]],[[0,16,9,0],[1,32,8,0],[1.5,46,8,0],[2,58,7,0],[3,60,7,0],[3.4,46,8,0],[4,10,9,0]],
  [[0,78,24,.5,0,0],[1,68,44,.5,0,0],[1.6,78,72,.55,0,0],[2,79,104,.58,0,0],[3,78,106,.58,0,0],[3.4,77,56,.54,0,0],[4,81,14,.5,0,0]],
  [[0,60,-24,75,-15,12],[1,40,-50,88,0,10],[2,30,-60,96,34,6],[3,30,-60,96,40,6],[4,75,-14,75,-14,12]],{'g':[[0,4]],'d':[[0,4]]},{'g':0,'d':0},vue=255,derape='true',
  tangage={'g':[[0,0],[1,-12],[1.6,-40],[2,-48],[3,-50],[3.5,-20],[4,0]],'d':[[0,0],[1,4],[1.6,22],[2,34],[3,34],[3.5,8],[4,0]]},
  mains={'g':[[0,0,26,-8,30],[1.1,0,20,-8,20],[1.65,1,38,-6,4],[3.05,1,38,-6,4],[3.5,0,22,-8,24],[4,0,26,-8,30]]}),
 "Moyenne : une courte vidéo sans explication.")

m('inward-toe-stop',['Vue normale','Vue en miroir'],"En reculant, tu sautes légèrement et tu retombes sur l'avant des deux lames, pointes tournées vers l'intérieur.","Sache freiner sur les pointes en reculant. Ce freinage demande des genoux et des chevilles solides.",
 [("Recule","Recule sur deux pieds, écartés comme les hanches.",(AR,_,2,"À plat."),(AR,_,2,"À plat."),"Bras ouverts."),
  ("Fléchis","Descends très bas, presque accroupi.",("Se rapproche",_,2,"À plat."),("Se rapproche",_,2,"À plat."),"Buste penché, mains aux genoux."),
  ("Petit saut","Saute juste assez pour écarter les deux pieds.",("S'écarte en l’air",_,0,"Le talon part vers l'extérieur."),("S'écarte en l’air",_,0,"Le talon part vers l'extérieur."),"Les bras s'ouvrent."),
  ("Pose sur les pointes","Retombe sur l'avant des lames, pieds loin de chaque côté, talons vers l'extérieur.",("Loin sur le côté",_,2,"Avant de la lame, talon levé.",'avant'),("Loin sur le côté",_,2,"Avant de la lame, talon levé.",'avant'),"Pousse les genoux l'un vers l'autre."),
  ("Écarte les pointes","Pousse les deux pointes vers l'extérieur : c'est cette poussée qui freine.",("Pousse vers la [ge]",_,2,"Avant de la lame.",'avant'),("Pousse vers la [de]",_,2,"Avant de la lame.",'avant'),"Genoux serrés, bras à l'horizontale."),
  ("Referme","Repose les lames à plat et ramène les pieds sous toi.",("À plat",_,2,"Sous ton bassin."),("À plat",_,2,"Sous ton bassin."),"Redresse-toi.","La sortie est déduite.")],
 (lambda A:anim(6,[[0,0,0],[1,0,80],[2,0,155],[3,0,220],[4,0,262],[5,0,282],[6,0,285]],[[0,0],[6,0]],[[t,f,-l,-h] for t,f,l,h in A],A,
  [[0,82,12,.5,0,0],[1,79,16,.5,0,0],[1.7,56,34,.5,0,0],[2,54,34,.5,0,0],[2.5,84,14,.5,0,0],[3,78,14,.5,0,0],[3.5,69,18,.5,0,0],[4,66,18,.5,0,0],[5,62,18,.5,0,0],[5.5,74,16,.5,0,0],[6,82,12,.5,0,0]],
  [b(0,OUV),[1.8,20,-46,20,-46,30],[2.5,80,6,80,6,8],[4,86,0,86,0,6],[5,88,2,88,2,5],b(6,OUV)],{'g':[[0,2.1],[2.92,6]],'d':[[0,2.1],[2.92,6]]},{'g':0,'d':0},vue=180,derape='.9',saut=[[0,0],[2.07,0],[2.5,10],[2.93,0],[6,0]],
  tangage={k:[[0,0],[2.1,0],[2.9,-34],[3.3,-38],[5,-38],[5.5,-8],[6,0]] for k in'gd'}))([[0,0,10,0],[1,0,10,0],[2,0,8.5,0],[2.5,0,22,-18],[3,0,36,-38],[4,0,42,-44],[5,0,50,-46],[5.5,0,28,-20],[6,0,10,0]]),
 "Bonne : le principe est expliqué dans une vidéo et la position est visible dans une autre.",pre=['backwards-double-toe'],erreurs=["Tu mets tout ton poids sur les pointes sans pousser vers l'extérieur : ça ne freine pas."])

m('eagle-stop-pointes',['Vue normale','Vue en miroir'],"Comme l'Eagle Stop, mais tu freines sur l'avant des deux lames, pieds ouverts sur une ligne.","Sache faire l'Eagle et l'Eagle Stop.",
 [("Glisse en Eagle","Glisse de face, pointes ouvertes de chaque côté, pieds sur une même ligne.",("Pointe vers la [ge]",_,2,"À plat."),("Pointe vers la [de]",_,2,"À plat."),"De face, bras ouverts."),
  ("Ouvre et plie","Écarte les pieds et plie les genoux vers l'extérieur.",("S'écarte",_,2,"À plat."),("S'écarte",_,2,"À plat."),"Bassin plus bas, buste droit."),
  ("Lève les talons","Lève les deux talons : l'avant des lames racle et projette de la neige.",("Talon levé",_,2,"L'avant de la lame racle.",'avant'),("Talon levé",_,2,"L'avant de la lame racle.",'avant'),"Buste au-dessus des pieds, un peu en arrière."),
  ("Repose les talons","Repose les lames et rapproche les pieds.",("À plat",_,2,"Se rapproche."),("À plat",_,2,"Se rapproche."),"Redresse-toi.")],
 (lambda A:anim(4,[[0,0,0],[1,0,-105],[2,0,-195],[3,0,-245],[4,0,-250]],[[0,0],[4,0]],[[t,f,-l,-h] for t,f,l,h in A],A,
  [[0,84,8,.5,0,2],[1,80,8,.5,0,2],[2,73,8,.5,0,1],[2.5,72,4,.5,0,-4],[3,73,4,.5,0,-4],[4,83,9,.5,0,1]],
  [[0,86,-2,86,-2,6],[4,86,-2,86,-2,6]],{'g':[[0,4]],'d':[[0,4]]},{'g':0,'d':0},vue=180,derape='.9',
  tangage={k:[[0,0],[1.9,0],[2.3,-26],[3,-30],[3.4,-6],[4,0]] for k in'gd'}))([[0,-3,22,86],[1,-3,26,88],[2,-3,38,88],[3,-3,40,88],[4,-2,22,80]]),
 "Moyenne : une vidéo sans explication, mais les pieds sont bien visibles.",pre=['eagle','eagle-stop'])

m('backwards-single-toe',['Freinage du pied gauche','Freinage du pied droit'],"En reculant, tu freines sur l'avant d'une seule lame, l'autre pied rangé derrière.","Sache faire le Backwards Double Toe Stop.",
 [("Recule, buste penché","Recule sur deux pieds, buste en avant et bras tendus devant.",(AR,_,2,"Sous ton bassin."),(AR,_,2,"Sous ton bassin."),"Buste bien penché en avant."),
  ("Allège le pied [d]","Lève le pied [d] et range-le derrière la cheville [ge].",(AR,_,3,"À plat, genou plié."),("Se range derrière",_,0,"Tout près de la cheville [ge]."),"Redresse-toi peu à peu."),
  ("Monte sur l'avant de la lame","Lève le talon [g] : l'avant de la lame racle la glace.",("Talon levé",_,3,"Freine sur l'avant de la lame.",'avant'),("Rangé derrière",_,0,"Ne bouge pas."),"Buste presque droit, bras ouverts."),
  ("Tiens","Garde la position jusqu'à l'arrêt, genou plié.",("Talon levé",_,3,"Continue de racler.",'avant'),("Rangé derrière",_,0,"Ne bouge pas."),"Reste immobile."),
  ("Repose","Repose le talon [g], puis l'autre pied.",("À plat",_,2,"Porte le poids."),("Se pose",_,2,"À côté."),"Redresse-toi.","La sortie est déduite.")],
 anim(5,[[0,0,0],[1,0,90],[2,0,175],[3,0,235],[4,0,268],[5,0,272]],[[0,0],[5,0]],
  [[0,0,-9,0],[1,0,-7,0],[1.7,0,-2,0],[4.2,0,-2,0],[5,0,-9,0]],[[0,0,9,0],[1,0,10,0],[1.5,-14,11,4],[2,-26,6,8],[3,-27,5,8],[4,-26,6,8],[4.5,-12,11,4],[5,0,9,0]],
  [[0,76,42,.5,0,0],[1,77,34,.35,0,0],[1.7,78,20,.03,0,0],[2,78,16,.02,0,0],[2.6,80,10,.02,0,-3],[4,80,9,.02,0,-3],[4.5,80,12,.2,0,0],[5,82,12,.5,0,0]],
  [[0,18,-4,18,-4,8],[1,34,-4,34,-4,8],[2,74,-4,74,-4,8],[3,84,4,84,4,6],[4,84,4,84,4,6],b(5,OUV)],{'g':[[0,5]],'d':[[0,1.15],[4.8,5]]},{'g':0,'d':[[0,2],[1.5,9],[2,14],[4,14],[4.6,5],[5,2]]},vue=250,derape='true',
  tangage={'g':[[0,0],[1.9,0],[2.4,-32],[2.8,-38],[4,-38],[4.5,0],[5,0]],'d':[[0,0],[1.2,0],[1.8,-24],[4,-26],[4.7,0],[5,0]]}),
 "Moyenne : une vidéo sans explication, très lisible de profil. Les deux pieds sont possibles.",pre=['backwards-double-toe'])

m('backwards-double-toe',['Vue normale','Vue en miroir'],"En reculant, tu lèves les deux talons et tu freines sur l'avant des lames.","Sache reculer à l'aise, genoux souples.",
 [("Recule","Recule sur deux pieds, écartés comme les épaules.",(AR,_,2,"À plat."),(AR,_,2,"À plat."),"Genoux souples."),
  ("Fléchis, buste en avant","Plie les genoux et penche le buste un peu en avant.",("Parallèle",_,2,"À plat."),("Parallèle",_,2,"À plat."),"Bras ouverts, regard devant."),
  ("Lève les deux talons","Lève les talons ensemble : l'avant des lames racle la glace.",("Talon levé",_,2,"Freine sur l'avant.",'avant'),("Talon levé",_,2,"Freine sur l'avant.",'avant'),"Garde les genoux pliés.","L'angle des pieds pendant le freinage ne se voit pas bien."),
  ("Repose","Repose les talons une fois arrêté.",("À plat",_,2,"Porte le poids."),("À plat",_,2,"Porte le poids."),"Redresse-toi.")],
 anim(4,[[0,0,0],[1,0,95],[2,0,180],[3,0,225],[4,0,230]],[[0,0],[4,0]],[[0,0,-15,0],[4,0,-14,0]],[[0,0,15,0],[4,0,14,0]],
  [[0,81,13,.5,0,0],[1,78,18,.5,0,0],[2,74,24,.5,0,0],[2.5,75,20,.5,0,-3],[3,75,19,.5,0,-3],[4,82,12,.5,0,0]],
  br(4,[72,-8,72,-8,12]),{'g':[[0,4]],'d':[[0,4]]},{'g':0,'d':0},vue=235,derape='true',tangage={k:[[0,0],[1.9,0],[2.4,-32],[3,-34],[3.5,-4],[4,0]] for k in'gd'}),
 "Moyenne : pas de vidéo sur Freestylepedia, décrit d'après un passage titré d'une compilation (à 2:32).",videos=[["Backwards toe stop dans une compilation (à 2:32)","https://www.youtube.com/watch?v=dNKy9PEhcG0&t=152s"]])

CR="Le bassin et l'inclinaison sont estimés."
m('x-stop',['Pied droit d’abord','Pied gauche d’abord'],"Tu freines sur les deux carres extérieures, jambes croisées, pointes tournées l'une vers l'autre.","Sache faire l'Outside Edge des deux côtés. Commence par ton meilleur côté, à faible vitesse.",
 [("Prends de l'élan","Avance sur deux pieds, bras ouverts.",(AV,_,2,"À plat."),(AV,_,2,"À plat."),"Genoux souples."),
  ("Freine en carre extérieure","Tourne le pied [d] vers la [de] et freine dessus, comme dans l'Outside Edge.",("Se lève",_,0,"Prêt à passer devant."),("En travers, pointe vers la [de]",'ext',3,"Racle sur la carre extérieure."),"Penche-toi en arrière, à l'opposé du déplacement.",CR),
  ("Pose l'autre pied devant","Croise la jambe [ge] devant et pose le pied [g], pointe vers la [ge].",("Croisé devant, pointe vers la [ge]",'ext',1,"Se pose sur sa carre extérieure."),("En travers",'ext',3,"Continue de racler."),"Descends plus bas."),
  ("Partage le poids","Mets la moitié du poids sur chaque pied et freine fort.",("En travers",'ext',2,"Pointe presque contre l'autre pointe."),("En travers",'ext',2,"Reste sur la carre extérieure."),"Genoux bien pliés, bras écartés à l'horizontale."),
  ("Relève-toi","Décroise les jambes une fois arrêté.",("Se décroise",_,2,"À plat."),("Se décroise",_,2,"À plat."),"Redresse-toi.","La sortie est déduite.")],
 anim(5,[[0,0,0],[1,0,-100],[2,0,-190],[3,0,-245],[4,0,-268],[5,0,-270]],[[0,0],[5,0]],
  [[0,0,-10,0],[1,2,-10,0],[1.5,12,-18,-10],[2,26,-8,-20],[2.5,29,8,-50],[2.85,19,15,-70],[3,18,16,-74],[4,20,16.5,-76],[4.2,27,20,-60],[4.35,31,17,-40],[4.6,31,-3,-10],[4.8,17,-11,0],[5,2,-11,0]],
  [[0,0,10,0],[1,2,10,2],[1.5,0,6,45],[2,-2,0,72],[2.5,-4,-10,76],[3,-5,-14,76],[4,-5,-15,76],[4.3,-6,-12,40],[4.6,-4,-2,12],[4.8,-2,8,4],[5,0,10,0]],
  [[0,80,13,.5,0,0],[1,78,14,.7,3,0],[2,78,12,.96,13,0],[2.5,74,14,.9,14,0],[3,68,18,.6,14,0],[3.9,65,18,.5,13,0],[4.2,81,16,.5,9,0],[4.5,82,15,.5,4,0],[5,81,12,.5,0,0]],
  [b(0,OUV),[1.6,84,-6,84,-6,8],[4,88,4,88,4,5],b(5,OUV)],{'g':[[0,1.1],[2.9,4.35],[4.85,5]],'d':[[0,5]]},{'g':9,'d':0},bassin=[[0,0],[1,6],[2,45],[3,20],[4,8],[5,0]],vue=205,libre=[[0,0],[1.6,0],[2.4,1],[4.4,1],[5,0]],derape='true',vers=(0,1),droit=0),
 "Bonne : expliqué à l'oral et vu dans deux vidéos.",pre=['outside-edge'],erreurs=["Tu restes trop haut : sans descendre, les chevilles ne peuvent pas prendre les deux carres extérieures.","Tu gardes le poids sur un seul pied."])

m('cross-acid',['Freinage du pied droit','Freinage du pied gauche'],"Un pied freine sur sa carre extérieure pendant que l'autre croise devant et pique la glace avec sa pointe.","Sache faire l'Outside Edge. Voici la version facile : le pied qui freine reste derrière.",
 [("Prends de l'élan","Pousse avec le pied [g] et glisse sur le pied [d].",("Pousse derrière",_,1,"Prêt à passer devant."),(AV,_,3,"Porte le poids."),"Buste en avant, bras devant."),
  ("Mets le pied [d] en travers","Tourne le pied [d] vers la [de] et freine sur la carre extérieure.",("Passe devant",_,0,"Au ras de la glace."),("En travers",'ext',3,"Commence à racler."),"Le corps part un peu en arrière."),
  ("Croise le pied [g]","Croise vite le pied [g] devant l'autre et pose sa pointe.",("Croisé devant, sur la pointe",_,1,"La pointe touche la glace.",'avant'),("Dérape",'ext',3,"Continue de racler."),"Bras levés pour l'équilibre.",CR),
  ("Tiens jusqu'à l'arrêt","Garde la position, poids sur le pied [d].",("Reste sur la pointe",_,1,"Croisé devant.",'avant'),("Dérape",'ext',3,"Porte presque tout le poids."),"Genoux pliés, un bras en haut."),
  ("Redresse-toi","Décroise le pied [g] et remets-toi droit.",("Se décroise",_,2,"À plat."),("À plat",_,2,"À plat."),"Redresse-toi.")],
 anim(5,[[0,0,0],[1,0,-105],[2,0,-195],[3,0,-250],[4,0,-280],[5,0,-283]],[[0,0],[1,10],[2,70],[3,80],[4,90],[5,90]],
  [[0,-32,-12,-20],[.6,-36,-13,-15],[1,-8,-15,0],[1.5,14,-17,0],[2,28,-8,2],[2.5,29,8,4],[2.9,20,20,4],[3,19,21,4],[4,19,22,4],[4.35,31,14,2],[4.6,31,-4,0],[4.8,17,-11,0],[5,0,-10,0]],
  [[0,2,6,0],[1,0,5,2],[1.6,-2,1,2],[2,-4,-2,2],[3,-5,-4,0],[4,-5,-4,-6],[4.6,-4,0,-6],[5,0,9,-6]],
  [[0,78,24,.85,0,0],[1,76,20,.95,2,0],[2,78,10,.98,13,0],[3,76,8,.92,19,0],[4,75,8,.9,19,0],[4.5,84,10,.8,8,0],[5,92,9,.5,0,0]],
  [[0,40,-24,40,-24,14],[1.4,76,-10,76,-10,10],[2.8,72,20,86,28,10],[4,64,46,88,4,10],b(5,OUV)],{'g':[[0,.6],[2.88,4.1],[4.9,5]],'d':[[0,5]]},{'g':7,'d':0},vue=250,derape='true',vers=(0,1),droit=0,
  tangage={'g':[[0,-10],[.8,-18],[1.4,0],[2.3,-20],[2.85,-44],[4,-44],[4.6,0],[5,0]]}),
 "Bonne : un tutoriel parlé et une vidéo.",pre=['outside-edge'],erreurs=["Tu croises trop lentement.","Dans la version difficile, le pied qui freine passe devant l'autre : tout le poids doit y aller d'un coup, sinon la lame accroche.","Ton pied croisé passe derrière le pied d'appui : ce n'est plus la même figure."])

C=(10,-95);K=lambda t,x,y,h:[t,C[0]+x,C[1]+y,h]
m('triangle-twist',['Tourne à droite','Tourne à gauche'],"Un Triangle interrompu par un tour sur les pointes : tu croises les jambes, elles se décroisent en tournant et se recroisent de l'autre côté.","Sache faire le Triangle sans hésiter, et pivoter sur l'avant des lames.",
 [("Commence un Triangle","Glisse vers l'avant sur le pied [d] pendant que le pied [g] passe derrière.",("Levé, passe derrière",_,0,"Au ras de la glace."),(AV,_,3,"Porte le poids et courbe vers la [de]."),"Comme dans la fiche Triangle."),
  ("Bascule sur le pied [g]","Pose le pied [g] devant toi et passe ton poids dessus. Le buste tourne d'un quart de tour vers la [de].",("Prend le poids",_,3,"À plat."),("S'allège",_,1,"Se prépare à passer derrière."),"Bras ouverts, prêt à tourner."),
  ("Enjambe le pied [d]","Croise le pied [g] devant l'autre.",("Croisé devant",_,2,"À plat."),("Croisé derrière",_,2,"À plat."),"Rassemble-toi."),
  ("Monte sur les pointes et tourne","Lève les deux talons et tourne vers la [de] : les jambes se décroisent.",("Pivote",_,2,"Sur l'avant de la lame.",'avant'),("Pivote",_,2,"Sur l'avant de la lame.",'avant'),"Corps droit, les épaules mènent le tour."),
  ("Recroise de l'autre côté","Continue le tour jusqu'à retrouver les jambes croisées, l'autre pied devant.",("Se retrouve derrière",_,2,"Repose la lame à la fin.",'avant'),("Se retrouve devant",_,2,"Repose la lame à la fin.",'avant'),"Freine la rotation avec les bras.","L'angle exact du tour sur les pointes n'est pas dit. Ici, trois quarts de tour."),
  ("Finis le Triangle","Glisse sur le pied [d] et écarte le pied [g].",("S'écarte",_,0,"Repasse à côté."),(AV,_,3,"Glisse et porte le poids."),"Reprends la fiche Triangle à ce moment-là.")],
 anim(6,[[0,0,0],[6,0,0]],[[0,0],[1,38],[2,90],[3,96],[3.4,130],[4,228],[4.6,328],[5,362],[6,392]],
  {'W':[[0,-10,6,0],[.5,-7,-14,4],[1,-14,-62,26],[1.6,-12,-112,64],[2,2,-122,84],[2.5,38,-116,92],[3,27,-86,96],[3.4,27,-85,130],K(4,16,11,228),K(4.6,13,14,328),K(5,11,16,360),K(5.35,4,14,364),K(5.7,-18,-4,370),K(6,-24,-26,376)]},
  {'W':[[0,9,0,6],[1,10,-60,34],[1.6,5,-78,62],[2,0,-82,78],[2.5,-6,-94,90],[3,-7,-104,96],[3.4,-7,-105,130],K(4,-16,-11,228),K(4.6,-13,-14,328),K(5,-11,-16,360),K(5.35,-10,-36,366),K(5.7,-5,-58,378),K(6,2,-78,390)]},
  [[0,80,12,.85,0,0],[1,80,12,.92,0,0],[1.6,79,12,.4,0,0],[2,79,12,.12,0,0],[3,80,10,.5,0,0],[3.5,84,5,.5,0,0],[4.6,84,5,.5,0,0],[5,80,10,.6,0,0],[5.4,79,12,.93,0,0],[6,80,12,.95,0,0]],
  [b(0,OUV),[2,84,-20,70,-26,14],[3,70,-26,84,-20,14],[4,56,-38,56,-38,30],[5,80,-18,80,-18,10],b(6,OUV)],{'g':[[1.75,5.12]],'d':[[0,6]]},{'g':5,'d':0},ep=[[0,2],[1,44],[2,100],[3,90],[3.4,140],[4,240],[4.6,334],[5,358],[6,394]],vue=205,cycles=0,
  tangage={k:[[0,0],[2.95,0],[3.3,-24],[4.5,-24],[4.95,0],[6,0]] for k in'gd'}),
 "Moyenne : le déroulé est dit dans un tutoriel pour la « Triangle Spin ». Que ce soit bien le Triangle Twist de Freestylepedia, qui n'a pas de vidéo, est une déduction.",pre=['triangle'],videos=[["Triangle Spin, tutoriel suivi par cette fiche","https://www.youtube.com/watch?v=xafVBme0U8U"],["Triangle Spin, vidéo 2","https://www.youtube.com/watch?v=U4cfIdFkM48"]])

F.ecrire(ICI+'/../www/moves.js','LOTS FREESTYLE 1 ET 2','outils/mouvements-lots-1-2.py')
