"""Écrit les acrobaties freestyle (fiches du lot 7) dans www/moves.js."""
import os,sys,json
ICI=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,ICI)
from pas import poses,Lot,STD
R=ICI+'/../../fiches-mouvements/'
F=Lot([R+'lots/fiches-lot-7.json'],json.load(open(R+'liste-freestylepedia.json'))['mouvements'])
m=F.mouv;_=None
AV='Vers l’avant';AR='Vers l’arrière';AIR='En l’air'
VM=['Vue normale','Vue en miroir'];TG=['Tourne à gauche','Tourne à droite']
HOR=(88,0,88,0,6);SER=(20,-20,20,-20,95);OUV=(76,-30,76,-30,18);DER=(122,-42,122,-42,8);HAUT=(20,80,20,80,6);ARM=(12,-34,115,-38,12)
S1="La vidéo n'a pas d'explication orale : tout est lu sur les images."
SOL="Figure acrobatique : apprends-la d'abord au sol, avec des tapis et quelqu'un qui t'accompagne. Sur la glace, porte un casque et des gants."
f=lambda **k:{**STD,**k}

m('handstand',['Jambe droite d’abord','Jambe gauche d’abord'],"Un équilibre sur les mains, en glissant tout doucement.","Sache tenir l'équilibre sur les mains au sol. Mets des gants qui accrochent, et garde tout le monde à plus de 3 mètres.",
 [("Arrête-toi presque","Laisse la vitesse tomber et vérifie que la piste est libre.",(AV,_,2,"Sous le bassin."),(AV,_,2,"Un peu devant."),"Debout, bras prêts."),
  ("Pose les mains","Penche-toi et pose les mains à 50 cm devant toi, à la largeur des épaules.",("Plié",_,3,"Sur l'avant de la lame.",'avant'),("Se lève derrière",_,0,"Prêt à monter."),"Bras tendus, épaules au-dessus des mains."),
  ("Lance une jambe","Monte la jambe [de] tendue et pousse avec l'autre.",("Pousse et décolle",_,0,"Suit l'autre."),("Monte à la verticale",_,0,"Tendu."),"Le poids passe entièrement sur les mains."),
  ("Rejoins à la verticale","Amène la jambe [ge] contre l'autre.",("Rejoint l'autre",_,0,"Tendu."),("À la verticale",_,0,"Tendu."),"Corps droit, regard entre les mains."),
  ("Redescends une jambe","Laisse redescendre la jambe [de] en premier.",("Suit",_,0,"Encore en l'air."),("Se pose, plié",_,2,"Amortit."),"Garde les bras tendus jusqu'au bout."),
  ("Relève-toi","Pose l'autre pied, passe accroupi, puis redresse-toi.",("Se pose",_,2,"À plat."),("À plat",_,2,"Porte le poids."),"Relève le buste en dernier.")],
 poses(6,[(0,f()),(.8,f()),(1.4,dict(H=78,b=70,c=(-6,-2),w=.2,g=(0,-6,0),d=(-30,9,0),yd=12,td=-24,mg=(1,56,-20,10),md=(1,56,20,10),nez=-10)),(2,dict(H=88,b=108,c=(6,-2),d=(-78,9,0),yd=84,td=-24,yg=0,tg=0)),
  (2.25,dict(rc=1,H=100,b=90,flip=(-50,0),c=(26,0),g=(-26,-9,0),yg=16,tg=-26,d=(-64,8,0),yd=60,td=-30)),(2.7,dict(saut=34,H=80,b=28,flip=(-138,0),c=(50,0),g=(-60,-9,0),yg=10,tg=-30,d=(-14,8,0),yd=-14,td=-40)),(3.1,dict(saut=50,H=68,b=2,flip=(-178,0),c=(56,0),g=(-42,-8,0),yg=-14,tg=-20,d=(0,8,0),yd=-44,td=-4,mg=(1,56,-20,8),md=(1,56,20,8))),
  (3.5,dict(H=69,b=0,flip=(-180,0),g=(0,-8,0),yg=-44,d=(0,8,0),yd=-44,tg=-4,td=-4)),(4,{}),(4.35,dict(saut=34,H=80,b=26,flip=(-140,0),c=(48,0),d=(-54,8,0),yd=2,td=-26,g=(-6,-9,0),yg=-14)),(4.7,dict(saut=0,H=94,b=92,flip=(-42,0),c=(20,0),d=(-18,9,0),yd=8,td=-20,g=(-54,-9,0),yg=60,tg=-30)),
  (4.9,dict(rc=0,H=80,b=104,flip=(0,0),c=(0,2),d=(0,7,0),yd=0,td=0,g=(-50,-9,0),yg=46,tg=-30,w=.8,mg=(1,52,-20,10),md=(1,52,20,10))),(5.3,dict(H=54,b=64,c=(-10,0),g=(-2,-10,0),yg=0,tg=0,d=(2,10,0),w=.5,mg=(.4,50,-20,12),md=(.4,50,20,12),nez=0)),(5.6,dict(H=70,b=34,mg=(0,50,-20,12),md=(0,50,20,12))),(6,f())],
  [[0,0],[6,0]],[[0,34],[1.4,20],[3,10],[6,12]],vue=60,monde=0,zoom=1.25),
 "Bonne : une vidéo longue et de près. "+S1,erreurs=["Tu poses les mains trop près des pieds.","Tes gants glissent trop."],alerte=SOL)

m('kip-up',VM,"Assis, tu roules sur le dos puis tu te relèves d'un coup de reins, sans t'aider des pieds.","Sache faire le Kip-up au sol, sur un tapis.",
 [("Assieds-toi","Assieds-toi sur la glace, jambes tendues devant toi.",("Tendu devant",_,0,"Talon posé."),("Tendu devant",_,0,"Talon posé."),"Buste droit."),
  ("Roule en arrière","Arrondis le dos et ramène les genoux au-dessus de ton visage.",("Au-dessus de la tête",_,0,"Genou plié."),("Au-dessus de la tête",_,0,"Genou plié."),"Dos rond, menton rentré."),
  ("Place les mains","Pose les paumes à côté des oreilles, coudes pliés.",("Près du visage",_,0,"Genou plié."),("Près du visage",_,0,"Genou plié."),"Poids sur les épaules."),
  ("Détends les jambes","Lance les deux jambes vers le haut et vers l'avant, et pousse sur les mains.",("Lancé vers l'avant",_,0,"Tendu."),("Lancé vers l'avant",_,0,"Tendu."),"Le dos se creuse."),
  ("Ramène les pieds dessous","Plie vite les genoux pour ramener les talons sous toi.",("Se pose sous toi",_,2,"À plat."),("Se pose sous toi",_,2,"À plat."),"Bassin poussé vers l'avant, bras devant."),
  ("Redresse-toi","Pousse sur les jambes en glissant.",(AV,_,2,"À plat."),(AV,_,2,"À plat."),"Bras devant pour l'équilibre.")],
 poses(6,[(0,f(rc=1,H=17,b=2,c=(-60,0),g=(95,-9,0),yg=12,tg=62,d=(95,9,0),yd=12,td=62,bras=(56,-44,56,-44,20))),(1,{}),(1.45,dict(H=17,b=30,flip=(44,0),c=(-66,0),g=(62,-10,0),yg=28,d=(62,10,0),yd=28,tg=40,td=40,nez=30,bras=(40,-10,40,-10,20))),(1.75,dict(mg=(.7,-108,-26,20),md=(.7,-108,26,20))),
  (2,dict(H=30,b=46,flip=(142,0),c=(-68,0),g=(38,-10,0),yg=42,d=(38,10,0),yd=42,tg=20,td=20,mg=(1,-112,-24,12),md=(1,-112,24,12),bras=(20,60,20,60,60))),(2.4,dict(H=40,b=42,flip=(165,0),g=(36,-10,0),yg=52,d=(36,10,0),yd=52,mg=(1,-112,-24,10),md=(1,-112,24,10))),(3,dict(g=(36,-17,0),d=(36,17,0))),
  (3.1,dict(H=42,g=(58,-22,0),d=(58,22,0),yg=46,yd=46)),(3.2,dict(H=44,g=(72,-18,0),d=(72,18,0),yg=8,yd=8)),(3.3,dict(H=46,b=20,flip=(142,0),c=(-60,0),g=(48,-9,0),yg=-22,d=(48,9,0),yd=-22,tg=-10,td=-10,mg=(1,-108,-24,10),md=(1,-108,24,10))),(3.55,dict(H=58,b=-14,flip=(94,0),c=(-36,0),g=(8,-9,0),yg=-30,d=(8,9,0),yd=-30,tg=-30,td=-30,nez=0,mg=(.3,-90,-26,20),md=(.3,-90,26,20),bras=(40,60,40,60,20))),
  (3.8,dict(H=52,b=-8,flip=(56,0),c=(-14,0),g=(-20,-9,0),yg=-10,d=(-20,9,0),yd=-10,mg=(0,-90,-26,20),md=(0,-90,26,20),bras=(20,40,20,40,14))),(4.1,dict(H=42,b=16,flip=(20,0),c=(-8,0),g=(4,-11,0),yg=4,d=(4,11,0),yd=4,tg=-16,td=-16,bras=(12,0,12,0,8))),
  (4.35,dict(rc=0,H=40,b=38,flip=(0,0),c=(-14,0),g=(0,-12,0),d=(0,12,0),yg=0,yd=0,tg=0,td=0)),(5,dict(H=46,b=42)),(5.5,dict(H=72,b=26,c=(-8,0),bras=HOR)),(6,f())],
  [[0,0],[6,0]],[[0,4],[3.2,6],[4,60],[6,50]],vue=65,monde=0),
 "Bonne : une vidéo sous trois angles. "+S1,erreurs=["Tu lances les jambes trop vers le haut, ou trop tôt.","Tu poses les pieds trop loin devant : tu retombes assis."],alerte=SOL)

# Butterfly et B-Twist : buste à plat, jambes qui passent l'une après l'autre
def papillon(vrille):
    A=[(0,f(H=74,b=26,w=.9,c=(-6,3),d=(4,5,0),g=(-24,-11,0),yg=4,tg=-14,bras=ARM,ep=20)),(.8,dict(H=68,b=30,d=(2,5,0))),(1.15,dict(H=66,b=44,g=(6,-16,0),yg=5,tg=0,ep=0,w=.6)),(1.4,dict(H=64,b=58,w=.25,g=(2,-9,0),yg=0,d=(-16,12,0),c=(-8,-2),bras=(70,-60,70,-60,10))),
      (2,dict(H=68,b=74,w=.06,c=(-12,-3),g=(0,-5,0),d=(-54,14,0),yd=8,td=-16,bras=(60,-70,60,-70,8),nez=-14)),(2.45,dict(H=86,b=84,c=(-4,-4),d=(-84,16,0),yd=56,td=-30,bras=(90,-30,90,-30,8))),(2.8,dict(H=100,b=78,c=(2,-4),d=(-82,16,0),yd=110,td=-40,tg=-30,bras=(96,0,96,0,6),nez=-24)),(2.95,dict(saut=8,yg=4))]
    if not vrille:
        A+=[(3.4,dict(rc=0,saut=26,H=98,b=80,g=(-58,-22,0),yg=64,tg=-34,d=(-80,24,0),yd=116)),(3.75,dict(saut=30,H=98,g=(-80,-22,0),yg=108,tg=-40,d=(-68,18,0),yd=66,td=-30)),(4.1,dict(saut=22,H=94,b=74,yg=118,d=(-34,10,0),yd=18,td=-20)),
            (4.4,dict(saut=0,H=86,b=66,w=.95,c=(-6,3),d=(0,5,0),yd=0,td=0,g=(-84,-14,0),yg=88,nez=-10))]
    else:
        A+=[(3.15,dict(rc=1,saut=20,H=100,b=44,flip=(-42,20),g=(-20,-10,0),yg=14,tg=-34,d=(-46,10,0),yd=30,td=-40,bras=(60,-20,60,-20,60))),(3.35,dict(saut=30,H=102,b=8,flip=(-84,80),g=(-6,-8,0),yg=4,d=(-10,8,0),yd=4,tg=-14,td=-14,bras=SER,nez=0)),
            (3.6,dict(saut=34,flip=(-90,180),b=4,g=(-2,-8,0),yg=-6,d=(-2,8,0),yd=-6,tg=-6,td=-6)),(3.85,dict(saut=32,flip=(-88,290))),(4.1,dict(saut=24,H=100,b=30,flip=(-58,350),d=(-10,9,0),yd=20,g=(-36,-10,0),yg=22,bras=(70,-10,70,-10,20))),
            (4.42,dict(rc=0,saut=0,H=84,b=68,flip=(0,360),w=.95,c=(-6,3),d=(0,5,0),yd=0,td=0,g=(-80,-13,0),yg=60,tg=-36,bras=HOR))]
    fl=(0,360) if vrille else (0,0)
    return A+[(4.7,dict(H=62,b=58,g=(-66,-13,0),yg=38,c=(-10,3),bras=HOR)),(5.15,dict(H=64,b=40,g=(-24,-12,0),yg=5,tg=-14,w=.8)),(5.4,dict(g=(-6,-11,0),yg=0,tg=0,w=.6,H=72,b=26,c=(-7,0),nez=0)),(6,f(flip=fl))]
PP=[[0,0],[1,-90],[2,-180],[2.45,-215],[3,-262],[3.75,-350],[4.4,-450],[5,-505],[6,-540]]
AB=" Le Butterfly est dangereux si le buste tombe."
m('butterfly',TG,"Un saut presque à plat : les jambes passent l'une après l'autre derrière toi.","Sache le faire sur l'herbe ou sur un tapis. Lance d'abord la jambe à moitié.",
 [("Fais un quart de tour","Glisse sur le pied [d], bras armés vers la [de], et tourne vers la [ge].",("Suit",_,0,"Au ras de la glace."),("Devant",_,3,"Genou plié."),"Prêt à passer sur l'autre pied."),
  ("Demi-tour, buste en bas","Pose le pied [g] plié et descends le buste en même temps.",("Se pose devant, plié",_,3,"Porte le poids."),("Reste derrière",_,1,"Prêt à balancer."),"Bras vers le bas, regard par-dessus l'épaule [ge]."),
  ("Lance la jambe [de]","Balance la jambe [de] tendue vers l'arrière et le haut, et pousse avec l'autre.",("Pousse",_,3,"Se tend."),("Balance vers le haut",_,0,"Tendu."),"Poitrine relevée, les bras remontent."),
  ("À plat en l'air","Laisse monter la jambe [ge] pendant que l'autre redescend.",("Monte à son tour",_,0,"Tendu."),("Commence à redescendre",_,0,"Tendu."),"Dos creusé, bras ouverts, regard vers l'épaule [ge]."),
  ("Reçois sur le pied [d]","Pose le pied [d], genou plié.",("Encore derrière",_,0,"En l'air."),("Se pose, plié",_,3,"Vers l'arrière."),"Le buste se redresse. Une main peut toucher la glace pour t'aider."),
  ("Finis","Pose l'autre pied et redresse-toi.",("Se pose",_,2,"À plat."),("Plié",_,2,"À plat."),"Bras ouverts.")],
 poses(6,papillon(0),PP,[[0,95],[2,55],[3,45],[6,60]],psi=[[0,0],[6,-20]],vue=290),
 "Très bonne : deux tutoriels parlés et une vidéo.",pre=['360'],
 erreurs=["Tu essaies directement sur la glace : apprends-le d'abord sur l'herbe.","Tu lances la jambe à fond dès le premier essai.","Ton buste tombe : garde la poitrine relevée."],alerte=SOL)

m('b-twist',TG,"Un Butterfly avec une vrille complète en l'air.","Sache parfaitement le Butterfly, et la vrille au sol sur des tapis.",
 [("Entre comme un Butterfly","Glisse sur le pied [d], bras armés vers la [de].",("Suit",_,0,"Au ras de la glace."),(AV,_,3,"Genou plié."),"Tourne vers la [ge]."),
  ("Demi-tour, buste en bas","Pose le pied [g] plié, le buste passe bas et les bras balaient.",("Se pose, plié",_,3,"Porte le poids."),("Reste derrière",_,1,"Prêt à balancer."),"Le buste descend en tournant."),
  ("Lance la jambe [de]","Balance la jambe [de] haut derrière et ouvre le bras [g] vers le haut.",("Pousse",_,3,"Se tend."),("Balance haut derrière",_,0,"Tendu."),"C'est ce bras qui lance la vrille."),
  ("Vrille à plat","Serre les bras et les jambes : le corps fait un tour complet sur lui-même.",("Rejoint l'autre",_,0,"Tendu."),("Tendu",_,0,"Serré contre l'autre."),"Face au ciel au milieu de la vrille."),
  ("Ouvre et reçois sur un pied","Ouvre les bras et pose le pied [d], genou plié.",("Encore en l'air",_,0,"Derrière."),("Se pose, plié",_,3,"Vers l'arrière."),"Buste penché.","Le pied exact à la réception se voit mal."),
  ("Redresse-toi","Pose l'autre pied et relève le buste.",("Se pose",_,2,"À plat."),("Plié",_,2,"À plat."),"Bras ouverts.")],
 poses(6,papillon(1),PP,[[0,95],[2,55],[3,45],[6,60]],psi=[[0,0],[6,-20]],vue=290,monde=0),
 "Moyenne : une vidéo au ralenti très nette. Les pieds suivent la fiche Butterfly. "+S1,pre=['butterfly'],erreurs=["Tu n'as pas encore un Butterfly solide : apprends d'abord la vrille au sol."],alerte=SOL)

m('backflip',VM,"Un salto arrière groupé, avec départ et arrivée sur deux pieds, en glissant doucement.","Cette fiche sert à comprendre la figure, pas à l'apprendre seul. Elle se travaille en salle, avec un entraîneur et des tapis.",
 [("Glisse lentement, bras en haut","Glisse en arrière sur deux pieds, très lentement.",(AR,_,2,"À plat."),(AR,_,2,"À plat."),"Bras tendus vers le ciel.","Le sens de la glisse au départ se voit mal."),
  ("Plie, bras en arrière","Plie les genoux pendant que les bras descendent et passent derrière.",("Plié",_,2,"À plat."),("Plié",_,2,"À plat."),"Buste un peu en avant."),
  ("Lance les bras et saute","Lance les bras vers le haut et saute droit vers le haut.",("Pousse",_,2,"Avant de la lame.",'avant'),("Pousse",_,2,"Avant de la lame.",'avant'),"Corps tendu, regard devant."),
  ("Groupe","Monte les genoux vers la poitrine : le corps bascule en arrière.",("Genou vers la poitrine",_,0,"En l'air."),("Genou vers la poitrine",_,0,"En l'air."),"Mains vers les genoux, tête en arrière."),
  ("Ouvre et reçois","Ouvre le corps, pose les deux pieds et plie beaucoup.",("Se tend, puis plie",_,2,"À plat."),("Se tend, puis plie",_,2,"À plat."),"Buste en avant, bras vers la glace."),
  ("Redresse-toi","Remonte doucement en laissant glisser.",(AR,_,2,"À plat."),(AR,_,2,"À plat."),"Bras devant.")],
 poses(6,[(0,f(H=92,b=6,bras=HAUT)),(1,{}),(1.8,dict(H=62,b=32,c=(-9,0),bras=(130,-50,130,-50,6))),(2.2,dict(H=82,b=16,c=(-4,0),bras=(30,-10,30,-10,8))),(2.5,dict(H=102,b=-4,c=(-2,0),tg=-36,td=-36,bras=HAUT)),
  (2.62,dict(saut=10,yg=3,yd=3,flip=(8,0))),(3.05,dict(saut=52,H=98,b=16,flip=(92,0),g=(20,-9,0),d=(20,9,0),yg=42,yd=42,tg=-16,td=-16,bras=(20,20,20,20,20))),(3.45,dict(saut=62,b=34,flip=(196,0),g=(26,-9,0),d=(26,9,0),yg=54,yd=54,bras=(14,-40,14,-40,20),nez=-16)),(3.85,dict(saut=42,b=26,flip=(290,0),g=(22,-10,0),d=(22,10,0),yg=38,yd=38,nez=0)),
  (4.2,dict(saut=6,H=90,b=22,flip=(348,0),g=(6,-11,0),d=(6,11,0),yg=8,yd=8,tg=0,td=0,bras=(20,-20,20,-20,8))),(4.32,dict(saut=0,flip=(360,0),H=84,b=28,g=(0,-12,0),d=(0,12,0),yg=0,yd=0,c=(-4,0))),(4.65,dict(H=54,b=52,c=(-12,0),bras=(20,-30,20,-30,6))),(5.1,dict(H=58,b=46)),(6,f(flip=(360,0)))],
  [[0,0],[6,0]],[[0,26],[6,22]],1,vue=65,monde=0),
 "Moyenne : une vidéo nette, relue au ralenti. "+S1,erreurs=["Tu l'essaies seul sur la glace : elle s'apprend en salle, avec un entraîneur et des tapis."],
 alerte="Figure à haut risque : une rotation incomplète peut faire tomber sur la tête. Cette fiche sert à comprendre la figure, pas à l'apprendre seul.")

m('sliding-headstand',VM,"Un équilibre sur la tête en glissant, une main de chaque côté.","Sache tenir l'équilibre sur la tête au sol. Mets un casque ou un bonnet épais, des genouillères et des gants, sur une glace neuve.",
 [("Patine à vitesse modérée","Glisse sur deux pieds, sur une glace lisse et propre.",(AV,_,2,"À plat."),(AV,_,2,"À plat."),"Regarde la glace devant toi."),
  ("Glisse sur les genoux","Descends sur les deux genoux, sans t'arrêter.",("Genou au sol",_,2,"Patin derrière."),("Genou au sol",_,2,"Patin derrière."),"Buste droit."),
  ("Pose la tête et les mains","Pose le haut du crâne et les deux mains en triangle, jambes tendues derrière.",("Tendu derrière",_,1,"Avant de la lame posé.",'avant'),("Tendu derrière",_,1,"Avant de la lame posé.",'avant'),"Mains un peu en arrière de la tête, ventre serré."),
  ("Monte les genoux groupés","Ramène les genoux vers la poitrine et laisse monter le bassin.",("Genou plié",_,0,"Contre la poitrine."),("Genou plié",_,0,"Contre la poitrine."),"Garde du poids sur les mains pour protéger le cou."),
  ("Tends les jambes","Tends les jambes vers le haut, serrées ou écartées.",("Tendu vers le haut",_,0,"Immobile."),("Tendu vers le haut",_,0,"Immobile."),"Corps droit."),
  ("Redescends","Refais le même chemin en sens inverse, genoux puis pieds.",("Genou, puis pied",_,2,"Se pose."),("Genou, puis pied",_,2,"Se pose."),"Relève la tête en dernier.")],
 poses(6,[(0,f()),(.8,f()),(1.4,dict(H=56,b=26,c=(-8,0),g=(-26,-11,0),d=(-26,11,0),yg=4,yd=4,tg=-40,td=-40,bras=HOR)),(1.75,dict(H=49,b=8,c=(0,0),g=(-42,-10,0),d=(-42,10,0),yg=2,yd=2,tg=-72,td=-72)),(2.1,{}),
  (2.5,dict(H=58,b=84,c=(-4,0),g=(-46,-10,0),d=(-46,10,0),yg=0,yd=0,tg=-56,td=-56,mg=(1,42,-27,9),md=(1,42,27,9),bras=(60,-20,60,-20,60))),(3,dict(H=70,b=118,c=(4,0),g=(-50,-11,0),d=(-50,11,0),nez=-8)),
  (3.3,dict(rc=1,H=78,b=96,flip=(-50,0),c=(18,0),g=(6,-10,0),d=(6,10,0),yg=30,yd=30,tg=-20,td=-20)),(3.7,dict(H=80,b=44,flip=(-140,0),c=(32,0),g=(30,-10,0),d=(30,10,0),yg=36,yd=36,mg=(1,40,-27,9),md=(1,40,27,9),nez=0)),(4,dict(H=79,b=22,flip=(-162,0),c=(36,0),g=(32,-10,0),d=(32,10,0),yg=36,yd=36)),
  (4.5,dict(H=78,b=0,flip=(-180,0),c=(44,0),g=(0,-10,0),d=(0,10,0),yg=-35,yd=-35,tg=-4,td=-4,mg=(1,28,-28,9),md=(1,28,28,9))),(5,{}),(5.25,dict(H=79,b=30,flip=(-152,0),c=(34,0),g=(32,-10,0),d=(32,10,0),yg=38,yd=38,tg=-20,td=-20,mg=(1,40,-27,9),md=(1,40,27,9))),
  (5.45,dict(H=66,b=84,flip=(-48,0),c=(12,0),g=(-12,-10,0),d=(-12,10,0),yg=24,yd=24)),(5.62,dict(rc=0,H=52,b=56,flip=(0,0),c=(-2,0),g=(-40,-10,0),d=(-40,10,0),yg=2,yd=2,tg=-68,td=-68,mg=(.5,42,-27,12),md=(.5,42,27,12))),(5.8,dict(H=62,b=34,mg=(0,42,-27,12),md=(0,42,27,12),g=(-20,-11,0),d=(-20,11,0),tg=-30,td=-30,yg=3,yd=3)),(6,f())],
  [[0,0],[6,0]],[[0,105],[4,80],[6,55]],vue=60,monde=0,zoom=1.15),
 "Très bonne : un tutoriel parlé et deux vidéos.",
 erreurs=["La glace est abîmée : tu risques des coupures et un arrêt brutal.","Tu ne sais pas encore tenir un équilibre sur la tête au sol.","Ton cou porte presque tout : progresse lentement."],alerte="Le cou porte une grande partie du poids : apprends l'équilibre au sol, avec quelqu'un qui t'accompagne, et porte un casque sur la glace.")

F.ecrire(ICI+'/../www/moves.js','LOT FREESTYLE 7','outils/mouvements-lot-7.py')
