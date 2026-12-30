"""Écrit les figures d'hydroblading (fiches du lot 4) dans www/moves.js."""
import os,sys,json
ICI=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,ICI)
from pas import poses,Lot
R=ICI+'/../../fiches-mouvements/'
F=Lot([R+'lots/fiches-lot-4.json'],json.load(open(R+'liste-freestylepedia.json'))['mouvements'])
m=F.mouv;_=None
AV='Vers l’avant';AR='Vers l’arrière'
CG=['Cercle à gauche','Cercle à droite']
HOR=(88,0,88,0,6);OUV=(76,-30,76,-30,18)
S1="La vidéo n'a pas d'explication orale : tout est lu sur les images."
FIN=dict(c=(-3,0),H=90,b=12,w=.5,flip=(0,0),g=(0,-10,0),yg=0,tg=0,rg=0,d=(0,10,0),yd=0,td=0,rd=0,bras=OUV,nez=0,ep=0)
f=lambda mg=None,md=None,**k:{**FIN,**({'mg':(0,*mg)} if mg else {}),**({'md':(0,*md)} if md else {}),**k}

m('plank',['Vue normale','Vue en miroir'],"Tu glisses à plat ventre, en gainage sur les avant-bras et l'avant des patins.","Mets des coudières et des gants. Il te faut une piste bien libre devant toi.",
 [("Glisse vers l'avant","Avance sur deux pieds, à vitesse modérée.",(AV,_,2,"À plat."),(AV,_,2,"À plat."),"Debout, regard devant."),
  ("Accroupis-toi","Plie les genoux et penche le buste, mains devant.",(AV,_,2,"Sous ton bassin."),(AV,_,2,"Sous ton bassin."),"Mains prêtes à se poser, à 50 cm devant les pieds."),
  ("Pose les mains puis les avant-bras","Mets ton poids sur les bras, coudes sous les épaules.",("Commence à reculer",_,1,"S'allège."),("Commence à reculer",_,1,"S'allège."),"Garde la tête relevée."),
  ("Allonge les jambes","Laisse partir les pieds derrière toi, un peu écartés.",("Tendu derrière",_,1,"Posé sur l'avant du patin.",'avant'),("Tendu derrière",_,1,"Posé sur l'avant du patin.",'avant'),"Corps droit de la tête aux talons, ventre serré."),
  ("Relève-toi","Ramène les pieds sous le bassin et pousse sur les mains.",("Revient sous le bassin",_,2,"À plat."),("Revient sous le bassin",_,2,"À plat."),"Pousse sur les mains, puis redresse-toi.","La façon de se relever ne se voit pas dans la vidéo.")],
 poses(5,[(0,f()),(1,f()),(2,dict(c=(-14,0),H=46,b=50,mg=(0,44,-16,9),md=(0,44,16,9),bras=(30,-5,30,-5,8))),
  (2.35,dict(H=42,b=52,flip=(-14,0),mg=(1,48,-14,8),md=(1,48,14,8),nez=-10)),
  (2.7,dict(c=(-18,0),H=46,b=32,flip=(-42,0),mg=(1,50,-9,8),md=(1,50,9,8),g=(-60,-13,0),d=(-60,13,0),tg=-34,td=-34,nez=-16)),(3,dict(c=(-20,0),H=41,b=14,flip=(-64,0),g=(-96,-14,0),d=(-96,14,0),tg=-48,td=-48,nez=-18)),
  (3.35,dict(c=(-20,0),H=31,b=0,flip=(-79,0),mg=(1,40,-7,8),md=(1,40,7,8),g=(-126,-15,0),d=(-126,15,0),tg=-60,td=-60,nez=-22)),
  (4,{}),(4.25,dict(c=(-20,0),H=47,b=26,flip=(-50,0),g=(-72,-13,0),d=(-72,13,0),tg=-40,td=-40)),(4.45,dict(c=(-18,0),H=48,b=44,flip=(-18,0),g=(-28,-13,0),d=(-28,13,0),tg=-22,td=-22,mg=(1,40,-15,8),md=(1,40,15,8),nez=-8)),
  (4.65,dict(c=(-10,0),H=56,b=36,flip=(0,0),g=(-2,-12,0),d=(-2,12,0),tg=0,td=0,mg=(0,40,-15,8),md=(0,40,15,8))),(5,f((40,-15,8),(40,15,8)))],
  [[0,0],[5,0]],[[0,100],[3,85],[4,45],[5,15]],vue=305),
 "Moyenne : une vidéo nette. "+S1)

m('knee-circle-avant',CG,"Tu dessines un cercle avec un genou au ras de la glace et une main posée au centre.","Mets des genouillères et des gants. Sache tenir une courbe bien penchée sur deux pieds.",
 [("Entre en courbe","Glisse sur deux pieds et penche-toi vers la [ge].",(AV,_,2,"À l'intérieur."),(AV,_,2,"À l'extérieur."),"Genoux souples, épaules vers le centre."),
  ("Descends le genou","Plie jusqu'à poser presque le genou [g], l'autre pied reste à plat devant.",("Genou au ras de la glace",_,1,"Le tibia suit derrière."),("À plat devant",_,3,"Genou à angle droit."),"Buste droit, bras [g] vers la glace.","On ne voit pas si le tibia touche vraiment la glace."),
  ("Pose la main au centre","Pose la main [g] à environ 60 cm du genou, vers le centre du cercle.",("Replié sous toi",_,1,"Au ras de la glace."),(AV,_,3,"Continue la courbe."),"Bras [d] levé à l'opposé."),
  ("Tourne","Garde la main au centre et laisse glisser.",("Reste replié",_,1,"Ne freine pas."),(AV,_,3,"Dessine un cercle d'environ 2 m."),"Regarde vers le centre."),
  ("Relève-toi","Redresse d'abord le buste, puis pousse sur le pied [d].",("Revient à plat",_,2,"Sous le bassin."),("Pousse",_,3,"Te remonte."),"Repars dans la courbe.")],
 poses(5,[(0,f(inc=0)),(1,f(H=84,flip=(0,14),c=(-3,-14))),(1.5,dict(H=62,b=14,g=(-24,-12,0),yg=4,tg=-34,d=(12,12,0),w=.9,c=(-4,-10),flip=(0,24))),
  (2,dict(H=45,b=8,g=(-44,-6,0),yg=2,tg=-72,d=(24,14,0),flip=(0,36),mg=(0,8,-70,8),bras=(60,-10,100,-8,8),c=(0,-6))),
  (2.5,dict(flip=(0,56),mg=(1,8,-76,8),bras=(60,-10,120,-10,8))),(4,{}),
  (4.35,dict(flip=(0,26),mg=(0,8,-76,8),H=50)),(4.65,dict(H=68,b=18,g=(-20,-12,0),yg=5,tg=-34,d=(14,12,0),flip=(0,12))),(5,f((8,-76,8)))],
  [[0,0],[1,-30],[2,-90],[3,-160],[4,-380],[5,-420]],[[0,100],[2,110],[3,140],[3.6,250],[4,150],[5,80]],vue=235),
 "Moyenne : une vidéo regardée image par image. "+S1)

m('groundtouch-avant',["Main gauche","Main droite"],"Tu glisses sur une jambe et tu touches la glace avec la main du même côté.","Sache glisser longtemps sur un pied en courbe, genou très plié.",
 [("Prends un grand cercle","Glisse sur le pied [g] vers la [ge], à vitesse moyenne.",(AV,'ext',3,"Un peu plié."),("Se lève derrière",_,0,"Commence le contrepoids."),"Penche-toi vers l'intérieur."),
  ("Plie plus bas","Plie fort le genou et penche le buste en avant et un peu vers la [ge].",(AV,'ext',3,"Appuie sur les orteils."),("Tendu derrière",_,0,"Sert de contrepoids."),"Le buste descend pendant que la jambe monte."),
  ("Touche la glace","Tends le bras [g] et pose le bout des doigts à côté du pied [g].",(AV,'ext',3,"Reste plié."),("Tendu derrière",_,0,"À hauteur de bassin."),"Bras [d] ouvert en l'air."),
  ("Tiens","Reste en bas sans appuyer fort sur la main.",(AV,'ext',3,"Porte tout le poids."),("Reste haut",_,0,"Tendu derrière."),"Regarde devant toi."),
  ("Remonte","Relève d'abord le buste, puis tends la jambe.",(AV,_,3,"Se tend."),("Redescend",_,0,"Revient à côté."),"Reste penché vers le cercle.","La remontée est déduite.")],
 poses(5,[(0,f(w=.05,g=(0,-3,0),c=(-2,-4),d=(-22,13,4),yd=6,td=-12)),(1,dict(H=88,b=18,flip=(0,9),c=(-3,-9),d=(-40,11,4),yd=16,td=-20)),
  (2,dict(H=58,b=48,flip=(0,14),c=(-10,-6),d=(-84,10,6),yd=42,td=-28,bras=(50,-5,95,5,8),mg=(0,22,-24,8))),(2.6,dict(H=50,b=72,c=(-7,-4),d=(-92,8,6),yd=52,td=-30,mg=(1,20,-22,12),nez=-14)),
  (4,{}),(4.4,dict(H=66,b=44,mg=(0,24,-24,8),d=(-74,9,6),yd=36,nez=0)),(5,dict(H=88,b=14,flip=(0,6),c=(-2,-7),d=(-20,12,4),yd=9,td=-12,bras=OUV))],
  [[0,0],[1,-20],[2,-48],[3,-78],[4,-130],[5,-160]],[[0,150],[5,130]],vue=265),
 "Bonne : un tutoriel parlé complet et deux vidéos.")

m('cannon-arriere',['Sur le pied gauche','Sur le pied droit'],"Tu recules assis sur un patin, l'autre jambe tendue devant toi.","Sache faire le Canon avant, et reculer sur un pied. Desserre un peu le haut du laçage pour plier la cheville.",
 [("Recule tout droit","Recule sur deux pieds, à vitesse moyenne ou rapide.",(AR,_,2,"À plat."),(AR,_,2,"À plat."),"Bras ouverts."),
  ("Passe sur le pied [g]","Lève le pied [d] devant toi et commence à plier.",(AR,_,3,"Appui au milieu de la lame.",'milieu'),("Se lève devant",_,0,"Jambe presque tendue."),"Bras largement ouverts, buste un peu en avant."),
  ("Descends jusqu'en bas","Assieds-toi à côté du patin et un peu derrière.",(AR,_,3,"Genou plié à fond."),("Tendu devant",_,0,"Au-dessus de la glace."),"Le buste avance pour faire contrepoids."),
  ("Tiens","Reste assis, bras tendus devant, ou attrape le pied [d].",(AR,_,3,"Le haut du patin touche la cuisse."),("Tendu devant",_,0,"Talon à 10 ou 20 cm de la glace."),"Buste penché vers la jambe tendue."),
  ("Remonte","Penche-toi en avant et pousse sur la jambe [ge].",(AR,_,3,"Se tend."),("Se replie et se pose",_,1,"Quand tu es presque debout."),"Bras devant pour t'aider.","La remontée est déduite.")],
 poses(5,[(0,f()),(1,f(w=.4)),(1.35,dict(w=.05,d=(8,9,0),yd=6,c=(-4,-3),g=(0,-4,0),H=88)),(2,dict(H=74,b=26,c=(-9,-2),d=(48,9,0),yd=20,bras=HOR,g=(0,-2,0))),(3,dict(H=34,b=46,c=(-18,-1),d=(71,9,0),yd=16,bras=(8,-14,4,-14,0),w=0)),(4,dict(H=33,b=48)),
  (4.5,dict(H=66,b=32,c=(-11,-2),d=(40,10,0),yd=14,bras=(40,-10,40,-10,6))),(4.8,dict(H=84,b=16,c=(-5,-2),d=(8,11,0),yd=3,w=.2)),(5,f(w=.4))],
  [[0,0],[5,0]],[[0,95],[5,80]],1,vue=60),
 "Bonne : un tutoriel parlé et une vidéo.",pre=['canon-avant'])

m('bootslide',['Jambe droite tendue','Jambe gauche tendue'],"Tu glisses en grande fente : la jambe tendue traîne sur le côté de la chaussure.","Sache faire une grande fente basse. Le côté de la chaussure va s'user : évite avec des patins neufs.",
 [("Prends de l'élan","Avance et pousse sur le pied [d].",(AV,_,3,"Porte le poids."),("Pousse",_,1,"Derrière toi."),"Bras ouverts."),
  ("Écarte en grand","Plie un peu le genou [g] et envoie la jambe [de] loin sur le côté.",("Devant, genou un peu plié",_,3,"Porte le poids."),("Loin sur le côté",_,1,"Tourne-le vers l'extérieur."),"Bras à l'horizontale."),
  ("Couche la chaussure","Descends un peu et laisse glisser le côté de la chaussure [de] sur la glace.",("Genou un peu plié",_,3,"Porte presque tout le poids."),("Couché sur le côté",_,1,"Glisse sur la chaussure, pas sur la lame."),"Penche-toi à l'opposé de la jambe tendue, bras [d] en haut.","On ne voit pas bien le côté exact : l'intérieur de la chaussure est le plus probable."),
  ("Laisse tourner","Garde la position : la jambe tendue te fait tourner vers la [ge].",("Reste un peu plié",_,3,"Suit la courbe."),("Glisse sur le côté",_,1,"Toujours couché."),"Un bras monte, l'autre équilibre."),
  ("Ramène et redresse-toi","Ramène la jambe [de] sous toi et remonte.",("Se tend",_,2,"À plat."),("Revient à plat",_,2,"Sous le bassin."),"Bras ouverts.")],
 poses(5,[(0,f(H=86,w=.2,d=(-22,16,20),yd=3,td=-10,c=(-3,-6))),(1,f(H=80,w=.2,c=(-2,-4),b=16,d=(-8,24,16),yd=3)),(2,dict(H=76,b=14,w=.05,c=(-6,-3),g=(0,-5,0),d=(-8,48,18),yd=2,rd=0,bras=HOR,flip=(0,16),td=0)),
  (2.6,dict(H=70,b=10,d=(-12,66,12),rd=-55,yd=3,flip=(0,31),bras=(92,0,118,-6,8))),(4,{}),(4.5,dict(H=80,b=16,d=(-6,34,8),rd=0,yd=3,flip=(0,10),bras=HOR)),(5,f())],
  [[0,0],[1,-12],[2,-45],[3,-90],[4,-150],[5,-180]],[[0,120],[2,130],[3,105],[4,60],[5,30]],vue=5),
 "Moyenne : une vidéo regardée image par image. "+S1)

# Spiderman : appui sur le pied droit, corps couché vers la gauche
SP=dict(H=30,b=30,w=1,c=(-12,-8),flip=(-10,60),d=(13,9,0),yd=0,g=(-84,16,0),yg=4,tg=-20,mg=(1,40,-66,8),md=(1,-10,-76,8),nez=-16,bras=(60,-10,60,-10,10))
ME={'g':'d','d':'g'}
def mir(p):
    q={}
    for k,v in p.items():
        k2={'g':'d','d':'g','yg':'yd','yd':'yg','tg':'td','td':'tg','rg':'rd','rd':'rg','mg':'md','md':'mg'}.get(k,k)
        if k in('g','d'):v=(v[0],-v[1],-v[2])
        elif k in('mg','md'):v=(v[0],v[1],-v[2],v[3])
        elif k=='c':v=(v[0],-v[1])
        elif k=='flip':v=(v[0],-v[1])
        elif k=='w':v=1-v
        elif k=='bras':v=(v[2],v[3],v[0],v[1],v[4])
        elif k in('ep',):v=-v
        elif k in('rg','rd'):v=-v
        q[k2]=v
    return q
ES="Mets des gants. Commence en ligne droite, l'autre pied laissé sur la glace, et travaille les deux côtés."
def sp(sens):return [(0,f(H=84,flip=(0,8),c=(-3,-8),w=.7)),(1,dict(H=82,b=20,flip=(0,12),c=(-5,-6),w=.95,g=(-6,-14,0),yg=4,bras=HOR)),
  (1.5,dict(H=66,b=32,flip=(0,24),c=(-9,-4),d=(5,8,0),g=(-34,-15,4),yg=10,tg=-24)),
  (2,dict(H=50,b=38,flip=(-4,38),c=(-13,-6),d=(8,8,0),g=(-50,-9,4),yg=12,tg=-34,mg=(0,36,-62,8),md=(0,0,-66,8))),
  (2.6,dict(H=39,flip=(-8,52),mg=(1,38,-64,8),md=(1,-4,-72,8),g=(-66,8,2),yg=8,nez=-12,d=(11,9,0),c=(-12,-7))),(3.4,SP),(4,{}),
  (4.4,dict(H=44,b=36,flip=(-4,40),mg=(1,36,-60,8),md=(1,0,-66,8),g=(-52,-8,4),yg=12,d=(8,8,0),c=(-13,-6),tg=-34,nez=-8)),(4.7,dict(H=66,b=28,flip=(0,18),c=(-7,-3),mg=(0,36,-60,8),md=(0,0,-66,8),g=(-26,-17,4),yg=8,d=(4,8,0))),(5,f((36,-60,8),(0,-66,8),H=88,c=(-3,-4)))]
m('spiderman',CG,"Tu recules au ras de la glace sur la jambe extérieure, l'autre jambe tendue, les mains sur la glace.",ES,
 [("Prends de la vitesse","Fais des croisés arrière vers la [ge].",(AR,_,1,"Vient de croiser."),(AR,_,3,"Jambe extérieure."),"Penche-toi vers le centre."),
  ("Reste sur la jambe extérieure","Plie le genou [d] et passe la jambe [ge] derrière l'autre.",("Se lève et passe derrière",_,0,"Derrière la jambe [de]."),(AR,'int',3,"Le genou plie."),"Les bras vont vers la glace."),
  ("Pose les deux mains","Pose le bout des doigts du côté du centre.",("Derrière l'autre jambe",_,0,"Encore plié."),(AR,'int',3,"Genou contre la poitrine."),"Tourne la poitrine vers la glace, tête relevée."),
  ("Descends et tends la jambe","Plie à fond et tends la jambe [ge] au ras de la glace.",("Tendu derrière",_,0,"Le côté de la chaussure peut toucher."),(AR,'int',3,"Cuisse contre le ventre."),"Jambe tendue et buste font un angle droit."),
  ("Remonte","Repousse la glace avec les mains et ramène la jambe [ge].",("Revient sous le bassin",_,1,"Se pose à la fin."),(AR,_,3,"Pousse."),"Relève le buste en dernier.","La remontée est déduite.")],
 poses(5,sp(1),[[0,0],[1,30],[2,68],[3,115],[4,190],[5,230]],[[0,130],[4,150],[5,110]],1,vue=125),
 "Très bonne : deux tutoriels parlés et plusieurs vidéos.",pre=['canon-avant'],
 erreurs=["Tu ne plies pas assez le corps : tu tombes en arrière.","Ton genou d'appui est loin du ventre : trop de poids sur les bras.","Tu poses les paumes à plat, et ça freine : glisse sur le bout des doigts."])

m('spiderman-avant',CG,"La position du Spiderman, mais en avançant.","Sache faire le Spiderman en arrière. Mets des gants.",
 [("Entre en courbe","Glisse sur le pied [d], l'autre suit, et penche-toi vers la [ge].",(AV,_,1,"Suit."),(AV,_,3,"Jambe extérieure."),"Penche-toi vers le centre."),
  ("Accroupis-toi","Plie le genou [d] à fond et passe la jambe [ge] derrière.",("Se lève et passe derrière",_,0,"Quitte la glace."),(AV,'int',3,"Le genou plie."),"Les bras vont vers la glace."),
  ("Pose les mains","Pose une ou deux mains devant toi, vers le centre.",("Replié derrière l'autre jambe",_,0,"Pas encore tendu."),(AV,'int',3,"Reste plié."),"Tourne la poitrine vers la glace."),
  ("Tends la jambe","Descends le bassin et tends la jambe [ge] au ras de la glace.",("Tendu au ras de la glace",_,0,"Ou replié et levé derrière."),(AV,'int',3,"Cuisse contre le ventre."),"Tête relevée, mains écartées."),
  ("Remonte","Repousse la glace et ramène la jambe [ge].",("Revient",_,1,"Se pose à la fin."),(AV,_,3,"Pousse."),"Relève le buste en dernier.","La remontée est déduite.")],
 poses(5,sp(0),[[0,0],[1,-30],[2,-68],[3,-115],[4,-190],[5,-230]],[[0,130],[4,150],[5,110]],vue=305),
 "Moyenne : une vidéo regardée image par image. Le placement du corps est repris du Spiderman. "+S1,pre=['spiderman'])

m('head-down',CG,"En reculant sur le pied extérieur, tu poses la tête sur la glace entre tes mains.","Porte un casque. Sache d'abord toucher la glace en reculant sur le pied extérieur, et choisis une glace bien lisse.",
 [("Recule et entre en courbe","Recule vers ton meilleur côté.",(AR,_,1,"Prêt à se lever."),(AR,_,3,"Jambe extérieure."),"Genoux souples."),
  ("Lève la jambe intérieure","Monte la jambe [ge] haut derrière toi et penche le buste.",("Monte derrière",_,0,"Haut, pour laisser de la place à la tête."),(AR,'int',3,"Genou plié."),"Buste vers l'avant."),
  ("Pose les deux mains","Pose les mains devant le pied, à la largeur des épaules.",("Haut derrière",_,0,"Genou un peu plié."),(AR,'int',3,"Plié à fond."),"Un peu de poids sur les mains."),
  ("Baisse la tête","Approche le haut du crâne de la glace, entre tes mains.",("Reste haut",_,0,"Fait contrepoids."),(AR,'int',3,"Porte le poids."),"La tête effleure la glace."),
  ("Tiens","Laisse la vitesse te porter.",("Tendu ou replié",_,0,"Tendu, tu tournes moins vite ; replié, plus vite."),(AR,'int',3,"Porte le poids."),"Garde du poids sur les mains."),
  ("Remonte","Remonte avant de perdre tout ton élan.",("Redescend",_,1,"Revient à côté."),(AR,_,3,"Se tend."),"Relève la tête d'abord.")],
 poses(6,[(0,f(w=.7,flip=(0,6),c=(-3,-5))),(.8,dict(w=.9,H=84,b=20,g=(-6,-12,0),yg=4)),(2,dict(w=1,H=78,b=52,flip=(-14,3),c=(-9,0),d=(0,4,0),g=(-66,-10,0),yg=60,tg=-46,bras=(40,-10,40,-10,8))),
  (3,dict(H=60,b=58,flip=(-40,0),c=(-9,0),d=(0,3,0),g=(-58,-9,0),yg=88,tg=-64,mg=(1,54,-25,8),md=(1,54,25,8))),(3.7,dict(H=58,b=60,flip=(-66,0),c=(-8,0),g=(-50,-8,0),yg=90,tg=-60)),(5,{}),
  (5.2,dict(H=62,b=56,flip=(-44,0),mg=(1,52,-25,10),md=(1,52,25,10))),(5.5,dict(H=72,b=44,flip=(-12,0),bras=(70,-20,70,-20,10),mg=(0,52,-25,8),md=(0,52,25,8),g=(-62,-9,0),yg=58)),(6,f((52,-25,8),(52,25,8),w=.7,H=86,g=(-6,-11,0),yg=2))],
  [[0,0],[1,26],[2,60],[3,100],[4,150],[5,270],[6,300]],[[0,130],[4,150],[5,160],[6,100]],1,vue=65),
 "Très bonne : deux tutoriels parlés qui concordent.",pre=['compass'],
 erreurs=["Tu essaies avant de savoir toucher la glace en reculant sur le pied extérieur.","Tu ne mets pas de poids sur les mains.","La glace est rugueuse : une bosse peut arrêter la tête d'un coup."])

m('couch-potato',['Sur le pied gauche','Sur le pied droit'],"Un canon arrière penché : une main sur la glace, la jambe libre tendue à hauteur de bassin.","Sache faire le canon arrière. Mets des gants.",
 [("Recule","Recule sur deux pieds.",(AR,_,2,"À plat."),(AR,_,2,"À plat."),"Bras ouverts."),
  ("Descends en canon arrière","Assieds-toi sur le pied [g], l'autre jambe tendue devant.",(AR,_,3,"Genou plié à fond."),("Tendu devant",_,0,"Au-dessus de la glace."),"Buste vers l'avant."),
  ("Penche-toi et pose la main","Penche-toi vers la [ge] et pose la main [g] à environ 40 cm du pied.",(AR,_,3,"Reste plié."),("Monte, tendu",_,0,"À hauteur de bassin."),"Dos rond, corps incliné à l'opposé de la jambe tendue.","Le côté exact de la main se voit mal par moments."),
  ("Tiens et tourne","Laisse la courbe se faire, la main suit.",(AR,_,3,"Dessine une large courbe."),("Tendu à l'horizontale",_,0,"Au-dessus de la glace."),"Tête près du genou."),
  ("Reviens","Repousse la glace et relève-toi.",(AR,_,3,"Se tend."),("Se repose",_,1,"Quand tu es presque debout."),"Bras devant.","La remontée est déduite.")],
 poses(5,[(0,f()),(.8,f(w=.3)),(1.1,dict(w=.05,d=(8,9,0),yd=6,c=(-4,-3),g=(0,-4,0),H=86)),(1.4,dict(H=72,b=28,c=(-9,-2),d=(48,9,0),yd=20,bras=HOR,g=(0,-2,0))),(2,dict(H=35,b=44,c=(-18,-1),d=(71,9,0),yd=17,bras=(8,-14,4,-14,0),w=0)),
  (2.6,dict(b=30,flip=(0,40),c=(-18,-2),d=(66,27,0),yd=30,g=(0,-7,0),mg=(1,14,-56,8),bras=(60,-20,90,-20,8))),(3,dict(flip=(0,47),yd=35)),(4,{}),(4.35,dict(H=48,flip=(0,16),mg=(0,14,-56,8),d=(56,20,0),yd=22)),(4.7,dict(H=78,b=20,flip=(0,3),c=(-6,-2),d=(12,11,0),yd=5,w=.2)),(5,f((14,-56,8),w=.4))],
  [[0,0],[1,0],[2,8],[3,45],[4,150],[5,185]],[[0,95],[2,95],[3,115],[4,150],[5,80]],1,vue=60),
 "Faible à moyenne : une seule vidéo, patineur souvent loin. "+S1,pre=['cannon-arriere'])

m('venom',CG,"Assis très bas sur une jambe, l'autre tendue sur le côté, une main au sol, tu tournes en reculant.","Mets des gants. Apprends d'abord en gardant bien les deux pieds sur la glace.",
 [("Prends de la vitesse","Fais des croisés arrière vers la [ge].",(AR,_,2,"À l'intérieur."),(AR,_,2,"À l'extérieur."),"Genoux souples."),
  ("Assieds-toi","Plie le genou [g] à fond et écarte la jambe [de], pied posé.",(AR,_,3,"Sous toi."),("S'écarte sur le côté",_,1,"Reste posé."),"Buste bien vers l'avant."),
  ("Pose la main","Pose la main [g] près du pied [g] : elle porte environ un tiers du poids.",(AR,_,3,"Plié à fond."),("Loin sur le côté",_,1,"C'est lui qui te stabilise."),"Tourne le buste vers la [ge] et vers le bas."),
  ("Penche-toi dans la courbe","Plus tu te penches, plus ça tourne.",(AR,_,3,"Reste plié."),("Glisse sur le cercle",_,1,"Jambe tendue."),"Ne te penche jamais en arrière."),
  ("Remonte","Repousse la glace et ramène la jambe [de].",("Se tend",_,2,"À plat."),("Revient",_,2,"À plat."),"Relève le buste en dernier.","La remontée est déduite.")],
 poses(5,[(0,f(flip=(0,6),c=(-3,-6))),(1,dict(H=80,b=22)),(1.5,dict(H=58,b=36,w=.2,c=(-10,-6),g=(0,-7,0),d=(-3,34,4),bras=HOR,flip=(0,8))),(2,dict(H=36,b=44,w=.08,c=(-17,-4),g=(0,-6,0),d=(-8,66,6))),
  (2.6,dict(H=31,b=46,flip=(0,28),c=(-16,-3),d=(-12,77,8),mg=(1,33,-36,8),bras=(60,-20,92,-5,8),w=0)),(3.4,dict(b=48,flip=(0,37),mg=(1,30,-44,8))),(4,{}),
  (4.35,dict(H=48,b=38,flip=(0,12),mg=(0,30,-40,8),d=(-5,46,6),c=(-13,-5))),(5,f((30,-40,8)))],
  [[0,0],[1,28],[2,60],[3,105],[4,230],[5,265]],[[0,125],[3,130],[4,170],[5,90]],1,vue=30),
 "Bonne : un tutoriel parlé et une courte vidéo en trois étapes.",pre=['canon-avant'],
 videos=[["Venom, tutoriel suivi par cette fiche","https://www.youtube.com/watch?v=5Veqi6n1Rec"],["Venom, vidéo 2","https://www.youtube.com/watch?v=32KWY9QDbds"]],
 erreurs=["Tu te penches en arrière : tu tombes.","Tu commences sans garder les deux pieds sur la glace."])

m('cantilever',['Pied droit devant','Pied gauche devant'],"Tu glisses en Eagle, genoux pliés devant toi, le dos presque à plat au-dessus de la glace.","Sache tenir un Eagle bien droit. Fais des séances courtes, une demi-heure au plus : les tibias travaillent beaucoup.",
 [("Glisse en Eagle, tout droit","Glisse sur les deux pieds, talons l'un vers l'autre.",("Derrière, pointe vers l'arrière",'int',2,"Carre intérieure."),("Devant, pointe vers la marche",'int',2,"Carre intérieure."),"Le bassin regarde sur le côté de la marche."),
  ("Assieds-toi vite","Descends comme sur une chaise.",("Genou en avant de la cheville",'int',2,"Carre intérieure."),("Genou en avant de la cheville",'int',2,"Carre intérieure."),"Bras devant toi ou sur les côtés."),
  ("Pousse les genoux et descends le bassin","Avance les genoux et laisse partir le dos en arrière.",("Un peu décalé vers l'avant",'int',2,"Stabilise."),("Guide la direction",'int',2,"Reste dans l'axe."),"Penche-toi aussi un peu vers le pied arrière."),
  ("Allonge le dos","Mets le dos presque à plat, bras ouverts.",("Porte le poids",'int',3,"Carre intérieure."),("Guide",'int',1,"Carre intérieure."),"Tête relevée, hanches relâchées."),
  ("Tourne avec le pied avant","Le pied [d] amène doucement une courbe du côté de ton dos.",("Suit",'int',2,"Garde la ligne."),("Amène la courbe",'int',2,"Tourne à peine."),"Reste couché."),
  ("Remonte","Ramène le bassin au-dessus des pieds et tends les jambes.",("Se tend",'int',2,"À plat."),("Se tend",'int',2,"À plat."),"Pose les mains sur la glace si besoin.")],
 poses(6,[(0,f(H=88,b=4,c=(-4,0),g=(0,-22,-84),d=(0,22,84),bras=HOR)),(1,{}),(1.7,dict(H=58,b=22,c=(-20,0),g=(0,-25,-82),d=(0,25,82),bras=(88,40,88,40,6))),(2,dict(H=50,b=14,c=(-21,0),flip=(16,0))),
  (3,dict(H=36,b=8,c=(-15,-2),flip=(58,0),g=(3,-26,-82),d=(0,26,82),bras=HOR,nez=12)),(4,dict(H=34,b=4,c=(-14,-2),flip=(79,0),w=.35,nez=22)),(5,{}),
  (5.4,dict(H=48,b=16,c=(-20,0),flip=(24,0),nez=0,w=.5,g=(0,-25,-82),bras=(88,40,88,40,6))),(6,f(H=88,b=4,c=(-4,0),g=(0,-22,-84),d=(0,22,84),bras=HOR))],
  [[0,0],[4,0],[5,45],[6,60]],[[0,110],[4,110],[5,95],[6,70]],cote=90,vue=30),
 "Très bonne : un tutoriel parlé complet et une vidéo.",pre=['eagle'],
 erreurs=["Tu tournes avant d'être assis.","Tu te crispes partout : relâche ce qui ne tient pas la position.","Tes tibias font mal : arrête-toi, et garde des séances courtes."])

BAS=dict(H=41,b=44,flip=(-14,16),c=(-14,0),mg=(1,46,-26,8),md=(1,46,16,8),nez=-10,tg=0)
MS=mir(SP)
m('spiderman-180',['Commence sur le pied droit','Commence sur le pied gauche'],"Un demi-tour au ras de la glace, pour passer du Spiderman avant au Spiderman arrière.","Sache tenir le Spiderman dans les deux sens. Mets des gants.",
 [("Tiens le Spiderman avant","Avance en Spiderman sur le pied [d].",("Tendu au ras de la glace",_,0,"Derrière l'autre jambe."),(AV,'int',3,"Plié à fond."),"Deux mains sur la glace, vers le centre."),
  ("Ramasse-toi","Replie la jambe [ge] sous toi et monte un peu le bassin.",("Se replie sous toi",_,0,"Prêt à se poser."),(AV,_,3,"Reste plié."),"Ton poids passe sur les mains."),
  ("Pivote","Tourne vers la [ge] en passant ton poids sur le pied [g].",("Se pose et prend le poids",_,3,"Pivote."),("Se libère",_,0,"Passe derrière."),"Les mains se déplacent l'une après l'autre.","Le moment exact du changement de pied se voit mal."),
  ("Ouvre en Spiderman arrière","Descends et tends la jambe [de] au ras de la glace.",(AR,'int',3,"Plié à fond."),("Tendu au ras de la glace",_,0,"Derrière l'autre jambe."),"Poitrine vers la glace, mains écartées."),
  ("Remonte","Repousse la glace et ramène la jambe [de].",(AR,_,3,"Pousse."),("Revient",_,1,"Se pose à la fin."),"Relève le buste en dernier.","La remontée est déduite.")],
 poses(5,[(0,SP),(1,{}),(1.5,dict(H=36,flip=(-12,40),b=38,c=(-12,-3),g=(-56,-5,4),yg=9,d=(9,8,0),tg=-30)),(2,{**BAS,'g':(-22,-14,0),'yg':5,'tg':-14,'d':(2,6,0)}),
  (2.35,dict(g=(-3,-9,0),yg=0,tg=0,w=.5,d=(0,10,0),flip=(-14,0),mg=(1,46,-22,8),md=(0,46,22,12))),(2.6,dict(w=.1,g=(1,-7,0),d=(-14,14,0),yd=4,td=-10,mg=(0,46,-18,12),md=(1,46,26,8))),
  (3,{**mir(BAS),'d':(-46,14,-4),'yd':9,'td':-30,'w':0,'g':(6,-8,0)}),(3.3,mir(dict(H=36,flip=(-12,40),b=38,c=(-12,-3),g=(-58,-6,4),yg=9,tg=-30,d=(10,8,0)))),(3.6,MS),(4,{}),(4.4,mir(dict(H=44,b=36,flip=(-4,40),mg=(1,36,-60,8),md=(1,0,-66,8),g=(-52,-8,4),yg=12,d=(8,8,0),c=(-13,-6),tg=-34,nez=-8))),
  (4.7,mir(dict(H=66,b=28,flip=(0,18),c=(-7,-3),mg=(0,36,-60,8),md=(0,0,-66,8),g=(-26,-17,4),yg=8,d=(4,8,0)))),(5,f((0,66,8),(36,60,8),H=88,c=(-3,4)))],
  [[0,0],[1,-34],[2,-62],[3,-165],[4,-205],[5,-232]],[[0,150],[1,140],[2,110],[3,95],[4,110],[5,90]],psi=[[0,0],[1,-34],[2,-50],[3,-20],[4,-25],[5,-52]],vue=305),
 "Moyenne : une vidéo longue. Le changement de pied est lu entre deux images. "+S1,pre=['spiderman','spiderman-avant'])

m('spiderman-360',['Tour à gauche','Tour à droite'],"Deux demi-tours au ras de la glace : tu passes par le Spiderman arrière entre les deux.","Sache faire le Spiderman 180. Mets des gants.",
 [("Tiens le Spiderman avant","Avance en Spiderman sur le pied [d].",("Tendu au ras de la glace",_,0,"Derrière l'autre jambe."),(AV,'int',3,"Plié à fond."),"Deux mains sur la glace, vers le centre."),
  ("Regroupe-toi, premier demi-tour","Replie la jambe [ge] contre l'autre et tourne d'un demi-tour vers la [ge].",("Se replie",_,0,"Au ras de la glace."),("Pivote",_,3,"Reste plié."),"Bassin un peu plus haut, dos rond. Une main à la fois.","L'ordre des mains ne se voit pas dans la vidéo."),
  ("Rouvre en Spiderman arrière","Tends la jambe [ge] et tiens la position environ une seconde, en reculant.",("Se tend",_,0,"Au ras de la glace."),(AR,'int',3,"Plié à fond."),"Poitrine vers la glace, mains écartées."),
  ("Regroupe-toi, second demi-tour","Replie la jambe [ge], fais le deuxième demi-tour dans le même sens, puis rouvre.",("Se replie, puis se tend",_,0,"Au ras de la glace."),("Pivote",_,3,"Reste plié."),"Les mains se relaient sur la glace."),
  ("Remonte","Repousse la glace et ramène la jambe [ge].",("Revient",_,1,"Se pose à la fin."),(AV,_,3,"Pousse."),"Relève le buste en dernier.","La remontée est déduite.")],
 poses(5,[(0,SP),(1,{}),*[x for t in(1,2.95) for x in [(t+.28,dict(H=36,flip=(-12,40),b=38,c=(-12,-3),g=(-56,-5,4),yg=9,d=(9,8,0),tg=-30)),(t+.48,{**BAS,'g':(-24,-13,0),'yg':7,'tg':-20,'d':(2,5,0),'mg':(0,46,-20,14),'md':(1,46,18,8)}),
   (t+.62,dict(mg=(1,46,-26,8),md=(0,46,14,14))),(t+.76,dict(H=37,flip=(-12,38),b=38,c=(-12,-3),g=(-56,-5,4),yg=9,d=(9,8,0),tg=-30,md=(1,46,16,8))),(t+1,SP)]],(2.9,SP),(4,{}),*[x for x in sp(1) if x[0]>4]],
  [[0,0],[1,-10],[1.28,-40],[1.76,-160],[2,-182],[2.95,-190],[3.23,-220],[3.71,-340],[3.95,-364],[5,-372]],[[0,150],[1.5,120],[2.5,125],[3.5,105],[5,90]],psi=[[0,0],[5,-12]],vue=125),
 "Moyenne : une vidéo relue deux fois, image par image. "+S1,pre=['spiderman-180'])

F.ecrire(ICI+'/../www/moves.js','LOT FREESTYLE 4','outils/mouvements-lot-4.py')
