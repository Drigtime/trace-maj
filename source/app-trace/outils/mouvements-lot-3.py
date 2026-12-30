"""Écrit les rotations freestyle (fiches du lot 3) dans www/moves.js."""
import os,sys,json
ICI=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,ICI)
from pas import anim,Lot
R=ICI+'/../../fiches-mouvements/'
F=Lot([R+'lots/fiches-lot-3.json'],json.load(open(R+'liste-freestylepedia.json'))['mouvements'])
m=lambda *a,**k:F.mouv(*a,cat='Toupies',**k);_=None
AV='Vers l’avant';AR='Vers l’arrière';PL='Tourne sur place'
GD=['Tourne à gauche','Tourne à droite']
b=lambda t,B:[t]+B
OUV=[76,-30,76,-30,18];HOR=[88,0,88,0,6];SER=[20,-20,20,-20,95]
S1="La vidéo n'a pas d'explication orale : tout est lu sur les images."
CH="Le sens et le pied d'appui sont un choix : prends ceux qui te viennent le mieux."

m('knee-spin',GD,"Une toupie à genoux : tu poses un genou, puis l'autre, et la rotation continue toute seule.","Mets des genouillères. Sache glisser en grande fente sans tomber sur le genou.",
 [("Glisse en grande fente","Avance sur le pied [d], genou très plié, l'autre jambe tendue derrière.",("Tendu derrière",_,1,"L'avant du patin frôle la glace."),(AV,_,3,"Porte le poids."),"Buste droit, bras ouverts à hauteur d'épaules."),
  ("Pose un genou","Descends en douceur le genou [g] et commence à tourner vers la [ge].",("Genou au sol",_,2,"Le patin reste derrière."),("À plat devant",_,2,"Freine et fait tourner."),"Descends sans te laisser tomber, bras encore ouverts."),
  ("Pose l'autre genou","Ramène le genou [d] contre l'autre.",("Genou au sol",_,2,"Patin derrière, au ras de la glace."),("Rejoint l'autre genou",_,2,"Passe par le côté puis derrière."),"Buste droit, ramène les bras vers la poitrine."),
  ("Tourne","Reste bien vertical, bassin au-dessus des genoux, sans t'asseoir sur les talons, et laisse la rotation se faire.",("Immobile derrière",_,2,"Ne touche pas la glace."),("Immobile derrière",_,2,"Ne touche pas la glace."),"Bras serrés pour accélérer, ouverts pour ralentir.","Le nombre de tours n'est pas visible, environ 3 à 5. Ici, deux et demi."),
  ("Relève-toi","Pose le pied [d] à plat devant toi et pousse dessus.",("Se relève en dernier",_,1,"Le genou quitte la glace."),("À plat devant",_,3,"Porte le poids."),"Mains sur la cuisse au besoin.")],
 anim(5,([[0,0],[1,-15],[2,-70],[5,-90]],[[0,95],[1,75],[1.6,38],[2.4,0],[5,0]]),[[0,0],[1,-12],[2,-90],[3,-190],[4,-1080],[5,-1080]],
  [[0,-58,-9,0],[1,-54,-9,0],[2,-44,-9,0],[3,-44,-9,0],[4,-44,-9,0],[4.4,-44,-9,0],[4.75,-22,-10,0],[5,-6,-10,0]],
  [[0,24,8,0],[1,27,8,0],[2,27,10,-8],[2.4,10,25,0],[2.75,-22,22,0],[3,-44,9,0],[4,-44,9,0],[4.2,-20,24,0],[4.4,14,20,0],[4.6,24,9,0],[5,2,10,0]],
  [[0,60,10,.8,0,0],[1,55,9,.7,2,-2],[1.5,54,8,.55,3,0],[2,53,5,.5,2,0],[3,53,2,.5,0,0],[4,53,2,.5,0,0],[4.4,54,10,.6,0,0],[4.7,66,24,.8,0,5],[5,90,12,.6,0,0]],
  [b(0,HOR),b(2,HOR),[2.7,60,-20,60,-20,50],b(3.1,SER),b(3.7,SER),[4,62,-10,62,-10,20],[4.5,40,-40,40,-40,20],b(5,OUV)],
  {'g':[[4.85,5]],'d':[[0,2.1],[4.5,5]]},{'g':[[0,2],[4.4,2],[4.7,5],[4.9,0]],'d':[[0,0],[2.05,0],[2.4,6],[3,2],[4,2],[4.2,7],[4.5,0]]},vue=215,centre=[[0,2,0],[1,2,0],[2,0,0],[3,0,0],[4,0,0],[4.5,0,0],[5,-3,0]],
  tangage={'g':[[0,-48],[1,-56],[1.5,-72],[4.4,-72],[4.75,-40],[5,0]],'d':[[0,0],[2.05,0],[2.4,-40],[2.8,-72],[4,-72],[4.25,-30],[4.5,0]]}),
 "Moyenne : une vidéo regardée image par image. "+S1)

m('v-spin-avant',GD,"Une toupie sur deux pieds, talons serrés et pointes ouvertes en V.","Sache faire la toupie sur deux pieds.",
 [("Entre en courbe","Glisse sur le pied [g] vers la [ge], après une poussée du pied [d].",(AV,'ext',3,"Dessine la courbe."),("Pousse, puis reste derrière",_,0,"Au ras de la glace."),"Debout, bras un peu ouverts."),
  ("Ramène le pied [d]","Fais-le tourner autour de toi et pose-le à côté de l'autre.",("Freine en pivotant",_,2,"À plat."),("Contourne et se pose à côté",_,2,"À un patin d'écart."),"Jambes presque tendues."),
  ("Ferme le V","Colle les deux talons et ouvre les pointes.",("Pointe ouverte",_,2,"Talon contre talon."),("Pointe ouverte",_,2,"Talon contre talon."),"Genoux à peine pliés, bras bas."),
  ("Tourne en V","Garde les talons serrés et tiens-toi bien droit.",(PL,_,2,"Garde l'ouverture."),(PL,_,2,"Garde l'ouverture."),"Corps vertical, bras le long du corps.","L'appui, plutôt talon ou plutôt pointe, ne se voit pas dans la vidéo."),
  ("Sors","Lève un peu le pied [g] et laisse glisser l'autre.",("Se lève à peine",_,0,"Juste au-dessus de la glace."),("Glisse",_,3,"Porte le poids."),"Bras ouverts pour freiner.")],
 anim(5,([[0,0],[1,-60],[2,-190],[4,-1080],[5,-1100]],[[0,105],[1,75],[1.7,34],[2.3,0],[4,0],[4.4,30],[5,55]]),[[0,0],[1,-62],[2,-190],[3,-390],[4,-1060],[5,-1085]],
  [[0,0,-4,0],[1,0,-5,-4],[2,1,-12,-6],[2.6,5,-13.6,-34],[3,5,-13.8,-40],[4,5,-13.8,-40],[4.4,2,-13,-12],[5,-9,-13,0]],
  [[0,-26,17,18],[.6,-26,20,16],[1.2,-10,26,8],[1.7,2,20,4],[2,2,13,6],[2.6,5,13.6,34],[3,5,13.8,40],[4,5,13.8,40],[4.4,2,8,12],[5,0,4,0]],
  [[0,88,11,.1,6,0],[1,88,9,.12,9,0],[2,94,5,.5,3,0],[3,98,3,.5,0,0],[4,98,3,.5,0,0],[4.4,93,6,.8,0,0],[5,90,9,.95,0,0]],
  [b(0,OUV),[2,70,-10,70,-10,14],[3,16,-6,16,-6,14],[3.7,16,-6,16,-6,14],[4.4,70,-6,70,-6,8],b(5,HOR)],
  {'g':[[0,4.35]],'d':[[1.75,5]]},{'g':[[0,0],[4.35,0],[5,5]],'d':[[0,6],[1.2,6],[1.7,0]]},vue=25),
 "Moyenne : une vidéo où les pieds se voient bien. "+S1,pre=['toupie-deux-pieds'])

m('pirouette',GD,"Une toupie debout sur un seul pied : la jambe libre lance le tour, puis tout se resserre pour accélérer.","Sache faire la toupie sur deux pieds et tenir en équilibre sur ton pied d'appui.",
 [("Prends l'élan bas","Glisse sur le pied [d], genou très plié, l'autre jambe tendue sur le côté.",("Tendu sur le côté",_,0,"Au ras de la glace."),("Glisse",_,3,"Genou très plié."),"Buste un peu penché, bras ramenés du côté [d] pour armer."),
  ("Monte sur le pied [g]","Pose le pied [g] sur une courbe serrée et pousse avec l'autre.",("Entre dans la courbe",'ext',3,"Porte tout le poids."),("Pousse, puis reste loin sur le côté",_,0,"À hauteur de genou."),"Redresse-toi, bras grands ouverts."),
  ("Balance la jambe libre devant","Fais passer la jambe [de] de l'arrière à l'avant, tendue.",(PL,_,3,"Pivote au même endroit."),("Passe devant",_,0,"Tendu, à hauteur de genou."),"Bras à l'horizontale."),
  ("Serre","Ramène le pied [d] contre l'autre jambe et les mains sur la poitrine.",(PL,_,3,"Reste centré."),("Contre l'autre jambe",_,0,"Au mollet ou au genou."),"Coudes pliés : la rotation accélère."),
  ("Tiens","Reste grand et immobile, regard droit.",(PL,_,3,"Jambe tendue."),("Reste contre l'autre jambe",_,0,"Ne bouge plus."),"Corps bien vertical."),
  ("Ouvre et sors","Ouvre les bras d'un coup et pose le pied [d] en glissant vers l'arrière.",("Se lève et part derrière",_,0,"Libère la glace."),(AR,_,3,"Prend le poids."),"Les bras ouverts freinent la rotation.","La sortie exacte ne se voit pas dans la vidéo.")],
 anim(6,([[0,0],[1,-30],[2,-130],[2.5,-160],[5,-180],[5.05,-170],[6,-195]],[[0,110],[1,80],[1.6,45],[2.2,0],[5.1,0],[5.5,45],[6,75]]),[[0,0],[1,-15],[2,-130],[3,-380],[4,-800],[5,-1760],[5.4,-1782],[6,-1815]],
  [[0,-4,-52,-10],[.8,-2,-46,-10],[1.2,0,-20,-8],[1.4,0,-3,-6],[2,0,-1,0],[5,0,-1,0],[5.3,-6,-14,0],[6,38,-13,-8]],
  [[0,0,2,0],[1,0,3,0],[1.4,-8,22,14],[1.8,-18,46,20],[2.3,-8,50,14],[2.7,26,36,8],[3,46,12,4],[3.5,24,11,6],[4,7,12,8],[4.8,7,12,8],[5.15,2,16,4],[5.4,0,4,0],[6,0,2,0]],
  [[0,70,22,.98,-2,0],[.9,73,20,.95,2,0],[1.4,84,12,.1,7,0],[2,95,6,.02,5,0],[3,104,2,.02,1,0],[4,104,2,.02,0,0],[5,104,2,.03,0,0],[5.4,88,9,.9,0,0],[6,84,14,.98,0,0]],
  [[0,50,-60,70,-10,22],[1,55,-50,80,0,18],b(1.7,HOR),b(3,HOR),b(3.7,SER),b(4.85,SER),b(5.2,HOR),b(6,HOR)],
  {'g':[[1.35,5.12]],'d':[[0,1.2],[5.35,6]]},{'g':[[0,5],[1,5],[1.35,0],[5.1,0],[5.4,9],[6,14]],'d':[[0,0],[1.2,0],[1.8,26],[2.3,34],[3,38],[3.5,34],[4,28],[4.8,28],[5.2,8],[5.35,0]]},vue=30,
  tangage={'d':[[0,0],[1.2,0],[1.8,-22],[3,-8],[4,-34],[4.8,-34],[5.35,0]],'g':[[0,-6],[1.35,0],[5.1,0],[5.6,-16],[6,-16]]}),
 "Moyenne : une vidéo longue et nette. "+S1+" "+CH,pre=['toupie-deux-pieds'])

m('deux-pieds-talons',GD,"Une toupie sur les deux talons, pointes levées.","Sache faire la pirouette. Essaie d'abord de lever les pointes à l'arrêt, près de la balustrade.",
 [("Arrive jambes écartées","Glisse sur deux pieds, écartés d'environ deux patins.",("Écarté",_,2,"À plat."),("Écarté",_,2,"À plat."),"Genoux pliés, buste un peu penché, bras armés du côté [d]."),
  ("Lance le tour","Tourne les épaules vers la [ge] et rapproche les pieds.",("Se rapproche",_,2,"À plat."),("Se rapproche en pivotant",_,2,"À plat."),"Les épaules partent d'abord."),
  ("Monte sur les talons","Tends les jambes et lève les deux pointes de quelques centimètres.",("Sur le talon",_,2,"Sous ton bassin.",'talon'),("Sur le talon",_,2,"À côté de l'autre.",'talon'),"Bras à l'horizontale."),
  ("Tourne","Reste bien au-dessus de tes talons.",(PL,_,2,"Pivote sur le talon.",'talon'),(PL,_,2,"Pivote sur le talon.",'talon'),"Corps vertical, bras ouverts."),
  ("Repose les pointes","Pose les lames à plat et écarte un peu les pieds.",("À plat",_,2,"S'écarte."),("À plat",_,2,"S'écarte."),"Plie les genoux pour absorber.")],
 anim(5,([[0,0],[1,-35],[2,-120],[4.2,-170],[5,-190]],[[0,95],[1,60],[1.9,0],[4.3,0],[5,45]]),[[0,0],[1,-30],[2,-180],[3,-420],[4,-1100],[4.4,-1235],[5,-1270]],
  [[0,0,-27,-4],[1,0,-25,-4],[2,0,-11,-3],[2.4,0,-9,-4],[4.1,0,-9,-4],[4.6,0,-14,-4],[5,0,-17,-4]],
  [[0,0,27,4],[1,0,25,4],[2,0,11,3],[2.4,0,9,4],[4.1,0,9,4],[4.6,0,14,4],[5,0,17,4]],
  [[0,76,17,.5,3,0],[1,75,17,.5,4,0],[2,86,9,.5,2,0],[2.5,104,2,.5,0,-9],[4,104,2,.5,0,-9],[4.4,90,8,.5,0,-3],[5,79,14,.5,0,0]],
  [[0,50,-60,75,-5,20],[1,50,-60,80,0,20],b(2,HOR),b(4,HOR),b(5,OUV)],
  {'g':[[0,5]],'d':[[0,5]]},{'g':0,'d':0},ep=[[0,10],[.8,8],[1,-20],[2,-205],[3,-430],[4,-1100],[4.4,-1235],[5,-1270]],vue=25,
  tangage={k:[[0,0],[2,0],[2.4,20],[4,20],[4.3,0],[5,0]] for k in'gd'}),
 "Moyenne : les pointes levées se voient mal de loin. "+S1,pre=['pirouette'])

m('twizzle',GD,"Des tours rapides sur un seul pied, tout en continuant d'avancer.","Sache faire la pirouette et le trois.",
 [("Arme les épaules","Avance sur deux pieds, bras [g] devant et bras [d] un peu en arrière.",(AV,_,2,"Prêt à pousser."),(AV,_,2,"À côté."),"Genoux souples."),
  ("Pousse sur le pied [d]","Pousse avec le pied [g] et passe tout ton poids sur l'autre.",("Pousse, puis se lève",_,0,"Quitte la glace."),(AV,'int',3,"Glisse sur la carre intérieure."),"Tout le poids au-dessus de la jambe [de]."),
  ("Premier demi-tour","Tourne vers la [ge] sur le pied [d], sans arrêter d'avancer.",("Contre l'autre jambe",_,0,"À hauteur de cheville."),("Tourne en avançant",_,3,"L'appui passe du talon à l'avant."),"Bloque les épaules juste après l'élan, bras serrés."),
  ("Deuxième demi-tour","Continue jusqu'à regarder de nouveau devant toi.",("Reste collé",_,0,"Ne bouge pas."),("Tourne en avançant",_,3,"L'appui repasse de l'avant au talon."),"Corps bien vertical."),
  ("Enchaîne","Recommence sans pause : talon, avant, talon.",("Reste collé",_,0,"Ne bouge pas."),("Tourne en avançant",_,3,"Environ 0,4 seconde par tour."),"Bras toujours serrés."),
  ("Repose le pied [g]","Ouvre les bras et pose le pied [g] en glissant.",(AV,_,3,"Prend le poids."),("Se lève",_,0,"Part derrière."),"Genou souple.")],
 anim(6,([[0,0],[6,0]],[[0,85],[2,100],[5,90],[6,85]]),[[0,0],[1.6,6],[2,-10],[3,-180],[4,-360],[4.9,-712],[5.3,-724],[6,-720]],
  [[0,0,-10,0],[1,0,-10,-4],[1.4,-20,-15,-16],[1.8,-20,-16,-14],[2.2,-7,-12,-4],[5,-7,-12,-4],[5.35,2,-9,0],[6,0,-4,0]],
  [[0,0,10,0],[1,0,8,0],[1.5,0,2,0],[5.2,0,2,0],[5.5,-12,10,6],[6,-34,10,12]],
  [[0,88,10,.5,0,0],[1,86,12,.6,0,0],[1.5,92,8,.98,0,0],[2.2,104,3,.98,0,0],[4.9,104,3,.98,0,0],[5.4,88,9,.2,0,0],[6,86,12,.03,0,0]],
  [[0,80,-55,70,15,14],[1.7,85,-50,75,10,14],[2.3,28,-34,28,-34,80],[4.7,28,-34,28,-34,80],b(5.3,HOR),b(6,OUV)],
  {'g':[[0,1.15],[5.35,6]],'d':[[0,5.35]]},{'g':[[0,0],[1.1,0],[1.5,12],[2.2,13],[5,13],[5.35,0]],'d':[[0,0],[5.35,0],[6,14]]},vue=60,
  tangage={'g':[[0,0],[1.1,0],[1.5,-18],[2.2,-10],[5,-10],[5.35,0]],'d':[[0,0],[5.35,0],[6,-18]]},ep=[[0,14],[1.6,18],[2,-30],[3,-196],[4,-374],[4.9,-716],[5.3,-722],[6,-716]]),
 "Bonne pour les pieds : un tutoriel parlé de patinage artistique, valable tel quel. Aucune vidéo freestyle trouvée. C'est la même figure que la Volte de l'espace artistique.",pre=['pirouette'],
 videos=[["Twizzle, tutoriel de patinage artistique","https://www.youtube.com/watch?v=57e3vAkCxHk"]],
 erreurs=["Tu restes sur l'avant de la lame : la figure devient une toupie sur place.","Ton poids reste entre les deux pieds."])

m('backwards-toe-spin',GD,"Tu arrives en arrière, tu fais un pas et tu montes tourner sur l'avant d'une seule lame.","Sache faire le Toe Donut et tenir sur l'avant de la lame.",
 [("Recule en courbe","Recule sur le pied [g], genou plié, l'autre pied suit.",(AR,_,3,"Dessine la courbe."),("Suit derrière",_,0,"Au ras de la glace."),"Bras ouverts, regard derrière toi.","Le pied exact et la courbe d'entrée se voient mal."),
  ("Ouvre et fais un pas","Tourne vers la [ge] et pose le pied [d] à l'intérieur de la courbe.",("Pousse, puis passe derrière",_,0,"Quitte la glace."),("Se pose dans la courbe",_,3,"Prend le poids."),"Un bras devant, l'autre derrière."),
  ("Monte sur l'avant de la lame","Lève le talon [d] et grandis-toi.",("Se lève derrière le mollet",_,0,"Genou plié."),("Sur l'avant de la lame",_,3,"Talon levé de quelques centimètres.",'avant'),"Les bras montent."),
  ("Tourne serré","Reste droit au-dessus de ta pointe, jambe libre collée.",("Contre l'autre jambe",_,0,"Au mollet ou au genou."),(PL,_,3,"Toujours sur l'avant.",'avant'),"Bras repliés devant toi."),
  ("Redescends","Pose la lame à plat et repars en arrière, bras ouverts.",("S'ouvre derrière",_,0,"Tendu."),(AR,_,3,"À plat, genou plié."),"Buste tenu.")],
 anim(5,([[0,0],[1,-45],[1.5,-95],[2.2,-150],[4,-180],[4.05,-160],[5,-190]],[[0,105],[1,80],[1.6,50],[2.2,0],[4.1,0],[4.5,45],[5,70]]),[[0,180],[1,120],[2,-30],[3,-330],[4,-1420],[4.4,-1432],[5,-1470]],
  [[0,0,-2,0],[1,0,-3,0],[1.35,-6,-10,-6],[1.7,-26,-10,-14],[2.3,-24,-7,-6],[3,-20,-7,0],[4,-20,-7,0],[4.5,30,-14,-4],[5,42,-13,-6]],
  [[0,20,8,4],[.8,18,12,12],[1.2,10,20,14],[1.55,0,4,6],[2,0,1,0],[5,0,1,0]],
  [[0,82,16,.03,4,0],[1,82,14,.08,6,0],[1.55,86,11,.9,5,0],[2,92,7,.98,2,0],[2.5,104,3,.98,0,6],[4,104,3,.98,0,6],[4.4,88,10,.97,0,0],[5,82,16,.98,0,0]],
  [b(0,HOR),[1.5,75,-45,75,20,10],[2.3,95,-10,95,-10,20],b(2.8,SER),b(3.7,SER),b(4.3,HOR),b(5,HOR)],
  {'g':[[0,1.3]],'d':[[1.5,5]]},{'g':[[0,0],[1.3,0],[1.7,14],[2.4,32],[4,32],[4.5,18],[5,16]],'d':[[0,6],[1.1,5],[1.5,0],[5,0]]},vue=60,pointe={'d':[[2.05,4.05]]},
  tangage={'g':[[0,0],[1.3,0],[1.8,-26],[2.4,-58],[4,-58],[4.5,-18],[5,-14]],'d':[[0,-6],[1.5,0],[2,0],[2.45,-38],[3.95,-38],[4.3,0]]}),
 "Moyenne : une vidéo où le patineur est petit à l'image. "+S1,pre=['toe-donut'])

m('heel-spin',GD,"Une toupie sur un seul talon, pointe levée.","Sache faire la pirouette, et la toupie sur deux talons si possible.",
 [("Entre jambes ouvertes","Glisse sur le pied [d], genou plié, l'autre jambe tendue devant.",("Tendu devant",_,0,"Prêt à se poser."),("Glisse",_,3,"Genou plié."),"Bras grands ouverts."),
  ("Passe sur le pied [g]","Pose-le dans une courbe serrée vers la [ge] et pousse.",("Entre dans la courbe",'ext',3,"Porte tout le poids."),("Pousse, puis reste sur le côté",_,0,"Levé."),"Redresse-toi."),
  ("Bascule sur le talon","Lève la pointe : seul l'arrière de la lame touche.",("Sur le talon",_,3,"Pointe levée.",'talon'),("Se rapproche",_,0,"À hauteur de cheville."),"Les bras se referment."),
  ("Tourne","Garde la jambe d'appui tendue et le corps au-dessus du talon.",(PL,_,3,"Pivote sur le talon.",'talon'),("Contre l'autre jambe",_,0,"À la cheville ou au mollet."),"Mains devant la poitrine."),
  ("Sors","Repose la pointe et glisse sur le pied [d].",("À plat, puis se lève",_,0,"Libère la glace."),("Se pose et glisse",_,3,"Prend le poids."),"Bras ouverts, genou plié.")],
 anim(5,([[0,0],[1,-40],[2,-140],[4,-170],[4.05,-40],[5,-60]],[[0,105],[1,75],[1.5,40],[2.1,0],[4.15,0],[4.5,45],[5,70]]),[[0,0],[1,-30],[2,-160],[3,-440],[4,-1440],[4.4,-1470],[5,-1495]],
  [[0,40,-8,0],[.8,34,-8,-4],[1.2,14,-4,-6],[1.45,2,-1,-4],[2,0,-1,0],[4,0,-1,0],[4.45,-14,-12,-6],[5,-34,-12,-14]],
  [[0,0,2,0],[1,0,3,0],[1.4,-10,20,12],[1.8,-10,34,16],[2.5,2,16,6],[3,3,11,4],[4,3,11,4],[4.35,2,5,0],[5,0,2,0]],
  [[0,78,17,.97,0,0],[1,78,15,.85,4,0],[1.45,88,9,.1,6,0],[2,96,5,.02,3,0],[2.4,104,2,.02,0,-9],[4,104,2,.02,0,-9],[4.4,86,10,.9,0,0],[5,80,15,.98,0,0]],
  [b(0,HOR),b(1.8,HOR),[2.6,50,-40,50,-40,60],[3,26,-34,26,-34,85],[3.8,26,-34,26,-34,85],b(4.3,HOR),b(5,HOR)],
  {'g':[[1.35,4.2]],'d':[[0,1.2],[4.3,5]]},{'g':[[0,9],[1,6],[1.35,0],[4.2,0],[4.5,8],[5,14]],'d':[[0,0],[1.2,0],[1.8,18],[2.5,17],[4,17],[4.3,0]]},vue=30,
  tangage={'g':[[0,12],[1.35,0],[2,0],[2.4,22],[3.95,22],[4.15,0],[4.5,-14],[5,-18]],'d':[[0,0],[1.2,0],[1.8,-20],[2.5,-12],[4,-12],[4.3,0]]}),
 "Moyenne : une vidéo avec des gros plans des pieds. "+S1+" "+CH,pre=['pirouette'])

m('pendulum',GD,"Tu tournes en rond sur une jambe qui pompe pendant que l'autre balance, comme un pendule.","Sache tenir en équilibre sur un pied en petit cercle. Pour débuter, repose le pied libre après chaque balancier.",
 [("Lance la rotation à deux pieds","Glisse sur deux pieds en petit cercle vers la [ge].",("Petit cercle",_,2,"À l'intérieur."),("Petit cercle",_,2,"À l'extérieur."),"Bras écartés et tendus pour l'équilibre."),
  ("Plie et recule la jambe libre","Lève le pied [d] derrière toi, genou plié, et plie la jambe d'appui.",("Petit cercle",_,3,"Genou plié, prêt à pomper."),("Part derrière",_,0,"Genou plié."),"Buste un peu penché en avant."),
  ("Pousse et lance devant","Tends la jambe d'appui et lance la jambe [de] tout droit devant.",("Pousse la glace",_,3,"Appui entre le milieu et l'avant de la lame."),("Lancé devant",_,0,"À hauteur de genou ou plus haut."),"Le buste part un peu en arrière pour équilibrer."),
  ("Laisse revenir le balancier","Laisse redescendre la jambe [de] et replie l'autre.",("Petit cercle",_,3,"Se replie."),("Redescend et repart derrière",_,0,"Passe tout près de la glace."),"Bras toujours écartés."),
  ("Recommence","Pousse encore : les deux jambes gardent le même rythme.",("Pousse la glace",_,3,"Se tend en même temps que l'autre part."),("Repart devant",_,0,"Même hauteur."),"Il faut un ou deux balanciers par tour, selon la vitesse.")],
 anim(5,([[0,0],[5,-450]],[[0,56],[5,56]]),[[0,0],[5,-450]],
  [[0,0,-10,0],[1,0,-7,0],[1.4,0,-1,0],[5,0,-1,0]],
  [[0,0,10,0],[1,0,10,0],[1.5,-24,11,2],[2,-46,11,2],[2.5,4,12,0],[3,66,10,0],[3.5,4,12,0],[4,-46,11,2],[4.5,4,12,0],[5,66,10,0]],
  [[0,86,10,.5,5,0],[1,84,12,.4,7,0],[1.4,80,14,.05,8,0],[2,76,18,.03,8,0],[2.5,84,6,.03,8,0],[3,95,-8,.03,8,-3],[3.5,84,5,.03,8,0],[4,76,18,.03,8,0],[4.5,84,6,.03,8,0],[5,95,-8,.03,8,-3]],
  [b(0,HOR),b(5,HOR)],{'g':[[0,5]],'d':[[0,1.1]]},{'g':0,'d':[[0,0],[1.1,0],[1.5,14],[2,36],[2.5,7],[3,46],[3.5,7],[4,36],[4.5,7],[5,46]]},vue=300,
  tangage={'d':[[0,0],[1.1,0],[2,-50],[2.5,0],[3,18],[3.5,0],[4,-50],[4.5,0],[5,18]]}),
 "Bonne : deux tutoriels parlés. Les hauteurs sont estimées. Une version en arrière existe, plus spectaculaire.",pre=[],
 erreurs=["Ton cercle est trop grand au début : les jambes se désynchronisent.","Trop ou pas assez d'élan : tu bascules vers l'extérieur ou vers l'intérieur.","Tu balances la jambe sans pousser sur l'autre : le mouvement s'éteint."][:2])

F.ecrire(ICI+'/../www/moves.js','LOT FREESTYLE 3','outils/mouvements-lot-3.py')
